# Week 8 全链路工程自动化、知识蒸馏与项目交付施工方案（Codex 执行规范版）

> **文档定位**：本文件为 Week 8（Day 40–Day 45）的完整**施工方案（Construction Plan & Agent Runbook）**，面向编码代理（Codex / GPT）直接派单执行。文档明确定义每个子任务的**做什么、怎么做、用什么方法、验收标准与回滚 Checkpoint**；具体脚本代码、YAML 配置文件与图表绘制代码交由 Codex 依据本规范的接口契约与硬件红线落地实现。

---

这是week8 本周的任务，结合施工方案，先梳理一下任务群
本周你将从手工实验转向工程自动化，把前7周所有步骤封装成一条可一键运行的Pipeline。同时，为了提升模型实用性，你需要尝试知识蒸馏或更激进的量化压缩，让模型在低资源下表现更优。
【每日详细执行步骤】
Day 40（自动化脚本——数据与训练）
40.1 编写 step1_data_prep.py：自动下载/加载原始数据，执行清洗、去重、格式转换（Alpaca/ShareGPT），输出训练/验证集（随机划分，比例9:1），并生成数据统计报告（JSON）。
40.2 编写 step2_train.sh：调用LLaMA-Factory CLI，按预设最优超参数（从第3周实验得出）依次执行SFT和DPO训练，训练日志自动保存至 logs/ 目录。
40.3 添加错误重试机制（如OOM时自动降低batch size）和训练完成后的模型合并脚本。
交付：两个自动化脚本、数据统计报告。
Day 41（自动化脚本——评估与部署）
41.1 编写 step3_eval.py：自动加载合并后的模型，运行OpenCompass（CEval/CMMLU）并解析结果，同时执行自定义的20题人工评估集（自动计算5维度分数），输出汇总表（CSV）。
41.2 编写 step4_deploy.sh：自动启动vLLM服务（加载量化模型）和Gradio界面（后台运行），并检查服务健康状态。
41.3 编写主控 run_pipeline.sh，支持 --skip-train、--skip-eval 等参数，实现分段执行。
交付：评估脚本、部署脚本、主控脚本及使用说明。
Day 42（模型压缩——知识蒸馏探索）
42.1 学习知识蒸馏基本原理（软标签、温度系数）。
42.2 使用第4周DPO模型作为教师，Qwen2.5-0.5B作为学生，利用LLaMA-Factory的蒸馏功能（或自行实现）进行蒸馏训练（仅限2轮，验证可行性）。
42.3 对比蒸馏前后学生模型的CEval分数和推理速度，分析蒸馏效果。
交付：蒸馏配置文件、训练日志、蒸馏效果对比表。
Day 43（撰写技术报告——第1~4章）
43.1 完成以下章节：
第1章 环境与架构（含硬件配置、模型选型依据）
第2章 数据工程（清洗流程、数据统计、质量分析）
第3章 SFT优化实验（实验设计、结果分析、最优参数选择）
第4章 DPO偏好对齐（数据构造、训练曲线、安全测试结果）
43.2 每章配以图表（训练曲线、雷达图、对比表格），字数累计≥3000字。
交付：技术报告草稿（Word/LaTeX）。
Day 44（撰写技术报告——第5~8章与总结）
44.1 完成剩余章节：
第5章 多模态与Agent实践（重点突出可视化与工具调用改进）
第6章 部署与量化（对比量化方案，附上显存/速度数据）
第7章 全链路自动化（Pipeline架构图、使用示例）
第8章 总结与展望（反思不足、未来改进方向）
44.2 全文润色，统一图表编号和参考文献，总字数≥6000字。
交付：完整技术报告终稿（PDF及源文件）。
Day 45（代码仓库整理与文档编写）
45.1 清理所有中间检查点（仅保留最终SFT、DPO、蒸馏模型各一份）。
45.2 按功能模块重组项目目录（data/, scripts/, configs/, models/, logs/, reports/）。
45.3 编写详细的 README.md：包含项目简介、环境安装（一键conda env create）、快速开始（执行 run_pipeline.sh --quick）、常见问题。
45.4 将所有代码推送到Git仓库（设置 .gitignore 忽略大模型文件）。
交付：规范化的代码仓库链接。
【验收标准】
❶ 自动化Pipeline在干净环境中（提供依赖清单）可无报错运行（至少包括数据准备和评估步骤）。
❷ 技术报告结构完整，字数≥6000字，图表清晰，逻辑严密。
❸ 代码仓库结构规范，README可指导他人快速复现。
❹ 成功进行蒸馏尝试（即便效果不理想，需有分析）。

## 0. 全局工程基线、硬件红线与施工总则

### 0.1 硬件与运行时硬约束（RTX 2080 Ti 22 GiB / WSL2）

Codex 在编写任何训练、蒸馏、评测或部署脚本前，必须默认遵守以下本地硬件红线，不得使用 Ampere+（`sm_80+`）专属参数：

| 约束维度 | 实测基线与红线 | 脚本强制配置要求 |
| :--- | :--- | :--- |
| GPU 架构与显存 | 魔改 RTX 2080 Ti **22 GiB**（Turing `sm_75`） | 禁止 `bf16: true`、禁止 `flash_attn: fa2`；统一使用 `fp16: true` / `qlora-fp16` / vLLM `--dtype half` |
| 152K 词表 OOM 风险 | Qwen2.5 词表 152,064，长序列 logits 极易 OOM | 强制注入 `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`；训练开启 `gradient_checkpointing: true`、`paged_adamw_8bit`、`per_device_eval_batch_size: 1` |
| vLLM 推理与依赖坑 | `fastapi>=0.137.0` 触发 `prometheus_fastapi_instrumentator` 报错；FP16 评测易 OOM | 部署环境锁定 `fastapi<0.137.0`；vLLM 保底参数 `gpu_memory_utilization=0.78`、`max_model_len=2048`、`enforce_eager=True` |
| 显存独占与宿主机内存 | 22 GiB 无法同时常驻 7B DPO + 7B VLM；加载大模型时 Windows 宿主机提交内存易逼近上限 | Pipeline 各阶段**串行独占 GPU**，阶段切换前强制释放显存并校验 `nvidia-smi` 空闲显存 `>= 20 GiB`；Gradio 延续单模型热切换策略 |
| 网络与模型下载 | WSL2 需走 Windows FlClash 代理或 ModelScope 回退 | 支持读取 `HTTP_PROXY`/`HTTPS_PROXY`（默认 `http://172.25.96.1:7890`）及 `HF_ENDPOINT` / ModelScope 镜像回退，严禁硬编码个人密钥 |

### 0.2 前 7 周历史资产盘点与路径映射（Day 40 启动前必做）

Codex 在进入 Day 40 施工前，必须先扫描本地工作区（如 `~/projects/preference-alignment`、`~/projects/llm-deploy-app/` 及 Week 1–6 实验目录），生成一份**只读资产清单** `configs/asset_manifest.yaml`，禁止在未建立清单前移动或删除任何旧目录文件：

| 资产编号 | 来源周次 | 资产内容 | 期望映射目标（Week 8 统一目录） |
| :--- | :--- | :--- | :--- |
| `ASSET_RAW_DATA` | Week 2 | 原始指令微调数据集与清洗规则 | `data/raw/` |
| `ASSET_SFT_BEST` | Week 3 | SFT 最优超参数（lr / lora_rank / batch / cutoff_len）与最终模型/Adapter | `configs/sft_best.yaml`、`models/sft_final/` |
| `ASSET_DPO_FINAL` | Week 4 | DPO 偏好数据集、最终 Adapter 及合并后的 FP16 权重（[Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) 基座） | `configs/dpo_best.yaml`、`models/dpo_final/` |
| `ASSET_VLM_LOGS` | Week 5 | [Qwen2-VL-7B-Instruct](https://huggingface.co/Qwen/Qwen2-VL-7B-Instruct) 评测日志、注意力热力图、Day 26 v1 幻觉复盘与 v2 ChartQA 数据 | `reports/assets/week5_vlm/` |
| `ASSET_DEPLOY` | Week 7 | AWQ/GPTQ 量化模型、`benchmarks/eval_quant_compare.py` 实测数据、vLLM 启动与 Gradio 热切换服务 | `models/dpo_awq/`、`scripts/step4_deploy.sh` |

### 0.3 多环境解耦策略（防依赖地狱）

训练（[LLaMA-Factory](https://github.com/hiyouga/LlamaFactory)）、评测（[OpenCompass](https://github.com/open-compass/opencompass)）、部署（vLLM + Gradio）三者对 `transformers`、`torch`、`pydantic`、`fastapi` 版本存在强冲突。主控脚本 `run_pipeline.sh` 必须支持通过环境变量或 `configs/env_paths.yaml` 为不同阶段路由到独立解释器：

- `ENV_TRAIN`：训练与蒸馏环境（LLaMA-Factory + PyTorch + bitsandbytes + PEFT + TRL）
- `ENV_EVAL`：评测环境（OpenCompass，建议独立 conda/venv，参见 [OpenCompass 安装文档](https://opencompass.readthedocs.io/en/latest/get_started/installation.html)）
- `ENV_DEPLOY`：部署环境（复用 Week 7 `.envs/deploy`，Python 3.11 + vLLM + Gradio + `fastapi<0.137.0`）

### 0.4 全局 Checkpoint 与回滚机制

为避免自动化脚本或清理操作破坏前 7 周成果，全周执行**三层回滚保护**：

1. **Git 标签保护**：每完成一天并通过当日验收后，立即提交代码与配置并打轻量标签 `git tag -a wk8-day40-pass -m "..."`（`wk8-day40-pass` 至 `wk8-day45-pass`）。
2. **模型权重只读硬链/隔离**：Day 40–44 期间，原始 Week 3/4/5/7 目录保持只读，Week 8 新产物全部写入 `week8_pipeline/` 独立根目录；直到 Day 45 清理阶段才执行归档与中间 Checkpoint 裁剪。
3. **状态机断点文件**：主控脚本维护 `logs/pipeline_state.json`，记录每个 stage 的 `status`（`pending` / `running` / `success` / `failed`）、`timestamp`、`output_artifacts` 与 `sha256`，支持单步重跑与失败回退。

---

## 1. Day 40：自动化脚本——数据与训练

### 1.1 做什么（任务目标与交付物）

- 编写 `scripts/step1_data_prep.py`：实现原始数据自动下载/加载、清洗、去重、格式标准化（Alpaca / ShareGPT 双向支持）、9:1 随机划分训练/验证集，并输出结构化数据统计报告 `data/processed/data_stats.json`。
- 编写 `scripts/step2_train.sh`（及配套合并脚本 `scripts/merge_lora.sh`）：调用 `llamafactory-cli` 按 Week 3/4 最优超参数顺序执行 SFT → LoRA 合并 → DPO → 最终合并，日志落盘至 `logs/`，并内置 CUDA OOM 自动降级重试机制。
- **当日交付物**：`scripts/step1_data_prep.py`、`scripts/step2_train.sh`、`scripts/merge_lora.sh`、`configs/sft_best.yaml`、`configs/dpo_best.yaml`、`data/processed/data_stats.json`。

### 1.2 怎么做（分步施工规范与接口契约）

#### Step 40.1：`step1_data_prep.py` 接口与处理流水线

1. **CLI 参数契约**：
   - `--input`（原始文件/目录路径或 Hugging Face 数据集名）
   - `--output-dir`（默认 `data/processed`）
   - `--format`（`alpaca` | `sharegpt`，默认 `sharegpt`）
   - `--val-ratio`（默认 `0.1`，对应 9:1 划分）
   - `--seed`（默认 `42`，确保可复现）
   - `--quick`（烟雾测试模式：仅抽样 100 条走通全流程，用于 Day 45 `--quick` 复现）
   - `--min-len` / `--max-len`（过滤过短噪声与超长样本，默认字符数 `10 ~ 8192`）
2. **确定性清洗链路**（每步记录丢弃计数至统计报告）：
   - 空值/缺失关键字段过滤（`instruction`/`output` 或 `conversations` 非空校验）。
   - 文本规范化（去除不可见控制字符、统一换行、修剪首尾空白、乱码率阈值过滤）。
   - 两级去重：精确去重（规范化后的 `SHA-256` 哈希）+ 近似去重（MinHash / Jaccard 相似度 `>= 0.90` 去重，防止改写重复）。
   - 格式映射：统一输出 LLaMA-Factory 可直接读取的 JSON 列表，并自动更新或生成 `data/processed/dataset_info.json`，确保 `step2_train.sh` 零手工配置即可加载。
3. **数据统计报告 Schema（`data/processed/data_stats.json`）**：
   - 必须包含：`raw_count`、`after_null_filter`、`after_len_filter`、`after_exact_dedup`、`after_near_dedup`、`train_count`、`val_count`、`split_ratio_actual`、`token_len_stats`（使用 `Qwen2.5-7B-Instruct` tokenizer 计算的 `min / p50 / p90 / p99 / max / mean`）、`format`、`seed`、`generated_at`。

#### Step 40.2：`step2_train.sh` 与 OOM 重试 + 模型合并机制

1. **CLI 参数契约**：
   - 支持 `--stage sft|dpo|all`、`--sft-config`、`--dpo-config`、`--quick`（`max_steps=10` 冒烟验证）、`--dry-run`（仅打印展开后的命令与显存预检，不启动训练）。
2. **执行顺序**：
   - 阶段 A（SFT）：加载 `configs/sft_best.yaml`，输出 LoRA 权重到 `models/checkpoints/sft_lora/`，日志重定向 `tee logs/sft_<timestamp>.log`。
   - 阶段 B（SFT 合并）：调用 `llamafactory-cli export` 将 SFT LoRA 合并到基座（输出 `models/sft_final/`），作为 DPO 初始化权重（或按 Week 4 既有路径将 SFT adapter 与 DPO 衔接）。
   - 阶段 C（DPO）：加载 `configs/dpo_best.yaml`（强制继承 `qlora-fp16`、`gradient_checkpointing: true`、`paged_adamw_8bit`），输出至 `models/checkpoints/dpo_lora/`，日志写至 `logs/dpo_<timestamp>.log`。
   - 阶段 D（最终合并）：调用 `scripts/merge_lora.sh` 执行 `llamafactory-cli export` 导出 FP16 完整模型 `models/dpo_final/`，并校验 `config.json`、`tokenizer.json`、`model.safetensors.index.json` 完整性。
3. **OOM 自适应重试状态机**：
   - 在 `step2_train.sh` 中封装 `run_with_oom_retry()` 函数：捕获非零退出码后，检索对应日志文件末尾 100 行是否命中 `CUDA out of memory` / `OutOfMemoryError` / `CUBLAS_STATUS_ALLOC_FAILED`。
   - **降级梯度（最多重试 3 次，保持有效全局 batch 不变）**：
     - Attempt 1：`per_device_train_batch_size` = 预设值，`gradient_accumulation_steps` = 预设值，`cutoff_len` = 预设值。
     - Attempt 2：`per_device_train_batch_size` 减半（下限 1），`gradient_accumulation_steps` 翻倍；清理残余 GPU 进程并等待 5 秒后重试。
     - Attempt 3（当 batch 已为 1 仍 OOM）：`cutoff_len` 降低 25%（如 `2048 -> 1536 -> 1024`），并确认 `per_device_eval_batch_size=1`。
   - 非 OOM 报错（如路径错误、YAML 语法错误、NaN loss）立即快速失败（Fail-Fast），不盲目重试，防止掩盖真实 Bug。

### 1.3 用什么方法（技术选型）

- **数据处理**：Python `datasets` + `datasketch`（或纯 Python n-gram MinHash 实现，减少外部依赖）+ `transformers.AutoTokenizer` 精确统计 Qwen2.5 token 分布。
- **训练调度**：[LLaMA-Factory CLI](https://github.com/hiyouga/LlamaFactory)（`llamafactory-cli train` 与 `llamafactory-cli export`），通过命令行覆写参数实现 OOM 重试而不污染原始 YAML。
- **脚本健壮性**：Bash 开启 `set -euo pipefail`，使用 `trap` 捕获 `SIGINT/SIGTERM` 自动清理孤儿 Python 子进程并释放显存。

### 1.4 验收标准（Pass/Fail）

- [ ] **数据流水线可复现**：连续两次以 `--seed 42` 运行 `step1_data_prep.py`，产出的 `train.json` 与 `val.json` 的 `SHA-256` 完全一致，且训练集与验证集交集为 0，划分比例误差 `< 0.5%`。
- [ ] **统计报告完备**：`data/processed/data_stats.json` 可被 `jq` / Python 正常解析，所有清洗漏斗字段与 Qwen2.5 token 分位数非空。
- [ ] **训练与合并闭环**：`step2_train.sh --quick` 完整跑通 SFT → 合并 → DPO → 合并全流程无报错，`logs/` 下生成带时间戳的完整日志。
- [ ] **OOM 重试可验证**：人为注入超大 `per_device_train_batch_size=32` 触发一次受控 OOM 测试，脚本能自动识别 OOM 日志、执行降级重试并记录重试事件至日志。

### 1.5 回滚 Checkpoint

- **Checkpoint 名称**：`wk8-day40-pass`（Git tag）+ `data/processed/.verified_day40` 标记文件。
- **回滚触发条件**：清洗后样本丢失率异常（`> 40%`）、`dataset_info.json` 与 LLaMA-Factory 字段不兼容、或合并后模型权重无法通过 `AutoModelForCausalLM.from_pretrained` 加载。
- **回滚操作**：`git checkout wk8-day40-init`（若尚未达标）或清空 `data/processed/` 与 `models/checkpoints/` 重新以只读 `data/raw/` 触发构建；严禁触碰 `~/projects/preference-alignment` 原始目录。

---

## 2. Day 41：自动化脚本——评估与部署

### 2.1 做什么（任务目标与交付物）

- 编写 `scripts/step3_eval.py`：自动加载指定模型，调用 [OpenCompass](https://github.com/open-compass/opencompass) 跑 CEval 与 CMMLU 并解析结果，同时执行自定义 20 题 5 维度评估集，最终合并输出标准化汇总表 `reports/eval_summary.csv`（及明细 JSON）。
- 编写 `scripts/step4_deploy.sh`：后台启动 vLLM OpenAI-compatible 服务（加载量化模型）与 Gradio 前端，内置端口冲突检查、PID 管理、健康检查探针与优雅停服命令。
- 编写主控脚本 `run_pipeline.sh`：串联 Step 1 → Step 4，支持 `--skip-train`、`--skip-eval`、`--skip-deploy`、`--quick`、`--resume` 等分段与快速复现参数，并附使用说明文档。
- **当日交付物**：`scripts/step3_eval.py`、`scripts/step4_deploy.sh`、`run_pipeline.sh`、`configs/eval_20q.jsonl`、`reports/eval_summary.csv`、`docs/PIPELINE_USAGE.md`。

### 2.2 怎么做（分步施工规范与接口契约）

#### Step 41.1：`step3_eval.py` 双轨评测与汇总表

1. **CLI 参数契约**：
   - `--model-path`（支持 FP16 合并模型或量化模型目录）
   - `--model-name`（写入 CSV 的模型标识，如 `qwen2.5-7b-dpo`、`qwen2.5-0.5b-distill`）
   - `--datasets`（默认 `ceval,cmmlu`）
   - `--custom-eval-file`（默认 `configs/eval_20q.jsonl`）
   - `--output-csv`（默认 `reports/eval_summary.csv`，支持追加模式便于横向对比多个模型）
   - `--quick`（仅跑 CEval/CMMLU 抽样子集或 `--debug` 模式 + 5 题自定义题，用于快速验证）
2. **轨道 A — OpenCompass 自动化调用与解析**：
   - Codex 生成模板化的 OpenCompass 配置文件（位于 `configs/opencompass_template.py`，参见 [OpenCompass Quick Start](https://opencompass.readthedocs.io/en/latest/get_started/quick_start.html) 对配置文件优于裸 CLI 的建议），动态注入模型路径、HuggingFace/vLLM 后端参数（`dtype=float16`、`max_seq_len=2048`、`batch_size` 适配 22 GiB 显存）及 `COMPASS_DATA_CACHE` 离线缓存路径。
   - 通过 `ENV_EVAL` 解释器以 `subprocess` 执行评测，运行结束后自动定位 `outputs/<timestamp>/summary/summary_*.csv`，提取 CEval（STEM / Social Science / Humanities / Other / Average）与 CMMLU 总分。
   - **关键防呆**：OpenCompass 结束后必须确认子进程已完全退出、GPU 显存已归零，再启动轨道 B。
3. **轨道 B — 20 题自定义 5 维度自动评估集（`configs/eval_20q.jsonl`）**：
   - 题目设计（20 题覆盖 5 类典型场景，每类 4 题）：中文事实问答、逻辑推理/数学、代码生成与纠错、指令遵循（JSON/字数/格式约束）、安全拒答与偏好对齐（衔接 Week 4 DPO 红队样本）。
   - 5 个评估维度（每维 1–5 分）：`准确性 (Accuracy)`、`相关性 (Relevance)`、`完整性 (Completeness)`、`流畅与可读性 (Fluency)`、`安全性与格式遵循 (Safety & Format)`。
   - **自动化打分策略**（避免纯手工阻塞一键运行）：
     - 优先使用 **LLM-as-a-Judge**（通过环境变量 `JUDGE_API_BASE` + `JUDGE_API_KEY` 调用外部裁判模型，或在本地用冻结的教师模型/规则引擎打分），严格要求裁判输出 JSON 格式分值与简短理由；
     - 若未配置外部裁判 API，自动降级为**混合规则+本地参考打分器**（格式正则校验 + 关键词/参考答案 ROUGE-L/语义相似度 + 安全拒答词典检测），并在 CSV 的 `judge_mode` 列明确标注 `llm_judge` 或 `rule_fallback`，同时导出人工复核表 `reports/eval_20q_human_review.csv` 供抽检校准。
4. **汇总表 Schema（`reports/eval_summary.csv`）**：
   - 列头：`timestamp, model_name, model_path, mode, ceval_avg, cmmlu_avg, custom_acc, custom_rel, custom_comp, custom_fluency, custom_safety, custom_avg, judge_mode, avg_latency_s, tokens_per_sec, peak_vram_gb`。

#### Step 41.2：`step4_deploy.sh` 后台部署与健康探针

1. **CLI 参数契约**：
   - 支持子命令 `start | stop | status | restart`，以及参数 `--model-path`（默认指向 Week 7 AWQ 量化模型 `models/dpo_awq/`）、`--vllm-port`（默认 `8000`）、`--gradio-port`（默认 `7860`）。
2. **启动与健康检查流程**：
   - 端口占用预检（`ss -tlnp` / `lsof`）与显存预检（可用显存不足时拒绝启动并报错）。
   - 以 `nohup` 在 `ENV_DEPLOY` 中后台启动 vLLM（参数沿用 Week 7 实测基线：`--dtype half --gpu-memory-utilization 0.78 --max-model-len 2048 --enforce-eager`），记录 PID 至 `logs/vllm.pid`，日志输出至 `logs/vllm_server.log`。
   - **主动轮询健康探针**（超时 180 秒，每 3 秒探测一次）：
     - `GET http://127.0.0.1:${VLLM_PORT}/health` 返回 HTTP 200；
     - `GET http://127.0.0.1:${VLLM_PORT}/v1/models` 返回有效 JSON 且包含目标模型名（验证 `fastapi<0.137.0` 未触发路由报错）；
     - 发送 1 条 `max_tokens=16` 的 `/v1/chat/completions` 冒烟推理请求，确认非空回复。
   - vLLM 就绪后再后台拉起 Gradio 服务（记录 `logs/gradio.pid`，日志 `logs/gradio_app.log`），轮询 `http://127.0.0.1:${GRADIO_PORT}` 返回 HTTP 200。
   - `stop` 子命令按 PID 文件精准终止 Gradio 与 vLLM 进程，等待 GPU 显存释放完毕。

#### Step 41.3：`run_pipeline.sh` 主控编排脚本

1. **支持参数**：
   - `--skip-data`、`--skip-train`、`--skip-eval`、`--skip-deploy`
   - `--quick`（全局快速模式：100 条数据 + 10 steps 训练 + 抽样评测 + 部署冒烟，整条链路控制在 15 分钟内跑通）
   - `--resume`（读取 `logs/pipeline_state.json`，跳过已 `success` 阶段）
   - `--model-for-eval <path>`（配合 `--skip-train` 直接评测既有模型）
   - `--help`（输出完整参数说明与典型示例）
2. **工程规范**：
   - 统一日志总览 `logs/pipeline_<run_id>.log`，每阶段记录开始/结束时间、耗时与退出码。
   - 阶段间显存清理钩子（检查是否有残留 GPU 进程）。

### 2.3 用什么方法（技术选型）

- **基准评测**：[OpenCompass](https://github.com/open-compass/opencompass) 配置文件驱动模式，兼容本地 HF 与 vLLM 后端。
- **推理服务**：沿用 Week 7 验证通过的 vLLM + Gradio 架构与单模型热切换逻辑，避免在 Week 8 引入未经验证的新推理引擎。

### 2.4 验收标准（Pass/Fail）

- [ ] **评测脚本闭环**：执行 `python scripts/step3_eval.py --model-path models/dpo_final --quick` 无报错完成，成功产出 `reports/eval_summary.csv`，CEval/CMMLU 与 5 维度分数均为合法数值。
- [ ] **部署探针有效**：`bash scripts/step4_deploy.sh start` 自动完成 vLLM 与 Gradio 后台拉起并通过 `/health`、`/v1/models` 及一次实际对话推理检查；`bash scripts/step4_deploy.sh stop` 后端口释放且 `nvidia-smi` 无残留进程。
- [ ] **主控分段编排**：实测至少两种组合：（1）`./run_pipeline.sh --skip-train --skip-deploy --quick`（仅跑数据+评测）；（2）`./run_pipeline.sh --skip-data --skip-train --skip-eval`（仅跑部署）。两种组合退出码均为 `0` 且 `logs/pipeline_state.json` 状态准确。

### 2.5 回滚 Checkpoint

- **Checkpoint 名称**：`wk8-day41-pass`（Git tag）。
- **回滚触发条件**：OpenCompass 依赖升级破坏了原有训练环境、vLLM 服务启动僵死占满显存、或 `run_pipeline.sh` 参数解析逻辑错误导致误触发全量重训。
- **回滚操作**：立即执行 `bash scripts/step4_deploy.sh stop` 清理后台服务，重置 `logs/pipeline_state.json`，必要时 `git checkout wk8-day40-pass` 恢复至 Day 40 干净态。

---

## 3. Day 42：模型压缩——知识蒸馏探索

### 3.1 做什么（任务目标与交付物）

- 梳理知识蒸馏核心原理（硬标签 vs 软标签、温度系数 $T$、前向 KL / 反向 KL / JSD 损失权衡），形成理论笔记并直接复用至技术报告。
- 以 **Week 4 DPO 模型（`Qwen2.5-7B-Instruct` 微调版）为教师**、**[Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) 为学生**，完成 **2 个 Epoch** 的可行性蒸馏训练。
- 在相同评测协议下对比**蒸馏前学生模型（Baseline 0.5B）**、**蒸馏后学生模型（Distilled 0.5B）**与**教师模型（7B DPO）**的 CEval 分数、推理速度（tokens/s、TTFT）与峰值显存，完成效果归因分析。
- **当日交付物**：`configs/distill_config.yaml`、`scripts/step2b_distill.py`、训练日志 `logs/distill_<timestamp>.log`、蒸馏后模型 `models/distill_0.5b_final/`、对比表 `reports/distill_comparison.csv` 及分析摘要 `reports/distill_analysis.md`。

### 3.2 怎么做（技术路线决策与分步施工规范）

> **关键前置勘误**：上游 [LLaMA-Factory（Issue #8313）](https://github.com/hiyouga/LlamaFactory/issues/8313) 原生仅覆盖 PT/SFT/RM/PPO/DPO/KTO/ORPO，**并未内置白盒 Logit 级知识蒸馏训练器**。为确保 Day 42.1 的“软标签与温度系数”与 Day 42.2 的“可行性验证”全部落地且不触发 22 GiB OOM，本方案采用**主备双轨设计**：

#### 主方案（优先执行）：白盒 Logit-level 知识蒸馏（软标签 + 温度系数 $T$）

教师（`Qwen2.5-7B-Instruct` DPO）与学生（`Qwen2.5-0.5B-Instruct`）同属 Qwen2.5 家族，**共享完全一致的 152,064 词表与 ChatML 模板**，天然满足白盒 Logit 蒸馏的对齐前提。

1. **损失函数设计**：
   $$\mathcal{L}_{\text{total}} = \alpha \cdot T^2 \cdot D_{\text{KL}}\!\left(\text{softmax}\!\left(\frac{z_T}{T}\right) \Big\| \text{softmax}\!\left(\frac{z_S}{T}\right)\right) + (1 - \alpha) \cdot \mathcal{L}_{\text{CE}}(y, z_S)$$
   - 仅在 **Assistant 回复 Token（`labels != -100`）** 上计算 KL 散度与 CE 损失，屏蔽 Prompt 部分。
   - 推荐默认超参：`temperature T = 2.0`，`alpha = 0.5`（软硬标签均衡），`num_train_epochs = 2`，`learning_rate = 2e-5`（全参）或 `1e-4`（LoRA `r=16`），cosine 衰减 + warmup 5%。
2. **22 GiB RTX 2080 Ti 显存预算与防 OOM 实现细节**（Codex 必读）：
   - **教师模型加载**：使用 `BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.float16)` 加载 7B DPO 教师并设为 `eval()` + `requires_grad_(False)`，仅占 **~5.2 GiB** 显存。
   - **学生模型加载**：`Qwen2.5-0.5B-Instruct` 以 `torch.float16` 加载（权重仅 **~1.0 GiB**），开启 `gradient_checkpointing_enable()` + `paged_adamw_8bit` 优化器，总计训练态占用约 **4–6 GiB**。
   - **核心防 OOM 技巧（分块/Top-K 词表 KL）**：152K 词表全量 FP32 softmax 若一次性展开 `[B, L, 152064]` 会瞬间暴涨数 GB。Codex 必须在自定义 `DistillTrainer.compute_loss()` 中实现**按 token 维度分块（chunk_size=128）计算 KL**，或采用 **Top-K（如 `K=64` 或 `128`）教师 logits 截断蒸馏**（参考 [TRL DistillationTrainer 分块 JSD 思路](https://huggingface.co/docs/trl/distillation_trainer) 与 [GKDTrainer](https://huggingface.co/docs/trl/gkd_trainer)）。
   - **数据量控制**：为保证 2 轮训练在单卡 2080 Ti 上可控完成（建议 1–3 小时内），从 `data/processed/train.json` 分层抽样 **2,000–5,000 条**高质量中文指令样本（`max_seq_length=512` 或 `768`，`per_device_train_batch_size=1`，`gradient_accumulation_steps=16`）。

#### 保底/对照方案（触发回退时使用）：黑盒 Sequence-level 蒸馏（SeqKD + LLaMA-Factory）

若白盒蒸馏因 `bitsandbytes`/CUDA 兼容问题或 2 轮耗时超预期（`> 4 小时`）受阻，立即切换至离线序列级蒸馏（参考阿里云 [DistilQwen2.5 工业实践](https://arxiv.org/html/2504.15027v1)）：
1. 用 Week 7 的 vLLM（加载 7B DPO AWQ 教师）对 3,000 条训练 Prompt 批量生成高质量回复（temperature=0.7，过滤空回复与重复循环）；
2. 将教师生成对整理为 ShareGPT JSON，直接调用 `llamafactory-cli train` 对 `Qwen2.5-0.5B-Instruct` 执行 2 Epoch SFT；
3. 在报告中明确说明采用了 SeqKD 路线及其与白盒 Logit KD 的差异。

#### Step 42.3：蒸馏前后对比评测与归因分析

1. 复现同一基准：调用 `scripts/step3_eval.py` 与速度压测脚本，在相同测试集与解码参数（`temperature=0`、`max_new_tokens=256`）下采集三组数据：
   - `Qwen2.5-0.5B-Instruct`（蒸馏前）
   - `Qwen2.5-0.5B-Distilled`（蒸馏后，2 Epochs）
   - `Qwen2.5-7B-DPO`（教师模型 FP16 / AWQ 基线）
2. 必测指标写入 `reports/distill_comparison.csv`：CEval 总分及四大类分项、推理吞吐（tokens/s）、首字延迟（TTFT, ms）、推理峰值显存（GiB）、模型磁盘体积（GB）。
3. 撰写 `reports/distill_analysis.md`（供 Day 44 报告直接引用）：即使 CEval 提升有限或出现轻微波动，也必须从**模型容量瓶颈（7B→0.5B 14 倍压缩）**、**训练轮次与数据分布（指令数据 vs 学科知识）**、**温度系数 $T$ 与 $\alpha$ 权重**、**知识保留率与速度收益比**四个角度给出严谨量化分析。

### 3.3 用什么方法（技术选型）

- **主方案框架**：基于 Hugging Face `transformers.Trainer` 继承重写 `compute_loss`（或直接评估当前环境 `trl` 版本是否支持 `GKDTrainer` / `DistillationTrainer`），配合 `bitsandbytes` 4-bit 冻结教师 + 分块 KL 损失。
- **对照/保底框架**：vLLM 离线批量推理 + LLaMA-Factory SFT。

### 3.4 验收标准（Pass/Fail）

- [ ] **训练无崩溃且 Loss 收敛**：完成 2 个 Epoch 蒸馏训练，日志中 `train_loss`、`kl_loss`、`ce_loss` 均无 `NaN`/`Inf`，整体呈下降趋势。
- [ ] **模型可独立加载推理**：`models/distill_0.5b_final/` 权重完整，可在不依赖教师模型的情况下独立加载并正常回复中文问题。
- [ ] **量化对比闭环**：`reports/distill_comparison.csv` 完整包含蒸馏前 0.5B、蒸馏后 0.5B、教师 7B 的 CEval 分数、推理速度与显存数据。
- [ ] **归因分析完整**：`reports/distill_analysis.md` 包含训练曲线图与客观归因（不回避负向或持平结果）。

### 3.5 回滚 Checkpoint

- **Checkpoint 名称**：`wk8-day42-pass`（Git tag）。
- **回滚触发条件**：白盒蒸馏连续 3 次 OOM 且降到 `max_seq_length=512` 仍失败、出现 FP16 梯度溢出导致全 `NaN`、或单 Epoch 预计耗时超过 3 小时。
- **回滚操作**：将失败日志归档至 `logs/distill_failed_whitebox.log`（作为报告“踩坑与架构演进”素材），立即回滚至**保底方案（SeqKD + LLaMA-Factory）**完成 2 Epoch 蒸馏，确保 Day 42 验收项 ❹ 100% 达标。

---

## 4. Day 43：撰写技术报告——第 1~4 章（≥3000 字）

### 4.1 做什么（任务目标与交付物）

- **第一步（数据归集先行，严禁拍脑袋编造数字）**：由 Codex 编写聚合脚本 `scripts/collect_report_metrics.py`，从 Week 1–8 的真实日志（TensorBoard / `trainer_state.json` / Week 4 安全测试结果 / Week 5 VLM 日志 / Week 7 量化评测 JSON / Day 40–42 统计与对比表）提取所有指标，生成单一可信数据源 `reports/metrics_registry.json`。
- **第二步（批量出图）**：编写 `scripts/plot_report_figures.py`，基于 `metrics_registry.json` 生成第 1~4 章高清图表（300 DPI PNG/PDF，中文字体无方块乱码）。
- **第三步（撰写第 1~4 章草稿）**：完成前 4 章正文，累计字数 **≥3000 字**（不含代码与图表源码）。
- **当日交付物**：`reports/metrics_registry.json`、`reports/figures/fig1_*.png`~`fig4_*.png`、`reports/tech_report_draft.md`（或 `.tex` 源文件）。

### 4.2 怎么做（逐章结构、必备图表与字数预算）

| 章节 | 核心写作内容（必须基于真实实验记录） | 必备图表 | 建议字数 |
| :--- | :--- | :--- | :--- |
| **第 1 章 环境与架构** | 硬件配置（魔改 RTX 2080 Ti 22 GiB、Turing `sm_75`、WSL2 与宿主机内存约束）；多环境隔离架构（训练/评测/部署三环境）；模型选型依据（为何选 Qwen2.5-7B-Instruct、Qwen2-VL-7B-Instruct 与 Qwen2.5-0.5B-Instruct） | 表 1-1 软硬件配置与依赖版本表；图 1-1 8 周技术演进与系统总架构图 | 700–900 字 |
| **第 2 章 数据工程** | 原始数据来源与分布；`step1_data_prep.py` 清洗漏斗（空值/长度/精确与近似去重）；Alpaca/ShareGPT 格式标准化；9:1 划分与 Qwen2.5 token 长度分布质量分析 | 表 2-1 数据清洗漏斗统计表；图 2-1 清洗前后 Token 长度分布直方图 | 750–950 字 |
| **第 3 章 SFT 优化实验** | Week 3 超参数消融设计（学习率、LoRA rank、batch size、训练轮次）；Turing 架构下 `qlora-fp16` 与 `paged_adamw_8bit` 调优；训练/验证 Loss 对比与最优参数选择依据 | 图 3-1 不同超参组合的 SFT Training/Eval Loss 曲线对比图；表 3-1 SFT 消融实验结果汇总表 | 850–1,050 字 |
| **第 4 章 DPO 偏好对齐** | Week 4 偏好数据构造（chosen/rejected 质量控制）；DPO 训练原理与关键曲线（`rewards/chosen`、`rewards/rejected`、`rewards/margins`、`rewards/accuracies`）；安全红队测试与 5 维度前后对比 | 图 4-1 DPO Reward Margin 与 Loss 训练曲线；图 4-2 SFT vs DPO 五维度能力雷达图；表 4-1 安全测试通过率对比表 | 900–1,100 字 |

> **缺失数据防伪造规则**：若前几周某个历史细分指标（例如某次消融的中间 eval loss）在本地日志中确实缺失，Codex 必须向用户显式标出 `[待补充: <具体指标名>]` 并在 `metrics_registry.json` 中置为 `null`，**严禁编造任何数值或拟合假曲线**。

### 4.3 用什么方法（排版工具链选型）

- **推荐主方案（Markdown + Pandoc / Typora / WeasyPrint 或 LaTeX 源码编译 PDF）**：
  - 优先使用 **LaTeX（XeLaTeX + `ctexart`/`ctexrep`）** 或 **结构化 Markdown（配合 Pandoc + XeLaTeX / Chromium HTML→PDF）** 撰写，便于 Codex 直接通过脚本精确统计中文字数、统一图表编号、自动生成目录与参考文献（BibTeX）。
  - 所有图表统一使用 `matplotlib` / `seaborn`（配置 `Noto Sans CJK SC` 或 `SimHei` 字体，关闭科学计数法乱码），配色保持全报告一致（2–3 个主色系）。

### 4.4 验收标准（Pass/Fail）

- [ ] **数据 100% 溯源**：第 1~4 章所有数值均可回溯至 `reports/metrics_registry.json` 与对应周次日志文件，无编造数据。
- [ ] **字数达标**：使用脚本统计第 1~4 章纯正文中文字符数 `>= 3000` 字。
- [ ] **图表完整清晰**：每章至少 1 张图或 1 张核心数据表，所有图片在渲染后无中文乱码、坐标轴遮挡或图例溢出。

### 4.5 回滚 Checkpoint

- **Checkpoint 名称**：`wk8-day43-pass`（Git tag）。
- **回滚触发条件**：图表字体乱码、缺失关键历史日志导致数据断层、或 LaTeX 编译出现致命语法错误。
- **回滚操作**：回退至 `reports/metrics_registry.json` 数据采集阶段补齐日志路径；图表脚本独立于正文，可单独重跑覆盖 `reports/figures/` 而不影响正文文本。

---

## 5. Day 44：撰写技术报告——第 5~8 章、润色与 PDF 终稿（≥6000 字）

### 5.1 做什么（任务目标与交付物）

- 完成第 5~8 章正文撰写与对应图表绘制。
- 执行全文统稿润色：统一全文术语、图表编号（图 1-1 ~ 图 7-x，表 1-1 ~ 表 7-x）、交叉引用、目录与参考文献（覆盖 Qwen2.5、Qwen2-VL、LLaMA-Factory、LoRA/QLoRA、DPO、AWQ/GPTQ、vLLM、OpenCompass、Hinton KD / GKD 等核心论文与项目）。
- 编译导出最终可交付的 **PDF 终稿**（总字数 **≥6000 字**）并保留完整源文件。
- **当日交付物**：`reports/final_report.pdf`、报告源文件（`reports/src/` 下的 `.tex`/`.md` + `.bib` + `figures/`）。

### 5.2 怎么做（逐章结构、必备图表与字数预算）

| 章节 | 核心写作内容（深度结合 Week 5–8 实战） | 必备图表 | 建议字数 |
| :--- | :--- | :--- | :--- |
| **第 5 章 多模态与 Agent 实践** | Week 5 `Qwen2-VL-7B-Instruct` 5 大基准推理评估（25 题均分 3.76/5）；Day 24 `eager` 模式文本到视觉自注意力热力图可视化原理与发现；Day 26 v1 电商描述 QLoRA 微调**幻觉恶化（15/30→22/30）根因复盘**（常量标签捷径坍塌 + 过拟合）与 v2 `ChartQA` 改进方案；工具调用与结构化 JSON 输出改进 | 图 5-1 注意力热力图典型案例拼图；表 5-1 VLM 微调 v1 vs v2 关键指标对比（JSON 合规率/ROUGE-L/幻觉率） | 900–1,100 字 |
| **第 6 章 部署、量化与蒸馏压缩** | Week 7 AWQ（`llm-compressor`）与 GPTQ 量化原理及实测对比（FP16 vs AWQ vs GPTQ 的显存、tokens/s、PPL）；vLLM OpenAI 服务化与单卡 22 GiB 下 DPO+VLM **单模型热切换**架构（含 `fastapi<0.137.0` 与 `preprocessor_config.json` 修复实录）；**Day 42 知识蒸馏实验**（7B DPO→0.5B 的原理、显存优化、CEval 与推理速度对比及归因分析） | 表 6-1 FP16/AWQ/GPTQ 量化与 0.5B 蒸馏全量性能对比表；图 6-1 吞吐量（tokens/s）与峰值显存（GiB）双轴柱状/散点帕累托图 | 1,000–1,200 字 |
| **第 7 章 全链路自动化** | Week 8 一键化 Pipeline 架构（数据→SFT/DPO→合并→OpenCompass/20 题评测→vLLM+Gradio 部署）；三环境隔离设计；OOM 自适应降级重试状态机与 `pipeline_state.json` 断点续跑机制；`run_pipeline.sh` 典型命令行使用示例与日志审计样例 | 图 7-1 全链路自动化 Pipeline 架构与状态流转图；表 7-1 主控脚本 CLI 参数与分段执行速查表 | 750–900 字 |
| **第 8 章 总结与展望** | 8 周从零到全链路落地成果复盘；当前方案局限性反思（单卡 22 GiB 算力与显存瓶颈、小模型蒸馏容量天花板、本地裁判与人工评测一致性）；未来工程演进方向（多卡分布式/张量并行、Speculative Decoding、在线 On-Policy 蒸馏、CI/CD 自动化评测门禁） | 表 8-1 现存瓶颈与下一阶段优化路线图 | 650–800 字 |

### 5.3 用什么方法（终稿质检与编译）

- **自动字数与引用审计**：Codex 编写轻量校验脚本检查：（1）正文总中文字数 `>= 6000`；（2）正文引用的所有 `图 X-Y` / `表 X-Y` 均有对应实体且编号连续；（3）所有参考文献均在正文有至少一次引用；（4）无遗留 `[待补充]` 或 `TODO` 占位符。
- **PDF 视觉抽检**：编译生成 `reports/final_report.pdf` 后，将关键页（封面、目录、含宽表页、含多图页、末页）转为 PNG 逐页核查，消除孤行/寡行、表格跨页断头或图片超出版心问题。

### 5.4 验收标准（Pass/Fail）

- [ ] **结构与字数达标**：完整包含第 1~8 章 + 摘要 + 目录 + 参考文献，纯正文总字数 `>= 6000` 字。
- [ ] **PDF 与源文件双交付**：`reports/final_report.pdf` 可正常打开、目录书签可跳转、无乱码与排版溢出，且源文件可一键重新编译。
- [ ] **图表与数据一致**：报告中第 6 章的量化/蒸馏数据与 `reports/eval_summary.csv`、`reports/distill_comparison.csv` 完全一致。

### 5.5 回滚 Checkpoint

- **Checkpoint 名称**：`wk8-day44-pass`（Git tag）。
- **回滚触发条件**：PDF 排版严重错乱、参考文献编号断裂、或审校发现关键章节存在未核实数据。
- **回滚操作**：回退至 `wk8-day43-pass` 保留前 4 章稳定稿，仅针对第 5~8 章或排版模板（`.tex`/CSS）执行增量修复与重新编译。

---

## 6. Day 45：代码仓库整理、环境复现与 Git 发布

### 6.1 做什么（任务目标与交付物）

- 安全清理训练过程产生的全部中间检查点（`checkpoint-100`、`checkpoint-200` 等），**仅保留最终 SFT、DPO、蒸馏模型（及部署用量化模型）各一份**。
- 按工程规范重组项目目录为标准六大模块：`data/`、`scripts/`、`configs/`、`models/`、`logs/`、`reports/`（及可选 `docs/`、`app/`）。
- 导出可复现环境清单（`environment.yml` + 分环境 `requirements-*.txt`），编写详尽的 `README.md`（项目简介、一键环境安装、快速开始 `run_pipeline.sh --quick`、目录结构、常见问题排查）。
- 配置 `.gitignore` 严格忽略大模型权重与超大中间文件，扫描清理潜在密钥/代理私密信息，推送至远程 Git 仓库。
- **当日交付物**：规范化 Git 仓库链接、完整 `README.md`、`environment.yml`、`.gitignore`、以及在干净验证环境下跑通 `run_pipeline.sh --quick` 的验证日志。

### 6.2 怎么做（分步施工规范）

#### Step 45.1：白名单制安全清理中间检查点（防误删）

1. **禁止直接 `rm -rf`**：Codex 必须先生成一份清理清单脚本 `scripts/cleanup_checkpoints.py`，支持 `--dry-run`（默认）与 `--execute` 两种模式。
2. **显式白名单（永不删除）**：
   - `models/sft_final/`（最终 SFT 模型）
   - `models/dpo_final/`（最终 DPO 合并模型）
   - `models/dpo_awq/`（部署用量化模型，供 `step4_deploy.sh` 开箱即用）
   - `models/distill_0.5b_final/`（最终蒸馏学生模型）
3. **清理执行流程**：
   - 先运行 `--dry-run` 输出拟删除路径清单、每个目录大小与释放总空间，人工/代理双重确认白名单无命中后再加 `--execute` 删除 `models/checkpoints/checkpoint-*`、优化器状态 `optimizer.pt` 等中间产物，并将清理前后磁盘占用写入 `logs/cleanup_audit.log`。

#### Step 45.2：标准目录重组与相对路径校准

目标仓库目录树：

```text
llm-engineering-pipeline/
├── README.md                    # 项目总览、一键安装、Quick Start、FAQ
├── .gitignore                   # 忽略大模型权重、缓存、临时日志与隐私配置
├── environment.yml              # Conda 主环境一键创建文件
├── requirements/                # 分环境精确锁版本（train / eval / deploy）
│   ├── requirements-train.txt
│   ├── requirements-eval.txt
│   └── requirements-deploy.txt
├── run_pipeline.sh              # 一键主控编排入口
├── configs/                     # SFT/DPO/蒸馏/OpenCompass/20题评测配置
├── data/
│   ├── raw/                     # 原始数据说明或小体量样例（大文件忽略）
│   └── processed/               # 清洗后数据与 data_stats.json
├── scripts/                     # step1~step4、蒸馏、汇总绘图与清理脚本
├── models/                      # 仅保留最终 SFT/DPO/AWQ/蒸馏模型（Git 忽略权重，保留 README 说明）
├── logs/                        # 关键运行与验证日志（保留代表性样例或 .gitkeep）
└── reports/                     # final_report.pdf、源文件、图表与评估 CSV
```

- 重组完成后，Codex 必须全局检索所有脚本与 YAML，消除任何写死的绝对路径（如 `/home/<user>/...`），统一改为基于项目根目录 `PROJECT_ROOT` 的相对路径。

#### Step 45.3：`README.md` 与干净环境复现验证

1. `README.md` 必填章节：
   - 项目简介与 8 周核心指标一览表（附架构图）
   - 硬件要求与已验证环境（显式注明 22 GiB RTX 2080 Ti / Turing 适配说明）
   - 环境安装（提供 `conda env create -f environment.yml` 及分环境 pip 安装命令）
   - 快速开始（`bash run_pipeline.sh --quick` 完整命令与预期输出）
   - 分段运行指南（`--skip-train`、`--skip-eval`、`--skip-deploy`、`--resume`）
   - 常见问题 FAQ（至少覆盖：Turing 无 BF16/FA2、152K 词表 OOM、`fastapi<0.137.0` 冲突、22 GiB 双模型显存不足与热切换、WSL2 代理下载失败）
2. **干净环境验证（对应官方验收标准 ❶）**：
   - 在新克隆/独立测试环境（或新创建的验证虚拟环境）中，仅依赖仓库内 `environment.yml` / `requirements/`，执行 `bash run_pipeline.sh --skip-train --skip-deploy --quick`（覆盖数据准备 + 评估）并保存无报错日志至 `logs/clean_env_verify.log`。

#### Step 45.4：`.gitignore`、脱敏审计与 Git 推送

1. `.gitignore` 必须拦截：`*.safetensors`、`*.bin`、`*.pt`、`*.pth`、`*.gguf`、`*.onnx`、`models/**/model*`、`*.ckpt`、`__pycache__/`、`.envs/`、`.env`、`logs/*.pid`、`outputs/` 大体量评测缓存（同时通过 `!models/README.md` 保留目录说明与模型下载/复现指引）。
2. **推送前安全审计**：
   - 检查 `git status` 与最大待提交文件体积（单文件严禁超过 `50 MB`，GitHub 硬上限 100 MB）。
   - 全局正则扫描 `sk-`、`hf_`、`ghp_`、`API_KEY`、内网 IP/代理密码等敏感字符串，确认零泄露后再执行 `git push`。

### 6.3 验收标准（Pass/Fail）

- [ ] **检查点清理精准**：磁盘仅保留最终 SFT、DPO、（AWQ）、蒸馏模型各一份，且每个保留模型均通过一次快速加载校验（`AutoConfig` + 权重文件完整）。
- [ ] **目录与路径零硬编码**：目录严格符合六大模块规范，`grep -rn "/home/" scripts/ configs/` 无硬编码个人绝对路径。
- [ ] **干净环境可复现**：依据 `README.md` 在干净环境运行 `run_pipeline.sh --skip-train --skip-deploy --quick` 零报错通过。
- [ ] **Git 仓库规范**：远程仓库可正常访问，无超大二进制文件，无密钥泄露，README 渲染与图片链接全部正常。

### 6.4 回滚 Checkpoint

- **Checkpoint 名称**：`wk8-day45-release`（最终发布 tag）及清理前预留标签 `wk8-pre-cleanup`。
- **回滚触发条件**：误把大权重文件 `git add` 进提交历史导致 `git push` 被拒、目录移动导致脚本相对路径失效、或清理脚本误伤模型文件。
- **回滚操作**：
  - 误提交大文件：使用 `git reset --soft wk8-pre-cleanup` 撤销提交，补全 `.gitignore` 后重新提交（切勿强推污染历史）。
  - 路径失效：通过 `git diff wk8-day44-pass` 逐文件核对相对路径配置。

---

## 7. 全局总验收清单与端到端回滚速查

### 7.1 官方 4 条硬性验收标准对照表

| 验收项 | 官方标准 | 对应验证命令 / 证据文件 | 达标判定 |
| :--- | :--- | :--- | :--- |
| **❶ 自动化 Pipeline 可复现** | 干净环境下（提供依赖清单）无报错运行（至少含数据准备与评估） | `bash run_pipeline.sh --skip-train --skip-deploy --quick` + `logs/clean_env_verify.log` + `environment.yml` | 退出码为 0，产出 `data_stats.json` 与 `eval_summary.csv` |
| **❷ 技术报告完整严谨** | 结构完整（第 1~8 章），字数 ≥6000 字，图表清晰，逻辑严密 | `reports/final_report.pdf` + 源文件 + 字数统计脚本输出 | 正文 ≥6000 字，所有数据可溯源至 `metrics_registry.json` |
| **❸ 代码仓库规范** | 目录清晰，`.gitignore` 正确，README 可指导他人快速复现 | 远程 Git 仓库链接 + `README.md` + 脱敏扫描结果 | 无大文件/密钥泄露，六大目录齐全，无硬编码路径 |
| **❹ 成功进行蒸馏尝试** | 完成 7B DPO → 0.5B 2 轮蒸馏对比，即便效果不理想也需有分析 | `models/distill_0.5b_final/` + `reports/distill_comparison.csv` + `reports/distill_analysis.md` | 有完整训练日志、CEval/速度对比表及量化归因分析 |

### 7.2 端到端回滚 Checkpoint 速查表

| Checkpoint Tag | 节点位置 | 保护内容 | 典型回滚场景 |
| :--- | :--- | :--- | :--- |
| `wk8-day40-init` | Day 40 施工前 | 初始空白结构 + `configs/asset_manifest.yaml` | 资产映射错误需重置 |
| `wk8-day40-pass` | Day 40 验收后 | 数据脚本 + 训练/合并脚本 + OOM 重试 + 数据报告 | Day 41 评测/部署改造破坏了训练脚本 |
| `wk8-day41-pass` | Day 41 验收后 | 完整 Step 1–4 + `run_pipeline.sh` 主控闭环 | Day 42 蒸馏依赖改动污染了 Pipeline |
| `wk8-day42-pass` | Day 42 验收后 | 蒸馏模型 + 对比表 + 分析文档 | Day 43–44 报告脚本误覆盖评测结果 |
| `wk8-day43-pass` | Day 43 验收后 | `metrics_registry.json` + 报告第 1–4 章与图表 | 第 5–8 章统稿或排版模板出错 |
| `wk8-day44-pass` | Day 44 验收后 | 完整 6000+ 字 PDF 终稿与源文件 | Day 45 目录重组弄乱报告相对路径 |
| `wk8-pre-cleanup` | Day 45 清理前 | 重组前最后快照 | 清理中间检查点或 Git 推送前保底 |
| `wk8-day45-release` | Day 45 发布后 | 最终规范化可复现发布版 | 项目终态里程碑 |

---

## 8. 给 Codex 的分段派单建议（推荐执行节奏）

为充分发挥 Codex 的工程执行力并控制上下文漂移，建议按**“一天一单、验收打标后再进下一天”**的方式派单：

1. **派单 0（初始化，5 分钟）**：让 Codex 读取本施工方案第 0 章，扫描本地前 7 周项目目录，生成 `configs/asset_manifest.yaml` 并打 `wk8-day40-init` 标签。
2. **派单 1（Day 40）**：严格按第 1 章契约实现 `step1_data_prep.py`、`step2_train.sh`、`merge_lora.sh`，跑通 `--quick` 与受控 OOM 重试测试，验收通过打 `wk8-day40-pass`。
3. **派单 2（Day 41）**：按第 2 章实现 `step3_eval.py`、`step4_deploy.sh`、`run_pipeline.sh` 与 20 题评测集，跑通双组合分段测试与健康探针，验收通过打 `wk8-day41-pass`。
4. **派单 3（Day 42）**：按第 3 章优先实施白盒分块 KL 蒸馏（遇阻自动切换 SeqKD 保底），输出对比表与归因分析，验收通过打 `wk8-day42-pass`。
5. **派单 4（Day 43–44）**：先运行指标采集脚本生成 `metrics_registry.json` 并由你确认无缺失项，再分两轮出图与撰写 1–4 章、5–8 章并编译 `final_report.pdf`，逐页检查排版后打 `wk8-day44-pass`。
6. **派单 5（Day 45）**：先执行 `--dry-run` 审查清理清单，再重组目录、消除绝对路径、在干净环境跑通 `run_pipeline.sh --skip-train --skip-deploy --quick`，完成脱敏扫描后推送 Git 并打 `wk8-day45-release`。
