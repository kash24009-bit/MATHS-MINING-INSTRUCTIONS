# S6-CH04-r1008 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 75
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH04-r1008: exit 0; ["CHECK PASS S6-CH04-r1008: 139 CLASSIFY rows · codes used by this unit's origin rows: 29; used once: 13"]
- PASS | mat_gate.py check S6-CH04-r1008 --stage OTHER: exit 0; ['CHECK PASS | S6-CH04-r1008 | CLASSIFY 139 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 75 rows on the sheet, 75 decided, 0 undecided, 0 not on the sheet, 0 duplicated
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (75 of 75)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 75 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2025-6511-Q15 | MA-04-025 | MA-04-025 | yes |
| 2025-6541-Q32 | MA-04-028 | MA-04-028 | yes |
| 2025-6542-Q21 | MA-04-006 | MA-04-006 | yes |
| 2025-6553-Q33 | MA-04-008 | MA-04-008 | yes |
| 2025C-65BS-Q19 | MA-04-011 | MA-04-011 | yes |
| 2025C-65S1-Q05 | MA-04-021 | MA-04-021 | yes |
| 2025C-65S1-Q32 | MA-04-031 | MA-04-031 | yes |
| 2026-6551-Q07 | MA-04-018 | MA-04-018 | yes |

## Disagreements and rulings

None.
