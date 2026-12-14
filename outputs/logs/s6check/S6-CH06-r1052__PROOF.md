# S6-CH06-r1052 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 51
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH06-r1052: exit 0; ["CHECK PASS S6-CH06-r1052: 108 CLASSIFY rows · codes used by this unit's origin rows: 26; used once: 15"]
- PASS | mat_gate.py check S6-CH06-r1052 --stage OTHER: exit 0; ['CHECK PASS | S6-CH06-r1052 | CLASSIFY 108 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 51 rows on the sheet, 51 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (51 of 51)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 51 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2024-6513-Q23 | MA-06-039 | MA-06-039 | yes |
| 2024-6521-Q36-i | MA-06-033 | MA-06-033 | yes |
| 2024-6531-Q27B | MA-06-006 | MA-06-006 | yes |
| 2024-6531-Q33A | MA-06-040 | MA-06-040 | yes |
| 2024-6531-Q33B | MA-06-007 | MA-06-007 | yes |
| 2024-6551-Q23 | MA-06-001 | MA-06-001 | yes |
| 2024-65B-Q36-ii | MA-06-026 | MA-06-026 | yes |
| 2024C-65S1-Q10 | MA-06-016 | MA-06-016 | yes |

## Disagreements and rulings

None.
