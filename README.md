# LLM Engineering Pipeline

A reproducible single-GPU workflow for Chinese instruction data preparation, SFT, DPO, OpenCompass evaluation, local vLLM/Gradio serving, and 7B-to-0.5B knowledge distillation. See [the technical report](reports/technical_report.md) for full results and measurement conditions.

```mermaid
flowchart LR
  A[Model and data assets] --> B[Normalize and split]
  B --> C[SFT and DPO training]
  C --> D[Merge and export]
  D --> E[OpenCompass and local evaluation]
  D --> F[vLLM and Gradio]
  D --> G[Distill to 0.5B]
```

## Verified Results

| Stage | Verified project result |
| --- | --- |
| Week 1 | FP16 7B inference and chat-template baseline on WSL2 |
| Week 2 | 4,875 retained records in the initial data exercise |
| Week 3 | Nine SFT ablations; LR05 final validation loss 1.48998 |
| Week 4 | DPO comparison with SFT, including behavior and refusal results |
| Week 5 | Qwen2-VL image analysis and LoRA, with format and factuality scored separately |
| Week 6 | Tool-call SFT passed 20/32 strict cases in the documented comparison |
| Week 7 | AWQ and GPTQ inference peaks of 5.30 and 5.53 GiB under the same benchmark |
| Week 8 | 85,705 accepted data records; distilled 0.5B scored 53.6683% CEval at 0.936 GiB |

## Prerequisites

- **Hardware**: Validated on a single RTX 2080 Ti 22 GiB (Turing, SM 7.5) under WSL2 with CUDA-enabled PyTorch and a compatible NVIDIA driver. Reserve ~50 GiB of free disk space for base weights, merged exports, and checkpoints.
- **Environment isolation**: Keep training, evaluation, and deployment in three independent Conda environments to avoid dependency conflicts.

```bash
# 1. Clone the repository
git clone [https://github.com/yidaTuo37/llm-finetuning-pipeline.git](https://github.com/yidaTuo37/llm-finetuning-pipeline.git)
cd llm-finetuning-pipeline

# 2. Training environment (LLaMA-Factory + PyTorch)
conda env create -f environment.yml
conda run -n pipeline-train python -m pip install -r requirements/requirements-train.txt
git clone [https://github.com/hiyouga/LLaMA-Factory.git](https://github.com/hiyouga/LLaMA-Factory.git) ../LLaMA-Factory
conda run -n pipeline-train python -m pip install -e ../LLaMA-Factory

# 3. Evaluation environment (OpenCompass)
conda create -n pipeline-eval python=3.10 pip -y
conda run -n pipeline-eval python -m pip install -r requirements/requirements-eval.txt

# 4. Deployment environment (vLLM + Gradio)
conda create -n pipeline-deploy python=3.11 pip -y
conda run -n pipeline-deploy python -m pip install -r requirements/requirements-deploy.txt

# 5. Export environment paths for pipeline scripts
export PIPELINE_TRAIN_PYTHON="$(conda run -n pipeline-train python -c 'import sys; print(sys.executable)')"
export ENV_TRAIN="$PIPELINE_TRAIN_PYTHON"
export ENV_EVAL="$(conda run -n pipeline-eval python -c 'import sys; print(sys.prefix)')"
export ENV_DEPLOY="$(conda run -n pipeline-deploy python -c 'import sys; print(sys.prefix)')"
```

## Asset Setup

1. Download the base weights following [models/README.md](models/README.md).
2. Prepare your local SFT and DPO JSONL datasets following [data/raw/README.md](data/raw/README.md).
3. Copy the asset manifest template and point it at your local model and data paths:

```bash
cp configs/asset_manifest.example.yaml configs/asset_manifest.yaml
```

If running OpenCompass offline, point `COMPASS_DATA_CACHE` to your local dataset cache directory.

## Quick Start

### 1. End-to-end smoke run (data + train + eval)

For a first run on a clean machine (before a quantized deployment model exists), skip deployment:

```bash
bash run_pipeline.sh --quick --skip-deploy
```

This runs smoke data normalization, SFT/DPO training, LoRA merging, and evaluation, producing `data/processed/quick/data_stats.json`, `reports/eval_summary.csv`, stage logs under `logs/`, and `logs/pipeline_state.json`.

Other common entry points:

```bash
# Data and evaluation only, using an existing merged DPO model
bash run_pipeline.sh --quick --skip-train --skip-deploy --model-for-eval models/dpo_final

# Resume from the last completed stage when signatures and outputs match
bash run_pipeline.sh --quick --resume

# Full quick route including deployment (requires a local quantized model at models/dpo_awq)
bash run_pipeline.sh --quick
```

### 2. Local serving (vLLM + Gradio)

Start the OpenAI-compatible vLLM backend and Gradio chat interface using a local quantized model (or specify another validated path with `--deploy-model`):

```bash
bash run_pipeline.sh --skip-data --skip-train --skip-eval --deploy-model models/dpo_awq
```

By default, `scripts/deploy_services.py` launches:
- **vLLM API**: `http://127.0.0.1:8000` (`--dtype half --gpu-memory-utilization 0.78 --max-model-len 2048 --enforce-eager`)
- **Gradio Chat UI**: `http://127.0.0.1:7860`

Verify that the API is up:

```bash
curl [http://127.0.0.1:8000/v1/models](http://127.0.0.1:8000/v1/models)
```

### 3. Knowledge distillation (7B teacher to 0.5B student)

Verify the paths in `configs/distill_config.yaml`, then run:

```bash
# Smoke test
bash run_distillation.sh smoke

# Full distillation training
bash run_distillation.sh train

# Evaluate the distilled 0.5B model
bash run_distillation.sh eval
```

Logs are written to `logs/distill_smoke_*.log`, `logs/distill_*.log`, and `logs/distill_eval_*.log`.

## Repository Layout

- `configs/`: Portable SFT, DPO, distillation, OpenCompass, and asset manifest templates.
- `data/`: Raw input instructions and processed dataset splits.
- `scripts/`: Stage entry points, distillation, evaluation, serving, and checkpoint cleanup scripts.
- `models/`: Local base weights, merged exports, quantized models, and distilled students (ignored by Git).
- `logs/`: Runtime state (`pipeline_state.json`) and per-stage execution logs.
- `reports/`: Evaluation summaries and the technical report.
- `requirements/`: Split pip dependency lists for training, evaluation, and deployment.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| BF16 or FA2 failure on Turing | Use the FP16 or NF4 + FP16 route and a supported attention backend. |
| OOM during training or distillation | Inspect the failing stage, allocator limit, sequence length and active processes. Preserve effective batch size where appropriate. |
| vLLM dependency conflicts | Check installed packages in the deployment environment. The observed deployment uses FastAPI 0.136.3 and OpenAI SDK 1.90.0. |
| Dual-service KV cache exhaustion | Lower context/image budgets or use the previously validated single-backend fallback. |
| WSL2 download failure | Check proxy, TLS connectivity and cache presence. Keep credentials in the local environment. |
| Unknown dataset name | Inspect the loaded data directory and its `dataset_info.json` registration. |

## Checkpoint Cleanup

Preview removable intermediate checkpoints with `python scripts/cleanup_checkpoints.py --dry-run` (optionally add `--verify-models` to verify final model configs and shards), then pass `--execute` to delete them.
