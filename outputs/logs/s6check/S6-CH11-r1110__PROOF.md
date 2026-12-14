# S6-CH11-r1110 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 40
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH11-r1110: exit 0; ["CHECK PASS S6-CH11-r1110: 80 CLASSIFY rows · codes used by this unit's origin rows: 22; used once: 12"]
- PASS | mat_gate.py check S6-CH11-r1110 --stage OTHER: exit 0; ['CHECK PASS | S6-CH11-r1110 | CLASSIFY 80 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 40 rows on the sheet, 40 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (40 of 40)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 40 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2024-6511-Q09 | MA-11-015 | MA-11-015 | yes |
| 2024-6513-Q32 | MA-11-034 | MA-11-034 | yes |
| 2024-6521-Q09 | MA-11-016 | MA-11-016 | yes |
| 2024-6522-Q32 | MA-11-031 | MA-11-031 | yes |
| 2024-6541-Q15 | MA-11-023 | MA-11-023 | yes |
| 2024-6541-Q35A | MA-11-011 | MA-11-011 | yes |
| 2024-6541-Q35B | MA-11-032 | MA-11-032 | yes |
| 2024C-65S1-Q16 | MA-11-013 | MA-11-013 | yes |

## Disagreements and rulings

None.
