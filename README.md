# LLM Engineering Pipeline

A reproducible single-GPU workflow for Chinese instruction data, SFT, DPO,
evaluation, local serving and knowledge distillation. See
[the technical report](reports/technical_report.md) for results and measurement
conditions.

```mermaid
flowchart TB
    A["Model and data assets"] --> B["Normalize and split"]
    B --> C["SFT and DPO training"]
    C --> D["Merge and export"]
    D --> E["OpenCompass and local evaluation"]
    D --> F["vLLM and Gradio"]
    D --> G["Distill to 0.5B"]
```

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

Validated project hardware is an RTX 2080 Ti 22 GiB (Turing, SM 7.5) on WSL2.
Use CUDA-enabled PyTorch and a compatible NVIDIA driver. Keep training,
OpenCompass and deployment in independent environments. The requirements
record observed core versions. The exact LLaMA-Factory source commit and the
full set of transitive pins must be exported from the original environment for
an exact reproduction.

```bash
conda env create -f environment.yml
conda run -n pipeline-train python -m pip install -r requirements/requirements-train.txt
# Install the original LLaMA-Factory 0.9.6.dev0 checkout.
conda run -n pipeline-train python -m pip install -e /path/to/LLaMA-Factory

conda create -n pipeline-eval python=3.10.22 pip
conda run -n pipeline-eval python -m pip install -r requirements/requirements-eval.txt
conda create -n pipeline-deploy python=3.11.18 pip
conda run -n pipeline-deploy python -m pip install -r requirements/requirements-deploy.txt

export PIPELINE_TRAIN_PYTHON="$(conda run -n pipeline-train python -c 'import sys; print(sys.executable)')"
export ENV_TRAIN="$PIPELINE_TRAIN_PYTHON"
export ENV_EVAL="$(conda run -n pipeline-eval python -c 'import sys; print(sys.prefix)')"
export ENV_DEPLOY="$(conda run -n pipeline-deploy python -c 'import sys; print(sys.prefix)')"
```

## Asset setup and quick start

From the repository root, copy `configs/asset_manifest.example.yaml` to
`configs/asset_manifest.yaml` and point it at your data, tokenizer and model.
See [models](models/README.md) and [raw data](data/raw/README.md). Provide the
OpenCompass dataset cache separately when offline via `COMPASS_DATA_CACHE`.

```bash
bash run_pipeline.sh --quick
```

The full quick route uses the smoke training and merged model outputs, produces
`data/processed/quick/data_stats.json` and `reports/eval_summary.csv`, and
starts deployment with `models/dpo_awq`. Deployment needs a local quantized
model. Set `--deploy-model` to use a validated alternative. An existing model
output may require using `--resume` or skipping training.

```bash
# Data and evaluation only, using an existing full DPO model.
bash run_pipeline.sh --quick --skip-train --skip-deploy --model-for-eval models/dpo_final
# Resume stages when the stored signature and output checks match.
bash run_pipeline.sh --quick --resume
# Deployment only.
bash run_pipeline.sh --skip-data --skip-train --skip-eval --deploy-model models/dpo_awq
```

Each run writes a stage log and updates `logs/pipeline_state.json`. Run the
release verification in freshly installed environments, with assets available:

```bash
export CLEAN_EVAL_MODEL="$PWD/models/dpo_final"
bash scripts/verify_clean_env.sh
```

Check `logs/clean_env_verify.log` for both successful stages and the final PASS.
Old results confirm the existing environment run, and are kept separate from
clean-environment results.

## Repository layout

`data/` holds inputs and processed datasets. `scripts/` contains stage
entry points, distillation, cleanup and auditing. `configs/` holds portable
training and evaluation settings. `models/` stores local weights. `logs/`
contains runtime state and evidence. `reports/` contains reporting artifacts.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| BF16 or FA2 failure on Turing | Use the FP16 or NF4 + FP16 route and a supported attention backend. |
| OOM during training or distillation | Inspect the failing stage, allocator limit, sequence length and active processes. Preserve effective batch size where appropriate. |
| vLLM dependency conflicts | Check installed packages in the deployment environment. The observed deployment uses FastAPI 0.136.3 and OpenAI SDK 1.90.0. |
| Dual-service KV cache exhaustion | Lower context/image budgets or use the previously validated single-backend fallback. |
| WSL2 download failure | Check proxy, TLS connectivity and cache presence. Keep credentials in the local environment. |
| Unknown dataset name | Inspect the loaded data directory and its dataset_info.json registration. |

## Before a manual push

Run `python scripts/cleanup_checkpoints.py --dry-run`, review the paths and
record the current Git state. Use `--verify-models` with the training
interpreter to verify final model configs and declared shards. If intermediate
artifacts are authorized for removal, use `--execute` only after review.
Stage the reviewed source paths, then run `python scripts/audit_release.py`.
After committing, repeat with `--history` to check all blobs reachable from the
current branch. Review the actual status, clean-environment log and any audit
findings before assigning the release tag.
