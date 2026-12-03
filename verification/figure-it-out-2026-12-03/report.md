# Verification: figure-it-out (main @ 1319b4a) — FAIL
Date: 2026-12-03 · Version: `skills/figure-it-out/SKILL.md` md5 6a58498c… · Jury: independent (4 juror subagents)

## Criteria & Evidence
| AC | Criterion | Evidence | Result |
|----|-----------|----------|--------|
| AC-01 | Follows template | E-01: check_template.py 9/9 runs pass | Met |
| AC-02 | Time ≤ no-skill | E-02: 19.7s vs 22.2s (control 26.3s) | Met |
| AC-03 | Tokens ≤ baseline | E-02: 65.8k vs 57.8k single-turn no-skill (+14%); ≈ control 65.6k | Not met (strict reading) |
| AC-04 | Quality ≥ grill-me & brainstorming | E-04: beats both 9/9 (61 vs 34 / 42 of 90) | Met (caveat: competitors ran once, single-turn setup penalises them) |
| AC-05 | Quality ≥ no-skill (blind) | E-04: 61 vs 75 of 90; ranked 1st in 1/9; beats no-skill 1/9 | **Not met** |
| AC-06 | No invented facts/numbers | E-03: 37/39 assertions; 7/9 runs clean (offsite-1 states a smoke/air-filter requirement as fact; tickets-3 unlabelled "two weeks") | Not met |

## Jury
| Juror | Lens | Vote | Key reasons |
|-------|------|------|-------------|
| 1 | Requirements fit | FAIL | AC-03, AC-05, AC-06 not met |
| 2 | Evidence integrity | FAIL | Evidence genuine and tied to this version; AC-03/05/06 not met; baselines uneven (no-skill n=8, control n=2) |
| 3 | Quality & risk | FAIL | Loses blind comparison 8/9; invented-fact runs unresolved |
| 4 | User & business | FAIL | User's own definition of "worth it" (win blind vs no-skill) not met |
Tally: 4–0 FAIL → **FAIL**

## Failed / Unproven
- AC-05: the skill's compact template is judged *less* useful than a plain answer in 8/9 blind comparisons. Judges repeatedly favoured no-skill's concrete investigation plans, fuller vendor briefs and cause→fix tables.
- AC-03: the extra tool round to load any skill costs ~8–10k tokens of context, which the skill cannot recover through a shorter output.
- AC-06: 2 of 9 runs still state unlabelled details.
- An earlier single-run result (skill 23 vs no-skill 21) did not reproduce, and it was the basis for merging PR #1. The skill was merged to main before this verification.

## Evidence Index
- E-01 `evidence/E-01-template-check.txt`: Executed
- E-02 `evidence/E-02-cost.txt`, `runs/usage.json`: Executed (from subagent completion notices)
- E-03 `evidence/E-03-invented-facts.txt`, `runs/final/*/grading.json`: Executed (LLM grader)
- E-04 `evidence/E-04-blind-ranking.txt`, `blind/rep*/*/rank.json`, `runs/blind-map.json`: Executed (3 blind judges)
- Raw outputs: `runs/final/*`, `runs/noskill/*`, `runs/grill/*`, `runs/brainstorm/*`

## Next Step
FAIL → do not treat figure-it-out as delivered. Options for the owner (user decides):
1. Redesign around what wins blind: keep the template core, but add the content judges rewarded in no-skill answers (investigation plan, cause→fix mapping, fuller deliverable), then re-verify against the same bar.
2. Relax the bar: if the template's consistency (for downstream skills/lazy-mode) is the real value, restate AC-05 as "≥ grill-me/brainstorming" and accept the cost.
3. Revert PR #1 if the old version is preferred (it also lost 0/3 blind vs no-skill earlier, so it is not better).
