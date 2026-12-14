# S6-CH10-r1105 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 42
- blind sample: 8
- blind agreement: 6 of 8 = 75.0%
- disagreements: 2; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH10-r1105: exit 0; ["CHECK PASS S6-CH10-r1105: 81 CLASSIFY rows · codes used by this unit's origin rows: 30; used once: 22"]
- PASS | mat_gate.py check S6-CH10-r1105 --stage OTHER: exit 0; ['CHECK PASS | S6-CH10-r1105 | CLASSIFY 81 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 42 rows on the sheet, 42 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (42 of 42)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 42 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (2 of 2)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2024-6511-Q07 | MA-10-054 | MA-10-054 | yes |
| 2024-6522-Q27 | MA-10-033 | MA-10-033 | yes |
| 2024-6531-Q20 | MA-10-062 | MA-10-062 | yes |
| 2024-6541-Q12 | MA-10-064 | MA-10-064 | yes |
| 2024-6541-Q13 | MA-10-069 | MA-10-069 | yes |
| 2024-6541-Q37-i | MA-10-001 | NEW | no |
| 2024-65B-Q37-i | MA-10-032 | MA-10-032 | yes |
| 2024-65B-Q37B-iii | MA-10-005 | NEW | no |

## Disagreements and rulings

- **2024-6541-Q37-i**: vault MA-10-001, blind NEW → ruling **KEEP**, final MA-10-001. The row's two lines are the first two lines of MA-10-001's chain (joining vector from position vectors, then its magnitude), and the code's name says it covers 'its magnitude and unit vector'; the vault already holds the sibling one-mark parts 2024-6541-Q37-ii and 2024-65B-Q37-ii (unit vector only) under it. A student who has mastered 001 scores this with no new idea (3.1); the row asks less, not something extra, so 3.2 rule 4 (nothing extra carries a mark) does not bar it. Whether the one-mark magnitude and unit-vector parts deserve a code of their own is a granularity question for the review unit (MAT-10 §9), not a wrong code. Vault code stands. Scheme lines cited: vec(AV) = position vector of V minus that of A = -10i^ + 2j^ + 3k^ (1/2); |vec(AV)| = sqrt(113) units (1/2)
- **2024-65B-Q37B-iii**: vault MA-10-005, blind NEW → ruling **KEEP**, final MA-10-005. MA-10-005's name reads 'Find a vector of given length perpendicular to two vectors, find their cross product': the cross product by the determinant is its first marked line, and this row stops there. The same law in the same chain for the same unknown (a vector perpendicular to both), asking less, not more (3.2 rules 2 to 4); MA-10-011 is the MCQ form. Vault code stands; the review unit can weigh a separate code for the bare cross product if more rows like it appear. Scheme lines cited: vec(AB) x vec(CD) = det[[i^, j^, k^], [2, -1, 3], [7, -1, -5]] (1); = 8i^ + 31j^ + 5k^ (1)
