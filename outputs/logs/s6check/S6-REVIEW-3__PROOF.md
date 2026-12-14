# S6-REVIEW-3 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 1
- blind sample: 1
- blind agreement: 1 of 1 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-REVIEW-3: exit 0; ["CHECK PASS S6-REVIEW-3: 0 CLASSIFY rows · codes used by this unit's origin rows: 0; used once: 0"]
- PASS | mat_gate.py check S6-REVIEW-3 --stage OTHER: exit 0; ['CHECK PASS | S6-REVIEW-3 | CLASSIFY 0, ERRATA 6 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 1 rows on the sheet, 1 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | after the commit (f4c99d2): GATE PASS, pyqkit validate 16/16 (the tool checks above ran before the commit, when the part files still existed)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (1 of 1)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 1 of 1 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (1 of 1)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2026-6521-Q35 | MA-11-029 | MA-11-029 | yes |

## Disagreements and rulings

None.
