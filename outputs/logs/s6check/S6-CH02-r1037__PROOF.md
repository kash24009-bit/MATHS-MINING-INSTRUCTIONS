# S6-CH02-r1037 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 24
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH02-r1037: exit 0; ["CHECK PASS S6-CH02-r1037: 42 CLASSIFY rows · codes used by this unit's origin rows: 10; used once: 5"]
- PASS | mat_gate.py check S6-CH02-r1037 --stage OTHER: exit 0; ['CHECK PASS | S6-CH02-r1037 | CLASSIFY 42 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 24 rows on the sheet, 24 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (24 of 24)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 24 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2024-6511-Q38-i | MA-02-014 | MA-02-014 | yes |
| 2024-6511-Q38B-iii | MA-02-003 | MA-02-003 | yes |
| 2024-6521-Q21B | MA-02-003 | MA-02-003 | yes |
| 2024-6531-Q21 | MA-02-010 | MA-02-010 | yes |
| 2024-6532-Q24 | MA-02-010 | MA-02-010 | yes |
| 2024-6552-Q21 | MA-02-001 | MA-02-001 | yes |
| 2024-65B-Q19 | MA-02-017 | MA-02-017 | yes |
| 2024C-65S2-Q21 | MA-02-002 | MA-02-002 | yes |

## Disagreements and rulings

None.
