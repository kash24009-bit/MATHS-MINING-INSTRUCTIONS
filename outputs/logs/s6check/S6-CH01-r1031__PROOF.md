# S6-CH01-r1031 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 29
- blind sample: 8
- blind agreement: 7 of 8 = 87.5%
- disagreements: 1; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH01-r1031: exit 0; ["CHECK PASS S6-CH01-r1031: 53 CLASSIFY rows · codes used by this unit's origin rows: 11; used once: 5"]
- PASS | mat_gate.py check S6-CH01-r1031 --stage OTHER: exit 0; ['CHECK PASS | S6-CH01-r1031 | CLASSIFY 53 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 29 rows on the sheet, 29 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (29 of 29)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 29 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (1 of 1)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2024-6512-Q13 | MA-01-024 | MA-01-024 | yes |
| 2024-6521-Q02 | MA-01-021 | MA-01-021 | yes |
| 2024-6522-Q14 | MA-01-024 | MA-01-024 | yes |
| 2024-6523-Q33A | MA-01-023 | MA-01-023 | yes |
| 2024-6533-Q33 | MA-01-004 | MA-01-004 | yes |
| 2024-6551-Q36A-i | MA-01-002 | MA-01-002 | yes |
| 2024-6551-Q36A-iii | MA-01-003 | MA-01-003 | yes |
| 2024C-65S2-Q32 | MA-01-002 | NEW | no |

## Disagreements and rulings

- **2024C-65S2-Q32**: vault MA-01-002, blind NEW → ruling **KEEP**, final MA-01-002. Four of the five marks are MA-01-002's skeleton line for line (each property tested, a counterexample where it fails). The last line is a second demand in the same unlabelled part ('Also, determine all x ...'), which CONVENTIONS would have split as -d2; the 2024 rows were mined without -d splits (Q-138), so the row carries its main demand's code and the 1-mark residue is listed in Q-138. The blind NEW names that residue, not a different pattern for the row, so the vault code stands. Scheme lines cited: reflexive counterexample 1/2 (1); symmetric counterexample (1,2) (1 1/2); transitive counterexample (10,6),(6,3) (1 1/2); (x,x) in S <=> x <= x^2 <=> x in R - (0,1) (1)
