# MAT-S6-VERIFICATION · Mathematics (041) · S6 pattern sorting, batches B04 (12 and 14 Dec 2026) B05 (2024, 14 Dec 2026) and B06 (2023, 21 Dec 2026)

Written by outputs/tools/mat_s6_verification.py from the proof files in outputs/logs/s6check and the committed part files. Each sorted unit got the per-unit check of her plan (step C): the tool and gate checks, coverage, a blind 10% sample (at least 8; all rows when 8 or fewer) with the fixed seed 20261212, every disagreement ruled by MAT-10's pattern test.

Columns: sheet rows (leader rows on the unit's sheet) · decided · CLASSIFY rows written (with shuffle copies) · blind sample · blind agreement · disagreements · fixes through ERRATA after the blind check · ERRATA rows the unit wrote · members checked / mismatches · proof check lines passed.

| unit | what | sheet rows | decided | CLASSIFY rows | sample | agreement | disagreements | fixes | ERRATA | members / mismatches | checks |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S6-B0-PILOT | step B: the 58 rows sorted at Batch 0 | 58 | 58 | - | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 12 of 12 · PASS |
| S6-FOLLOW-2025 | group follow (members copy the leader) | 4 | 4 | 4 | - | - | - | 0 | 0 | - | 1 of 1 · PASS |
| S6-CH01-r0951 | chapter 01 | 78 | 78 | 180 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH02-r0958 | chapter 02 | 67 | 67 | 102 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH03-r1002 | chapter 03 | 101 | 101 | 161 | 11 | 11 of 11 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH04-r1008 | chapter 04 | 75 | 75 | 139 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH05-r1013 | chapter 05 | 119 | 119 | 236 | 12 | 12 of 12 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH06-r1020 | chapter 06 | 148 | 148 | 261 | 15 | 15 of 15 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH07-r1026 | chapter 07 | 134 | 134 | 203 | 14 | 14 of 14 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH08-r1035 | chapter 08 | 49 | 49 | 105 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH09-r1040 | chapter 09 | 77 | 77 | 144 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-GFIX-09 | re-decided the chapter 09 members | 7 | 7 | 0 | 7 | 7 of 7 (100.0%) | 0 | 0 | 23 | - | 13 of 13 · PASS |
| S6-CH10-r1047 | chapter 10 | 95 | 95 | 211 | 10 | 10 of 10 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH11-r1057 | chapter 11 | 92 | 92 | 187 | 10 | 10 of 10 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH12-r1103 | chapter 12 | 63 | 64 | 118 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 14 of 14 · PASS |
| S6-CH13-r0420 | chapter 13 | 129 | 129 | 280 | 13 | 12 of 13 (92.3%) | 1 | 0 | 0 | - | 13 of 13 · PASS |
| S6-MEMBERS-01-10 | member check, chapters 01-10 | - | - | - | - | - | - | 0 | 0 | 19 / 0 | 3 of 3 · PASS |
| S6-MEMBERS-11-13 | member check, chapters 11-13 | - | - | - | - | - | - | 0 | 0 | 0 / 0 | 3 of 3 · PASS |
| S6-REVIEW-1 | review, chapters 01-05 | - | - | - | - | - | - | 0 | 0 | - | 3 of 3 · PASS |
| S6-REVIEW-2 | review, chapters 06-10 | - | - | - | - | - | - | 0 | 1 | - | 4 of 4 · PASS |
| S6-REVIEW-3 | review, chapters 11-13 | 1 | 1 | 0 | 1 | 1 of 1 (100.0%) | 0 | 0 | 6 | - | 14 of 14 · PASS |
| **Totals** | 21 units | 1297 | 1298 | 2331 | 149 | 148 of 149 (99.3%) | 1 | 0 | 30 | 19 / 0 | 223 of 223 |

## The 2024 units, batch B05 (14 Dec 2026)

Same columns and the same per-unit check. S6-FOLLOW-2024's rows were written by script from their leader or origin; its proof checks each one against the member check or the origin's code now.

| unit | what | sheet rows | decided | CLASSIFY rows | sample | agreement | disagreements | fixes | ERRATA | members / mismatches | checks |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S6-FOLLOW-2024 | group follow (members copy the leader) | 18 | 18 | 18 | - | - | - | 0 | 0 | - | 2 of 2 · PASS |
| S6-CH01-r1031 | chapter 01 | 29 | 29 | 53 | 8 | 7 of 8 (87.5%) | 1 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH02-r1037 | chapter 02 | 24 | 24 | 42 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH03-r1040 | chapter 03 | 33 | 33 | 65 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH04-r1043 | chapter 04 | 36 | 36 | 70 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-GFIX-04 | applies chapter 04's fix to 2024-6511-Q32A | 1 | 1 | 0 | 1 | 1 of 1 (100.0%) | 0 | 0 | 3 | - | 13 of 13 · PASS |
| S6-CH05-r1047 | chapter 05 | 76 | 76 | 125 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH06-r1052 | chapter 06 | 51 | 51 | 108 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH07-r1056 | chapter 07 | 64 | 64 | 107 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH08-r1059 | chapter 08 | 15 | 15 | 31 | 8 | 7 of 8 (87.5%) | 1 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH09-r1102 | chapter 09 | 34 | 34 | 56 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH10-r1105 | chapter 10 | 42 | 42 | 81 | 8 | 6 of 8 (75.0%) | 2 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH11-r1110 | chapter 11 | 40 | 40 | 80 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH12-r1114 | chapter 12 | 26 | 26 | 46 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH13-r1116 | chapter 13 | 44 | 44 | 112 | 8 | 7 of 8 (87.5%) | 1 | 1 | 0 | - | 13 of 13 · PASS |
| S6-GFIX-13 | applies chapter 13's blind-check fix | - | - | - | - | - | - | 0 | 6 | - | 8 of 8 · PASS |
| S6-MEMBERS-2024 | member check, every repeat group with a 2024 row | - | - | - | - | - | - | 0 | 0 | 29 / 3 | 3 of 3 · PASS |
| S6-GFIX-09B | applies the member check's fixes | - | - | - | - | - | - | 0 | 10 | - | 4 of 4 · PASS |
| S6-REVIEW-2024-1 | review, chapters 01-05 | - | - | - | - | - | - | 0 | 0 | - | 3 of 3 · PASS |
| S6-REVIEW-2024-2 | review, chapters 06-10 | - | - | - | - | - | - | 0 | 3 | - | 8 of 8 · PASS |
| S6-REVIEW-2024-2B | widens MA-09-018's name after the merge | - | - | - | - | - | - | 0 | 0 | - | 4 of 4 · PASS |
| S6-REVIEW-2024-3 | review, chapters 11-13 | - | - | - | - | - | - | 0 | 6 | - | 11 of 11 · PASS |
| S6-REVIEW-2024-3B | widens MA-13-013's name after the merge | - | - | - | - | - | - | 0 | 0 | - | 4 of 4 · PASS |
| **Totals 2024** | 23 units | 533 | 533 | 994 | 105 | 100 of 105 (95.2%) | 5 | 1 | 28 | 29 / 3 | 229 of 229 |

## The 2023 units, batch B06 (21 Dec 2026)

Same columns and the same per-unit check (MAT-2023-PROMPT.md step C). Each chapter unit's blind 10% sample is in its proof; every disagreement was ruled on a page-image crop (copies in outputs/logs/crops-2023/) and written by an S6-GFIX unit.

| unit | what | sheet rows | decided | CLASSIFY rows | sample | agreement | disagreements | fixes | ERRATA | members / mismatches | checks |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S6-FOLLOW-2023 | group follow (repeats copy the earlier leader) | 26 | 26 | 26 | - | - | - | 0 | 0 | - | 2 of 2 · PASS |
| S6-CH01-r1148 | chapter 01 | 29 | 29 | 58 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH02-r1152 | chapter 02 | 21 | 21 | 52 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH03-r1154 | chapter 03 | 37 | 37 | 67 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH04-r1157 | chapter 04 | 40 | 40 | 72 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH05-r1201 | chapter 05 | 51 | 51 | 93 | 8 | 7 of 8 (87.5%) | 1 | 1 | 0 | - | 13 of 13 · PASS |
| S6-GFIX-2023-05 | applies chapter 05's blind ruling (new MA-05-051) | - | - | - | - | - | - | 0 | 12 | - | 16 of 16 · PASS |
| S6-CH06-r1208 | chapter 06 | 60 | 60 | 113 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH07-r1213 | chapter 07 | 72 | 72 | 117 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH08-r1216 | chapter 08 | 18 | 18 | 23 | 8 | 7 of 8 (87.5%) | 1 | 1 | 0 | - | 13 of 13 · PASS |
| S6-GFIX-2023-08 | applies chapter 08's blind ruling | - | - | - | - | - | - | 0 | 2 | - | 5 of 5 · PASS |
| S6-CH09-r1221 | chapter 09 | 32 | 32 | 62 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-GFIX-2023-09 | re-decides group member 2023-6511-Q28A | - | - | - | - | - | - | 0 | 2 | - | 4 of 4 · PASS |
| S6-CH10-r1224 | chapter 10 | 52 | 52 | 88 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH11-r1229 | chapter 11 | 63 | 63 | 117 | 8 | 7 of 8 (87.5%) | 1 | 1 | 0 | - | 13 of 13 · PASS |
| S6-GFIX-2023-11 | applies chapter 11's blind ruling (new MA-11-042) | - | - | - | - | - | - | 0 | 2 | - | 6 of 6 · PASS |
| S6-CH12-r1236 | chapter 12 | 31 | 31 | 52 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-CH13-r1239 | chapter 13 | 65 | 65 | 136 | 8 | 8 of 8 (100.0%) | 0 | 0 | 0 | - | 13 of 13 · PASS |
| S6-MEMBERS-2023 | member check, every repeat group | - | - | - | - | - | - | 0 | 0 | 48 / 3 | 3 of 3 · PASS |
| S6-GFIX-2023-M | applies the member check's fixes | - | - | - | - | - | - | 0 | 21 | - | 27 of 27 · PASS |
| S6-REVIEW-2023-1 | review, chapters 01-05 | - | - | - | - | - | - | 0 | 0 | - | 9 of 9 · PASS |
| S6-REVIEW-2023-1C | the merge 050 -> 011 as a re-code | - | - | - | - | - | - | 0 | 3 | - | 8 of 8 · PASS |
| S6-REVIEW-2023-2 | review, chapters 06-10 | - | - | - | - | - | - | 0 | 3 | - | 13 of 13 · PASS |
| S6-REVIEW-2023-2B | widens MA-10-060 after the merge | - | - | - | - | - | - | 0 | 0 | - | 3 of 3 · PASS |
| S6-REVIEW-2023-2C | two re-codes (Q-183, 2024C-65S2-Q14) | - | - | - | - | - | - | 0 | 3 | - | 6 of 6 · PASS |
| S6-REVIEW-2023-3 | review, chapters 11-13 | - | - | - | - | - | - | 0 | 1 | - | 6 of 6 · PASS |
| S6-REVIEW-2023-3B | widens MA-11-006 after the merge | - | - | - | - | - | - | 0 | 0 | - | 3 of 3 · PASS |
| **Totals 2023** | 27 units | 597 | 597 | 1076 | 104 | 101 of 104 (97.1%) | 3 | 3 | 49 | 48 / 3 | 280 of 280 |
| **Totals, all sorted years** | 71 units | 2427 | 2428 | 4401 | 358 | 349 of 358 (97.5%) | 9 | 4 | 107 | 96 / 6 | 732 of 732 |

Notes
- The S6-B0-PILOT row is step B (the 58 classify rows already in the vault, checked before any new sorting).
- The S6-FOLLOW-2025 rows were group members given their leader's code; S6-GFIX-09 re-decided them (blind-checked) and the member check confirmed them (its proof lists each row).
- The review units decide no rows by a sheet except S6-REVIEW-3, whose re-coded leader row was blind-checked; S6-REVIEW-1 changed nothing and S6-REVIEW-2 made one merge (their proofs list the checks).
- Chapter 12 decided one row beyond its sheet: the optional visually-impaired alternative of the sample paper's Q25 (the tool and the gate accept it; check_s6 counts it apart).
- 2024: S6-GFIX-04 re-decided the row the chapter 04 reader found on a wrong code (its own blind check is in its proof); S6-GFIX-13 applied chapter 13's FIX ruling; S6-GFIX-09B applied the mismatches of S6-MEMBERS-2024; the B units only widen a merged code's name. The 2024 proofs of the units without a sheet are written by s6_extra_proof_2024.py.
- 2023: the GFIX units apply the three blind rulings (chapters 05, 08, 11), one group member the chapter 09 reader found, and the three members S6-MEMBERS-2023 found WRONG (G0010's 2024 leader moved with its identical 2023 repeat); the B and C units widen a kept code or re-code rows after a review merge. The 2023 proofs of the units without a sheet are written by s6_extra_proof_2023.py.
- The totals add each unit's own column, so rows re-decided by S6-FOLLOW-2025, S6-GFIX-09 and S6-REVIEW-3 count again. The rows of the vault, each sorted once, are the coverage below.

Coverage (mat_s6.py coverage):

```
  2023: 1076 rows, 1076 classified, 0 to go
  2024: 994 rows, 994 classified, 0 to go
  2025: 1243 rows, 1243 classified, 0 to go
  2026: 1087 rows, 1087 classified, 0 to go
  2027: 54 rows, 54 classified, 0 to go
```

## The final proof check (mat_final_check.py)

```
PASS | every question reference in the teacher files exists in INSTANCES (1055 references; missing 0)
PASS | every reference is a row sorted under its pattern (0 not)
PASS | every case reference in the overview exists in CASES (249 listed, 249 in CASES, missing 0)
PASS | each pattern listed exactly once (491 in the teacher files, 491 in INSTRUCTOR-TIERS.csv, repeated 0)
PASS | years asked, difficulty, chapter and tier of every pattern match INSTRUCTOR-TIERS.csv (0 differ)
PASS | patterns numbered 1, 2, 3 in the tool's learning order within each chapter (0 out of order)
PASS | the overview's sort counts equal INSTRUCTOR-REPORT.md's tables (11 of 11 equal)
PASS | the overview's patterns per chapter equal INSTRUCTOR-TIERS.csv (13 chapters, 0 differ)
PASS | size caps met: 14 chapter files for 13 chapters, each under 25 KB (largest 25188 bytes), overview under 10 KB (6363 bytes)
PASS | INSTRUCTOR-RUN.json is byte for byte the file analyse wrote, before and after the teacher edition
PASS | INSTRUCTOR-RUN.json fingerprints hold: 18 outputs and 7 vault inputs unchanged (0 changed)
PASS | every S6 unit has its __PROOF.md (50 units, 0 without)
PASS | every S6 proof reads PASS (0 not)
PASS | the 65/6/3 mini check is saved (4 files in logs/doublecheck/B04, report present, PROGRESS line ticked)
PASS | 2024: every paper saved with check-paper PASS 38/38, 80/80 (19 of 19 papers)
PASS | 2024: 19 of 20 schemes saved; open 1, each with no question paper in the vault (65/B/S)
PASS | 2024 year check saved and ticked (values compared 1987, mismatches 49, real errors fixed 1)
PASS | 2024 S6 sorting and S7 derive ticked in PROGRESS
PASS | mining_instructor.py check: 11 of 11 lines pass
PASS | check_teacher.py recount: 6 of 6 lines pass
PASS | 2023: every paper saved with check-paper PASS 38/38, 80/80 (20 of 20 papers)
PASS | 2023: 20 of 20 schemes saved
PASS | 2023 year check saved and ticked (values compared 4039, mismatches 145, real errors fixed 0; FIX-14 for the queued -21x rows)
PASS | 2023 year check: rows checked per paper stated for 20 papers; each of the 5 scans re-read more (35 rows) than any born-digital paper (at most 31)
PASS | 2023 year check sample includes both VI papers (2) and the compartment series (3 papers)
PASS | 2023 S6 sorting, S7 derive and S8 year-close ticked in PROGRESS (S6, S7, S8)
PASS | pyqkit year-close 2023: 10 of 10 lines pass
PASS | 2023 S6: every blind disagreement ruled with an existing page-image crop (3 of 3)
PASS | 2023 S6: 13 chapter units, each blind re-sorted (13 found; blind 101 of 104 agree; every disagreement ruled on the page image in the unit's ADJUDICATE file)
PASS | pyqkit validate: 16/16 checks pass
PASS | S6 coverage: 5 years, rows still to sort 0
FINAL: PASS (31 of 31 lines pass)
```
