# S6-CH05-r1047 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 76
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH05-r1047: exit 0; ["CHECK PASS S6-CH05-r1047: 125 CLASSIFY rows · codes used by this unit's origin rows: 28; used once: 10"]
- PASS | mat_gate.py check S6-CH05-r1047 --stage OTHER: exit 0; ['CHECK PASS | S6-CH05-r1047 | CLASSIFY 125 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 76 rows on the sheet, 76 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (76 of 76)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 76 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2024-6511-Q13 | MA-05-027 | MA-05-027 | yes |
| 2024-6513-Q22B | MA-05-007 | MA-05-007 | yes |
| 2024-6522-Q25A | MA-05-004 | MA-05-004 | yes |
| 2024-6533-Q02 | MA-05-038 | MA-05-038 | yes |
| 2024-6541-Q07 | MA-05-019 | MA-05-019 | yes |
| 2024-6541-Q22B | MA-05-037 | MA-05-037 | yes |
| 2024C-65S1-Q06 | MA-05-027 | MA-05-027 | yes |
| 2024C-65S2-Q07 | MA-05-046 | MA-05-046 | yes |

## Disagreements and rulings

None.
