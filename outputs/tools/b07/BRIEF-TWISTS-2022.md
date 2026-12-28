# Twist mapper's brief (her MAT-2022-PROMPT, step C3) · batch 7
You map what the board has done with each pattern of one chapter in the papers of 2022 to 2026: never what it might do. Text only: never open an image or a PDF; never call any mcp__hearthbot__ tool; never touch git; write only the files named here.
O = /home/user/maths-mining-instructions/outputs/logs/s6twists/ ; T = /home/user/maths-mining-instructions/outputs/tools/ .
1. Read O/TWIST-RULES.md: the ten twists and the order in which they are tested. Then O/CH<cc>__SHEET.md: every pattern asked in two or more board years, with every question on it. A question cut with "~" where the cut part matters is printed whole by `python3 T/mat_full.py <id> <id>`.
2. For each pattern, sort its questions into its different SHAPES. A shape = the same kind of thing given, the same kind of thing asked, the same twist. Other numbers, letters or functions of the same kind are the same shape. Make a new shape when a student would notice that something else is given, something else is asked, or the board turned it another way. A pattern with few questions may have one shape; a big pattern seldom needs more than eight. Shapes with the same twist need different givens or askings.
3. Write O/CH<cc>__SHAPES.csv with Python's csv module, header code,shape,given,asked,twist,instance_ids:
   - shape: a plain name of 3 to 8 words, unique within the pattern, e.g. "Area given, find the constant";
   - given / asked: what the paper gives / what it asks, in plain words with the maths in ASCII, at most 14 words each, true for every question of the shape;
   - twist: exactly one word from the list;
   - instance_ids: every question of the shape from the sheet, separated by single spaces. Every question of the sheet stands in exactly one shape. Shuffles and years are added by script: do not write them.
   Save after every few patterns. Then `python3 T/mat_twists.py check --chapter <cc>` until TWISTS PASS.
4. Second look: go through your shapes once more with TWIST-RULES in hand, straight ones too, and correct.
These pages are for her revision: short, concrete, no filler, no advice.
Return, at most 8 lines: your exact model ID as your system prompt shows it (or "not visible"); patterns, questions, shapes; count by twist; the closest calls; the TWISTS line.
