# S6-CH13-r1239 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 65
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH13-r1239: exit 0; ["CHECK PASS S6-CH13-r1239: 136 CLASSIFY rows · codes used by this unit's origin rows: 29; used once: 14"]
- PASS | mat_gate.py check S6-CH13-r1239 --stage OTHER: exit 0; ['CHECK PASS | S6-CH13-r1239 | CLASSIFY 136 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 65 rows on the sheet, 65 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (65 of 65)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 65 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2023-6511-Q36-ii | MA-13-047 | MA-13-047 | yes |
| 2023-6521-Q12 | MA-13-008 | MA-13-008 | yes |
| 2023-6522-Q08 | MA-13-023 | MA-13-023 | yes |
| 2023-6541-Q37-ii | MA-13-004 | MA-13-004 | yes |
| 2023-6542-Q27 | MA-13-006 | MA-13-006 | yes |
| 2023-6551-Q35B | MA-13-006 | MA-13-006 | yes |
| 2023C-65BC-Q38-ii | MA-13-005 | MA-13-005 | yes |
| 2023C-65C1-Q05 | MA-13-008 | MA-13-008 | yes |

## Disagreements and rulings

None.
