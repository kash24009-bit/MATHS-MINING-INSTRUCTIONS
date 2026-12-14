# S6-REVIEW-3 · chapters 11 to 13 · granularity review decisions

Test: MAT-10 §3.1 (a student who has mastered the older code scores full marks on the newer code's rows with no new idea), §3.2 to §3.4. Sources: `mat_s6.py lines` (printed scoring lines), l1/STEP-AWARDS.csv, l1/FIGURES.csv text, j/REGISTRY.csv skeletons. Text only; no image opened.

Result: no merge; no split of a whole code; 1 new code (MA-11-029, from MA-11-021), 3 rows re-coded (2026-6521-Q35 and its shuffles 2026-6522-Q33, 2026-6523-Q34; ERRATA ER-B04-037 to ER-B04-042); MA-11-021's traps and note changed to drop the moved row; every other code KEEP.

## Re-tested rows
- 2026-6521-Q35 (was MA-11-021 at L): RE-CODE to new MA-11-029 "Find the line through the intersection of two lines, perpendicular to both" (FAM-11-05). The required direction comes from perpendicularity to both lines and carries 2 of the 5 marks: "Since l perp l_1 and l perp l_2, 2a + 3b + 4c = 0, 5a + 2b + c = 0 => a/(3 - 8) = b/(20 - 2) = c/(4 - 15)" (1) and "Hence, the required line is (x + 1)/(-5) = (y + 1)/18 = (z + 1)/(-11)" (1). MA-11-021's other rows take a stated direction ("parallel to the vector 3i^ + 2j^ - 8k^", 2026-6541-Q35) or a second point ("as well as origin", 2026-6512-Q33), so this is a new idea (§3.2 item 4, §3.3). MA-11-009 does not pass either: it has none of the 3 marks for the intersection ("When the lines intersect, the points P and Q must coincide ..." (1); "The point of intersection is (-1, -1, -1)" (1/2)). Shuffles 2026-6522-Q33 and 2026-6523-Q34 follow it.
- MA-13-026 / MA-13-029: KEEP both, two patterns. 026 is one complement product: "A coin is tossed 3 times. The probability of getting at least one head is" (2026C-65B7-Q16), 1 minus (1/2)^3. 029 needs the cases of two and of three heads counted and added: "A coin is tossed three times. The probability of getting at least two heads is" (2025C-65S1-Q18); 1 minus the product of the complements does not give it. (Both MCQ, key only: "(C)", "(A)".)

## Chapter 11
- MA-11-001 (used once, 2025C-65BS-Q25): KEEP. Only written code that rewrites a line to standard form and reads its ratios and a point: "(x - 2)/2 = (2y - 5)/(-3), z = -1 => (x - 2)/2 = (y - 5/2)/(-3/2) = (z + 1)/0" (1).
- MA-11-007 (used once, 2026-6511-Q35): KEEP. The parallel test carries marks MA-11-005 does not ask: "Drs of the two lines are not proportional. Hence, the lines are not parallel." (1), before the intersection.
- MA-11-008 (used once, SQP2627-041-Q23A): KEEP. Unknown coordinates from proportional ratios: "as the lines are parallel, 1/3 = (p - 6)/..." (1); "=> -1 = p - 6 and q - 4 = 3 x 2" (1/2). Its MCQ cousin MA-11-014 is another q_type group.
- MA-11-023 (used once, MCQ, 2026C-65B7-Q12): KEEP. Perpendicular condition ("are perpendicular to each other"), not MA-11-014's proportional ratios ("for which l_1 and l_2 are parallel").
- MA-11-014 / MA-11-023 (look-alike): KEEP both (above).
- MA-11-024 (used once, A-R, 2026-6511-Q20): KEEP. Only A-R code on the perpendicular condition: "Lines given by x = py + q, z = ry + s and x = p'y + q', z = r'y + s' are perpendicular to each other when pp' + rr' = 1"; MA-11-012 is the direction-cosine A-R.
- MA-11-025 (used once, MCQ, 2026-6531-Q16): KEEP. Only MCQ on the angle relation from direction cosines: "theta is the acute angle between them, then".
- MA-11-026 (used once, MCQ, 2026-6533-Q03): KEEP. MCQ side of MA-11-009: "The direction ratios of the line perpendicular to both l_1 and l_2 are".
- MA-11-027 (used once, 2026C-6571-Q29B): KEEP. Two marks for the lines through two points, which MA-11-022 does not ask: "Required eq. of line AC: (x - 3)/1 = (y + 4)/5 = (z - 2)/(-3)" (1); "Required eq. of line BD ..." (1); then "1 x 5 + 5 x 2 + (-3) x 5 = ... = 0" (1). MA-11-002 has no perpendicularity line.
- MA-11-028 (used once, 2026-6551-Q35B): KEEP. Different unknown (§3.3, as MA-07-030 and MA-03-020 in REVIEW-1 and -2): "(-3p - 3)/(3 sqrt(2)) = +/- 3/sqrt(2)" (1 1/2); "gives p = -4, 2" (1).
- MA-11-003 / MA-11-004, MA-11-003 / MA-11-011, MA-11-003 / MA-11-028 (look-alikes): KEEP. The angle uses "cos theta = (3 x 1 + 2 x 2 + 6 x 2)/(7 x 3)" (2026-6551-Q25); the distance codes use the cross-product formula. Different law.
- MA-11-004 / MA-11-011 (look-alike): KEEP both. Different formula: skew "vec(a_2) - vec(a_1) = -3i^ + 2k^, vec(b_1) x vec(b_2) = 2i^ - j^" (2026-6541-Q30B); parallel "Shortest Distance = |vec(b) x (vec(a_2) - vec(a_1))|/|vec(b)|" (2025-6571-Q31B).
- MA-11-004 / MA-11-028, MA-11-011 / MA-11-028 (look-alikes): KEEP (028 above; 011 is the parallel formula).
- MA-11-006 / MA-11-009 (look-alike): KEEP. Foot of a perpendicular to one line ("PQ perp l => 1.lambda - 1(-lambda - 1) - 2(3 - 2lambda) = 0", 2026-6522-Q23) against a direction perpendicular to two lines ("3a - 16b + 7c = 0"; "3a - 8b - 5c = 0", 2025C-65S2-Q25).
- MA-11-006 / MA-11-019 (look-alike): KEEP. The image adds the mid-point step: "Let the image be R(a, b, c), so a + 2 = 2, b - 1 = 4, c + 5 = 6 => R(0, 5, 1)" (2026-65B-Q25).
- MA-11-009 / MA-11-021 (look-alike): KEEP. 021 marks the intersection ("For intersection points: 2a + 1 = 5b + 4, 4a + 3 = b" (1), 2026-6541-Q35); 009 has no such line.

## Chapter 12
- MA-12-007 (used once, GRF, 2025-6573-Q24): KEEP. The figure prints no coordinates (FIGURES F-2025-6573-12: "No coordinates printed"), so the corner points come from the boundary lines, which MA-12-003's given corner points do not need; and no graph is drawn, which MA-12-002 marks on its own (§3.3). "Corner Points / Value of Z = 5x + 3y: A (3,2) 21; B (0,5) 15; C (0,3) 9" (1 1/2).
- MA-12-011 (used once, MCQ, 2026-65B-Q15): KEEP. "the objective function has the same minimum value on two corner points ... the number of points at which the minimum value ... occurs"; MA-12-010 asks where the optimum lies.
- MA-12-012 (used once, A-R, 2026-6551-Q20): KEEP. Only A-R on an optimum at infinitely many points: "which gives minimum Z at infinitely many points".
- MA-12-013 (used once, A-R, 2025-6521-Q20): KEEP. "Every point of the feasible region ... is an optimal solution. Reason (R): The optimal solution ... exists only at one or more" corner points; a different claim from 012.
- MA-12-014 (used once, A-R, 2025-6551-Q19): KEEP. Only A-R on the unbounded half-plane test: "The shaded portion of the graph represents the feasible region ... Min Z = 50x + 70y".
- MA-12-015 (used once, A-R, 2025-6541-Q20): KEEP. Only A-R on an empty region: "if the feasible region is empty, then the Linear Programming Problem has no solution".
- MA-12-017 (used once, MCQ, 2026-6521-Q17): KEEP. Constraints read from a region ("For the feasible region shown below, the non-trivial constraints ... are"), the reverse of MA-12-016's region from inequalities ("The region represented by the system of inequations ... is", 2026-6541-Q14).
- MA-12-002 / MA-12-004 (look-alike): KEEP both. The unbounded code marks the open half-plane test: "Since feasible region is unbounded. Plot x + 2y > 6 which has common region with feasible region, thus Z has no maximum value." (1/2, 2025-6511-Q27).
- MA-12-009 / MA-12-010 (look-alike): KEEP both. Different concept: "The degree of an objective function of a linear programming problem is" (2026-6511-Q18) against "for maximum or minimum values of the objective function, the point lies" (2025-65B-Q16).

## Chapter 13
- MA-13-010 (used once, MCQ, SQP2627-041-Q18): KEEP. "If the probability of occurrence of exactly one of them is 1/3, then find the value of k"; MA-13-027 starts from the union instead ("P(E U F) = 1/2", 2026-6531-Q18).
- MA-13-012 (used once, 2026C-6571-Q25B): KEEP. The complement of the union is a new idea against MA-13-011: "P(A U B) = (3 + 4 - 2)/8 = 5/8" (1); "P(bar(A) n bar(B))/P(bar(B)) = (1 - P(A U B))/(1 - P(B))" (1/2).
- MA-13-016 (used once, PRF, 2026-6511-Q31B): KEEP. Proof, not use (§3.3), against MA-13-015: "P(X U Y) - P(X n Y) = b; hence, P(X n Y) = a - b" (1); "= 2 - [P(X U Y) + P(X n Y)] = 2 - 2a + b" (1/2).
- MA-13-019 (used once, 2025-65B-Q31B): KEEP. Different unknown from MA-13-018: "P(E u F) = P(exactly one of E, F) + P(E n F) = 5/9 + p x 2p" (1); "(3p - 1)(12p - 5) = 0 => p = 1/3 or 5/12" (1).
- MA-13-020 (used once, CON, 2025-6521-Q30B): KEEP. Extra marked sub-result beyond MA-13-003 (§3.2 item 4): "A and B are not mutually exclusive as A n B != phi" (1/2).
- MA-13-023 (used once, MCQ, 2026-65B-Q16): KEEP. "If events A and B are such that P(A|B) = P(B|A), then"; no other code deduces a relation.
- MA-13-024 (used once, MCQ, 2025-6551-Q02): KEEP. "If P(A U B) = 0.9 and P(A n B) = 0.4, then P(bar(A)) + P(bar(B)) is"; MA-13-021 is a conditional probability.
- MA-13-025 (used once, A-R, 2026-6511-Q19): KEEP. Only A-R on conditional probability ("the probability of getting a prime number given that number appearing on the die being odd is 2/3"); MA-13-030 is on independent events.
- MA-13-029 (used once, MCQ): KEEP (re-test above).
- MA-13-036 (used once, 2026-6511-Q37-i): KEEP. A case sub-part coded by its own demand (§3.3): "(i) What are the possible amounts, the person can win ?" "Rs 300000, Rs 200000, Rs 50000" (1); MA-13-006 marks the whole distribution and mean.
- MA-13-038 (used once, MCQ, 2025-6522-Q11) and MA-13-039 (used once, MCQ, 2025-6523-Q11), also a look-alike pair: KEEP both. "the value of p is : [table: ... P(X) = p, p, 0.3, 2p]" (sum to one) against "Then E(X) of distribution is" (sum of value times probability).
- MA-13-004 / MA-13-005 (look-alike): KEEP both. Bayes divides by the total: "P(C/E) = (P(C) x P(E/C))/P(E) = ..." (2025-6521-Q37-ii); total probability stops at "P(A) = P(E_1)P(A/E_1) + P(E_2)P(A/E_2)" (2026-6511-Q31A).
- MA-13-006 / MA-13-032 (look-alike): KEEP both. 006 marks the values and the table ("Possible values of X are -2, 0, 2" (1/2); "X -2, 0, 2; P(X) 1/4, 2/4 = 1/2, 1/4" (1 1/2), 2025-6541-Q29B); 032's rows are sub-parts that ask only the mean ("(ii) E(X) = sum p_i x_i = ..." (1/2), 2025-6551-Q31B-ii), coded by their own demand.
- MA-13-032 / MA-13-034 (look-alike): KEEP both. Different unknown: "Given sum X.P(X) = 3.2. Therefore 24 + 36lambda = 96 => lambda = 2" (1, 2025-6542-Q29B-i).

## Tool runs
- `registry --unit S6-REVIEW-3`: 1 new code (MA-11-029), 1 changed (MA-11-021 traps and note).
- `expand --unit S6-REVIEW-3 --any` (DECISIONS: the leader 2026-6521-Q35 only; the shuffles follow): 6 ERRATA rows, ER-B04-037 to ER-B04-042. A first run that also listed the two shuffles drew duplicate rows; the second run rewrote the file, and the ids ER-B04-027 to ER-B04-036 were left unused.
- `mat_s6.py check`: CHECK PASS. `mat_gate.py check S6-REVIEW-3 --stage OTHER`: CHECK PASS, validate 16/16.
- No `alias` run (no merge).
