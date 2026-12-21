# S6-CH12-r1236 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 31; sample 8 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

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
- MA-12-016 [VERIFIED] MCQ · FAM-12-04 Feasible regions · Identify the region a set of linear inequalities defines (MCQ) · Asks you to choose, from four options, the region or half-plane given inequalities define, a point in it, its count of corner points or solutions, or that it is empty. · skeleton: correct option from the key (1); no working is marked
- MA-12-017 [VERIFIED] MCQ · FAM-12-02 Graphical method · Identify the constraints of a shown feasible region (MCQ) · Asks you to choose, from four options, the non-trivial constraints that bound a feasible region shaded on a graph. · skeleton: correct option from the key (1); no working is marked
- MA-12-018 [VERIFIED] MCQ · FAM-12-02 Graphical method · Find the optimum at given corner points (MCQ) · Asks you to choose, from four options, the maximum or minimum of the objective function, or where it occurs, from given or readable corner points. · skeleton: correct option from the key (1); no working is marked
- MA-12-019 [VERIFIED] MCQ · FAM-12-05 Conditions on the objective function · Find an unknown coefficient of the objective function (MCQ) · Asks you to choose, from four options, the value of or relation between the objective function's coefficients from where its optimum occurs. · skeleton: correct option from the key (1); no working is marked
- MA-12-020 [VERIFIED] MCQ · FAM-12-01 Formulation · Recall the name of the constraints or the feasible region (MCQ) · Asks you to choose, from four options, the name of the restrictions on the decision variables or of the common region of all the constraints. · skeleton: correct option from the key (1); no working is marked

## Rows

### 2023-6512-Q27
- chapter 12 · topic T-12-02 · q_type GRF · marks_part - · q_marks 3 · 2023 MAIN · rel origin
- stem: Solve the following linear programming problem graphically : Maximize P = 100x + 5y subject to the constraints x + y <= 300, 3x + y <= 600, y <= x + 200, x, y >= 0.
- givens: Maximize P = 100x + 5y; x + y <= 300; 3x + y <= 600; y <= x + 200; x, y >= 0
- unknown: maximum of P
- figure (region, demanded): Graph the candidate must draw to solve the LPP: boundary lines x + y = 300, 3x + y = 600 and y = x + 200 with x >= 0, y >= 0, and the feasible region bounded by them (corners follow from the constraints; not printed). · values: 
- printed scoring lines (marks): Correct Graph (drawn at the top of p9): lines x + y = 300, 3x + y = 600 and the line through (0, 200) and (50, 250), labelled "y=x+100" (sic; y = x + 200, as read on the low-resolution embedded graph), on axes with x ticks 0, 100, 200, 300, 400 and y ticks 100, 200, 300; corner points (0, 0), (200, 0), (150, 150), (50, 250), (0, 200) labelled; the pentagon between them shaded [2] | Corner points and Value of Z = 100x + 5y: (0, 0) 0; (200, 0) 20000 -> Maximum; (150, 150) 15750; (50, 250) 6250; (0, 200) 1000 [1]

### 2023-6521-Q17
- chapter 12 · topic T-12-02 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: The objective function Z = ax + by of an LPP has maximum value 42 at (4, 6) and minimum value 19 at (3, 2). Which of the following is true ?
- givens: Z = ax + by; maximum 42 at (4, 6); minimum 19 at (3, 2)
- unknown: a, b
- options: A) a = 9, b = 1 | B) a = 5, b = 2 | C) a = 3, b = 5 | D) a = 5, b = 3
- printed scoring lines (marks): (C) [1]

### 2023-6522-Q29
- chapter 12 · topic T-12-02 · q_type GRF · marks_part - · q_marks 3 · 2023 MAIN · rel origin
- stem: Solve the following linear programming problem graphically : Maximize : Z = x + 2y subject to constraints : x + 2y >= 100, 2x - y <= 0, 2x + y <= 200, x >= 0, y >= 0.
- givens: Maximize Z = x + 2y; x + 2y >= 100; 2x - y <= 0; 2x + y <= 200; x >= 0, y >= 0
- unknown: maximum of Z and where it occurs
- figure (region, demanded): Graph the candidate must draw to solve the LPP: boundary lines x + 2y = 100, 2x - y = 0 and 2x + y = 200 with x >= 0, y >= 0, and the feasible region bounded by them (corners follow from the constraints; not printed). · values: 
- printed scoring lines (marks): Correct Graph (printed: lines X + 2Y = 100, 2X - Y = 0 and 2X + Y = 200 on axes ticked every 50, x from -150 to 200 and y from -50 to 200; the shaded feasible region with corners A(0, 200), B(0, 50), C(20, 40), D(50, 100)) [2] | Corner points / Value of Z: A(0, 200) 400 (Max); B(0, 50) 100; C(20, 40) 100; D(50, 100) 250; Min(Z) = 400 at x = 0; y = 200 (sic; Max(Z) = 400 at x = 0, y = 200, as the table marks it and the problem maximises Z) [1]

### 2023-6523-Q26
- chapter 12 · topic T-12-02 · q_type GRF · marks_part - · q_marks 3 · 2023 MAIN · rel origin
- stem: Solve the following Linear Programming problem graphically : Maximize : Z = 3x + 3.5y subject to constraints : x + 2y >= 240, 3x + 1.5y >= 270, 1.5x + 2y <= 310, x >= 0, y >= 0.
- givens: Maximize Z = 3x + 3.5y; x + 2y >= 240; 3x + 1.5y >= 270; 1.5x + 2y <= 310; x >= 0, y >= 0
- unknown: maximum of Z and where it occurs
- figure (region, demanded): Graph the candidate must draw to solve the LPP: boundary lines x + 2y = 240, 3x + 1.5y = 270 and 1.5x + 2y = 310 with x >= 0, y >= 0, and the feasible region bounded by them (corners follow from the constraints; not printed). · values: 
- printed scoring lines (marks): Correct Graph (printed: lines x + 2y = 240, 3x + 1.5y = 270 and 1.5x + 2y = 310 on axes ticked every 20, x from -20 to 260 and y from -20 to 200; the shaded feasible region with corners A(40, 100), B(140, 50), C(20, 140)) [2] | Corner points / Value of Z: A(40, 100) 470; B(140, 50) 595 (Max); C(20, 140) 550; Max(Z) = 595 at x = 140; y = 50 [1]

### 2023-6541-Q15
- chapter 12 · topic T-12-02 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: The solution set of the inequation 3x + 5y < 7 is :
- givens: 3x + 5y < 7
- unknown: solution set
- options: A) whole xy-plane except the points lying on the line 3x + 5y = 7. | B) whole xy-plane along with the points lying on the line 3x + 5y = 7. | C) open half plane containing the origin except the points of line 3x + 5y = 7. | D) open half plane not containing the origin.
- printed scoring lines (marks): (c) [1]

### 2023-6551-Q34
- chapter 12 · topic T-12-02 · q_type GRF · marks_part - · q_marks 5 · 2023 MAIN · rel origin
- stem: Solve the following Linear Programming Problem graphically : Maximize : P = 70x + 40y subject to : 3x + 2y <= 9, 3x + y <= 9, x >= 0, y >= 0
- givens: maximise P = 70x + 40y; 3x + 2y <= 9; 3x + y <= 9; x >= 0, y >= 0
- unknown: maximum of P and where it occurs
- figure (region, demanded): Graph the candidate must draw to solve the LPP: boundary lines 3x + 2y = 9 and 3x + y = 9 with x >= 0, y >= 0, and the feasible region bounded by them (corners follow from the constraints; not printed). · values: 
- printed scoring lines (marks): Graph: lines 3x + 2y = 9 and 3x + y = 9 with A = (0, 9), B = (0, 4.5), C = (3, 0), O = (0, 0); feasible region OBC shaded; 3 for correct figure and shading [3] | Corner Points | Value of P: O(0, 0) 0; B(0, 4.5) 180; C(3, 0) 210 -> Max Value [1.5] | Maximum value of P = 210 at x = 3 and y = 0 [0.5]

### 2023-65B-Q16
- chapter 12 · topic T-12-02 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: The solution set of the inequation 2x + y >= 5 is :
- givens: 2x + y >= 5
- unknown: solution set
- options: A) half plane that contains the origin | B) open half plane not containing the origin and not containing the points on the line 2x + y = 5. | C) whole xy-plane except the points lying on the line 2x + y = 5. | D) open half plane not containing the origin, but containing the points on the line 2x + y = 5.
- printed scoring lines (marks): (d) [1]

### 2023C-65C2-Q31
- chapter 12 · topic T-12-02 · q_type GRF · marks_part - · q_marks 3 · 2023 COMPT · rel origin
- stem: Solve the following Linear Programming Problem graphically: Maximise z = 10x + 15y subject to the constraints : 3x + 2y <= 50, x + 4y >= 20, x >= 8, y >= 0
- givens: Maximise z = 10x + 15y; 3x + 2y <= 50; x + 4y >= 20; x >= 8, y >= 0
- unknown: maximum of z
- figure (region, demanded): Graph the candidate must draw to solve the LPP: boundary lines 3x + 2y = 50, x + 4y = 20 and x = 8 with y >= 0, and the bounded feasible region between them (corners follow from the constraints; not printed). · values: 
- printed scoring lines (marks): Correct graph 1 mark: lines 3x + 2y = 50, x + 4y = 20 and x = 8 on squared axes x (-2 to 20) and y (-2 to 14); corner points A(8, 3), B(16, 1) and C(8, 13) marked; the bounded feasible region, the triangle ABC, shaded [1] | Corner Point | z = 10x + 15y: A(8, 3) 125; B(16, 1) 175; C(8, 13) 275 (printed "1 ½") [1.5] | z_max is 275 when x = 8, y = 13 [0.5]
