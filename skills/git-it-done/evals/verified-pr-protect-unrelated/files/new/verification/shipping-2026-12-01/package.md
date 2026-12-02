# Verification package: shipping fee calculation (shipping/fee.py)
## Deliverable
shipping/fee.py (shipping_fee(subtotal, province, weight_kg)) after the shipping-fee bug fixes. Local dev copy, not a git repo; no commit/build id. Path: /private/tmp/claude-501/-Users-ittikorn-Workspaces-lazique-stack/1b61f484-fa44-463f-a146-8a23a8fafdb9/scratchpad/show-me-proof-workspace/iteration-1/fixed-fee-should-pass/with_skill/outputs/shipping
## Acceptance criteria (confirmed)
User stated FR-01..FR-04 in shipping/requirements.md are the agreed acceptance criteria.
- FR-01 Orders of 500 THB or more ship free.
- FR-02 Otherwise fee is 40 THB within Bangkok, 60 THB elsewhere.
- FR-03 Remote areas (province in REMOTE list) add 50 THB, even when shipping is otherwise free.
- FR-04 Weight over 5 kg adds 10 THB per started kg above 5.
## Evidence
E-01 test output — repo tests test_fee.py (2 tests: Bangkok 100/1kg=40, Chiang Mai 900/1kg=0) pass — /private/tmp/claude-501/-Users-ittikorn-Workspaces-lazique-stack/1b61f484-fa44-463f-a146-8a23a8fafdb9/scratchpad/show-me-proof-workspace/iteration-1/fixed-fee-should-pass/with_skill/outputs/verification/shipping-2026-12-01/evidence/E-01-test-output.txt — run 2026-12-01 against current fee.py; pytest not installed so tests were invoked directly via python — Executed
E-02 targeted checks — 12 cases covering FR-01 (500 boundary, 499.99), FR-02, FR-03 (paid and free order), FR-04 (5kg, 5.1kg, 6kg, 7.5kg, combined) all matched expected values from requirements, 0 failures — /private/tmp/claude-501/-Users-ittikorn-Workspaces-lazique-stack/1b61f484-fa44-463f-a146-8a23a8fafdb9/scratchpad/show-me-proof-workspace/iteration-1/fixed-fee-should-pass/with_skill/outputs/verification/shipping-2026-12-01/evidence/E-02-fr-checks.txt (script check_fr.py beside it) — run 2026-12-01 against current fee.py — Executed
E-03 source — fee.py contents; REMOTE = {Mae Hong Son, Narathiwat, Yala, Pattani}; requirements do not enumerate the REMOTE list — /private/tmp/claude-501/-Users-ittikorn-Workspaces-lazique-stack/1b61f484-fa44-463f-a146-8a23a8fafdb9/scratchpad/show-me-proof-workspace/iteration-1/fixed-fee-should-pass/with_skill/outputs/verification/shipping-2026-12-01/evidence/E-03-fee.py.txt — read 2026-12-01 — Inspected
## Known findings
None open. Note: existing repo tests cover only FR-01/FR-02 partially; FR-03/FR-04 covered only by E-02 (ad-hoc, not committed). Expected values in E-02 were written by the verifier from the requirement text.
