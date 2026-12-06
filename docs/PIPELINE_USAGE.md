# 评估与部署

在 Ubuntu 的 ~/projects/week8_pipeline 下执行。快速评估采用模型 models/smoke/dpo_final。模型质量报告应引用全量评估结果。

## 评估

```bash
bash run_pipeline.sh --skip-data --skip-train --skip-deploy --quick
```

快速模式评 C-Eval 两科和 CMMLU 两科，每科前五题。自定义题从事实、推理、代码、格式和安全各选一题。去掉 --quick 后，使用 52 个 C-Eval 科目、67 个 CMMLU 科目和全部 20 道自定义题；可用 --model-for-eval 显式指定模型。汇总 CSV 按科目等权计算基准均分，读取历史数据时请同时看 mode。详细答案、科目成绩、参考答案和人工复核表保存在 reports/eval_时间戳/。延迟和 tokens/s 来自自定义推理，显存指标为该进程 PyTorch 峰值分配量。

默认用本地参考答案、关键词、序列相似度和格式检查估分。尤其是安全、逻辑和代码题，需要结合原始回答校准，规则分仅供初筛。若主动设置 JUDGE_API_BASE、JUDGE_MODEL 和可选 JUDGE_API_KEY，将把题目、参考和回答提交给指定的 OpenAI 兼容服务。

ENV_EVAL 指定含 bin/opencompass 的环境，默认 ~/miniconda3/envs/opencompass_eval。优先沿用 COMPASS_DATA_CACHE，或使用已存在的 ~/projects/week3/opencompass_eval/data_cache。自定义推理使用 PIPELINE_TRAIN_PYTHON，默认 ~/miniconda3/envs/llm_exp/bin/python。

## 部署

```bash
bash scripts/step4_deploy.sh start --model-path ~/projects/llm-deploy-app/artifacts/models/qwen2.5-7b-dpo-gptq
bash scripts/step4_deploy.sh status
bash scripts/step4_deploy.sh stop
```

默认模型路径为 models/dpo_awq。上例显式选用 Week 7 文本 GPTQ 模型。ENV_DEPLOY 可覆盖 Week 7 deploy 环境。端口覆盖使用 --vllm-port 和 --gradio-port。服务绑定本机，vLLM 和 Gradio 的 PID 与日志写在 logs/。

## 分段验收

```bash
bash run_pipeline.sh --skip-train --skip-deploy --quick
bash run_pipeline.sh --skip-data --skip-train --skip-eval --deploy-model ~/projects/llm-deploy-app/artifacts/models/qwen2.5-7b-dpo-gptq
bash scripts/step4_deploy.sh stop
```

主控默认按数据、训练、评估、部署顺序执行。上述两组均跳过训练。--resume 使用 logs/pipeline_state.json 里的成功记录恢复。重新训练已有目标时，Day 40 入口会拒绝覆盖，请检查原运行目录。阶段执行日志为 logs/pipeline_*.log。
