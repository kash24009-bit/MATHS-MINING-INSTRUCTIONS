# S6-CH12-r1103 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 64
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH12-r1103: exit 0; ["CHECK PASS S6-CH12-r1103: 118 CLASSIFY rows · codes used by this unit's origin rows: 18; used once: 8"]
- PASS | mat_gate.py check S6-CH12-r1103 --stage OTHER: exit 0; ['CHECK PASS | S6-CH12-r1103 | CLASSIFY 118 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 63 rows on the sheet, 64 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 1 optional VI row(s) decided: SQP2627-041-Q25-VI)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | after the commit (62cbf28): pyqkit validate 16/16 checks pass, 14 Dec
- # Lines 1-2 were run before the gate commit on 12 Dec (kept from commit 62cbf28). The 12 Dec coverage line printed FAIL because check_s6.py did not yet accept the optional VI row SQP2627-041-Q25-VI, which MAT-10 and mat_s6.py expand allow; check_s6.py was fixed on 14 Dec and the coverage lines above are its re-run on the committed unit files (work/done).
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (63 of 63)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 64 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2025-6521-Q20 | MA-12-013 | MA-12-013 | yes |
| 2025-6541-Q18 | MA-12-019 | MA-12-019 | yes |
| 2025-6561-Q14 | MA-12-018 | MA-12-018 | yes |
| 2025-6561-Q15 | MA-12-016 | MA-12-016 | yes |
| 2026-6511-Q17 | MA-12-018 | MA-12-018 | yes |
| 2026C-6571-Q24 | MA-12-006 | MA-12-006 | yes |
| 2026C-6571-Q31 | MA-12-004 | MA-12-004 | yes |
| 2026C-65B7-Q31 | MA-12-003 | MA-12-003 | yes |

## Disagreements and rulings

None.
