# S6-CH13-r1116 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 44
- blind sample: 8
- blind agreement: 7 of 8 = 87.5%
- disagreements: 1; fixes through ERRATA: 1
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH13-r1116: exit 0; ["CHECK PASS S6-CH13-r1116: 112 CLASSIFY rows · codes used by this unit's origin rows: 23; used once: 14"]
- PASS | mat_gate.py check S6-CH13-r1116 --stage OTHER: exit 0; ['CHECK PASS | S6-CH13-r1116 | CLASSIFY 112 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 44 rows on the sheet, 44 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (44 of 44)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 44 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (1 of 1)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2024-6511-Q11 | MA-13-021 | MA-13-023 | no |
| 2024-6521-Q38-i | MA-13-014 | MA-13-014 | yes |
| 2024-6531-Q11 | MA-13-022 | MA-13-022 | yes |
| 2024-6541-Q31A | MA-13-005 | MA-13-005 | yes |
| 2024-6541-Q31B | MA-13-006 | MA-13-006 | yes |
| 2024-6541-Q38-i | MA-13-018 | MA-13-018 | yes |
| 2024-65B-Q18 | MA-13-026 | MA-13-026 | yes |
| 2024-65B-Q38-i | MA-13-018 | MA-13-018 | yes |

## Disagreements and rulings

- **2024-6511-Q11**: vault MA-13-021, blind MA-13-023 → ruling **FIX**, final MA-13-023. The unknown is a relation between the events deduced from two equal conditional probabilities (P(A|B) = P(A'|B) gives P(A n B) = P(B)/2): MA-13-023's chain, as its rows 2024-6551-Q18 and 2026-65B-Q16 (P(A|B) = P(B|A), deduce the relation) show. MA-13-021's rows all ask for the value of a conditional probability with a complement, a different kind of unknown (3.2 rule 2, 3.3). Fixed by S6-GFIX-13 (expand --any; the row and its shuffles re-pointed by ERRATA). Scheme lines cited: key (C) (1); stem: If P(A|B) = P(A'|B), which statement is true; options P(A) = P(A'), P(A) = 2P(B), P(A n B) = (1/2)P(B), P(A n B) = 2P(B)
