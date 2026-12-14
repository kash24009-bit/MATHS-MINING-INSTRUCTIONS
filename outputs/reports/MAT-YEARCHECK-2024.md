# Year check · 2024 · batch B05
*Written by mat_gate.py 2026-12-04 on 2026-12-14T10:29:50Z from the vault and the check files; every number is computed.*

## Tier 1 · every row, by script
- findings: options 4, scheme 4, text-layer 141

## Tier 2 · blind re-reading
- question rows re-read: 207 (direction 6, options 4, sample 59, text-layer 141); scheme parts re-read: 63
- values compared: 1987; mismatches: 49
- decisions: extractor_right 49, part_fixed 1
- real errors found and fixed: 1 (2024-6521-Q36B-iii)
- FIX errata of this check: 12 (ER-B05-128 to ER-B05-139)

## Session notes (B05, written from the check files by script)
- The blind checker ran in three parts on the question rows (YC-2024-P1, -P2, -P3; 66, 83 and 58 rows) and once on the scheme parts; the parts were joined into YC-2024__VERIFY.csv (207 rows, the skeleton's rows exactly).
- Parts 2 and 3 also wrote "MISSING" rows for printed questions the sample did not list (155 in part 2, 12 in part 3). Each named a question or part that already has its own row in the vault (checked by script against INSTANCES), so they were taken out before the compare; the raw files are kept in render/YC-2024/P2__VERIFY-raw.csv and P3__VERIFY-raw.csv.
- ADJUDICATE.csv holds 52 decisions: {'extractor_right': 49, 'part_fixed': 3}. The three part_fixed rows are one real error, the car-dashboard photo of 65/2/1 Q36(b)(iii) (coolant and fuel gauges missing, speedometer and rev-counter marks held only as ranges), present on the origin row and copied to its shuffle rows in 65/2/2 and 65/2/3; FIX-11 corrected all 12 photo rows. After FIX-11 the 65/2/2 and 65/2/3 rows still differed only by the rev-counter marks 3 and 4, which the checker left out; a fresh adjudicator confirmed both on 400 dpi crops (adj-49, adj-50), so the gate's tally counts those two as extractor_right.
- Noted, not an error: 65/1/1 Q36's passage prints "a distance of 300 m", which no sub-part uses and no row holds (card D5 does not require it).
