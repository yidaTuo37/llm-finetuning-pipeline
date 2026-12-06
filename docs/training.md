# Pipeline Training

将压缩包内的目录与文件放到 WSL 工程根目录 `/home/yidatuo37/projects/week8_pipeline`。任务群 A 已安装的 `configs/asset_manifest.yaml` 提供模型和数据源路径。若项目已有顶层 README，可把本说明保留为 `docs/training.md`，并从根 README 链接。

## 冒烟验证

在 Ubuntu 终端从工程根目录运行。每个训练阶段最多执行 10 步，两个合并阶段仍会写出完整 7B FP16 模型，请预留约 35 GiB 磁盘空间。运行前结束当前占用 GPU 的推理任务。

```bash
cd /home/yidatuo37/projects/week8_pipeline
set -o pipefail
train_python="$HOME/miniconda3/envs/llm_exp/bin/python"
mkdir -p logs
stamp="$(date +%Y%m%d-%H%M%S)"
"$train_python" scripts/step1_data_prep.py --quick 2>&1 | tee "logs/week8_day40_data_quick_${stamp}.log" &&
bash scripts/step2_train.sh --quick --dry-run 2>&1 | tee "logs/week8_day40_dry_run_${stamp}.log" &&
bash scripts/step2_train.sh --quick 2>&1 | tee "logs/week8_day40_train_quick_${stamp}.log"
```

快速数据位于 `data/processed/quick/`，模型位于 `models/smoke/`。每次训练另建 `logs/week8_day40_<UTC 时间>/`，保存每个阶段的实际配置和日志。工具会保留已有的模型产物；如需独立重跑，传入一个新的 `--model-dir`。如果训练成功但模型导出失败，可直接用 `merge_lora.sh --base <基座> --adapter <适配器> --output <目标>` 继续合并。合并后的 SFT 已存在时，可用 `step2_train.sh --stage dpo` 单独继续 DPO。恢复快速运行时也带上 `--quick`。

## 正式数据与可复现性

```bash
cd /home/yidatuo37/projects/week8_pipeline
set -o pipefail
train_python="$HOME/miniconda3/envs/llm_exp/bin/python"
mkdir -p logs
stamp="$(date +%Y%m%d-%H%M%S)"
"$train_python" scripts/step1_data_prep.py --seed 42 2>&1 | tee "logs/week8_day40_data_${stamp}.log" &&
check="$(mktemp -d)" &&
"$train_python" scripts/step1_data_prep.py --seed 42 --output-dir "$check" 2>&1 | tee "logs/week8_day40_data_repeat_${stamp}.log" &&
cmp data/processed/train.json "$check/train.json" &&
cmp data/processed/val.json "$check/val.json" &&
sha256sum data/processed/train.json data/processed/val.json | tee "logs/week8_day40_data_sha256_${stamp}.log"
```

正式数据产物在 `data/processed/`。SFT 全量读取两份 Week 2 原始数据，按施工约定执行格式校验、字符长度过滤、精确与近似去重，再按固定种子 9:1 切分。近似去重用 MinHash 候选检索和 Jaccard 核验。DPO 保留 Week 4 全部 701 对与原有的训练设置，不额外划分验证集。快速模式才抽样。报告 `data/processed/data_stats.json` 的 token 统计来自本地 Qwen2.5 tokenizer 对完整对话模板的编码。

快速链路验收后，正式训练用 `bash scripts/step2_train.sh`。输出为 `models/sft_final/` 和 `models/dpo_final/`。SFT 使用 LR05 的主超参数和适配本机显存的 NF4 FP16。DPO 接续该 SFT 合并权重，沿用原版偏好数据、学习率、轮数、beta 和批次策略，优化器按施工方案使用 `paged_adamw_8bit`。损失计算以 SFT 合并权重为参考，训练 DPO adapter 后再独立导出 FP16 权重。

## 受控 OOM 检查

正常冒烟链路完成后可单独运行测试。测试产物使用独立目录。

```bash
bash scripts/step2_train.sh --quick --stage sft --batch-size 32 \
  --model-dir "models/oom_probe/$(date +%Y%m%d-%H%M%S)"
```

出现 CUDA OOM 时检查对应运行目录的 `oom_retries.log`。显存足够时大 batch 可能直接运行，此次测试就没有观察到真实 OOM。非 OOM 错误会立即退出。默认最多重试三次，优先调整 batch 与梯度累积并保持乘积，batch 降至 1 后再缩短序列。
