# Model Assets

Model weights and checkpoints are stored locally and excluded from Git. Download the base models before running the pipeline and verify that the paths match `configs/asset_manifest.yaml` and `configs/distill_config.yaml`.

## Expected Directories

| Directory | Use |
| --- | --- |
| `base_qwen2_5_7b` | `Qwen/Qwen2.5-7B-Instruct` base model for SFT and tokenizer |
| `sft_final` | Merged SFT model output |
| `dpo_final` | Merged DPO model output |
| `dpo_awq` | Quantized model used by local vLLM/Gradio deployment |
| `dpo_teacher` | Merged DPO teacher model for knowledge distillation |
| `distill_0.5b_final` | Final distilled 0.5B student model |

## Downloading Base Models

Install `huggingface_hub` if needed, then fetch the base weights:

```bash
pip install -U huggingface_hub

# Base 7B model for SFT/DPO
huggingface-cli download Qwen/Qwen2.5-7B-Instruct --local-dir models/base_qwen2_5_7b

# Optional: 0.5B student base model for distillation (match path in configs/distill_config.yaml)
huggingface-cli download Qwen/Qwen2.5-0.5B-Instruct --local-dir models/base_qwen2_5_0_5b
```

If downloads are slow from your network, prefix the command with `HF_ENDPOINT=https://hf-mirror.com`. Keep model and tokenizer configs, the `safetensors` index (if sharded), and every referenced shard intact for each exported model.
