#!/usr/bin/env bash
# Ralph-Lean loop: iterate until Lean compiles or max tries.
# Usage: ./ralph_loop.sh <problem-id> [max_tries=10]
# Requires: lean/lake in PATH, and $GENERATOR_CMD that writes proof to lean/Proof.lean
# This is a scaffold — wire GENERATOR_CMD to your agent (Jules / Antigravity / Claude Code).
set -euo pipefail
ID="${1:?problem id required}"
MAX="${2:-10}"
mkdir -p "results/$ID/lean"
for i in $(seq 1 "$MAX"); do
  echo "=== try $i/$MAX for Erdős #$ID ==="
  # TODO: call your generator here, e.g.:
  #   jules run --prompt "$(cat skill/generator.md) problem $ID" --out "results/$ID/lean/Proof.lean"
  if [ ! -f "results/$ID/lean/Proof.lean" ]; then
    echo "No Proof.lean yet — put generator output here, then re-run."
    exit 2
  fi
  if (cd "results/$ID/lean" && lake build 2>&1 | tee build.log); then
    echo "PASS: Lean compiled for #$ID on try $i"
    echo "PASS try=$i" > "results/$ID/STATUS.md"
    exit 0
  fi
  echo "Lean failed, feeding build.log back to reviser (try $i)..."
  # TODO: call reviser with build.log
  sleep 2
done
echo "FAIL: $MAX tries exhausted for #$ID" | tee "results/$ID/STATUS.md"
exit 1
