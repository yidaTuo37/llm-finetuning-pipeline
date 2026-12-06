# Model assets

Store or link verified model folders here. Model weights and checkpoints are local artifacts.

| Directory | Use |
| --- | --- |
| base_qwen2_5_7b | Qwen2.5-7B-Instruct base for SFT and tokenizer |
| sft_final | Final merged SFT model |
| dpo_final | Final merged DPO model |
| dpo_awq | Deployment artifact |
| dpo_teacher | Merged DPO teacher for the original distillation experiment |
| distill_0.5b_final | Final distilled student |

Keep provenance, model and tokenizer configs, the safetensors index if sharded, and every referenced shard with each exported model.
