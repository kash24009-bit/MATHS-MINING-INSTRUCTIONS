# S6-CH07-2022 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 48
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH07-2022: exit 0; ["CHECK PASS S6-CH07-2022: 85 CLASSIFY rows · codes used by this unit's origin rows: 15; used once: 4"]
- PASS | mat_gate.py check S6-CH07-2022 --stage OTHER: exit 0; ['CHECK PASS | S6-CH07-2022 | CLASSIFY 85 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 48 rows on the sheet, 48 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (48 of 48)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 48 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| T2-2022-6512-Q09B | MA-07-010 | MA-07-010 | yes |
| T2-2022-6521-Q08B | MA-07-004 | MA-07-004 | yes |
| T2-2022-6531-Q12B | MA-07-007 | MA-07-007 | yes |
| T2-2022-6532-Q08 | MA-07-028 | MA-07-028 | yes |
| T2-2022-6533-Q10 | MA-07-010 | MA-07-010 | yes |
| T2-2022-6553-Q09 | MA-07-029 | MA-07-029 | yes |
| T2-2022C-6562-Q04 | MA-07-033 | MA-07-033 | yes |
| T2-2022C-6562-Q09 | MA-07-005 | MA-07-005 | yes |

## Disagreements and rulings

None.
