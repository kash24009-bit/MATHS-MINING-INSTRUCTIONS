# MAT-S6-VERIFICATION · Mathematics (041) · S6 pattern sorting, batch B04 (12 and 14 Dec 2026)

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

Notes
- The S6-B0-PILOT row is step B (the 58 classify rows already in the vault, checked before any new sorting).
- The S6-FOLLOW-2025 rows were group members given their leader's code; S6-GFIX-09 re-decided them (blind-checked) and the member check confirmed them (its proof lists each row).
- The review units decide no rows by a sheet except S6-REVIEW-3, whose re-coded leader row was blind-checked; S6-REVIEW-1 changed nothing and S6-REVIEW-2 made one merge (their proofs list the checks).
- Chapter 12 decided one row beyond its sheet: the optional visually-impaired alternative of the sample paper's Q25 (the tool and the gate accept it; check_s6 counts it apart).
- The totals add each unit's own column, so rows re-decided by S6-FOLLOW-2025, S6-GFIX-09 and S6-REVIEW-3 count again. The rows of the vault, each sorted once, are the coverage below.

Coverage (mat_s6.py coverage):

```
  2025: 1243 rows, 1243 classified, 0 to go
  2026: 1087 rows, 1087 classified, 0 to go
  2027: 54 rows, 54 classified, 0 to go
```

## The final proof check (mat_final_check.py)

```
PASS | every question reference in the teacher files exists in INSTANCES (748 references; missing 0)
PASS | every reference is a row sorted under its pattern (0 not)
PASS | every case reference in the overview exists in CASES (132 listed, 132 in CASES, missing 0)
PASS | each pattern listed exactly once (374 in the teacher files, 374 in INSTRUCTOR-TIERS.csv, repeated 0)
PASS | years asked, difficulty, chapter and tier of every pattern match INSTRUCTOR-TIERS.csv (0 differ)
PASS | patterns numbered 1, 2, 3 in the tool's learning order within each chapter (0 out of order)
PASS | the overview's sort counts equal INSTRUCTOR-REPORT.md's tables (8 of 8 equal)
PASS | the overview's patterns per chapter equal INSTRUCTOR-TIERS.csv (13 chapters, 0 differ)
PASS | size caps met: 13 chapter files under 25 KB (largest 22982 bytes), overview under 10 KB (4257 bytes)
PASS | INSTRUCTOR-RUN.json is byte for byte the file analyse wrote, before and after the teacher edition
PASS | INSTRUCTOR-RUN.json fingerprints hold: 18 outputs and 6 vault inputs unchanged (0 changed)
PASS | every S6 unit has its __PROOF.md (21 units, 0 without)
PASS | every S6 proof reads PASS (0 not)
PASS | the 65/6/3 mini check is saved (4 files in logs/doublecheck/B04, report present, PROGRESS line ticked)
PASS | pyqkit validate: 16/16 checks pass
PASS | S6 coverage: 3 years, rows still to sort 0
FINAL: PASS (16 of 16 lines pass)
```
