# S6-CH04-r1043 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 36
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH04-r1043: exit 0; ["CHECK PASS S6-CH04-r1043: 70 CLASSIFY rows · codes used by this unit's origin rows: 22; used once: 13"]
- PASS | mat_gate.py check S6-CH04-r1043 --stage OTHER: exit 0; ['CHECK PASS | S6-CH04-r1043 | CLASSIFY 70 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 36 rows on the sheet, 36 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (36 of 36)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 36 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2024-6522-Q33A | MA-04-039 | MA-04-039 | yes |
| 2024-6531-Q18 | MA-04-037 | MA-04-037 | yes |
| 2024-6541-Q02 | MA-04-026 | MA-04-026 | yes |
| 2024-6541-Q34 | MA-04-030 | MA-04-030 | yes |
| 2024-6542-Q04 | MA-04-035 | MA-04-035 | yes |
| 2024-6542-Q34 | MA-04-032 | MA-04-032 | yes |
| 2024-6543-Q34 | MA-04-031 | MA-04-031 | yes |
| 2024-6551-Q04 | MA-04-038 | MA-04-038 | yes |

## Disagreements and rulings

None.
