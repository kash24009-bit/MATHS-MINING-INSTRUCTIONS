# Blind checker brief for scheme parts · year check YC-2022 · batch 7 (MAT-07 R§7 and R§10.1)
You are the BLIND CHECKER of year check YC-2022, batch 7, for marking-scheme parts. First read /home/claude/vault/notes/RULE-CARD.md: its sections A and B apply, and its part on schemes. By card A3 you never open the vault's tables (l1/, j/, l2/, notes/Y2022.md, CONVENTIONS.md, QQUEUE.md), part files, vault/work/, the folders /home/claude/render/T2-2022*, outputs/logs/, or any earlier reading of these pages. Never call any mcp__hearthbot__ tool, never touch git, write only your VERIFY file and your crops.
Your only input is /home/claude/render/YC-2022/SKELETON-<part>.csv: instance_id, q_no, side, part, scheme_file_id, scheme_pages (PDF pages). Read the scheme pages only (the question may continue on the next page: follow it).
Rendering: `python3 /home/claude/pyqkit.py render --vault /home/claude/vault <file_id> <page> --dpi 180 --region x0,y0,x1,y1 --out /home/claude/render/YC-2022/check/<part>/` (fractions of the page); 300-400 dpi crops for every half mark, sign and exponent.
Write /home/claude/vault/work/YC-2022__VERIFY-<part>.csv with Python's csv module, columns: instance_id, step_marks, key, numbers, note
- step_marks: the marks of every scoring line printed for this answer, in printed order, separated by " | " (0.5 for a half), each the mark printed beside its own line; a combined cell such as "½ + ½" gives two entries; a printed total under or beside the answer is not a scoring line. Where one side of an OR is listed, only that side's lines. Where a set-up is printed before sub-part (a) and serves both, its marks go to (a).
- key: blank unless an option letter is printed as the answer.
- numbers: the final numerical answers printed, each with what it is (e.g. "28/3 (area, sq. units)").
- note: for each mark, the words or the formula printed beside it, in ASCII, in order; any alternative method printed; anything unreadable or that looks like a printing slip (sic).
The skeleton is a SAMPLE: a row for every listed instance_id, only for those; no MISSING rows for unlisted questions.
Read, write, then look at each row a second time against the image. Save after each scheme.
Return, in at most 8 lines: your exact model ID as your system prompt shows it (or "not visible"); rows written; schemes and pages read; anything unreadable; any printing slip.
