# S6-CH02-r1152 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 21
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH02-r1152: exit 0; ["CHECK PASS S6-CH02-r1152: 52 CLASSIFY rows · codes used by this unit's origin rows: 9; used once: 3"]
- PASS | mat_gate.py check S6-CH02-r1152 --stage OTHER: exit 0; ['CHECK PASS | S6-CH02-r1152 | CLASSIFY 52 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 21 rows on the sheet, 21 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (21 of 21)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 21 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2023-6521-Q21A | MA-02-002 | MA-02-002 | yes |
| 2023-6521-Q21B-d2 | MA-02-003 | MA-02-003 | yes |
| 2023-6531-Q24B-d1 | MA-02-004 | MA-02-004 | yes |
| 2023-6531-Q24B-d2 | MA-02-003 | MA-02-003 | yes |
| 2023-6541-Q19 | MA-02-015 | MA-02-015 | yes |
| 2023-6552-Q21 | MA-02-004 | MA-02-004 | yes |
| 2023C-65C1-Q19 | MA-02-017 | MA-02-017 | yes |
| 2023C-65C1-Q22A | MA-02-009 | MA-02-009 | yes |

## Disagreements and rulings

None.
