# S6-CH02-r0958 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 67
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH02-r0958: exit 0; ["CHECK PASS S6-CH02-r0958: 102 CLASSIFY rows · codes used by this unit's origin rows: 15; used once: 5"]
- PASS | mat_gate.py check S6-CH02-r0958 --stage OTHER: exit 0; ['CHECK PASS | S6-CH02-r0958 | CLASSIFY 102 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 67 rows on the sheet, 67 decided, 0 undecided, 0 not on the sheet, 0 duplicated
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (67 of 67)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 67 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2025-6542-Q01 | MA-02-005 | MA-02-005 | yes |
| 2025-6551-Q07 | MA-02-006 | MA-02-006 | yes |
| 2026-6511-Q25A | MA-02-009 | MA-02-009 | yes |
| 2026-6512-Q12 | MA-02-005 | MA-02-005 | yes |
| 2026-6512-Q25B | MA-02-001 | MA-02-001 | yes |
| 2026-6522-Q32-d1 | MA-02-013 | MA-02-013 | yes |
| 2026-6543-Q01 | MA-02-007 | MA-02-007 | yes |
| 2026-6551-Q03 | MA-02-005 | MA-02-005 | yes |

## Disagreements and rulings

None.
