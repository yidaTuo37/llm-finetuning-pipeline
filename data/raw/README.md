# Local Datasets

Place your raw SFT and DPO dataset files here (or point `configs/asset_manifest.yaml` to their paths on disk, using `configs/asset_manifest.example.yaml` as a reference).

## Expected Formats

- **SFT instruction data** (JSON/JSONL):

```json
{"instruction": "请简要解释什么是知识蒸馏。", "input": "", "output": "知识蒸馏是将大模型（教师模型）学到的知识迁移到小模型（学生模型）的技术。"}
```

- **DPO preference pairs** (JSON/JSONL — must retain `instruction`, `chosen`, and `rejected`):

```json
{"instruction": "如何提高单卡微调的显存利用率？", "chosen": "可以结合 QLoRA（NF4 量化）、梯度检查点和梯度累积，在保持有效 batch size 的同时降低显存峰值。", "rejected": "直接把 batch size 调到最大即可。"}
```
