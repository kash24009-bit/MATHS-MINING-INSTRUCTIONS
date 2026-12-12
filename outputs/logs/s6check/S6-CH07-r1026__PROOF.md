# S6-CH07-r1026 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 134
- blind sample: 14
- blind agreement: 14 of 14 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH07-r1026: exit 0; ["CHECK PASS S6-CH07-r1026: 203 CLASSIFY rows · codes used by this unit's origin rows: 27; used once: 4"]
- PASS | mat_gate.py check S6-CH07-r1026 --stage OTHER: exit 0; ['CHECK PASS | S6-CH07-r1026 | CLASSIFY 203 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 134 rows on the sheet, 134 decided, 0 undecided, 0 not on the sheet, 0 duplicated
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (134 of 134)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 14 of 134 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (14 of 14)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2025-6511-Q28B | MA-07-002 | MA-07-002 | yes |
| 2025-6523-Q31 | MA-07-030 | MA-07-030 | yes |
| 2025-6541-Q28 | MA-07-006 | MA-07-006 | yes |
| 2025-6543-Q26 | MA-07-002 | MA-07-002 | yes |
| 2025-6552-Q11 | MA-07-016 | MA-07-016 | yes |
| 2025-65B-Q11 | MA-07-017 | MA-07-017 | yes |
| 2025C-65S1-Q27A | MA-07-007 | MA-07-007 | yes |
| 2025C-65S2-Q26B | MA-07-023 | MA-07-023 | yes |
| 2026-6511-Q27A | MA-07-021 | MA-07-021 | yes |
| 2026-6531-Q11 | MA-07-020 | MA-07-020 | yes |
| 2026-6531-Q27 | MA-07-029 | MA-07-029 | yes |
| 2026-65B-Q27A | MA-07-008 | MA-07-008 | yes |
| 2026C-6571-Q32 | MA-07-007 | MA-07-007 | yes |
| 2026C-6572-Q32 | MA-07-029 | MA-07-029 | yes |

## Disagreements and rulings

None.
