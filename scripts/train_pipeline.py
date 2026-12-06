#!/usr/bin/env python3
"""Single-GPU LlamaFactory training, isolated retries, and LoRA export."""
import argparse
from collections import deque
from datetime import datetime, timezone
import json
import math
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import time

import yaml

ROOT = Path(__file__).resolve().parents[1]
OOM = re.compile(r"CUDA out of memory|OutOfMemoryError|CUBLAS_STATUS_ALLOC_FAILED", re.I)


def load(path):
    return yaml.safe_load(path.read_text(encoding="utf-8-sig"))


def require_file(path):
    if not path.is_file() or not path.stat().st_size:
        raise ValueError(f"Missing or empty file: {path}")


def verify_model(path, fp16=False):
    for name in ("config.json", "tokenizer.json"):
        require_file(path / name)
    config = load(path / "config.json")
    index = path / "model.safetensors.index.json"
    if index.is_file():
        shards = set(load(index)["weight_map"].values())
        if not shards:
            raise ValueError(f"Empty model index: {index}")
    else:
        shards = {"model.safetensors"}
    for shard in shards:
        require_file(path / shard)
    if fp16 and config.get("dtype", config.get("torch_dtype")) != "float16":
        raise ValueError(f"Expected FP16 export: {path / 'config.json'}")


def verify_adapter(path):
    for name in ("adapter_config.json", "adapter_model.safetensors"):
        require_file(path / name)


def run_cli(cli, command, config, prefix, dry_run=False):
    if dry_run:
        print(f"{cli} {command}\n{yaml.safe_dump(config, sort_keys=False)}", flush=True)
        return 0, []
    config_path = prefix.with_suffix(".yaml")
    config_path.write_text(yaml.safe_dump(config, sort_keys=False), encoding="utf-8")
    tail = deque(maxlen=100)
    with prefix.with_suffix(".log").open("w", encoding="utf-8", errors="replace") as log:
        with subprocess.Popen(
            [str(cli), command, str(config_path)], cwd=ROOT,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
            encoding="utf-8", errors="replace", start_new_session=True,
        ) as process:
            try:
                for line in process.stdout:
                    print(line, end="", flush=True)
                    log.write(line)
                    log.flush()
                    tail.append(line)
                return process.wait(), tail
            except BaseException:
                try:
                    os.killpg(process.pid, signal.SIGTERM)
                    process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    os.killpg(process.pid, signal.SIGKILL)
                    process.wait()
                except ProcessLookupError:
                    pass
                raise


def build_train_config(template, stage, model, data_dir, quick):
    config = load(template)
    if config.get("stage") != stage or config.get("finetuning_type") != "lora":
        raise ValueError(f"Expected a {stage} LoRA training config: {template}")
    forbidden = {"adapter_name_or_path", "ref_model", "ref_model_adapters", "resume_from_checkpoint"}
    if forbidden & config.keys():
        raise ValueError(f"Remove historical model/resume overrides from {template}: {forbidden & config.keys()}")
    if config.get("bf16") or config.get("pure_bf16") or not config.get("fp16"):
        raise ValueError(f"Training on this GPU requires fp16: {template}")
    if config.get("flash_attn") == "fa2":
        raise ValueError(f"FlashAttention 2 is unsupported on Turing: {template}")
    config.update(model_name_or_path=str(model), dataset_dir=str(data_dir),
                  dataset=f"{stage}_train", overwrite_output_dir=False)
    if stage == "sft" and config.get("do_eval"):
        config["eval_dataset"] = "sft_val"
    if quick:
        config.update(max_steps=10, logging_steps=1, save_strategy="steps", save_steps=10)
    return config


def run_with_oom_retry(cli, config, adapter, attempts, logs, args):
    config = dict(config)
    if args.batch_size is not None:
        config["per_device_train_batch_size"] = args.batch_size
    batch = int(config["per_device_train_batch_size"])
    accumulation = int(config["gradient_accumulation_steps"])
    effective_batch = batch * accumulation
    for attempt in range(args.oom_retries + 1):
        prefix = logs / f"{config['stage']}_attempt_{attempt+1}"
        attempt_dir = attempts / f"{config['stage']}_{attempt+1}"
        config["output_dir"] = str(attempt_dir)
        status, tail = run_cli(cli, "train", config, prefix, args.dry_run)
        if args.dry_run:
            return
        if status == 0:
            verify_adapter(attempt_dir)
            attempt_dir.rename(adapter)
            print(f"Adapter: {adapter}", flush=True)
            return
        if not OOM.search("".join(tail)) or attempt == args.oom_retries:
            raise RuntimeError(f"Training failed with exit {status}. See {prefix.with_suffix('.log')}")
        if batch > 1:
            next_batch = next(size for size in range(batch//2, 0, -1)
                              if effective_batch % size == 0)
            batch = next_batch
            config.update(per_device_train_batch_size=batch,
                          gradient_accumulation_steps=effective_batch//batch)
        else:
            cutoff = int(config["cutoff_len"])
            if cutoff <= 256:
                raise RuntimeError("OOM at minimum retry cutoff of 256.")
            config.update(cutoff_len=max(256, math.floor(cutoff*0.75)),
                          per_device_eval_batch_size=1)
        message = (
            f"OOM retry after attempt {attempt+1}: "
            f"batch={batch} accumulation={config['gradient_accumulation_steps']} "
            f"effective_batch={effective_batch} cutoff={config['cutoff_len']}"
        )
        with (logs / "oom_retries.log").open("a", encoding="utf-8") as log:
            print(message, file=log)
        print(message, flush=True)
        time.sleep(5)


def merge(cli, model, adapter, output, logs, label, template, device, dry_run):
    staged = output.with_name(f".{output.name}.{logs.name}.exporting")
    config = dict(model_name_or_path=str(model), adapter_name_or_path=str(adapter),
                  finetuning_type="lora", template=template, infer_dtype="float16",
                  export_dir=str(staged), export_size=2, export_device=device,
                  export_legacy_format=False)
    if not dry_run:
        verify_model(model)
        verify_adapter(adapter)
        if os.path.lexists(output) or os.path.lexists(staged):
            raise FileExistsError(f"Output or staging path already exists: {output}")
        output.parent.mkdir(parents=True, exist_ok=True)
    status, _ = run_cli(cli, "export", config, logs / f"merge_{label}", dry_run)
    if status:
        raise RuntimeError(f"Export failed with exit {status}. See {logs / ('merge_' + label + '.log')}")
    if not dry_run:
        verify_model(staged, fp16=True)
        staged.rename(output)
    print(f"Export destination: {output}", flush=True)


def train(cli, args, logs):
    manifest = load(args.manifest)
    original = Path(manifest["assets"]["ASSET_SFT_BEST"]["base_model_path_from_config"])
    data = (args.data_dir or ROOT / "data/processed" / ("quick" if args.quick else "")).resolve()
    models = (args.model_dir or ROOT / "models" / ("smoke" if args.quick else "")).resolve()
    checkpoints = models / "checkpoints"
    attempts = checkpoints / "attempts" / logs.name
    stages = ("sft", "dpo") if args.stage == "all" else (args.stage,)
    final_models = {stage: models / f"{stage}_final" for stage in ("sft", "dpo")}
    adapters = {stage: checkpoints / f"{stage}_lora" for stage in stages}
    templates = {"sft": args.sft_config, "dpo": args.dpo_config}
    for stage in stages:
        for target in (final_models[stage], adapters[stage]):
            if os.path.lexists(target) and not args.dry_run:
                raise FileExistsError(f"Refusing to overwrite {target}")
    if not args.dry_run:
        stats = load(data / "data_stats.json")
        if bool(stats["quick"]) != args.quick:
            raise ValueError("Training and data preparation must use the same quick/full mode.")
        entries = load(data / "dataset_info.json")
        for key in sorted({f"{stage}_train" for stage in stages} | ({"sft_val"} if "sft" in stages else set())):
            require_file(data / entries[key]["file_name"])
        verify_model(original if "sft" in stages else final_models["sft"])
        attempts.mkdir(parents=True, exist_ok=False)
    configs = {}
    for stage in stages:
        model = original if stage == "sft" else final_models["sft"]
        configs[stage] = build_train_config(templates[stage], stage, model, data, args.quick)
    for stage in stages:
        config = configs[stage]
        run_with_oom_retry(cli, config, adapters[stage], attempts, logs, args)
        merge(cli, Path(config["model_name_or_path"]), adapters[stage], final_models[stage],
              logs, stage, config["template"], args.export_device, args.dry_run)


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--dry-run", action="store_true")
    common.add_argument("--export-device", choices=("auto", "cpu"), default="auto")
    subparsers = parser.add_subparsers(dest="command", required=True)
    training = subparsers.add_parser("train", parents=[common])
    training.add_argument("--stage", choices=("sft", "dpo", "all"), default="all")
    training.add_argument("--manifest", type=Path, default=ROOT / "configs/asset_manifest.yaml")
    training.add_argument("--sft-config", type=Path, default=ROOT / "configs/sft_best.yaml")
    training.add_argument("--dpo-config", type=Path, default=ROOT / "configs/dpo_best.yaml")
    training.add_argument("--data-dir", type=Path)
    training.add_argument("--model-dir", type=Path, help="Separate output root for an independent run")
    training.add_argument("--quick", action="store_true")
    training.add_argument("--batch-size", type=int, help="Explicit batch override, e.g. for OOM testing")
    training.add_argument("--oom-retries", type=int, choices=range(4), default=3)
    export = subparsers.add_parser("merge", parents=[common])
    export.add_argument("--base", type=Path, required=True)
    export.add_argument("--adapter", type=Path, required=True)
    export.add_argument("--output", type=Path, required=True)
    export.add_argument("--template", default="qwen")
    args = parser.parse_args()
    if args.command == "train" and args.batch_size is not None and args.batch_size < 1:
        parser.error("--batch-size must be positive")
    return args


def preflight(dry_run):
    result = subprocess.run(
        ["nvidia-smi", "--query-gpu=index,name,memory.free", "--format=csv,noheader,nounits"],
        text=True, capture_output=True, check=False, timeout=15,
    )
    print((result.stdout or result.stderr).strip(), flush=True)
    if not dry_run and result.returncode:
        raise RuntimeError("nvidia-smi failed. Check WSL GPU visibility.")


def main():
    args = parse_args()
    executable_dir = Path(sys.executable).parent
    cli = executable_dir / "llamafactory-cli"
    os.environ["PATH"] = str(executable_dir) + os.pathsep + os.environ.get("PATH", "")
    os.environ.setdefault("CUDA_VISIBLE_DEVICES", "0")
    if len(os.environ["CUDA_VISIBLE_DEVICES"].split(",")) != 1:
        raise ValueError("Select a single GPU using CUDA_VISIBLE_DEVICES.")
    os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")
    os.environ["FORCE_TORCHRUN"] = "0"
    try:
        preflight(args.dry_run)
    except OSError:
        if not args.dry_run:
            raise
        print("nvidia-smi unavailable for dry run.")
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    logs = ROOT / "logs" / f"week8_day40_{run_id}"
    def dispatch():
        if args.command == "train":
            train(cli, args, logs)
        else:
            merge(cli, args.base.resolve(), args.adapter.resolve(), args.output.resolve(),
                  logs, "standalone", args.template, args.export_device, args.dry_run)
    if args.dry_run:
        dispatch()
        return
    import fcntl
    require_file(cli)
    logs.mkdir(parents=True, exist_ok=False)
    print(f"Log directory: {logs}", flush=True)
    with (logs.parent / ".training.lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise RuntimeError("A pipeline training or export is already active.") from exc
        dispatch()


def terminate(_signum, _frame):
    raise KeyboardInterrupt


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, terminate)
    try:
        main()
    except (OSError, ValueError, RuntimeError, KeyError, subprocess.SubprocessError) as exc:
        sys.exit(f"ERROR: {exc}")
    except KeyboardInterrupt:
        sys.exit("Interrupted.")
