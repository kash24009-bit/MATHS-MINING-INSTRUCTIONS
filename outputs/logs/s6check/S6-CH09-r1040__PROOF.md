# S6-CH09-r1040 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 77
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH09-r1040: exit 0; ["CHECK PASS S6-CH09-r1040: 144 CLASSIFY rows · codes used by this unit's origin rows: 16; used once: 5"]
- PASS | mat_gate.py check S6-CH09-r1040 --stage OTHER: exit 0; ['CHECK PASS | S6-CH09-r1040 | CLASSIFY 144 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 77 rows on the sheet, 77 decided, 0 undecided, 0 not on the sheet, 0 duplicated
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (77 of 77)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 77 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2025-6511-Q12 | MA-09-017 | MA-09-017 | yes |
| 2025-6551-Q15 | MA-09-009 | MA-09-009 | yes |
| 2025-6561-Q34A | MA-09-004 | MA-09-004 | yes |
| 2025C-65BS-Q28A | MA-09-004 | MA-09-004 | yes |
| 2025C-65S1-Q14 | MA-09-014 | MA-09-014 | yes |
| 2025C-65S3-Q18 | MA-09-017 | MA-09-017 | yes |
| 2026-6551-Q14 | MA-09-014 | MA-09-014 | yes |
| 2026-65B-Q28A | MA-09-004 | MA-09-004 | yes |

## Disagreements and rulings

None.
