#!/usr/bin/env bash
set -euo pipefail
root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
exec "${PIPELINE_TRAIN_PYTHON:-$HOME/miniconda3/envs/llm_exp/bin/python}" "$root/scripts/train_pipeline.py" merge "$@"
