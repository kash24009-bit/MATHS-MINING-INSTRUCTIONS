# S6-CH13-r0420 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 129
- blind sample: 13
- blind agreement: 12 of 13 = 92.3%
- disagreements: 1; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH13-r0420: exit 0; ["CHECK PASS S6-CH13-r0420: 280 CLASSIFY rows · codes used by this unit's origin rows: 37; used once: 12"]
- PASS | mat_gate.py check S6-CH13-r0420 --stage OTHER: exit 0; ['CHECK PASS | S6-CH13-r0420 | CLASSIFY 280 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 129 rows on the sheet, 129 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (129 of 129)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 13 of 129 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (13 of 13)
- PASS | every disagreement has a ruling (1 of 1)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2025-6511-Q30B | MA-13-004 | MA-13-004 | yes |
| 2025-6541-Q36A-iii | MA-13-005 | MA-13-005 | yes |
| 2025-6542-Q29B-ii | MA-13-035 | MA-13-035 | yes |
| 2025-6551-Q31A-i | MA-13-017 | MA-13-017 | yes |
| 2025-6561-Q31-i | MA-13-018 | MA-13-018 | yes |
| 2025-65B-Q37-i | MA-13-004 | MA-13-004 | yes |
| 2025C-65S1-Q31B | MA-13-034 | MA-13-034 | yes |
| 2026-6511-Q19 | MA-13-025 | MA-13-025 | yes |
| 2026-6511-Q37A-ii | MA-13-037 | MA-13-037 | yes |
| 2026-6531-Q37B-iii | MA-13-005 | MA-13-005 | yes |
| 2026C-6571-Q25A | MA-13-002 | MA-13-002 | yes |
| 2026C-65B7-Q16 | MA-13-026 | MA-13-029 | no |
| 2026C-65B7-Q18 | MA-13-022 | MA-13-022 | yes |

## Disagreements and rulings

- **2026C-65B7-Q16**: vault MA-13-026, blind MA-13-029 → ruling **KEEP**, final MA-13-026. Both MCQ in FAM-13-03, so the q_type group does not decide. The unknown is P(at least one), whose chain is 1 minus the product of the complements, 1 - (1/2)^3: exactly MA-13-026's skeleton (none or at least one of independent events from the product of the complements). Its rows 2025-6561-Q18 (pen drawn with replacement 3 times, at least one) and the 2026-6541-Q18 repeated-draw row are the same chain in another context; a coin instead of a marble is only context (3.1). MA-13-029's rows (2025C-65S1-Q18, 2025C-65S2-Q13, 2025C-65S3-Q16) all ask at least two heads, which needs counting the cases P(2)+P(3) with no complement shortcut: a different chain for a different kind of unknown (3.3). A MA-13-029 student could enumerate 8 outcomes too, but MA-13-026 matches the chain and its rows more closely, so the vault code stands; the blind choice followed the coin wording. Scheme lines cited: 1 key (C); stem: A coin is tossed 3 times. The probability of getting at least one head is : (options A) 1/8 | B) 3/8 | C) 7/8 | D) 1/2)
