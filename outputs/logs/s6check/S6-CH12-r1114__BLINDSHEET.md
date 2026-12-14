# S6-CH12-r1114 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 26; sample 8 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

Decide each row's code by MAT-10's pattern test (§3.1 to §3.4): pick the one code below whose scoring skeleton a student who has mastered it would use to score full marks on this row with no new idea. If no code passes, write NEW and describe the pattern.
The decisions already made are hidden on purpose; do not open j/CLASSIFY.csv, work/, work/done/ or any S6 file.

## Codebook (chapters 12; VERIFIED codes; DRAFT seeds listed for reference only, never to be chosen)
- MA-12-001 [DRAFT] APP · FAM-12-01 Formulation · Formulate a linear programming problem from a word problem · Asks you to choose variables, write the objective function and the constraints from a described situation. · skeleton: variables; objective function; constraints
- MA-12-002 [VERIFIED] GRF · FAM-12-02 Graphical method · Solve a linear programming problem graphically on a bounded region · Asks you to draw the constraint lines, shade the bounded feasible region, find its corner points and evaluate the objective function there to give the optimum. · skeleton: constraint lines drawn and the feasible region shaded, its vertices marked (1 1/2); feasible region stated bounded and its corner points found (1); objective function evaluated at each corner point and the optimum stated with its point (1/2)
- MA-12-003 [VERIFIED] NUM · FAM-12-02 Graphical method · Find the optimum of an objective function at given corner points · Asks you to evaluate the objective function at each given corner point of the feasible region and choose the maximum or minimum value. · skeleton: corner points listed and the objective function evaluated at each (2); minimum and maximum values stated with their points (1)
- MA-12-004 [VERIFIED] GRF · FAM-12-03 Unbounded regions · Solve a linear programming problem graphically on an unbounded region · Asks you to shade an unbounded feasible region, evaluate the objective function at its corner points and test an open half-plane to see whether the optimum exists. · skeleton: constraint lines drawn and the unbounded feasible region shaded, with the dashed line of the objective function at its candidate value (1 1/2); corner points and the value of the objective function at each (1); the open half-plane beyond the candidate value has no point in common with the region, so the optimum is that value at its point, or has common points, so there is no optimum (1/2)
- MA-12-005 [VERIFIED] GRF · FAM-12-02 Graphical method · Write the constraints of a given feasible region · Asks you to read a shaded feasible region on a graph and write all the constraints on the decision variables that bound it. · skeleton: constraints of the two boundary lines written with their inequality signs (1 1/2); non-negativity constraint y >= 0 of the axis the region rests on (1/2)
- MA-12-006 [VERIFIED] GRF · FAM-12-04 Feasible regions · Shade the feasible region and find its corner points · Asks you to draw the lines of the given constraints, shade the feasible region they define and write or mark the coordinates of its corner points. · skeleton: constraint lines drawn and the feasible region shaded (1; 1 1/2 in 2025 MAIN); coordinates of the corner points written (1), or shading and corner points marked (1/2 in 2025 MAIN)
- MA-12-007 [VERIFIED] GRF · FAM-12-02 Graphical method · Find the optimum over a feasible region shown in a graph · Asks you to find the corner points of a feasible region shaded in a given figure, evaluate the objective function at each and state the optimum. · skeleton: corner points and the value of the objective function at each (1 1/2); optimum value stated (1/2)
- MA-12-008 [VERIFIED] NUM · FAM-12-05 Conditions on the objective function · Find a condition for the optimum to occur at two points · Asks you to equate the values of the objective function at two given points where its optimum occurs and find the relation between the unknowns. · skeleton: value of the objective function written at each of the two points (1 each, or 2 together); the two values equated and simplified to the relation between the unknowns (1)
- MA-12-009 [VERIFIED] MCQ · FAM-12-01 Formulation · Recall what the objective function of a linear programming problem is (MCQ) · Asks you to choose, from four options, the name, degree or meaning of the objective function of a linear programming problem. · skeleton: correct option from the key (1); no working is marked
- MA-12-010 [VERIFIED] MCQ · FAM-12-06 Corner point theorem · Recall where the optimum of a linear programming problem lies (MCQ) · Asks you to choose, from four options, where the optimum of the objective function lies, or that a bounded region gives both a maximum and a minimum. · skeleton: correct option from the key (1); no working is marked
- MA-12-011 [VERIFIED] MCQ · FAM-12-06 Corner point theorem · Recall when the optimum occurs at infinitely many points (MCQ) · Asks you to choose, from four options, how many points give the optimum when two corner points give the same optimal value. · skeleton: correct option from the key (1); no working is marked
- MA-12-012 [VERIFIED] AR · FAM-12-06 Corner point theorem · Judge a claim of an optimum at infinitely many points (A-R) · Asks you to judge a claim that a linear programming problem has its optimum at infinitely many points and whether the reason on two equal corner values explains it. · skeleton: correct option from the key (1); no working is marked
- MA-12-013 [VERIFIED] AR · FAM-12-06 Corner point theorem · Judge a statement on where the optimal solution lies (A-R) · Asks you to judge a statement on which points of the feasible region are optimal and whether the reason that the optimum lies at corner points explains it. · skeleton: correct option from the key (1); no working is marked
- MA-12-014 [VERIFIED] AR · FAM-12-03 Unbounded regions · Judge a minimum on an unbounded region by the half-plane test (A-R) · Asks you to judge a shaded feasible region and its minimum on an unbounded region and whether the reason that the open half-plane has no common point explains it. · skeleton: correct option from the key (1); no working is marked
- MA-12-015 [VERIFIED] AR · FAM-12-04 Feasible regions · Judge a statement on an empty feasible region (A-R) · Asks you to judge a statement that an empty feasible region gives no solution and whether the reason defining the feasible region explains it. · skeleton: correct option from the key (1); no working is marked
- MA-12-016 [VERIFIED] MCQ · FAM-12-04 Feasible regions · Identify the region a set of linear inequalities defines (MCQ) · Asks you to choose, from four options, the region, quadrant or half-plane that given linear inequalities define, or that the feasible region is empty. · skeleton: correct option from the key (1); no working is marked
- MA-12-017 [VERIFIED] MCQ · FAM-12-02 Graphical method · Identify the constraints of a shown feasible region (MCQ) · Asks you to choose, from four options, the non-trivial constraints that bound a feasible region shaded on a graph. · skeleton: correct option from the key (1); no working is marked
- MA-12-018 [VERIFIED] MCQ · FAM-12-02 Graphical method · Find the optimum at given corner points (MCQ) · Asks you to choose, from four options, the maximum or minimum of the objective function, or where it occurs, from given or readable corner points. · skeleton: correct option from the key (1); no working is marked
- MA-12-019 [VERIFIED] MCQ · FAM-12-05 Conditions on the objective function · Find an unknown coefficient of the objective function (MCQ) · Asks you to choose, from four options, the value of or relation between the objective function's coefficients from where its optimum occurs. · skeleton: correct option from the key (1); no working is marked
- MA-12-020 [VERIFIED] MCQ · FAM-12-01 Formulation · Recall the name of the constraints or the feasible region (MCQ) · Asks you to choose, from four options, the name of the restrictions on the decision variables or of the common region of all the constraints. · skeleton: correct option from the key (1); no working is marked

## Rows

### 2024-6512-Q28
- chapter 12 · topic T-12-02 · q_type GRF · marks_part - · q_marks 3 · 2024 MAIN · rel origin
- stem: Solve the following linear programming problem graphically : Maximise z = 5x + 4y subject to the constraints x + 2y >= 4; 3x + y <= 6; x + y <= 4; x, y >= 0
- givens: Maximise z = 5x + 4y; x + 2y >= 4; 3x + y <= 6; x + y <= 4; x, y >= 0
- unknown: maximum of z
- figure (region, demanded): Graph the candidate must draw to solve the LPP: boundary lines x + 2y = 4, 3x + y = 6 and x + y = 4 with x >= 0, y >= 0, and the feasible region bounded by them (corners follow from the constraints; not printed). · values: 
- printed scoring lines (marks): Max z = 5x + 4y. Correct graph (printed in the marks cell as "Correct graph - 1½"): lines 3x + y = 6, x + y = 4 and x + 2y = 4 labelled on a grid with axes X and Y (x ticks -1 to 5, y ticks -1 to 6); corner points A(0,2), B(0,4), C (1, 3), D(8/5, 6/5) marked with dots; region ABCD shaded [1.5] | Correct table (printed in the marks cell as "Correct table -1"): Corner Point and Z = 5x + 4y: A (0,2) 8; B (0,4) 16; C (1,3) 17; D (8/5, 6/5) 64/5 [1] | Maximum z = 17 at x = 1, y = 3 [0.5]

### 2024-6521-Q10
- chapter 12 · topic T-12-01 · q_type MCQ · marks_part - · q_marks 1 · 2024 MAIN · rel origin
- stem: The common region determined by all the constraints of a linear programming problem is called :
- unknown: name of the common region of all the constraints
- options: A) an unbounded region | B) an optimal region | C) a bounded region | D) a feasible region
- printed scoring lines (marks): (D) [1]

### 2024-6531-Q10
- chapter 12 · topic T-12-01 · q_type MCQ · marks_part - · q_marks 1 · 2024 MAIN · rel origin
- stem: The restrictions imposed on decision variables involved in an objective function of a linear programming problem are called :
- unknown: name of the restrictions on the decision variables of an LPP
- options: A) feasible solutions | B) constraints | C) optimal solutions | D) infeasible solutions
- printed scoring lines (marks): (B) [1]

### 2024-6531-Q17
- chapter 12 · topic T-12-02 · q_type MCQ · marks_part - · q_marks 1 · 2024 MAIN · rel origin
- stem: Of the following, which group of constraints represents the feasible region given below ? [figure]
- givens: feasible region F-2024-6531-01: hatched triangle bounded by the y-axis, the line 2x + y = 104 above and the line x + 2y = 76 below, closing where the two lines cross
- unknown: the constraints of the region
- options: A) x + 2y <= 76, 2x + y >= 104, x, y >= 0 | B) x + 2y <= 76, 2x + y <= 104, x, y >= 0 | C) x + 2y >= 76, 2x + y <= 104, x, y >= 0 | D) x + 2y >= 76, 2x + y >= 104, x, y >= 0
- figure (region, printed): LPP feasible region on axes labelled x and y, each with arrowheads at both ends, origin labelled O. Two straight lines with arrowheads at both ends: the steeper one labelled 2x + y = 104 along it, the flatter one labelled x + 2y = 76 along it; they cross in the first quadrant. Hatched triangle between the y-axis, the steeper line above and the flatter line below, closing at the crossing point. No coordinates, ticks or intercepts printed; the lines are not drawn to scale (intercept positions measured, not printed). · values: x + 2y = 76; 2x + y = 104; labels O, x, y
- printed scoring lines (marks): (C) [1]

### 2024-6541-Q30
- chapter 12 · topic T-12-02 · q_type GRF · marks_part - · q_marks 3 · 2024 MAIN · rel origin
- stem: Solve the following linear programming problem graphically : Maximise Z = 2x + 3y, subject to the constraints : x + y <= 6; x >= 2; y <= 3; x, y >= 0
- givens: Maximise Z = 2x + 3y; x + y <= 6; x >= 2; y <= 3; x, y >= 0
- unknown: maximum of Z
- figure (region, demanded): Graph the candidate must draw to solve the LPP: boundary lines x + y = 6, x = 2 and y = 3 with x >= 0, y >= 0, and the bounded feasible region (corners follow from the constraints; not printed). · values: 
- printed scoring lines (marks): On plotting the graph of x + y <= 6, x >= 2, y <= 3, & x >= 0, y >= 0 we get the following graph and common shaded region is the region ABCD. Correct graph (printed in the marks cell as "For correct Graph 1½"): lines x + y = 6, x = 2 and y = 3 with hatching on a grid (axis labels 0 and 5 on each axis); region ABCD with A, B, C, D labelled shaded [1.5] | Now, Corner points of the common shaded region are A(2,3), B(3,3), C(6,0) & D(2,0). Thus, correct table (printed in the marks cell as "For correct Table 1"): Corner points and Value of Z = 2x + 3y: A(2,3) 13; B(3,3) 15; C(6,0) 12; D(2,0) 4 [1] | So, Maximum Value of Z is 15 at x = 3, y = 3. [0.5]

### 2024-6543-Q30-i
- chapter 12 · topic T-12-02 · q_type NUM · marks_part - · q_marks 3 · 2024 MAIN · rel origin
- stem: (i) If Z = 3x - 4y be the objective function, then find the maximum value of Z.
- givens: corner points of the feasible region in figure F-2024-6543-01: O (0, 0), A (0, 8), B (4, 10), C (6, 8), D (6, 5), E (4, 0); Z = 3x - 4y
- unknown: maximum value of Z
- figure (region, printed): LPP feasible region on axes X and Y with arrowheads, origin labelled 0. Hatched hexagon 0, A, B, C, D, E: A on the Y-axis, segments A to B, B to C, C straight down to D, D to E on the X-axis, then along the X-axis back to 0 and up the Y-axis to A; A, B, C, D, E drawn as dots. Ticks 4, 8, 10, 11 on the Y-axis and 2, 4, 6, 8 on the X-axis. · values: Y-axis marks 4, 8, 10, 11; X-axis marks 2, 4, 6, 8; A (0, 8); B (4, 10); C (6, 8); D (6, 5); E (4, 0)
- printed scoring lines (marks): (i) Table corner points and Z = 3x - 4y: A(0,8) -> -32; B(4,10) -> -28; C(6,8) -> -14; D(6,5) -> -2; E(4,0) -> 12 (Maximum); O(0,0) -> 0; Maximum value of Z is 12 at E when x = 4, y = 0 [1.5]

### 2024-6552-Q35
- chapter 12 · topic T-12-02 · q_type GRF · marks_part - · q_marks 5 · 2024 MAIN · rel origin
- stem: Solve the following Linear Programming problem graphically : Maximise Z = 300x + 600y Subject to x + 2y <= 12; 2x + y <= 12; x + (5/4)y >= 5; x >= 0, y >= 0.
- givens: Maximise Z = 300x + 600y; x + 2y <= 12; 2x + y <= 12; x + (5/4)y >= 5; x >= 0, y >= 0
- unknown: maximum of Z
- figure (region, demanded): Graph the candidate must draw to solve the LPP: boundary lines x + 2y = 12, 2x + y = 12 and x + (5/4)y = 5 with x >= 0, y >= 0, and the feasible region bounded by them (corners follow from the constraints; not printed). · values: 
- printed scoring lines (marks): Correct graph (printed beside the graph): lines x + 2y = 12, 2x + y = 12 and x + (5/4)y = 5 labelled on axes X, X', Y (x ticks -5 to 15, y ticks -1 to 11, in steps of 1); corner points B(0,6), C(4,4), A(0,4), D(6,0), E(5,0) labelled; region ABCDE shaded [3.5] | Corner Points and Value of Z = 300x + 600y: A(0,4) Z = 2400; B(0,6) Z = 3600 (the ½ is printed beside the B(0,6) row of the table) [0.5] | C(4,4) Z = 3600; D(6,0) Z = 1800; E(5,0) Z = 1500 (the 1 is printed beside the E(5,0) row of the table); Max(Z) = 3600, at all points on the line segment BC (printed below the table with no mark of its own) [1]

### 2024-65B-Q30
- chapter 12 · topic T-12-02 · q_type NUM · marks_part - · q_marks 3 · 2024 MAIN · rel origin
- stem: The corner points of the feasible region determined by the system of linear constraints are A(0, 40), B(20, 40), C(60, 20) and D(60, 0). The objective function of the L.P.P. is z = 4x + 3y. Find the point of the feasible region at which the value of objective function is maximum and the point at which the value is minimum. Hence, find the maximum and the minimum values.
- givens: corner points A(0, 40), B(20, 40), C(60, 20), D(60, 0); z = 4x + 3y
- unknown: points of maximum and minimum of z; maximum and minimum values
- printed scoring lines (marks): Z = 4x + 3y; Table: Z_A = 120, Z_B = 200, Z_C = 300, Z_D = 240 [2] | Max Z = 300 at point C; Min Z = 120 at point A (printed in one brace with one mark) [1]
