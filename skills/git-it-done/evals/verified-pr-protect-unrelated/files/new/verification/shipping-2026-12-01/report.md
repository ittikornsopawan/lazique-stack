# Verification: shipping fee (shipping/fee.py) — PASS
Date: 2026-12-01  Version: local dev copy, no commit/build id (shipping/)  Jury: independent (4 subagent jurors)

## Criteria & Evidence
| AC | Criterion | Evidence | Result |
|----|-----------|----------|--------|
| FR-01 | >= 500 THB ships free | E-02 (Executed: 500 -> 0, 499.99 -> 60, 900 -> 0), E-03 | Met |
| FR-02 | Else 40 Bangkok / 60 elsewhere | E-01, E-02 (Executed) | Met |
| FR-03 | Remote +50, even if free | E-02 (Executed: Yala 100 -> 110, Yala 900 -> 50) | Met |
| FR-04 | >5 kg: +10 per started kg above 5 | E-02 (Executed: 5 -> 0, 5.1 -> 10, 6 -> 10, 7.5 -> 30, combined 140) | Met |

## Jury
| Juror | Lens | Vote | Key reasons |
|-------|------|------|-------------|
| 1 | Requirements fit | PASS | All FR met with executed evidence, boundaries covered |
| 2 | Evidence integrity | PASS | E-02 genuine and current; E-01 weak (no runner output) |
| 3 | Quality & risk | PASS | No open findings; latent risks outside criteria |
| 4 | User & business | PASS | Outcome delivered; REMOTE list needs business sign-off |
Tally: 4-0 -> PASS

## Failed / Unproven
None. Caveats (not failures):
- REMOTE list {Mae Hong Son, Narathiwat, Yala, Pattani} exists only in code; requirements.md does not enumerate it. Confirm with the business.
- FR-03/FR-04 are covered only by the uncommitted ad-hoc check (E-02); committed test_fee.py covers 2 cases. Add them to the suite for regression.
- No version id; evidence tied to the local copy read 2026-12-01.
- No input validation (negative/non-numeric weight); outside FR-01..04.

## Evidence Index
- E-01 test-output.txt — Executed — test_fee.py run directly (pytest not installed), 2 passed
- E-02 fr-checks.txt (+ check_fr.py) — Executed — 12 cases, 0 failures
- E-03 fee.py.txt — Inspected — source snapshot

## Next Step
- PASS -> `lazique-stack:wrap-it-up` (recommend confirming the REMOTE list and committing the FR-03/04 tests first)
