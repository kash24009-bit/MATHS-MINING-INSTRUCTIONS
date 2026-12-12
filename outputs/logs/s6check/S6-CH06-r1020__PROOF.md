# S6-CH06-r1020 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 148
- blind sample: 15
- blind agreement: 15 of 15 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH06-r1020: exit 0; ["CHECK PASS S6-CH06-r1020: 261 CLASSIFY rows · codes used by this unit's origin rows: 31; used once: 7"]
- PASS | mat_gate.py check S6-CH06-r1020 --stage OTHER: exit 0; ['CHECK PASS | S6-CH06-r1020 | CLASSIFY 261 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 148 rows on the sheet, 148 decided, 0 undecided, 0 not on the sheet, 0 duplicated
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (148 of 148)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 15 of 148 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (15 of 15)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2025-6511-Q26 | MA-06-001 | MA-06-001 | yes |
| 2025-6541-Q22B | MA-06-003 | MA-06-003 | yes |
| 2025-6542-Q25 | MA-06-004 | MA-06-004 | yes |
| 2025-6551-Q36B-iii | MA-06-026 | MA-06-026 | yes |
| 2025-6561-Q37-ii | MA-06-010 | MA-06-010 | yes |
| 2025-65B-Q36A-iii | MA-06-026 | MA-06-026 | yes |
| 2025C-65S1-Q09 | MA-06-017 | MA-06-017 | yes |
| 2025C-65S1-Q33B-i | MA-06-002 | MA-06-002 | yes |
| 2025C-65S1-Q36B-iii | MA-06-024 | MA-06-024 | yes |
| 2026-6521-Q33B | MA-06-007 | MA-06-007 | yes |
| 2026-6523-Q32A | MA-06-002 | MA-06-002 | yes |
| 2026-6551-Q38-i | MA-06-025 | MA-06-025 | yes |
| 2026-65B-Q05 | MA-06-009 | MA-06-009 | yes |
| 2026-65B-Q22A | MA-06-001 | MA-06-001 | yes |
| 2026C-6572-Q28 | MA-06-006 | MA-06-006 | yes |

## Disagreements and rulings

None.
