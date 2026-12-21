# S6-CH10-r1224 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 52
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH10-r1224: exit 0; ["CHECK PASS S6-CH10-r1224: 88 CLASSIFY rows · codes used by this unit's origin rows: 33; used once: 24"]
- PASS | mat_gate.py check S6-CH10-r1224 --stage OTHER: exit 0; ['CHECK PASS | S6-CH10-r1224 | CLASSIFY 88 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 52 rows on the sheet, 52 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (52 of 52)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 52 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2023-6512-Q25 | MA-10-033 | MA-10-033 | yes |
| 2023-6521-Q10 | MA-10-041 | MA-10-041 | yes |
| 2023-6531-Q10 | MA-10-075 | MA-10-075 | yes |
| 2023-6531-Q11 | MA-10-041 | MA-10-041 | yes |
| 2023-6531-Q12 | MA-10-028 | MA-10-028 | yes |
| 2023-6551-Q24B | MA-10-004 | MA-10-004 | yes |
| 2023C-65BC-Q17 | MA-10-018 | MA-10-018 | yes |
| 2023C-65C1-Q04 | MA-10-041 | MA-10-041 | yes |

## Disagreements and rulings

None.
