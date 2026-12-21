# S6-CH08-r1216 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 18
- blind sample: 8
- blind agreement: 7 of 8 = 87.5%
- disagreements: 1; fixes through ERRATA: 1
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH08-r1216: exit 0; ["CHECK PASS S6-CH08-r1216: 23 CLASSIFY rows · codes used by this unit's origin rows: 6; used once: 2"]
- PASS | mat_gate.py check S6-CH08-r1216 --stage OTHER: exit 0; ['CHECK PASS | S6-CH08-r1216 | CLASSIFY 23 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 18 rows on the sheet, 18 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (18 of 18)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 18 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (1 of 1)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2023-6512-Q33 | MA-08-004 | MA-08-004 | yes |
| 2023-6513-Q34 | MA-08-017 | MA-08-017 | yes |
| 2023-6541-Q33 | MA-08-002 | MA-08-002 | yes |
| 2023-6542-Q32 | MA-08-004 | MA-08-008 | no |
| 2023-6551-Q23 | MA-08-001 | MA-08-001 | yes |
| 2023-6551-Q29 | MA-08-004 | MA-08-004 | yes |
| 2023-6552-Q29 | MA-08-002 | MA-08-002 | yes |
| 2023C-65C2-Q35 | MA-08-017 | MA-08-017 | yes |

## Disagreements and rulings

- **2023-6542-Q32**: vault MA-08-004, blind MA-08-008 → ruling **FIX**, final MA-08-008. Read on the crop: the scheme writes the area as a SUM of two integrals in y split at the meeting point y = 2 sqrt(2), the first under the line x = y, the second under the circle x = sqrt(16 - y^2); it is not one integral of upper minus lower between intersection points (MA-08-004 skeleton line 3). §3.2 rule 3 fails for MA-08-004 (different scheme lines) and holds for MA-08-008 (graph; split sum of integrals each under its own curve; antiderivatives at limits; area). §3.1: the same chain as 2025-6571-Q33 (circle x^2 + y^2 = 64 and line y = x, int_0^(4 sqrt(2)) x dx + int_(4 sqrt(2))^8 sqrt(64 - x^2) dx), coded MA-08-008; the vault's other 2023 MA-08-004 rows (6512-Q33, 6521-Q34, 6523-Q35, 6551-Q29, 65B-Q34) all write one difference of integrals over a common range. Scheme lines cited: (1) figure, region between y-axis, line x = y and circle shaded, (2 sqrt(2), 2 sqrt(2)) marked; (1) Required area = int_0^(2 sqrt(2)) y dy + int_(2 sqrt(2))^4 sqrt(16 - y^2) dy; (1 1/2) = |y^2/2|_0^(2 sqrt(2)) + |(y/2) sqrt(16 - y^2) + (16/2) sin^-1 (y/4)|_(2 sqrt(2))^4; (1/2) = 4 + {8 sin^-1 (1) - sqrt(2) . sqrt(8) - 8 sin^-1 (1/sqrt(2))}; (1, p18) = 4 + 8(pi/2) - 4 - 8(pi/4) = 2pi
