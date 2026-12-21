# S6-CH04-r1157 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 40
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH04-r1157: exit 0; ["CHECK PASS S6-CH04-r1157: 72 CLASSIFY rows · codes used by this unit's origin rows: 23; used once: 14"]
- PASS | mat_gate.py check S6-CH04-r1157 --stage OTHER: exit 0; ['CHECK PASS | S6-CH04-r1157 | CLASSIFY 72 | no check-paper at this stage | validate 16/16 checks pass']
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
| 2023-6511-Q02 | MA-04-024 | MA-04-024 | yes |
| 2023-6513-Q11 | MA-04-013 | MA-04-013 | yes |
| 2023-6521-Q03 | MA-04-013 | MA-04-013 | yes |
| 2023-6531-Q02 | MA-04-023 | MA-04-023 | yes |
| 2023-6543-Q02 | MA-04-018 | MA-04-018 | yes |
| 2023-6551-Q05 | MA-04-013 | MA-04-013 | yes |
| 2023-6551-Q37-I | MA-04-029 | MA-04-029 | yes |
| 2023C-65BC-Q36-ii | MA-04-029 | MA-04-029 | yes |

## Disagreements and rulings

None.
