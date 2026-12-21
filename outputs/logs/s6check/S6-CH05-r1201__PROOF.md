# S6-CH05-r1201 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 51
- blind sample: 8
- blind agreement: 7 of 8 = 87.5%
- disagreements: 1; fixes through ERRATA: 1
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH05-r1201: exit 0; ["CHECK PASS S6-CH05-r1201: 93 CLASSIFY rows · codes used by this unit's origin rows: 30; used once: 19"]
- PASS | mat_gate.py check S6-CH05-r1201 --stage OTHER: exit 0; ['CHECK PASS | S6-CH05-r1201 | CLASSIFY 93 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 51 rows on the sheet, 51 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (51 of 51)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 51 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (1 of 1)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2023-6513-Q25 | MA-05-010 | MA-05-010 | yes |
| 2023-6521-Q25B | MA-05-044 | MA-05-044 | yes |
| 2023-6541-Q07 | MA-05-027 | MA-05-027 | yes |
| 2023-6541-Q22 | MA-05-007 | MA-05-007 | yes |
| 2023-6541-Q36-i | MA-05-026 | MA-05-004 | no |
| 2023-6551-Q22B | MA-05-018 | MA-05-018 | yes |
| 2023C-65BC-Q08 | MA-05-020 | MA-05-020 | yes |
| 2023C-65C1-Q14 | MA-05-048 | MA-05-048 | yes |

## Disagreements and rulings

- **2023-6541-Q36-i**: vault MA-05-026, blind MA-05-004 → ruling **FIX**, final MA-05-051. NEW, neither existing code passes §3.1. Not MA-05-026: the scheme scores the one-sided derivative at the joint x = 1 from its limit with f(1), not a piece differentiated inside its interval (§3.2.2 different relation; §3.2.3 different line); the paper prints Lf'(a), Rf'(a) as limits. Not MA-05-004: its rows carry marks for the other side and the conclusion that (i) does not ask (§3.2.4), so mastering (i) does not score a 004 row; a case sub-part is coded by its own demand (§3.3), as MA-05-049 was. Draft: MA-05-051, FAM-05-02 Differentiability, T-05-02, NUM; name 'Find a one-sided derivative at a point from its limit'; asks_you_to 'Asks you to find the left-hand or right-hand derivative of a piecewise function at the point where its pieces meet, from the limit definition.'; skeleton 'one-sided derivative written as its limit with the value at the point, the piece on that side substituted, any modulus opened, and the limit evaluated (1)'; traps 'No trap printed in the 2022-2026 schemes'; VERIFIED; first_instance 2023-6541-Q36-i; issued_batch B06; note 'issued at S6 from 2023-6541-Q36-i'. Scheme lines cited: (i) R.H.D. of f(x) at x = 1 = lim(h->0) (f(1 + h) - f(1))/h = lim(h->0) (|1 + h - 3| - |-2|)/h = lim(h->0) (2 - h - 2)/h = -1 (1) [MS 65/4/1 p21]
