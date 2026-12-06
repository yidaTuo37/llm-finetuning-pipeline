# Day 42 知识蒸馏

教师默认使用历史资产清单中的 Week 4 合并版 DPO，路径为 ~/projects/preference_alignment/outputs/dpo_merged。若实际路径不同，在训练和评测命令中传入相同的 --teacher。学生使用 Qwen/Qwen2.5-0.5B-Instruct。可以通过 --student 在三个阶段传入同一份本地学生模型。训练解释器默认是 llm_exp。评测复用 Day 41 的 step3_eval.py、OpenCompass 模板及 ENV_EVAL。

## 在 Ubuntu 项目目录执行

把压缩包下载到 Windows 的 Downloads，然后执行以下命令。在每次启动前用 nvidia-smi 确认有至少 20 GiB 空闲显存。

```bash
cd ~/projects/week8_pipeline
unzip -n /mnt/c/Users/3777/Downloads/pipeline_distillation.zip
bash run_distillation.sh smoke
```

冒烟从 Day 41 快速数据读取两条有效样本并执行一次参数更新，单独导出到 models/smoke/distill_0_5b。记录应出现有限的 train_loss、kl_loss、ce_loss 和 Exported standalone student。

正式训练读取 data/processed/train.json，按固定随机种子从该文件抽取 2,000 条有效样本，运行两轮。若目前只生成了 quick 数据，按 Day 40 既有流程先产出正式 train.json。

```bash
bash run_distillation.sh train
```

完成后用该次训练的真实日志路径运行评测。

```bash
bash run_distillation.sh eval --train-log logs/distill_<实际时间戳>.log
```

正式输出为 models/distill_0.5b_final/、reports/distill_comparison.csv 和 reports/distill_analysis.md。逐模型生成记录、科目分数和训练损失图位于 reports/distill_<时间戳>/ 下。确认三个模型的分数、性能记录和回答质量后再标记验收通过。

## 蒸馏原理

硬标签只给出训练文本中的实际下一个 token。软标签来自教师的下一 token 概率分布，也反映教师对其他候选 token 的相对偏好。增大温度 T 会把 logits 之间的差异缩小，使低概率候选提供更多监督信息。软标签损失乘 T²，以补偿温度升高时梯度尺度的变化。

脚本将原始硬标签的交叉熵和教师到学生的前向 KL 按配置加权。前向 KL 对教师权重高而学生遗漏的候选更敏感。反向 KL 对学生在教师低概率位置放入过多概率更敏感，也更容易集中在少数高概率候选。JSD 通过教师与学生的混合分布衡量两者差异，具有对称性和有限上界。本实验用前向 KL，训练用教师 NF4 和学生 FP16 LoRA，KL 与交叉熵以 FP32 计算，对有效回答 token 按 64 个分块。每个分块经过激活重算以降低反向传播保留的显存，使用完整词表概率分布。

- [Distilling the Knowledge in a Neural Network](https://arxiv.org/abs/1503.02531)
- [Bitsandbytes 量化](https://huggingface.co/docs/transformers/main/quantization/bitsandbytes)
