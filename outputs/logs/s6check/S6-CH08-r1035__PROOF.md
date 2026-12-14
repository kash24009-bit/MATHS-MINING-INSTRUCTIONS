# S6-CH08-r1035 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 49
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH08-r1035: exit 0; ["CHECK PASS S6-CH08-r1035: 105 CLASSIFY rows · codes used by this unit's origin rows: 14; used once: 4"]
- PASS | mat_gate.py check S6-CH08-r1035 --stage OTHER: exit 0; ['CHECK PASS | S6-CH08-r1035 | CLASSIFY 105 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 49 rows on the sheet, 49 decided, 0 undecided, 0 not on the sheet, 0 duplicated
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (49 of 49)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 49 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2025-6551-Q13 | MA-08-006 | MA-08-006 | yes |
| 2025-6561-Q17 | MA-08-011 | MA-08-011 | yes |
| 2025C-65BS-Q12 | MA-08-012 | MA-08-012 | yes |
| 2025C-65BS-Q34 | MA-08-002 | MA-08-002 | yes |
| 2025C-65S1-Q08 | MA-08-011 | MA-08-011 | yes |
| 2026-6521-Q37B-iii | MA-08-010 | MA-08-010 | yes |
| 2026-6543-Q33 | MA-08-005 | MA-08-005 | yes |
| 2026-6551-Q12 | MA-08-006 | MA-08-006 | yes |

## Disagreements and rulings

None.
