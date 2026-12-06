"""Train a standalone Qwen2.5 student with token-level forward KL."""
import argparse
import json
import math
import os
import random
import tempfile
import time
from pathlib import Path

os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")
ROOT = Path(__file__).resolve().parents[1]


def project_path(value):
    return ROOT / Path(value).expanduser()


def compatible_model_path(path, overlay):
    """Expose a compatible tokenizer config beside links to the original model."""
    config_path = path / "tokenizer_config.json"
    if not config_path.is_file():
        return path
    config = json.loads(config_path.read_text(encoding="utf-8"))
    legacy = config.get("extra_special_tokens")
    if not isinstance(legacy, list):
        return path

    # This export used a list of unnamed special tokens. Keep their order
    # and metadata while moving them to the list field Transformers expects.
    special_map = path / "special_tokens_map.json"
    mapped = json.loads(special_map.read_text(encoding="utf-8")) if special_map.is_file() else {}
    merged = {}
    for token in [*config.get("additional_special_tokens", []),
                  *mapped.get("additional_special_tokens", []), *legacy]:
        content = token["content"] if isinstance(token, dict) else token
        merged.setdefault(content, token)
    config["additional_special_tokens"] = list(merged.values())
    config.pop("extra_special_tokens")

    overlay.mkdir()
    for entry in path.iterdir():
        if entry.name != config_path.name:
            (overlay / entry.name).symlink_to(entry.resolve(), target_is_directory=entry.is_dir())
    (overlay / config_path.name).write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n",
                                            encoding="utf-8")
    print(f"Normalized legacy extra_special_tokens for {path}", flush=True)
    return overlay


def messages(row):
    result = []
    if row.get("system"):
        result.append({"role": "system", "content": row["system"]})
    if "conversations" in row:
        roles = {"human": "user", "gpt": "assistant"}
        result.extend({"role": roles[turn["from"]], "content": turn["value"]}
                      for turn in row["conversations"])
    else:
        for question, answer in row.get("history", []):
            result.extend([{"role": "user", "content": question},
                           {"role": "assistant", "content": answer}])
        prompt = "\n".join(filter(None, [row["instruction"], row.get("input")]))
        result.extend([{"role": "user", "content": prompt},
                       {"role": "assistant", "content": row["output"]}])
    if not result or result[-1]["role"] != "assistant":
        raise ValueError("Training row must end with an assistant reply")
    return result


def encode(tokenizer, row, limit):
    conversation = messages(row)
    full = tokenizer.apply_chat_template(conversation, tokenize=True, return_dict=False)
    mask = [False] * len(full)
    for pos, turn in enumerate(conversation):
        if turn["role"] != "assistant":
            continue
        prefix = tokenizer.apply_chat_template(conversation[:pos], tokenize=True,
                                               add_generation_prompt=True, return_dict=False)
        through_reply = tokenizer.apply_chat_template(conversation[:pos + 1], tokenize=True, return_dict=False)
        if full[:len(prefix)] != prefix or full[:len(through_reply)] != through_reply:
            raise ValueError("Chat template does not preserve assistant boundaries")
        stop = len(through_reply)
        # Keep the end-of-turn token, while masking layout after it.
        if tokenizer.eos_token_id in through_reply[len(prefix):]:
            stop = through_reply.index(tokenizer.eos_token_id, len(prefix)) + 1
        mask[len(prefix):stop] = [True] * (stop - len(prefix))
    return full[:limit], mask[:limit]


def load_teacher(path, torch, transformers):
    if not (path / "config.json").is_file():
        raise FileNotFoundError(f"Merged DPO teacher not found: {path}. Pass --teacher with its directory.")
    config = transformers.AutoConfig.from_pretrained(path)
    if config.model_type != "qwen2" or config.vocab_size != 152064 or getattr(config, "quantization_config", None):
        raise ValueError("Expected merged, unquantized Qwen2.5 DPO weights as the teacher source")
    quant = transformers.BitsAndBytesConfig(
        load_in_4bit=True, bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype=torch.float16, bnb_4bit_use_double_quant=True)
    return transformers.AutoModelForCausalLM.from_pretrained(
        path, quantization_config=quant, torch_dtype=torch.float16,
        device_map={"": 0}, attn_implementation="sdpa").eval().requires_grad_(False)


def training_loss(base, teacher, ids, mask, shared_ids, cfg, torch, checkpoint):
    import torch.nn.functional as F

    with torch.no_grad():
        target_hidden = teacher.model(input_ids=ids, use_cache=False).last_hidden_state[0, :-1][mask]
    student_hidden = base.model(input_ids=ids, use_cache=False).last_hidden_state[0, :-1][mask]
    labels = ids[0, 1:][mask]
    temperature = cfg["temperature"]

    def chunk_loss(student_states, teacher_states, target_ids):
        with torch.no_grad():
            teacher_logits = teacher.lm_head(teacher_states).index_select(-1, shared_ids).float()
            teacher_logp = F.log_softmax(teacher_logits / temperature, dim=-1)
        student_logits = base.lm_head(student_states).float()
        shared_student_logits = student_logits.index_select(-1, shared_ids)
        student_logp = F.log_softmax(shared_student_logits / temperature, dim=-1)
        kl = F.kl_div(student_logp, teacher_logp, log_target=True, reduction="sum")
        ce = F.cross_entropy(student_logits, target_ids, reduction="sum")
        return torch.stack((kl, ce))

    chunks = zip(student_hidden.split(cfg["chunk_tokens"]), target_hidden.split(cfg["chunk_tokens"]),
                 labels.split(cfg["chunk_tokens"]))
    kl, ce = torch.stack([checkpoint(chunk_loss, *chunk, use_reentrant=False)
                          for chunk in chunks]).sum(dim=0) / labels.numel()
    return cfg["alpha"] * temperature ** 2 * kl + (1 - cfg["alpha"]) * ce, kl, ce


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=ROOT / "configs/distill_config.yaml")
    parser.add_argument("--teacher", type=Path)
    parser.add_argument("--student", help="Local student directory or Hugging Face model ID")
    parser.add_argument("--train-data", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--smoke", action="store_true", help="Run one optimizer step and export separately")
    args = parser.parse_args()

    import bitsandbytes as bnb
    import torch
    import transformers
    import yaml
    from peft import LoraConfig, get_peft_model
    from torch.utils.checkpoint import checkpoint

    cfg = yaml.safe_load(args.config.read_text(encoding="utf-8"))
    teacher_path = project_path(args.teacher or cfg["teacher"])
    student_source = args.student or cfg["student"]
    data = project_path(args.train_data or (
        "data/processed/quick/train.json" if args.smoke else cfg["train_data"]))
    output = project_path(args.output or (
        "models/smoke/distill_0_5b" if args.smoke else cfg["output"]))
    if output.exists():
        raise FileExistsError(f"Export already exists: {output}. Use --output for another run.")
    if not torch.cuda.is_available():
        raise RuntimeError("CUDA is required")
    if cfg["temperature"] <= 0 or not 0 <= cfg["alpha"] <= 1:
        raise ValueError("Temperature must be positive and alpha must lie in [0, 1]")
    free, total = torch.cuda.mem_get_info()
    print(f"GPU={torch.cuda.get_device_name()} free={free/2**30:.2f}/{total/2**30:.2f} GiB", flush=True)
    if free < 20 * 2**30:
        raise RuntimeError("Expected at least 20 GiB of free VRAM. Stop other GPU workloads.")
    rng = random.Random(cfg["seed"])
    torch.manual_seed(cfg["seed"])
    tokenizer = transformers.AutoTokenizer.from_pretrained(student_source)
    with tempfile.TemporaryDirectory(prefix="distill-tokenizer-") as tmp:
        tokenizer_path = compatible_model_path(teacher_path, Path(tmp) / "model")
        teacher_tokenizer = transformers.AutoTokenizer.from_pretrained(tokenizer_path)
    vocab = tokenizer.get_vocab()
    if (teacher_tokenizer.get_vocab() != vocab
            or teacher_tokenizer.eos_token_id != tokenizer.eos_token_id):
        raise ValueError("Teacher and student vocabulary or EOS differ. Verify the merged teacher export.")
    token_ids = sorted(set(vocab.values()))
    teacher_config = transformers.AutoConfig.from_pretrained(teacher_path)
    student_config = transformers.AutoConfig.from_pretrained(student_source)
    if student_config.model_type != "qwen2" or teacher_config.model_type != "qwen2":
        raise ValueError("Expected Qwen2-based teacher and student")
    if not token_ids or token_ids[0] < 0 or token_ids[-1] >= min(
            teacher_config.vocab_size, student_config.vocab_size):
        raise ValueError("Tokenizer IDs must fit both model outputs")
    print(f"Shared tokenizer IDs={len(token_ids)} teacher logits={teacher_config.vocab_size} "
          f"student logits={student_config.vocab_size}", flush=True)
    shared_ids = torch.tensor(token_ids, dtype=torch.long, device="cuda")
    rows = json.loads(data.read_text(encoding="utf-8"))
    if not isinstance(rows, list):
        raise ValueError("Expected an array from step1_data_prep.py")
    rng.shuffle(rows)
    limit = 2 if args.smoke else cfg["train_examples"]
    samples = []
    skipped = 0
    for row in rows:
        tokens, mask = encode(tokenizer, row, min(256, cfg["max_length"]) if args.smoke else cfg["max_length"])
        if any(mask[1:]):
            samples.append((tokens, mask[1:]))
            if len(samples) == limit:
                break
        else:
            skipped += 1
    if len(samples) != limit:
        raise ValueError(f"Need {limit} examples with an assistant target, got {len(samples)} from {data}")

    teacher = load_teacher(teacher_path, torch, transformers)
    base = transformers.AutoModelForCausalLM.from_pretrained(
        student_source, torch_dtype=torch.float16, attn_implementation="sdpa").to("cuda")
    base.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
    student = get_peft_model(base, LoraConfig(
        task_type="CAUSAL_LM", r=16, lora_alpha=32, lora_dropout=0.05,
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"]))
    student.train()
    params = [p for p in student.parameters() if p.requires_grad]
    for param in params:
        param.data = param.data.float()
    optim = bnb.optim.PagedAdamW8bit(params, lr=cfg["learning_rate"])
    epochs = 1 if args.smoke else cfg["epochs"]
    accum = len(samples) if args.smoke else cfg["grad_accum"]
    updates = epochs * math.ceil(len(samples) / accum)
    scheduler = transformers.get_cosine_schedule_with_warmup(
        optim, int(cfg["warmup_ratio"] * updates), updates)
    scaler = torch.amp.GradScaler("cuda", init_scale=256.0)
    print(json.dumps({"teacher": str(teacher_path), "student": student_source, "data": str(data),
                      "samples": len(samples), "no_assistant_target": skipped,
                      "epochs": epochs, "optimizer_steps_planned": updates,
                      "smoke": args.smoke, "config": cfg}), flush=True)
    start = time.perf_counter()
    step = 0
    for epoch in range(1, epochs + 1):
        rng.shuffle(samples)
        epoch_steps = step
        for offset in range(0, len(samples), accum):
            group = samples[offset:offset + accum]
            optim.zero_grad(set_to_none=True)
            metrics = []
            for tokens, target_mask in group:
                ids = torch.tensor([tokens], device="cuda")
                mask = torch.tensor(target_mask, device="cuda", dtype=torch.bool)
                loss, kl, ce = training_loss(base, teacher, ids, mask, shared_ids, cfg, torch, checkpoint)
                values = torch.stack((loss, kl, ce)).detach().tolist()
                if not all(math.isfinite(n) for n in values):
                    raise FloatingPointError(f"Nonfinite student loss at epoch={epoch}, offset={offset}: {values}")
                metrics.append(values)
                scaler.scale(loss / len(group)).backward()
            scale_before = scaler.get_scale()
            scaler.unscale_(optim)
            torch.nn.utils.clip_grad_norm_(params, 1.0)
            scaler.step(optim)
            scaler.update()
            if scaler.get_scale() < scale_before:
                raise FloatingPointError(f"FP16 gradient overflow at epoch={epoch}, offset={offset}")
            scheduler.step()
            step += 1
            loss, kl, ce = [sum(column) / len(group) for column in zip(*metrics)]
            print(json.dumps({"epoch": epoch, "step": step, "train_loss": loss, "kl_loss": kl,
                              "ce_loss": ce, "elapsed_s": round(time.perf_counter() - start, 2),
                              "peak_vram_gib": round(torch.cuda.max_memory_allocated() / 2**30, 3)}), flush=True)
        print(f"epoch {epoch} complete: {step - epoch_steps} optimizer updates", flush=True)

    del teacher, optim, scheduler
    torch.cuda.empty_cache()
    merged = student.merge_and_unload(safe_merge=True).eval()
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=f".{output.name}.", dir=output.parent) as tmp:
        staging = Path(tmp) / output.name
        merged.save_pretrained(staging, safe_serialization=True)
        tokenizer.save_pretrained(staging)
        staging.rename(output)
    print(f"Exported standalone student: {output}", flush=True)


if __name__ == "__main__":
    main()
