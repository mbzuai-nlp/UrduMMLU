#!/bin/bash
# =============================================================================
# Urdu MMLU — 1-shot, 3-shot, 5-shot evaluation via lm-evaluation-harness
#
# Models  : see MODELS below (reported runs: Llama-3.1-8B-Instruct, gemma-3-4b-it, Qwen3-8B, Qwen3-4B-Instruct-2507)
# Shots   : 1, 3, 5  (tasks registered in lm-eval-harness as urdummlu_*)
# Metric  : exact_match on "Answer key: X" (generate_until)
# Data    : data/26-eval/mcqs_eval.jsonl (test) | data/26-eval/mcqs_dev.json (few-shot)
# Results : output/lm_eval/<model_slug>/
#
# Each model is loaded once and all three shot configs are evaluated together.
#
# Requirements:
#   pip install lm-eval accelerate
#   Task registered at:
#     lm_eval/tasks/urdummlu/  (inside lm-evaluation-harness install)
# =============================================================================

set -uo pipefail

# ── Knobs ────────────────────────────────────────────────────────────────────
SEED=42
BATCH_SIZE=256         # 3x A100-80GB — safe for 8B generation; increase if no OOM
DEVICE=cuda           # overridden by parallelize=True below; kept for single-GPU fallback
OVERWRITE=false      # true = re-run even if results exist
LIMIT=                 # empty = full dataset; integer = first N samples (testing only)

# All three shot configs evaluated in one pass per model (single model load).
TASKS="urdummlu_1shot,urdummlu_3shot,urdummlu_5shot"
RESULTS_DIR="$(pwd)/output/lm_eval"

MODELS=(
    "meta-llama/Llama-3.1-8B-Instruct"
)

# ── Helper ───────────────────────────────────────────────────────────────────
model_slug() { echo "$1" | tr '/' '__'; }

run_eval() {
    local model="$1"
    local slug
    slug=$(model_slug "${model}")
    local out="${RESULTS_DIR}/${slug}"

    if [ "${OVERWRITE}" = false ] && compgen -G "${out}/results_*.json" > /dev/null 2>&1; then
        echo "(skip — results exist) ${slug}"
        return 0
    fi

    mkdir -p "${out}"
    echo ""
    echo "==> ${slug}"

    lm-eval \
        --model hf \
        --model_args "pretrained=${model},dtype=bfloat16,trust_remote_code=True,parallelize=True" \
        --tasks "${TASKS}" \
        --batch_size "${BATCH_SIZE}" \
        --device "${DEVICE}" \
        --log_samples \
        --output_path "${out}" \
        --seed "${SEED}" \
        ${LIMIT:+--limit "${LIMIT}"}
}

# ── Main loop ────────────────────────────────────────────────────────────────
mkdir -p "${RESULTS_DIR}"

for MODEL in "${MODELS[@]}"; do
    run_eval "${MODEL}" || {
        echo -e "\033[31mFAILED: ${MODEL} (continuing)\033[0m"
    }
done

# ── Summary table ────────────────────────────────────────────────────────────
echo ""
echo "All runs done. Results: ${RESULTS_DIR}/"
echo ""

python3 - <<'PY'
import json, glob, os

results_dir = "output/lm_eval"
task_order = ["urdummlu_1shot", "urdummlu_3shot", "urdummlu_5shot"]
label_map  = {"urdummlu_1shot": "1-shot", "urdummlu_3shot": "3-shot", "urdummlu_5shot": "5-shot"}

rows = []
for result_file in sorted(glob.glob(f"{results_dir}/**/results_*.json", recursive=True)):
    with open(result_file) as f:
        data = json.load(f)
    slug = result_file.replace(results_dir + "/", "").split("/")[0]
    model = slug.replace("__", "/")
    task_results = data.get("results", {})
    for task in task_order:
        if task not in task_results:
            continue
        acc = task_results[task].get("exact_match,none") or task_results[task].get("exact_match")
        rows.append((model, label_map[task], acc))

if not rows:
    print("No results found yet.")
else:
    print(f"{'Model':<48} {'Setting':<10} {'Exact Match %':>14}")
    print("-" * 76)
    for model, setting, acc in rows:
        acc_s = f"{acc*100:.2f}" if acc is not None else "—"
        print(f"{model:<48} {setting:<10} {acc_s:>14}")
PY