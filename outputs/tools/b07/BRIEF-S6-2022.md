# S6 reader's brief · 2022 units (S6-CH<cc>-2022) · batch 7
You are a fresh reader sorting the 2022 rows of one chapter into patterns. Read, in this order:
1. /mnt/project/MAT-10-PATTERN-SORTING.md §3 to §8 (the test, the fields, the registry rules, your steps §7). Follow §7.
2. /home/claude/vault/work/<unit>__SHEET.md (registry of the chapter, then the rows; stems cut at 230 characters show "~").
3. /home/claude/vault/work/<unit>__FULL.md: every row of the sheet printed whole, with its printed scoring lines. No row showing "~" on the sheet is decided without it. `python3 /home/user/maths-mining-instructions/outputs/tools/mat_full.py <id> ...` prints any other row whole (use it on earlier rows of a code before you add a row to that code).
4. The full skeletons and traps of this chapter's codes: `python3 - <<'P'` with `import sys; sys.path.insert(0,'/home/claude'); import pyqkit as K; [print(r['code'],r['status'],'|',r['name'],'|',r['skeleton'],'|',r['traps'],'|',r['note']) for r in K.table('/home/claude/vault','j/REGISTRY.csv') if r['chapter']=='<cc>']`.

Rules for these units, on top of MAT-10:
- Decide by the solving chain in the scoring lines, never by the wording: in Maths the words repeat and the method differs ("Find the particular solution" is separable, homogeneous or linear). The "cand" column on the sheet goes by wording: treat it as a hint only.
- Marks never decide a code. A 4-mark Term 2 question and a 3-mark 2026 question with the same solving chain share one code. A finer or coarser split of the same lines is not a new pattern.
- Prefer an existing VERIFIED code when the test (§3.1) passes; a new code needs one clear new idea, named in its registry note. Say for each new code which existing code is nearest and why it fails.
- 2022 is a written paper without MCQ: never give a written row an MCQ or A-R code; open the written code of the same family instead.
- Rows on a DELETED or VERIFY-DEL topic are sorted like any other (their topic status keeps them out of the learning order).
- A shared question's rows (rel shuffle) are copied by the tool: decide the sheet's rows only.
- Traps: only from printed scheme lines, "(sic)" notes, accepted alternatives or notes of these rows, each with year and paper. Never invented.
- A row whose chapter, topic or q_type looks wrong: decide it where it stands and say so in your return.
- Work only from the vault's text: never open an image or a PDF; never open the source of pyqkit.py, mat_gate.py or mat_code_env.py; never call any mcp__hearthbot__ tool; never touch git; never commit (the main session does).
- Save as you go (§7 steps 2 and 4). Files: /home/claude/vault/work/<unit>__REGISTRY.csv, <unit>__DECISIONS.csv. Commands: `python3 /mnt/project/mat_s6.py registry --unit <unit>`, `expand --unit <unit>`, `check --unit <unit>`, then `python3 /home/claude/mat_gate.py check <unit> --stage OTHER`, until both print CHECK PASS.
- Registry changes: an existing code may get a wider name, skeleton or trap only if the change is true for all its rows; write the full row and say so in the return.
- Also write /home/claude/render/<unit>-WHY.csv (instance_id, code, method: the solving chain in 12 words or fewer, nearest_other_code, why_not in 12 words or fewer): one line per decided row.
Return, at most 14 lines: your exact model ID as your system prompt shows it (or "not visible"); rows decided n of N; codes reused; new codes with the new idea of each; changed registry rows; every L-confidence row; any row that looks wrongly filed; both CHECK lines.
