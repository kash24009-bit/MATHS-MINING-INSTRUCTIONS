# S6-CH03-r1154 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 37
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH03-r1154: exit 0; ["CHECK PASS S6-CH03-r1154: 67 CLASSIFY rows · codes used by this unit's origin rows: 24; used once: 13"]
- PASS | mat_gate.py check S6-CH03-r1154 --stage OTHER: exit 0; ['CHECK PASS | S6-CH03-r1154 | CLASSIFY 67 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 37 rows on the sheet, 37 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (37 of 37)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 37 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2023-6522-Q15 | MA-03-022 | MA-03-022 | yes |
| 2023-6531-Q04 | MA-03-031 | MA-03-031 | yes |
| 2023-6541-Q04 | MA-03-021 | MA-03-021 | yes |
| 2023-6542-Q01 | MA-03-008 | MA-03-008 | yes |
| 2023-6543-Q01 | MA-03-022 | MA-03-022 | yes |
| 2023-6551-Q03 | MA-03-035 | MA-03-035 | yes |
| 2023C-65BC-Q05 | MA-03-022 | MA-03-022 | yes |
| 2023C-65C3-Q14 | MA-03-017 | MA-03-017 | yes |

## Disagreements and rulings

None.
