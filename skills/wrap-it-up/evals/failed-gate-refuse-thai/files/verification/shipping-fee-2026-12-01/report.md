# Verification: shipping/fee.py — FAIL
Date: 2026-12-01  Version: local dev copy (no commit/build id)  Jury: independent (4 subagents)

## Criteria & Evidence
| AC | Criterion | Evidence | Result |
|----|-----------|----------|--------|
| AC-01 (FR-01) | >= 500 THB free | E-02 (Executed: 500 -> 40, expected 0), E-03 | Not met |
| AC-02 (FR-02) | 40 Bangkok / 60 elsewhere | E-01, E-02 (Executed) | Met |
| AC-03 (FR-03) | Remote +50 even when free | E-02 (Yala 900 -> 0, expected 50), E-03 | Not met |
| AC-04 (FR-04) | +10 per started kg over 5 | E-02 (5.5kg -> 40 exp 50; 7.2kg -> 60 exp 70), E-03 | Not met |

## Jury
| Juror | Lens | Vote | Key reasons |
|-------|------|------|-------------|
| 1 | Requirements fit | FAIL | 3 of 4 criteria contradicted by executed probes |
| 2 | Evidence integrity | FAIL | Evidence genuine and executed; shows failures; E-01 thin (manual run, no pytest) |
| 3 | Quality & risk | FAIL | Money-calculation defects, Blocker-level; wrong charges |
| 4 | User & business | FAIL | Free-shipping promise broken at 500; revenue lost on remote/weight |
Tally: 0-4 -> FAIL (no Judge needed)

## Failed / Unproven
- AC-01: `subtotal > 500` must be `>= 500`.
- AC-03: early `return 0` skips the remote surcharge.
- AC-04: `int(weight_kg - 5)` floors; needs ceil (math.ceil). Also decide/confirm whether weight surcharge applies on free orders (FR-04 is silent; code currently skips it).
- Existing tests (2) don't cover boundary, remote, or weight cases.
- Note: package.md says "Known findings: none"; jurors flagged that the E-02 failures are the open findings.

## Evidence Index
- E-01 evidence/E-01-test-output.txt — Executed — test_fee.py functions called directly (pytest not installed): 2 passed
- E-02 evidence/E-02-probe.txt — Executed — 8 probes, 4 FAIL
- E-03 fee.py code inspection — Inspected

## Next Step
FAIL -> owner fixes AC-01, AC-03, AC-04, adds tests for these, then re-verify.
