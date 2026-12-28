# S6-CH13-2022 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 38
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH13-2022: exit 0; ["CHECK PASS S6-CH13-2022: 83 CLASSIFY rows · codes used by this unit's origin rows: 13; used once: 4"]
- PASS | mat_gate.py check S6-CH13-2022 --stage OTHER: exit 0; ['CHECK PASS | S6-CH13-2022 | CLASSIFY 83 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 38 rows on the sheet, 38 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (38 of 38)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 38 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| T2-2022-6511-Q04 | MA-13-011 | MA-13-011 | yes |
| T2-2022-6511-Q12 | MA-13-005 | MA-13-005 | yes |
| T2-2022-6521-Q14-a | MA-13-031 | MA-13-031 | yes |
| T2-2022-6531-Q06B | MA-13-018 | MA-13-018 | yes |
| T2-2022-6541-Q14-b | MA-13-018 | MA-13-018 | yes |
| T2-2022-6542-Q06 | MA-13-004 | MA-13-004 | yes |
| T2-2022-6543-Q03 | MA-13-001 | MA-13-001 | yes |
| T2-2022C-6561-Q04 | MA-13-004 | MA-13-004 | yes |

## Disagreements and rulings

None.
