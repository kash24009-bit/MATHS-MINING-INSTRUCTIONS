# S6-CH05-r1013 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 119
- blind sample: 12
- blind agreement: 12 of 12 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH05-r1013: exit 0; ["CHECK PASS S6-CH05-r1013: 236 CLASSIFY rows · codes used by this unit's origin rows: 37; used once: 11"]
- PASS | mat_gate.py check S6-CH05-r1013 --stage OTHER: exit 0; ['CHECK PASS | S6-CH05-r1013 | CLASSIFY 236 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 119 rows on the sheet, 119 decided, 0 undecided, 0 not on the sheet, 0 duplicated
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (119 of 119)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 12 of 119 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (12 of 12)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2025-6521-Q29B | MA-05-032 | MA-05-032 | yes |
| 2025-6551-Q05 | MA-05-019 | MA-05-019 | yes |
| 2025-6571-Q08 | MA-05-020 | MA-05-020 | yes |
| 2025-6571-Q19 | MA-05-017 | MA-05-017 | yes |
| 2025-6571-Q23B | MA-05-007 | MA-05-007 | yes |
| 2025C-65S3-Q08 | MA-05-039 | MA-05-039 | yes |
| 2026-6521-Q22 | MA-05-010 | MA-05-010 | yes |
| 2026-6531-Q30 | MA-05-037 | MA-05-037 | yes |
| 2026-6531-Q36-ii | MA-05-005 | MA-05-005 | yes |
| 2026-6541-Q07 | MA-05-019 | MA-05-019 | yes |
| 2026C-6572-Q27 | MA-05-005 | MA-05-005 | yes |
| 2026C-6573-Q27 | MA-05-005 | MA-05-005 | yes |

## Disagreements and rulings

None.
