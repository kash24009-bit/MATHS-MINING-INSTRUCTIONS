# S6-CH10-2022 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 31
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH10-2022: exit 0; ["CHECK PASS S6-CH10-2022: 55 CLASSIFY rows · codes used by this unit's origin rows: 22; used once: 15"]
- PASS | mat_gate.py check S6-CH10-2022 --stage OTHER: exit 0; ['CHECK PASS | S6-CH10-2022 | CLASSIFY 55 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 31 rows on the sheet, 31 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (31 of 31)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 31 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| T2-2022-6513-Q06 | MA-10-039 | MA-10-039 | yes |
| T2-2022-6521-Q07 | MA-10-089 | MA-10-089 | yes |
| T2-2022-6531-Q03 | MA-10-067 | MA-10-067 | yes |
| T2-2022-6531-Q09A-d1 | MA-10-029 | MA-10-029 | yes |
| T2-2022-6541-Q04B | MA-10-013 | MA-10-013 | yes |
| T2-2022-6551-Q08A | MA-10-087 | MA-10-087 | yes |
| T2-2022-6552-Q09A | MA-10-005 | MA-10-005 | yes |
| T2-2022C-65B6-Q09-i | MA-10-005 | MA-10-005 | yes |

## Disagreements and rulings

None.
