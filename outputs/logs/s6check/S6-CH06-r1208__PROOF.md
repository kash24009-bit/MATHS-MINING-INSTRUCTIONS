# S6-CH06-r1208 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 60
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH06-r1208: exit 0; ["CHECK PASS S6-CH06-r1208: 113 CLASSIFY rows · codes used by this unit's origin rows: 20; used once: 9"]
- PASS | mat_gate.py check S6-CH06-r1208 --stage OTHER: exit 0; ['CHECK PASS | S6-CH06-r1208 | CLASSIFY 113 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 60 rows on the sheet, 60 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (60 of 60)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 60 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2023-6512-Q23 | MA-06-002 | MA-06-002 | yes |
| 2023-6521-Q36-ii | MA-06-025 | MA-06-025 | yes |
| 2023-6531-Q23 | MA-06-003 | MA-06-003 | yes |
| 2023-6531-Q37-i | MA-06-024 | MA-06-024 | yes |
| 2023-6531-Q37-ii | MA-06-025 | MA-06-025 | yes |
| 2023-6551-Q32A | MA-06-001 | MA-06-001 | yes |
| 2023-65B-Q37A-iii | MA-06-026 | MA-06-026 | yes |
| 2023C-65BC-Q10 | MA-06-016 | MA-06-016 | yes |

## Disagreements and rulings

None.
