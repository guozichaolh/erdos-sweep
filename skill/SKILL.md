---
name: erdos-autonomous-research
description: Autonomous closed-loop research for Erdős problems — literature check, generate, verify, revise, Lean/compute check, then PaperOrchestra-style paper writing. Use when the user wants to sweep open Erdős problems without watching, or to turn a verified candidate into a submission-ready LaTeX paper. Triggers on "Erdős", "扫题", "自主科研", "自动写论文".
---

# Erdős Autonomous Research Skill

Closed loop, not one-shot generation. Built from the hot patterns in Dec 2026:

- **The AI Scientist / Agentic Scientist (Sakana AI, Nature 2026)**: ideation → Semantic Scholar lit search → tree-search experiments → LaTeX manuscript → automated reviewer.
- **PaperOrchestra (Song et al., arXiv:2604.05018, 2026)**: 5 agents — outline, plotting, literature-review, section-writing, content-refinement — into `paper.tex + paper.pdf`.
- **Aletheia (DeepMind, Feb 2026)**: Generator → Verifier → Reviser, with Deep Think. On 700 Erdős problems: 200 human-graded, 137 fundamentally flawed, 13 meaningfully correct, 4 novel.
- **MOTO Autonomous ASI / Numina-Lean-Agent / Ralph-Lean**: Lean 4 as oracle — a proof only counts if Lean compiles. Loop until compile or give up.
- **Research Paper skill (10 agents)**: Orchestrator → Researcher → Methodologist → Analyst → Visualizer → Writer → Citation → Validator → Reviewer → Publisher.

## The loop (one problem = one run)

```
1. literature-check.md   — Is it really open? Search arXiv/MathSciNet.
                          If already solved → STOP, record citation, next problem.
2. generator.md          — One route only: (a) prove / (b) disprove by counterexample / (c) partial result.
                          Mark [确定] / [需验证]. No invented citations.
3. verifier.md           — INDEPENDENT session. Verdict: PASS / FAIL / UNCERTAIN.
                          Must list exact line of first fatal error. No empty praise.
4. reviser.md            — Fix only flagged lines. Max 3 rounds.
                          Still FAIL → kill route, try another route, or kill problem.
5. oracle check          — Lean 4 (`lake build`) OR Python search (counterexample).
                          Lean fails / search finds no counterexample in scope → FAIL.
                          This is the only hard gate. Natural-language PASS is not enough.
6. paper-orchestra       — Only if step 5 passes:
                          outline → lit-review + refs.bib → section writing → refinement (3 iters)
                          → paper.tex + paper.pdf + audit trail.
7. reviewer.md           — Adversarial review: rival explanation, citation audit, novelty check.
                          Score < threshold → back to step 4, do not publish.
8. publish               — Human checkpoint. NEVER auto-submit to arXiv/journal.
                          Human owns the contribution; AI owns scaffolding.
                          See ETHICS below.
```

## Rules (hard)

- Never run Generator and Verifier in the same conversation.
- Never claim PASS without Lean/compute evidence.
- Never invent a paper, theorem, author, or arXiv ID. Every citation must be checked against Semantic Scholar / arXiv.
- Never publish a paper under a human name without that human reading the final draft and confirming correctness. AI assistance must be disclosed per journal policy.
- Erdős prizes: Combinatorics Foundation only pays after peer-reviewed publication + community acceptance. No prize has been paid for an AI solution as of Nov 2026. Do not promise money.
- Batch order: Batch-1 in `batches/batch-1.md` — falsifiable/decidable first (#128, #64, #19, #114, #7), then $50–$100 (#647, #32, #78, #86, #99, #101, #104, #120, #159, #241, #552, #588, #661). Lottery problems (#142, #1135 Collatz, #89, #107, #52, #20) are excluded from Batch-1.

## Inputs / outputs

Input per problem: `{id, statement, prize, known partial results, lean_formalised: bool}`
Output per problem: `results/<id>/` with `literature.md`, `candidate.tex`, `verifier-report.md`, `lean/` or `search.py + log`, `paper/` (if passed), `STATUS.md` (PASS/FAIL + reason).

## Running it

- **Jules (Google AI Pro)**: 100 tasks/day, 15 concurrent. One Jules task = one problem, prompt = `skill/generator.md` + problem file. Verifier = a second Jules task with `skill/verifier.md`.
- **Antigravity**: open `workflows/closed-loop.md`, run locally, Lean + Python available.
- **Local Ralph loop**: `src/ralph_loop.sh <problem-id>` — bash loop, feeds Lean errors back until compile or max 10 tries. See `src/`.
