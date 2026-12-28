MATHS 2022 (TERM 2) · mine, year check, advanced sorting, map, close · her decisions 2026-12-28

MODEL: Opus 5.6 for the main session and every reader, start to finish. Pass no model or effort in an Agent call. The boot report and every reader's return name the exact model ID their system prompt shows, or "not visible", never a guess. If it is another model, finish the unit, commit, stop and tell me.

Read CLAUDE.md in full first. It wins over everything here except the decisions this prompt makes.
Work only in this channel: never start a Claude Code session, a scheduled task, a check-in or a wake-up (those bill my plan, not the Duet credit). Never two channels on one vault, never two readers at once. "Stop." = finish the gate step, commit, push, report. "cut it off" = save what is done and stop at once.

MY DECISIONS (record them where the kit records her decisions)
- Chemistry 2022 and Maths 2022 run side by side, one vault each. This replaces the alternation, for 2022 only.
- 2022 is the last year. "Patterns 2022." is my word for this channel: after the year check go straight on to C, D, E and F.
- The open line "Y2024 S5 scheme 65/B/S" still waits for its question paper (Q-140, ASKED). Leave it open.
- No packs, no mocks, no predictions here.

0 · START
1. Run the setup (CLAUDE.md §6). The restored vault must have the year checks of B0, 2026, 2025, 2024 and 2023 ticked, with that one 2024 line as its only open line that is not DEFERRED. If not, stop and tell me in one line what you found. Use the newest kit, the one in the vault; the pyqkit.py at the repository root is older and fails check V09 wrongly.
2. Save this prompt word for word as outputs/prompts/MAT-2022-PROMPT.md and commit it. A resumed session reads it first.
3. Two-line boot report, then work.

A · MINE 2022 (Y§2 intake, Y§9, rule card B 6, then the loop of CLAUDE.md §7)
Sources. MATHS-2022-COMP-AND-PYQS: Math (2).zip = 65/1/1 to 65/5/3 + the main VI paper 65/B/5; MATHS (1).zip = compartment 65/6/1 to 65/6/3 + the compartment VI paper 65/B/6. MATHS-MS-2022: Math (3).zip = 16 main schemes + 1 Applied Maths scheme; Maths (2).zip = 3 compartment schemes. In scope: 20 papers, 19 schemes, no two files with the same sha256.
G1 Identity from the page-1 image, never the file name. The papers print no year and no term: both come from the same-code scheme's header. Main: exam T2, ids T2-2022-6511 to T2-2022-6553 and T2-2022-65B5. Compartment: exam COMPT, ids T2-2022C-6561 to -6563 and T2-2022C-65B6. Report "identified n of 39" from the kit's count.
G2 Series as printed: 65/1 ABCD3/1, 65/2 ABCD1/2, 65/3 ABCD4/3, 65/4 ABDC2/4 (printed ABDC, not ABCD), 65/5 ABCD5/5, 65/6 A6BAB/C, 65/B/5 %BAB%, 65/B/6 %BAB%/C (SET-4). The series digit does not follow the paper code.
G3 "465_Applied Mathematics.pdf" is a trap: its cover prints "MATHEMATICS (SUBJECT CODE - 041)", but it also prints PAPER CODE 465 and, inside, Subject Code 241. It is Applied Mathematics: registered out of scope, never mined, never matched to a paper.
G4 VI papers. "041B_65B_Mathematics.pdf" prints only "65B"; its first answers fit 65/B/5. A reader confirms it on the images with three questions and writes the proof into the S5 part file. 65/B/6 has NO scheme: never apply 65B's scheme or a 65/6 scheme to it. Add one ASKED item to QQUEUE; after C1 its scoring lines are TRANSFERRED or INFERRED as Y§12 says, labelled so, never PRINTED.
G5 No text layer: 65/1/1-3, 65/3/1-3, 65/5/1-3 and 65/B/6. Read each in full from the images, no digit cross-check, never assume a shuffle from a sibling. Measure each page with pdfimages first: outline pages stay sharp at any zoom. 65/5/1-3 are true scans at about 206 ppi with broken strokes: never render above their own ppi, and give every bar over a letter, minus sign, power, limit of integration, vector arrow and hat a second look.
G6 Expected on every paper: 14 questions, 40 marks, 2 hours; Q1-6 of 2 marks, Q7-10 of 3, Q11-14 of 4, Q14 a case of 2 + 2. Every BLUEPRINTS row still comes from that paper's own instructions page.
G7 PLANES have left the syllabus, and the vault has no topic row for them. Before the first paper unit, seed one: T-11-D1, chapter 11, "The plane: equations, angles, distances, a line and a plane", status DELETED, source "absent from the 2026-27 syllabus, which prints only T-11-01 to T-11-04". Every question that needs a plane goes there, also when it starts with a line. Random variables stay on T-13-06, already DELETED. Area between a curve and a line follows the vault's own precedent (SQP2627-041-Q34B, IN). Mine deleted topics as printed, never drop them. A question with no matching topic row is never forced into a near one: seed it VERIFY-DEL and add a Q-QUEUE item.
G8 Every reader reports "located n of N" questions and parts against the paper's own count. A blind checker reports MISSING only for the instance_ids in its brief.
G9 No Term 1 paper was supplied. Open no Term 1 line; write in notes/Y2022.md that 2022 holds Term 2 only.

B · YEAR CHECK 2022 (Y§11)
As CLAUDE.md §7 says: blind checker, compare, every mismatch settled on a crop, wrong values fixed by FIX units, MAT-YEARCHECK-2022.md, YC line ticked. The sample takes more rows from each of the ten papers in G5, most of all from 65/5/1-3, and rows from both VI papers; the report states rows checked per paper.

C · ADVANCED SORTING
Tools first: port eng_full.py and eng_pairs.py from https://raw.githubusercontent.com/kash24009-bit/ENGLISH-CORE-MINING-INSTRUCTONS-/main/outputs/tools/ to outputs/tools/ as mat_full.py and mat_pairs.py (read only on the vault, tables through the kit's table()).
C1 SORT 2022 (MAT-10; S6-FOLLOW-2022, then the chapter units)
- The sheet cuts stems at 230 characters and options at 120: no row showing "~" is decided without mat_full.py.
- In Maths the words repeat and the method differs: "Find the particular solution" is separable, homogeneous or linear. Decide by the solving chain in the scoring lines, never by the wording.
- Marks never decide a code. A 4-mark Term 2 question and a 3-mark 2026 question with the same solving chain share one code.
- After each chapter: check_s6.py with a blind sample of 10%, at least 8. Two or more disagreements: correct the codebook, re-decide the rows it touches, take a second blind sample with a new seed; keep both results. Then mat_pairs.py on the chapter, every listed pair ruled in one line.
C2 FIVE-YEAR AUDIT (2022 to 2026 and the sample paper, chapter by chapter, a fresh reader)
- Identical questions: any question asked more than once must carry the same set of codes. Before 2022, 22 questions repeat word for word and none differ: keep it so.
- Close wording with different codes (mat_pairs.py), leaving out parts of one question. Most will be right here (same words, another method): the ruling names the two methods.
- Every code used once and every look-alike pair from `mat_s6.py review`: keep or merge, with the reason.
- The burden is on a change: change only what the MAT-10 §3 test requires. Merges by alias, moves by expand --any, all through ERRATA. Rulings in outputs/logs/s6audit/CH<nn>__RULINGS.csv (kind, codes, rows, ruling, reason).
C3 TWIST MAP (what the board has done, never what it might do)
- For every pattern asked in two or more board years: its different shapes. Columns: code, shape, what is given, what is asked, twist, instance_ids, years, marks.
- twist is one of: straight, reversed (the usual answer is given), data-form (graph, table, figure or words instead), disguised (the method is not named), combined (joined to another idea), condition-changed, proof-asked, find-the-error, extra-step, other.
- outputs/reports/MAT-TWISTS.csv, and one page per chapter, outputs/instructor/MAT/teacher/CH<nn>-TWISTS.md, at most 25 KB: each pattern's shapes, newest first, each with its paper and question number.
- A second reader labels a blind 10% sample, at least 8 a chapter; every disagreement ruled.

D · MAP AND TEACHER EDITION, 2022 to 2026
1. Fix outputs/tools/mat_teacher.py (and check_teacher.py to match) first. It accepts only exam MAIN and COMPT, so it would drop every Term 2 main paper, and it divides by the number of all years. Accept T2, and count years and papers only where the chapter was covered: chapters with no 2022 row count out of 4 years (2023-2026) and out of those years' papers. The rule is in https://raw.githubusercontent.com/kash24009-bit/pyq-physics-minning-instructions-updated/main/outputs/tools/phy_teacher_edition.py.
2. Test it: before 2022, 87 patterns outside deleted topics were asked in all four years, 42 of them in chapters 01 to 06 and 12. Each of those 42 must still read 4 of 4, or be named with the audit ruling that changed it.
3. Rebuild map and teacher edition with mining_instructor.py, mat_teacher.py and check_teacher.py. No DELETED or VERIFY-DEL pattern in the learning order. Every count matches the instructor's output; print that check.

E · CLOSE
1. S7 and S8 for 2022: derive, workbook, notes/Y2022.md, S8-FILES-2022, year-close 10 of 10.
2. S8 for 2026 and 2025: a dry run on a copy failed only on file statuses. Give each file its true status through ERRATA (S8-FILES-<year>), never DONE for a file nobody read, then regenerate the workbook and year-close, 10 of 10.
3. 2024: set its true file statuses too, but it stays open while the 65/B/S scheme has no question paper. Say so; never mark that scheme DONE. The map keeps its --preview stamp for that one reason.

F · FINAL PROOF
Extend outputs/tools/mat_final_check.py to 2022, one PASS or FAIL line each: every 2022 row coded to a VERIFIED code; format group of every row matches its code; every plane question on T-11-D1 and out of the learning order; every repeated question carries one set of codes or a written ruling; no unruled pair; every audit chapter has its rulings file; every twist row's instance_ids exist and carry its code; no PRINTED line on 65/B/6; the D2 test; 2022, 2023, 2025 and 2026 closed. Add 2022 and the audit to MAT-S6-VERIFICATION.md. Open one pull request to main, give me its link, don't merge it.

REPORT (CLAUDE.md §11, at most 12 lines): model as shown, papers mined (n of 20) and schemes (n of 19), year-check result with the 65/5 scans named, blind agreement, what the audit changed, twist map size, the final-check line, years closed, open items, and the path of the file that proves each claim. Every number from the kit or the gate output.
