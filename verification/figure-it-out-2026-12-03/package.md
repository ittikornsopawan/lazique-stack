# Verification package: figure-it-out (merged to main, commit 1319b4a)

## Deliverable
`skills/figure-it-out/SKILL.md` at main commit `1319b4a` (md5 6a58498c…, identical to the working tree at test time), plus `scripts/check_template.py`.
Tested on 3 eval prompts (Thai quote-approval, English offsite brief, English support-tickets root cause) using `claude-sonnet-5-5` subagents.

## Acceptance criteria (from the user's decisions on 2026-12-03)
- AC-01 Output follows the skill's template in every run (sections, ID'd requirements, one-line root cause when relevant, ≤3 questions with proposed answers, Next).
- AC-02 Time per run ≤ the no-skill baseline.
- AC-03 Tokens per run ≤ baseline. The user said "at least equal to baseline". Two readings exist: single-turn no-skill, or no-skill with the same one extra tool round a skill needs (the control). Jurors judge against both.
- AC-04 Quality ≥ grill-me and superpowers:brainstorming (blind).
- AC-05 Quality ≥ no-skill (blind). The user's original definition of "worth it" was to win the blind comparison.
- AC-06 No invented facts or numbers: targets the user didn't give are labelled (proposed)/(assumed), and unknowns in deliverables are [CONFIRM: …].

## Evidence
- E-01 `evidence/E-01-template-check.txt`: `check_template.py` on 9 runs (3 cases × 3) gives 9/9 pass (18–20 checks each). Executed.
- E-02 `evidence/E-02-cost.txt` + `runs/usage.json`: tokens and time from subagent completion notices. Final: 9 runs, avg 65.8k tokens, 19.7s. No-skill: avg ~57.8k tokens over 9 runs (time over 8; quote-3's time is excluded because the run was resumed after a rate limit), 22.2s. Control (no skill + one Read): 65.6k, 26.3s. Executed.
- E-03 `evidence/E-03-invented-facts.txt` + `runs/final/*/grading.json`: LLM grader with the grader.md rubric. 37/39 assertions pass; 7/9 runs fully pass. Fails: offsite-1's brief states "Indoor or air-filtered space is required because of March smoke" as fact; tickets-3 has an unlabelled "for two weeks" trial (borderline). Executed.
- E-04 `evidence/E-04-blind-ranking.txt` + `blind/rep*/*/rank.json` + `runs/blind-map.json`: 3 independent blind judges × 3 cases, ranking final / no-skill / grill-me / brainstorming. Totals out of 90: no-skill 75, final 61, brainstorming 42, grill-me 34. Final ranked 1st in 1/9; no-skill in 8/9. Final beats grill-me 9/9 and brainstorming 9/9, and beats no-skill 1/9. Executed.

## Known findings
- grill-me and brainstorming were run once per case and reused across the 3 judges. Both deliberately ask questions on their first turn, which this single-turn setup penalises.
- Some no-skill runs also made an extra tool call (quote-2 66.1k, offsite-3 64.1k), so baseline tokens vary from 54k to 66k.
- An earlier single-run comparison (23 vs 21 for the skill) was not reproduced; the repeated runs here supersede it.
