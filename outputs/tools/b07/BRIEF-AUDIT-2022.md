# Auditor's brief · five-year audit of the pattern sorting (her MAT-2022-PROMPT, step C2) · batch 7
You audit how the questions of one chapter, asked in 2022 to 2026 and in the 2026-27 sample paper, were sorted into patterns. You are a fresh reader. Text only: never open an image or a PDF; never call any mcp__hearthbot__ tool; never touch git; never write anything in /home/claude/vault; never open the source of pyqkit.py, mat_gate.py or mat_code_env.py.
Read first: /mnt/project/MAT-10-PATTERN-SORTING.md §3 (the test and its limits) and §5 (names, skeletons, traps). A = /home/user/maths-mining-instructions/outputs/logs/s6audit/ ; T = /home/user/maths-mining-instructions/outputs/tools/ .
The test: two rows share a code if and only if a student who has mastered the scoring skeleton of one would score full marks on the other with no new idea, only different numbers, wording or context. Decide by the solving chain in the scoring lines, never by the wording. Marks never decide a code: a 4-mark Term 2 question and a 3-mark 2026 question with the same chain share one code. MCQ and assertion-reason codes stay apart from written codes (§3.4).
**The burden is on a change.** The sorting was already checked blind; most of it is right. Change only what the test requires, and say which test point requires it. "I would have named it differently" is not a reason.

Your chapter <cc>, in this order, saving after each part:
1. A/CH<cc>__AUDIT.md, section 4: read every code with its questions. Where a question's chain is not its code's skeleton, print it whole (`python3 T/mat_full.py <id> <id>`) before you say so. Each real misfit is a ruling of kind `member` (ruling "move" with the code it goes to, or "keep" when you looked hard and it stays).
2. Sections 1 to 3: rule every item listed in A/CH<cc>__TODO.csv.
   - identical: "keep" when the sets of codes are the same (the reason says what the question is).
   - raised: answer the question asked; ruling keep, move, merge or split.
   - used-once: "keep" (the reason names the new idea no other code has) or "merge" (into which code, and why the test passes). A code used once stays when no other code passes the test.
   - look-alike: "different" (the reason names the two methods or unknowns) or "merge".
3. A/CODEPAIRS-CH<cc>.md: pairs of codes whose questions share their wording. Fill `ruling` and `reason` in A/CODEPAIRS-CH<cc>.csv for every block on the sheet (Python's csv module; keep every other row and the row order): "different" with a reason naming the two methods in one line, or "merge" / "move" with the rows and lines that show it. No cell stays blank, "merge?" or "move?".
Files you write:
- A/CH<cc>__RULINGS.csv, header kind,codes,rows,ruling,reason: `codes` and `rows` separated by single spaces, copied from the TODO row they answer; reason one line, naming methods.
- A/CH<cc>__CHANGES.csv, header n,op,from_code,to_code,rows,reason,test_point: one line per change you propose and nothing else: op = move (rows from one code to another: list ORIGIN rows only, shuffles follow by tool), merge (from_code becomes an alias of to_code: the newer into the older), split (rows to a NEW code; to_code = "NEW: <name>"), registry (a wording fix of a code that is false for one of its rows; reason gives the new cell). Header only when there is none. You change nothing yourself: a second reader rules on each proposal.
Then `python3 T/mat_audit.py join --chapter <cc>` and `python3 T/mat_audit.py check --chapter <cc>` until it prints AUDIT PASS.
Return, at most 14 lines: your exact model ID as your system prompt shows it (or "not visible"); questions and codes read; items ruled by kind; pairs of codes ruled; every proposed change with its rows, codes and the scoring lines that require it; the AUDIT line.
