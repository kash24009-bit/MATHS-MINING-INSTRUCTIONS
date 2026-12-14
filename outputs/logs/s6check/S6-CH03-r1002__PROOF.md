# S6-CH03-r1002 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 101
- blind sample: 11
- blind agreement: 11 of 11 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH03-r1002: exit 0; ["CHECK PASS S6-CH03-r1002: 161 CLASSIFY rows · codes used by this unit's origin rows: 34; used once: 11"]
- PASS | mat_gate.py check S6-CH03-r1002 --stage OTHER: exit 0; ['CHECK PASS | S6-CH03-r1002 | CLASSIFY 161 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 101 rows on the sheet, 101 decided, 0 undecided, 0 not on the sheet, 0 duplicated
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (101 of 101)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 11 of 101 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (11 of 11)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2025-6541-Q02 | MA-03-027 | MA-03-027 | yes |
| 2025-6561-Q01 | MA-03-022 | MA-03-022 | yes |
| 2025-6572-Q22 | MA-03-006 | MA-03-006 | yes |
| 2025-65B-Q03 | MA-03-017 | MA-03-017 | yes |
| 2025-65B-Q05 | MA-03-034 | MA-03-034 | yes |
| 2026-6531-Q02 | MA-03-035 | MA-03-035 | yes |
| 2026-6541-Q19 | MA-03-033 | MA-03-033 | yes |
| 2026-6551-Q04 | MA-03-023 | MA-03-023 | yes |
| 2026-6553-Q01 | MA-03-028 | MA-03-028 | yes |
| 2026-6553-Q02 | MA-03-014 | MA-03-014 | yes |
| 2026C-6571-Q09 | MA-03-021 | MA-03-021 | yes |

## Disagreements and rulings

None.
