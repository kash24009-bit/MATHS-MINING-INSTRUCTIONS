# S6-CH01-r1148 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 29
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH01-r1148: exit 0; ["CHECK PASS S6-CH01-r1148: 58 CLASSIFY rows · codes used by this unit's origin rows: 14; used once: 8"]
- PASS | mat_gate.py check S6-CH01-r1148 --stage OTHER: exit 0; ['CHECK PASS | S6-CH01-r1148 | CLASSIFY 58 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 29 rows on the sheet, 29 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (29 of 29)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 29 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2023-6521-Q35-d1 | MA-01-004 | MA-01-004 | yes |
| 2023-6531-Q32 | MA-01-004 | MA-01-004 | yes |
| 2023-6541-Q34A | MA-01-001 | MA-01-001 | yes |
| 2023-6541-Q34B-d1 | MA-01-016 | MA-01-016 | yes |
| 2023-6551-Q36B-III | MA-01-017 | MA-01-017 | yes |
| 2023-65B-Q32B-d1 | MA-01-016 | MA-01-016 | yes |
| 2023C-65BC-Q21A | MA-01-014 | MA-01-014 | yes |
| 2023C-65C1-Q35A | MA-01-002 | MA-01-002 | yes |

## Disagreements and rulings

None.
