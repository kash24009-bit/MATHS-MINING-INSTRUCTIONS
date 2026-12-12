# S6-B0-PILOT · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 58
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- pilot rows: CLASSIFY batch 0, 58 leader rows
- PASS | (1) no unit in flight for the pilot rows: pyqkit validate **16/16 checks pass.** Quarantined papers: none.
- PASS | coverage: 58 rows on the sheet, 58 decided, 0 undecided, 0 not on the sheet, 0 duplicated
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (58 of 58)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 58 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| SQP2627-041-Q06 | MA-03-008 | MA-03-008 | yes |
| SQP2627-041-Q10 | MA-05-013 | MA-05-013 | yes |
| SQP2627-041-Q17 | MA-13-008 | MA-13-008 | yes |
| SQP2627-041-Q18 | MA-13-010 | MA-13-010 | yes |
| SQP2627-041-Q19 | MA-07-013 | MA-07-013 | yes |
| SQP2627-041-Q28B | MA-05-009 | MA-05-009 | yes |
| SQP2627-041-Q33 | MA-07-010 | MA-07-010 | yes |
| SQP2627-041-Q34B | MA-08-004 | MA-08-004 | yes |

## Disagreements and rulings

None.
