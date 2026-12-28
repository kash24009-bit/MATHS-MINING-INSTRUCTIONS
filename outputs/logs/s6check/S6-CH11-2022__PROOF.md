# S6-CH11-2022 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 39
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH11-2022: exit 0; ["CHECK PASS S6-CH11-2022: 77 CLASSIFY rows · codes used by this unit's origin rows: 20; used once: 10"]
- PASS | mat_gate.py check S6-CH11-2022 --stage OTHER: exit 0; ['CHECK PASS | S6-CH11-2022 | CLASSIFY 77 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 39 rows on the sheet, 39 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (39 of 39)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 39 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| T2-2022-6511-Q06 | MA-11-050 | MA-11-050 | yes |
| T2-2022-6513-Q08 | MA-11-052 | MA-11-052 | yes |
| T2-2022-6521-Q06 | MA-11-044 | MA-11-044 | yes |
| T2-2022-6523-Q13 | MA-11-051 | MA-11-051 | yes |
| T2-2022-6541-Q10B | MA-11-005 | MA-11-005 | yes |
| T2-2022-6541-Q11 | MA-11-048 | MA-11-048 | yes |
| T2-2022-6551-Q05 | MA-11-039 | MA-11-039 | yes |
| T2-2022C-6561-Q10A | MA-11-011 | MA-11-011 | yes |

## Disagreements and rulings

None.
