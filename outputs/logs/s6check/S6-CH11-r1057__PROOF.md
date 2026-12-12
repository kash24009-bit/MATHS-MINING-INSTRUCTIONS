# S6-CH11-r1057 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 92
- blind sample: 10
- blind agreement: 10 of 10 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH11-r1057: exit 0; ["CHECK PASS S6-CH11-r1057: 187 CLASSIFY rows · codes used by this unit's origin rows: 27; used once: 9"]
- PASS | mat_gate.py check S6-CH11-r1057 --stage OTHER: exit 0; ['CHECK PASS | S6-CH11-r1057 | CLASSIFY 187 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 92 rows on the sheet, 92 decided, 0 undecided, 0 not on the sheet, 0 duplicated
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (92 of 92)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 10 of 92 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (10 of 10)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2025-6541-Q35B | MA-11-009 | MA-11-009 | yes |
| 2025-6551-Q35B | MA-11-020 | MA-11-020 | yes |
| 2025-65B-Q35A | MA-11-004 | MA-11-004 | yes |
| 2025C-65BS-Q20 | MA-11-012 | MA-11-012 | yes |
| 2025C-65BS-Q35A | MA-11-011 | MA-11-011 | yes |
| 2026-6531-Q25B | MA-11-009 | MA-11-009 | yes |
| 2026-6541-Q30B | MA-11-004 | MA-11-004 | yes |
| 2026C-6571-Q36-ii | MA-11-002 | MA-11-002 | yes |
| 2026C-6571-Q36A-iii | MA-11-006 | MA-11-006 | yes |
| 2026C-65B7-Q38-i | MA-11-002 | MA-11-002 | yes |

## Disagreements and rulings

None.
