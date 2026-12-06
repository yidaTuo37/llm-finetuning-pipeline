"""Compare completed Day 42 runs using the Day 41 CEval protocol."""
import argparse
import csv
import gc
import json
import math
import statistics
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

from step2b_distill import ROOT, compatible_model_path, project_path
from step3_eval import benchmark, save_json


def disk_gb(path):
    return sum(p.stat().st_size for p in path.rglob("*") if p.is_file()) / 10**9


class FirstToken:
    def __init__(self):
        self.prompt_seen = False
        self.at = None

    def put(self, _tokens):
        if not self.prompt_seen:
            self.prompt_seen = True
        elif self.at is None:
            self.at = time.perf_counter()

    def end(self):
        pass


def profile(path, prompts, torch, transformers):
    torch.cuda.empty_cache()
    torch.cuda.reset_peak_memory_stats()
    tokenizer = transformers.AutoTokenizer.from_pretrained(path)
    model = transformers.AutoModelForCausalLM.from_pretrained(
        path, torch_dtype=torch.float16, attn_implementation="sdpa",
        device_map={"": 0}).eval()
    trials = []
    for n, prompt in enumerate([prompts[0], *prompts]):
        inputs = tokenizer.apply_chat_template(
            [{"role": "user", "content": prompt}], tokenize=True, add_generation_prompt=True,
            return_dict=True, return_tensors="pt").to("cuda")
        streamer = FirstToken()
        torch.cuda.synchronize()
        start = time.perf_counter()
        with torch.inference_mode():
            output = model.generate(
                **inputs, do_sample=False, max_new_tokens=256 if n else 16,
                pad_token_id=tokenizer.eos_token_id, streamer=streamer)
        torch.cuda.synchronize()
        done = time.perf_counter()
        count = output.shape[1] - inputs["input_ids"].shape[1]
        if streamer.at is None:
            raise RuntimeError("Generation returned no token timestamp")
        if n:
            trials.append({"prompt": prompt, "new_tokens": count,
                           "ttft_ms": (streamer.at - start) * 1000,
                           "tokens_per_s": count / (done - start),
                           "response": tokenizer.decode(output[0, -count:], skip_special_tokens=True)})
    peak = torch.cuda.max_memory_allocated() / 2**30
    del model, inputs, output
    gc.collect()
    torch.cuda.empty_cache()
    return trials, peak


def training_history(path):
    updates = []
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if line.startswith("{"):
            obj = json.loads(line)
            if "train_loss" in obj:
                updates.append(obj)
    expected = "epoch 2 complete:"
    source = path.read_text(encoding="utf-8-sig")
    if not updates or expected not in source or "Exported standalone student:" not in source:
        raise ValueError(f"Expected a successful two-epoch training log: {path}")
    if not all(math.isfinite(row[key]) for row in updates for key in ("train_loss", "kl_loss", "ce_loss")):
        raise ValueError(f"Nonfinite training metrics in {path}")
    return updates


def publish(path, value):
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="", dir=path.parent,
                                     delete=False) as f:
        f.write(value)
        staging = Path(f.name)
    staging.replace(path)


def report(out, rows, steps, log, run):
    import io
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    figure, axis = plt.subplots(figsize=(8, 4))
    for key in ("train_loss", "kl_loss", "ce_loss"):
        axis.plot([s["step"] for s in steps], [s[key] for s in steps], label=key)
    axis.set(xlabel="Optimizer step", ylabel="Loss")
    axis.legend()
    figure.tight_layout()
    figure.savefig(run / "distill_loss.png", dpi=180)
    plt.close(figure)
    csv_buffer = io.StringIO()
    writer = csv.DictWriter(csv_buffer, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
    baseline, distilled, teacher = rows
    improvement = distilled["ceval_pct"] - baseline["ceval_pct"]
    before_loss, after_loss = [
        statistics.mean(s["train_loss"] for s in steps if s["epoch"] == i) for i in (1, 2)]
    text = f"""# 知识蒸馏对比与分析

训练日志位于 `{log}`。本次记录了 {len(steps)} 次优化器更新。第 1、2 轮训练损失均值分别为 {before_loss:.4f} 和 {after_loss:.4f}。

![训练损失]({run.name}/distill_loss.png)

| 模型 | CEval（%） | 吞吐（token/s） | TTFT（ms） | 峰值显存（GiB） | 文件大小（GB） |
| --- | ---: | ---: | ---: | ---: | ---: |
"""
    for row in rows:
        text += (f'| {row["model"]} | {row["ceval_pct"]:.2f} | {row["tokens_per_s"]:.2f} | '
                 f'{row["ttft_ms"]:.2f} | {row["peak_vram_gib"]:.3f} | {row["disk_gb"]:.3f} |\n')
    text += f"""
CEval 沿用 Day 41 的 OpenCompass 配置，按该配置纳入的科目取准确率均值。三组均使用 FP16 推理，教师在训练阶段以 NF4 加载。固定中文提示分别经过一次预热和三次计时，采用贪心生成，上限 256 token。TTFT 从请求生成到首个 token 发出，吞吐包含首 token 等待，峰值显存取 PyTorch 分配峰值并包含已加载权重。详细回答、科目与类别分数保存在 `{run.name}/`。

蒸馏后学生的 CEval 相对基线变化为 {improvement:+.2f} 个百分点，与教师的差值为 {distilled["ceval_pct"] - teacher["ceval_pct"]:+.2f} 个百分点。7B 与 0.5B 的标称参数量相差约 14 倍，学生容量会限制可迁移的行为。训练来自通用指令数据，CEval 测量学科选择题表现，两者分布不同。此次只评估一个温度和损失权重组合，无法单独估计这两个超参数的贡献。蒸馏前后的学生具有相同架构，吞吐和 TTFT 还受输出长度影响，单次对比只能反映记录中的测试条件。
"""
    publish(out / "distill_comparison.csv", csv_buffer.getvalue())
    publish(out / "distill_analysis.md", text)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--train-log", type=Path, required=True)
    parser.add_argument("--teacher", type=Path)
    parser.add_argument("--student")
    parser.add_argument("--distilled", type=Path)
    parser.add_argument("--config", type=Path, default=ROOT / "configs/distill_config.yaml")
    args = parser.parse_args()

    import torch
    import transformers
    import yaml

    cfg = yaml.safe_load(args.config.read_text(encoding="utf-8"))
    log = project_path(args.train_log)
    steps = training_history(log)
    student = args.student or cfg["student"]
    baseline = Path(student).expanduser()
    if not baseline.is_dir():
        from huggingface_hub import snapshot_download
        baseline = Path(snapshot_download(student, allow_patterns=[
            "*.json", "*.safetensors", "*.jinja", "merges.txt", "vocab.*"]))
    model_paths = {
        "baseline_0.5b": baseline.resolve(),
        "distilled_0.5b": project_path(args.distilled or cfg["output"]).resolve(),
        "teacher_7b_dpo": project_path(args.teacher or cfg["teacher"]).resolve(),
    }
    if len(set(model_paths.values())) != 3:
        raise ValueError("Expected three distinct model paths")
    for path in model_paths.values():
        if not (path / "config.json").is_file():
            raise FileNotFoundError(path / "config.json")
    free, _ = torch.cuda.mem_get_info()
    if free < 20 * 2**30:
        raise RuntimeError("Expected at least 20 GiB of free VRAM before evaluation")
    out = ROOT / "reports"
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    run = out / f"distill_{stamp}"
    run.mkdir(parents=True)
    prompts = [
        "用通俗语言解释缓存和内存的区别，并给两个例子。",
        "写一段 Python 代码统计列表中每个元素出现的次数，并解释复杂度。",
        "请用中文分点说明如何验证一份实验报告的结果可以复现。",
    ]
    comparison = []
    for label, path in model_paths.items():
        arm = run / label
        arm.mkdir()
        print(f"Evaluating {label} from {path}", flush=True)
        eval_path = compatible_model_path(path, arm / "model")
        score = benchmark(SimpleNamespace(model_path=eval_path, datasets="ceval", quick=False), arm)
        trials, peak = profile(eval_path, prompts, torch, transformers)
        save_json(arm / "generation_profile.json", trials)
        groups = json.loads((arm / "ceval_groups.json").read_text(encoding="utf8"))
        comparison.append({
            "model": label, "source": str(path), "ceval_pct": score["ceval_avg"],
            **{f"ceval_{key}_pct": value for key, value in sorted(groups.items())},
            "tokens_per_s": round(statistics.median(t["tokens_per_s"] for t in trials), 3),
            "ttft_ms": round(statistics.median(t["ttft_ms"] for t in trials), 3),
            "peak_vram_gib": round(peak, 3), "disk_gb": round(disk_gb(path), 3),
        })
    save_json(run / "comparison.json", comparison)
    report(out, comparison, steps, log, run)
    print(f"Reports saved in {out}", flush=True)


if __name__ == "__main__":
    main()
