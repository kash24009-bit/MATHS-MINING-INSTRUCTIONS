```
MATHS 2023 · mine, year check, patterns, map · her decisions 2026-12-21

Read CLAUDE.md in full first. It wins over everything here except the decisions this prompt makes.
Work only in this channel: never start a Claude Code session, a scheduled task, a check-in or a wake-up (those bill my plan, not the Duet credit). Never two channels on one vault. "Stop." = finish the gate step, commit, push, report. "cut it off" = save what is done and stop at once.

MY DECISIONS (record them where the kit records her decisions)
- Chemistry 2023 and Maths 2023 run side by side in separate channels, one vault each. This replaces the Chemistry → Maths alternation, for 2023 only.
- "Patterns 2023." is my word for this channel: after the year check, go straight on to C, D and E.
- The open line "Y2024 S5 scheme 65/B/S" waits for the 2024 compartment VI question paper, which is in no repository. Leave it open, make sure one Q-QUEUE item says ASKED (add it if none exists), never mine a scheme without its paper, and start 2023.

0 · START
1. Run the setup (CLAUDE.md §6). The vault it restores must have the year checks of B0, 2026, 2025 and 2024 ticked, with that one 2024 line as its only open line that is not DEFERRED. If not, stop and tell me in one line which vault it restored and what is open.
2. Save this prompt word for word as outputs/prompts/MAT-2023-PROMPT.md and commit it. A resumed session reads it first.
3. Two-line boot report, then work.

A · MINE 2023 (Y§2 intake, then the per-paper loop of CLAUDE.md §7)
Sources. MATHS-PYQ-2023: loose PDFs 65/1/1–65/2/3 + the main VI paper; Mathematics (15).zip = compartment 65/C/1–3 + the compartment VI paper + 1 Applied Maths paper. MATHS-PYQ-2023-2-AND-MS: loose PDFs 65/3/1–65/5/3; Mathematices_ Applied_Mathe.zip = 4 compartment schemes + 1 Applied Maths scheme. MATHS-2023--2-MS: Math_XII.zip = 16 main schemes. In scope: 20 papers, 20 schemes. These were checked before you start (sha256, pages, text layers); confirm each one on its page-1 image anyway.
G1 Identity from the page image, never the file name: series EF1GH/1–EF1GH/5 and EF1GH/C, SET, Q.P. code; sha256 into FILES. Report "identified n of 40" from the kit's count.
G2 "465_C Applied Mathematics.pdf" and "241 Applied Math.pdf" are Applied Mathematics (241), another subject: registered out of scope as the kit registers foreign files, never mined.
G3 Both VI papers print "Q.P. Code 65(B)" and "Set-5", and they are DIFFERENT papers (different sha256, different text).
   Main VI = "65(B) MATHEMATICS FOR VI.pdf" (loose in MATHS-PYQ-2023); its scheme = "MS 041_65(B) Mathematics 2022-23.pdf" (header: Senior School Certificate Examination, 2023, FOR VISUALLY IMPAIRED CANDIDATES ONLY).
   Compartment VI = "65_C_B Mathematics.pdf" (Mathematics (15).zip, with 65/C/1–3); its scheme = "041  Blind Marking Scheme_.pdf" (two spaces after 041; header: Supplementary Examination, July-2023, PAPER CODE 65(B), and "QUESTION PAPER CODE 65C(B)" printed inside: record both as printed).
   Ids: the kit's Y§2 rule, one main and one compartment, as 2025-65B and 2025C-65BS are. Before S5 applies either VI scheme, a reader proves on the images that it fits its paper on three questions (the first MCQ, one 3-mark, one 5-mark) and writes that proof into the S5 part file. If it does not fit, the schemes are swapped: ERRATA with page evidence, then the right scheme. A printed code alone never decides a VI paper.
G4 SCANS. 65/2/1, 65/2/3, 65/5/1, 65/5/2 and 65/5/3 have no text layer (0 characters on pages 1–2). Every value comes from the image at the rule card's scan setting, with no digit cross-check. The sibling worksheet cannot align an image-only sibling by text: read 65/2/3, 65/5/2 and 65/5/3 in full from the images and never assume a shuffle. Series 65/5 has no text-layer paper at all.
G5 The playbook's "2023 printed 35 questions" line came from Physics. Maths 2023 prints 38 questions, 80 marks, five sections (text layers of 65/1/1, 65/C/1 and 65(B)). Every BLUEPRINTS row comes from that paper's own instructions-page image.
G6 "2022-23" in the scheme names is the session; the exam year printed on the schemes is 2023. "(1)" in "MS 041_65-4-1 Mathematics 2022-23 (1).pdf" is not a duplicate: it is the only 65/4/1 scheme, and no two files share a sha256.
G7 2023 used the 2022-23 syllabus. A question on a topic the kit marks DELETED or VERIFY-DEL is mined as printed and tagged as the kit tags it, never dropped.
G8 Every reader reports "located n of N" questions and parts against the paper's own count. An MCQ whose scheme letter and printed option words disagree: record both, add a Q-QUEUE item. A blind checker reports MISSING only for the instance_ids in its brief.

B · YEAR CHECK 2023 (Y§11)
As CLAUDE.md §7 says: blind checker, compare, every mismatch settled on a crop, wrong values fixed by FIX units, MAT-YEARCHECK-2023.md, YC line ticked. The blind sample takes MORE rows from each of the five scans than from a born-digital paper, and rows from both VI papers and the compartment series; the report states rows checked per paper.

C · PATTERNS 2023 (MAT-10; the year's DEFERRED lines in order)
S6 as the 2024 run did: S6-FOLLOW-2023, then the chapter units, each verified by a blind re-sort of a sample ("blind k of m" in its checkpoint), every disagreement ruled on the page image and fixed by an S6-FIX unit; the extra S6 proof as outputs/tools/s6_extra_proof_2024.py did it for 2024. New archetype codes only in REGISTRY.csv. Then any no-scheme lines (none expected), S7 with the year workbook, S8. Each line ticked through the gate.

D · MAP AND TEACHER EDITION for 2023–2026
Rebuild them with the same tools and commands the 2024 run used (outputs/tools/mining_instructor.py, mat_teacher.py, check_teacher.py) so 2023 is in every count. Every count in the map and the teacher edition matches the instructor's own output; print that check.

E · FINAL PROOF
Extend outputs/tools/mat_final_check.py to 2023 and run it: every line PASS. Add the 2023 units to outputs/reports/MAT-S6-VERIFICATION.md (outputs/tools/mat_s6_verification.py). Open one pull request from your branch to main, give me its link, don't merge it.

REPORT (CLAUDE.md §11, at most 12 lines): papers and schemes mined (n of 20 each), year-check result with the five scans named, S6 blind results, the final-check summary line, open items, and the path of the file that proves each claim. Every number from the kit or the gate output.
```
