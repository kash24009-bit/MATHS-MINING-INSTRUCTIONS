# S6-CH08-r1059 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 15
- blind sample: 8
- blind agreement: 7 of 8 = 87.5%
- disagreements: 1; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH08-r1059: exit 0; ["CHECK PASS S6-CH08-r1059: 31 CLASSIFY rows · codes used by this unit's origin rows: 4; used once: 0"]
- PASS | mat_gate.py check S6-CH08-r1059 --stage OTHER: exit 0; ['CHECK PASS | S6-CH08-r1059 | CLASSIFY 31 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 15 rows on the sheet, 15 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (15 of 15)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 15 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (1 of 1)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2024-6511-Q34 | MA-08-002 | MA-08-002 | yes |
| 2024-6521-Q35 | MA-08-001 | MA-08-002 | no |
| 2024-6531-Q34 | MA-08-002 | MA-08-002 | yes |
| 2024-6533-Q35 | MA-08-002 | MA-08-002 | yes |
| 2024-6551-Q13 | MA-08-011 | MA-08-011 | yes |
| 2024-6551-Q33 | MA-08-002 | MA-08-002 | yes |
| 2024C-65S1-Q33A | MA-08-002 | MA-08-002 | yes |
| 2024C-65S1-Q33B | MA-08-001 | MA-08-001 | yes |

## Disagreements and rulings

- **2024-6521-Q35**: vault MA-08-001, blind MA-08-002 → ruling **KEEP**, final MA-08-001. Both areas are the integral of y = 2 sqrt(x) between given vertical limits with a power antiderivative: MA-08-001's chain, as its parabola rows SQP2627-041-Q34B-VI (y^2 = 8x and a line) and 2025-6552-Q32 (y = sqrt(x)) show. MA-08-002's rows are all circles and ellipses whose chain is the standard antiderivative of sqrt(a^2 - x^2) and symmetry of the closed curve; the doubling of A_2 here is only the parabola's reflection in the x-axis, not that chain. The ratio line uses the two results with no new idea (3.1), so the vault code stands; the row's two demands are listed under Q-138. Scheme lines cited: correct graph (2); A_1 = int_0^1 2 sqrt(x) dx = 4/3 (1); A_2 = 2 int_0^4 2 sqrt(x) dx = 64/3 (1); A_1 : A_2 = 1 : 16 (1)
