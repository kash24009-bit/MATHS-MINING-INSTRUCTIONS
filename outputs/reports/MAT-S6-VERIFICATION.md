# MAT-S6-VERIFICATION · Mathematics (041) · S6 pattern sorting, batches B04 (12 and 14 Dec 2026) and B05 (2024, 14 Dec 2026)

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
| **Totals, all sorted years** | 44 units | 1830 | 1831 | 3325 | 254 | 248 of 254 (97.6%) | 6 | 1 | 58 | 48 / 3 | 452 of 452 |

Notes
- The S6-B0-PILOT row is step B (the 58 classify rows already in the vault, checked before any new sorting).
- The S6-FOLLOW-2025 rows were group members given their leader's code; S6-GFIX-09 re-decided them (blind-checked) and the member check confirmed them (its proof lists each row).
- The review units decide no rows by a sheet except S6-REVIEW-3, whose re-coded leader row was blind-checked; S6-REVIEW-1 changed nothing and S6-REVIEW-2 made one merge (their proofs list the checks).
- Chapter 12 decided one row beyond its sheet: the optional visually-impaired alternative of the sample paper's Q25 (the tool and the gate accept it; check_s6 counts it apart).
- 2024: S6-GFIX-04 re-decided the row the chapter 04 reader found on a wrong code (its own blind check is in its proof); S6-GFIX-13 applied chapter 13's FIX ruling; S6-GFIX-09B applied the mismatches of S6-MEMBERS-2024; the B units only widen a merged code's name. The 2024 proofs of the units without a sheet are written by s6_extra_proof_2024.py.
- The totals add each unit's own column, so rows re-decided by S6-FOLLOW-2025, S6-GFIX-09 and S6-REVIEW-3 count again. The rows of the vault, each sorted once, are the coverage below.

Coverage (mat_s6.py coverage):

```
  2024: 994 rows, 994 classified, 0 to go
  2025: 1243 rows, 1243 classified, 0 to go
  2026: 1087 rows, 1087 classified, 0 to go
  2027: 54 rows, 54 classified, 0 to go
```

## The final proof check (mat_final_check.py)

```
PASS | every question reference in the teacher files exists in INSTANCES (911 references; missing 0)
PASS | every reference is a row sorted under its pattern (0 not)
PASS | every case reference in the overview exists in CASES (189 listed, 189 in CASES, missing 0)
PASS | each pattern listed exactly once (440 in the teacher files, 440 in INSTRUCTOR-TIERS.csv, repeated 0)
PASS | years asked, difficulty, chapter and tier of every pattern match INSTRUCTOR-TIERS.csv (0 differ)
PASS | patterns numbered 1, 2, 3 in the tool's learning order within each chapter (0 out of order)
PASS | the overview's sort counts equal INSTRUCTOR-REPORT.md's tables (11 of 11 equal)
PASS | the overview's patterns per chapter equal INSTRUCTOR-TIERS.csv (13 chapters, 0 differ)
PASS | size caps met: 14 chapter files for 13 chapters, each under 25 KB (largest 25405 bytes), overview under 10 KB (5539 bytes)
PASS | INSTRUCTOR-RUN.json is byte for byte the file analyse wrote, before and after the teacher edition
PASS | INSTRUCTOR-RUN.json fingerprints hold: 18 outputs and 7 vault inputs unchanged (0 changed)
PASS | every S6 unit has its __PROOF.md (44 units, 0 without)
PASS | every S6 proof reads PASS (0 not)
PASS | the 65/6/3 mini check is saved (4 files in logs/doublecheck/B04, report present, PROGRESS line ticked)
PASS | 2024: every paper saved with check-paper PASS 38/38, 80/80 (19 of 19 papers)
PASS | 2024: 19 of 20 schemes saved; open 1, each with no question paper in the vault (65/B/S)
PASS | 2024 year check saved and ticked (values compared 1987, mismatches 49, real errors fixed 1)
PASS | 2024 S6 sorting and S7 derive ticked in PROGRESS
PASS | mining_instructor.py check: 11 of 11 lines pass
PASS | check_teacher.py recount: 6 of 6 lines pass
PASS | pyqkit validate: 16/16 checks pass
PASS | S6 coverage: 4 years, rows still to sort 0
FINAL: PASS (22 of 22 lines pass)
```
