# S6-CH12-r1236 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 31
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH12-r1236: exit 0; ["CHECK PASS S6-CH12-r1236: 52 CLASSIFY rows · codes used by this unit's origin rows: 7; used once: 1"]
- PASS | mat_gate.py check S6-CH12-r1236 --stage OTHER: exit 0; ['CHECK PASS | S6-CH12-r1236 | CLASSIFY 52 | no check-paper at this stage | validate 16/16 checks pass']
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
| 2023-6512-Q27 | MA-12-002 | MA-12-002 | yes |
| 2023-6521-Q17 | MA-12-019 | MA-12-019 | yes |
| 2023-6522-Q29 | MA-12-002 | MA-12-002 | yes |
| 2023-6523-Q26 | MA-12-002 | MA-12-002 | yes |
| 2023-6541-Q15 | MA-12-016 | MA-12-016 | yes |
| 2023-6551-Q34 | MA-12-002 | MA-12-002 | yes |
| 2023-65B-Q16 | MA-12-016 | MA-12-016 | yes |
| 2023C-65C2-Q31 | MA-12-002 | MA-12-002 | yes |

## Disagreements and rulings

None.
