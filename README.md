# Erdős Autonomous Research — 临雪全自动科研闭环

> 用闲置的 Gemini AI Pro 额度（Jules + Antigravity + Deep Think），半自动扫 Erdős 悬赏题。
> 目标不是冲黎曼，是找低垂果实：文献检索 + 组合已知结果 + 可计算反例。

**Status: 2026-12-04 — Batch-1 ready, first compute done (#647 scanned to 1,000,000, none found). No paper claimed yet.**

## Why this repo exists

Recent work shows what actually works — and what doesn't:

- **Aletheia (DeepMind, Feb 2026)**: Generator → Verifier → Reviser on 700 Erdős problems. 200 human-graded, 137 fundamentally flawed, 13 meaningfully correct, 4 novel.
- **The AI Scientist / Agentic Scientist (Sakana AI, Nature 2026)**: ideation → Semantic Scholar lit search → tree-search experiments → LaTeX manuscript → automated reviewer.
- **PaperOrchestra (Song et al., arXiv:2604.05018, 2026)**: 5 agents — outline, plotting, literature-review, section-writing, content-refinement — to submission-ready `paper.tex + paper.pdf`.
- **MOTO / Numina-Lean-Agent / Ralph-Lean**: Lean 4 as oracle. A proof only counts if Lean compiles.

This repo combines them into one closed loop tuned for Erdős problems, where most statements are already formalised in Lean (1027/1221) and many are falsifiable by computation.

## The closed loop

```
Literature check → Generate → Verify (independent) → Revise (≤3)
  → Oracle: Lean 4 build OR Python counterexample search
  → PaperOrchestra: outline → lit-review → writing → refinement
  → Adversarial review → HUMAN GATE → done
```

No step is skipped. Natural-language PASS is not enough — Lean must compile or a counterexample must be independently re-checked.

Full spec: [`skill/SKILL.md`](skill/SKILL.md) · [`workflows/closed-loop.md`](workflows/closed-loop.md)

## Batch-1 (20 problems)

Falsifiable/decidable first: #128, #64, #19, #114, #7 — then $50–$100: #647, #32, #78, #86, #99, #101, #104, #120, #159, #241, #552, #588, #661 — then $250 second wave: #18, #50, #165.

See [`batches/batch-1.md`](batches/batch-1.md) and [`batches/tracker.md`](batches/tracker.md).

Excluded: already-solved in 2026 (#652, #1051, #659, etc.) and lottery problems (#142, Collatz #1135, #89, #107, #52, #20).

## Quick start

```bash
# 1. Jules (Google AI Pro, 100 tasks/day)
# One Jules task = one problem, prompt = skill/generator.md + batches/batch-1.md entry
# Verifier = second Jules task, prompt = skill/verifier.md (fresh session)

# 2. Local Ralph-Lean loop
chmod +x src/ralph_loop.sh
./src/ralph_loop.sh 647

# 3. Batch runner (stub — wire dispatch() to Jules)
python3 src/sweep.py
```

## Ethics — read this before using

- **This repo is a tool, not a paper mill.** Code/skill is MIT.
- **Papers**: human author(s) must read, understand, and verify the final draft. AI assistance must be disclosed per arXiv/journal policy.
- **Do not list a human as author of a proof they have not verified.** An AI-written proof you haven't read is worthless and can be retracted.
- **Erdős prizes**: Combinatorics Foundation only pays after peer-reviewed publication + community acceptance. No AI solution has been paid as of Nov 2026.

## License

MIT — see LICENSE.
