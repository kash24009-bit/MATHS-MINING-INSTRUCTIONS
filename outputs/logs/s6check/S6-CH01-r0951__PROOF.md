# S6-CH01-r0951 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 78
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH01-r0951: exit 0; ["CHECK PASS S6-CH01-r0951: 180 CLASSIFY rows · codes used by this unit's origin rows: 19; used once: 3"]
- PASS | mat_gate.py check S6-CH01-r0951 --stage OTHER: exit 0; ['CHECK PASS | S6-CH01-r0951 | CLASSIFY 180 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 78 rows on the sheet, 78 decided, 0 undecided, 0 not on the sheet, 0 duplicated
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (78 of 78)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 78 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2025-6511-Q37-i | MA-01-007 | MA-01-007 | yes |
| 2025-6541-Q03 | MA-01-021 | MA-01-021 | yes |
| 2025-6551-Q37-ii | MA-01-017 | MA-01-017 | yes |
| 2025-65B-Q38A-iii | MA-01-004 | MA-01-004 | yes |
| 2025C-65BS-Q01 | MA-01-010 | MA-01-010 | yes |
| 2025C-65S1-Q19 | MA-01-019 | MA-01-019 | yes |
| 2026-6551-Q36-ii | MA-01-018 | MA-01-018 | yes |
| 2026-65B-Q36A-iii | MA-01-002 | MA-01-002 | yes |

## Disagreements and rulings

None.
