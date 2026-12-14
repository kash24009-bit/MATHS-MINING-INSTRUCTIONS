# S6-GFIX-09 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 7
- blind sample: 7
- blind agreement: 7 of 7 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-GFIX-09: exit 0; ["CHECK PASS S6-GFIX-09: 0 CLASSIFY rows · codes used by this unit's origin rows: 0; used once: 0"]
- PASS | mat_gate.py check S6-GFIX-09 --stage OTHER: exit 0; ['CHECK PASS | S6-GFIX-09 | CLASSIFY 0, ERRATA 23 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 7 rows on the sheet, 7 decided, 0 undecided, 0 not on the sheet, 0 duplicated
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (7 of 7)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 7 of 7 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (7 of 7)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2025-6573-Q34 | MA-09-011 | MA-09-011 | yes |
| 2025-65B-Q28A | MA-09-006 | MA-09-006 | yes |
| 2025C-65S1-Q29A | MA-09-005 | MA-09-005 | yes |
| 2026-6513-Q30B | MA-09-006 | MA-09-006 | yes |
| 2026-6521-Q29B | MA-09-005 | MA-09-005 | yes |
| 2026-6531-Q29B | MA-09-006 | MA-09-006 | yes |
| 2026C-65B7-Q30B | MA-09-006 | MA-09-006 | yes |

## Disagreements and rulings

None.
