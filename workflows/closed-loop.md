# Closed-Loop Workflow — Erdős Sweep

## State machine

```
QUEUED → LIT_CHECK → GENERATE → VERIFY → REVISE (≤3) → ORACLE → PAPER → REVIEW → HUMAN_GATE → DONE / KILLED
              ↓ fail        ↓ fail      ↓ fail          ↓ fail       ↓ fail
            KILLED      KILLED      KILLED          KILLED       KILLED (log reason)
```

Each transition writes a file. No step is skipped. No “looks good” without a file.

## Stage details

### 0. Pick
From `batches/batch-1.md`. Falsifiable first. Record `started_at`, model, quota source (e.g. Gemini AI Pro / Jules).

### 1. Lit check (30 min budget)
Use `skill/literature-check.md` + Deep Research.
- Search: erdosproblems.com/<id>, arXiv, Semantic Scholar, Tao's wiki.
- If solved: write `literature.md` with citation, mark KILLED — already solved, move on.
- If typo/ill-posed (cf. Erdős #75): mark KILLED — ill-posed.

### 2. Generate
`skill/generator.md`. One route. Output LaTeX + `[确定]/[需验证]` tags + code if computational.

### 3. Verify (independent)
`skill/verifier.md` in a fresh session. No shared history with Generator.
Verdict must be PASS / FAIL / UNCERTAIN with line numbers.

### 4. Revise (≤3)
`skill/reviser.md`. Each round appends to `verifier-report.md`. After 3 fails → KILLED.

### 5. Oracle — the only hard gate
- **Lean track**: formalise statement from Formal Conjectures repo if available. `lake build` must pass with no `sorry`. Log Lean version + mathlib commit.
- **Compute track**: `search.py` must output an explicit counterexample with independent re-check (second script / second run with different seed). No counterexample in scope → do NOT claim proof; return to Generate with “search failed up to N”.
- Either track fails → KILLED or back to step 2 with new route.

### 6. Paper (PaperOrchestra-style, 5 sub-agents)
Only after Oracle PASS.
1. Outline — `paper/outline.json`
2. Plotting + Lit Review in parallel — figures + `refs.bib` (20+ rounds of citation check vs Semantic Scholar, per AI Scientist)
3. Section Writing — `paper/draft.tex`
4. Content Refinement — 3 iters → `paper/paper.tex` + `paper/paper.pdf`
5. Provenance — `paper/AUDIT.md`: prompts, model versions, Lean log hash, search log hash.

### 7. Adversarial review
Separate Reviewer agent: rival explanations, citation audit, novelty vs literature.
Score 1–10 on correctness / novelty / clarity. <7 → back to step 4.

### 8. Human gate (mandatory)
Human reads `paper/paper.pdf` + `verifier-report.md` + Lean log.
Human decides: submit to arXiv / journal, or keep as draft, or kill.
AI never submits, never signs as sole author, never claims a prize.

## Automation

- `src/ralph_loop.sh`: Ralph-style bash loop for Lean track.
- `src/sweep.py`: batch runner — iterates Batch-1, respects Jules 100/day limit, writes `batches/tracker.md`.
- Cron / Jules schedule: 3 problems/day to start, scale only after first Oracle PASS.

## Ethics / authorship

This repo is a *tool*, not a paper mill.
- Code/skill: MIT, author = repo owner.
- Papers: authorship = human(s) who verified + AI assistance disclosed. Follow arXiv + journal AI policies.
- Do not list a human as author of a proof they have not read and understood.
