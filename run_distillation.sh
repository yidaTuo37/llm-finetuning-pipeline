#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
mkdir -p logs
stamp=$(date -u +%Y%m%dT%H%M%S%NZ)
train_python=${ENV_TRAIN:-"$HOME/miniconda3/envs/llm_exp/bin/python"}
if [[ -d "$train_python" ]]; then
    train_python="$train_python/bin/python"
fi
stage=${1:-}
if [[ "$stage" != smoke && "$stage" != train && "$stage" != eval ]]; then
    printf 'Usage: bash run_distillation.sh {smoke|train|eval} [arguments]\n' >&2
    exit 2
fi
shift
case "$stage" in
    smoke) "$train_python" -u scripts/step2b_distill.py --smoke "$@" 2>&1 | tee "logs/distill_smoke_$stamp.log" ;;
    train) "$train_python" -u scripts/step2b_distill.py "$@" 2>&1 | tee "logs/distill_$stamp.log" ;;
    eval) "$train_python" -u scripts/eval_distill.py "$@" 2>&1 | tee "logs/distill_eval_$stamp.log" ;;
esac
