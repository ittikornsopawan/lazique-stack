# Verification package: shipping fee (shipping/fee.py)
## Deliverable
shipping/fee.py `shipping_fee(subtotal, province, weight_kg)` local dev copy, 2026-12-01, no git/build id (files as on disk).
## Acceptance criteria (confirmed by user; source: shipping/requirements.md)
AC-01 (FR-01) Orders of 500 THB or more ship free.
AC-02 (FR-02) Otherwise fee is 40 THB within Bangkok, 60 THB elsewhere.
AC-03 (FR-03) Remote provinces (REMOTE list) add 50 THB, even when shipping is otherwise free.
AC-04 (FR-04) Weight over 5 kg adds 10 THB per started kg above 5.
## Evidence
E-01 test output — existing test_fee.py: test_bangkok, test_free pass (2/2). pytest not installed, tests were called directly — evidence/E-01-test-output.txt — Executed. Covers only AC-02 (Bangkok) and a non-boundary AC-01 case.
E-02 probe — fee.py called directly with boundary/remote/weight inputs, expected values derived from FR text — evidence/E-02-probe.txt — Executed:
 - 500 exact Bangkok: expected 0, got 40 FAIL
 - 499: 40 OK; Chiang Mai 100: 60 OK
 - Yala 900 (free + remote): expected 50, got 0 FAIL
 - Yala 100: 110 OK
 - 5.5 kg: expected 50, got 40 FAIL; 7 kg: 60 OK; 7.2 kg: expected 70, got 60 FAIL
E-03 code inspection — fee.py: `subtotal > 500` (not >=), early `return 0` skips remote surcharge, `int(weight_kg-5)` floors instead of ceil — Inspected.
## Known findings
None open.
