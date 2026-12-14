# S6-CH12-r1103 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 64; sample 8 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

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

## Rows

### 2025-6521-Q20
- chapter 12 · topic T-12-02 · q_type AR · marks_part - · q_marks 1 · 2025 MAIN · rel origin
- stem: Assertion (A): Every point of the feasible region of a Linear Programming Problem is an optimal solution. Reason (R): The optimal solution for a Linear Programming Problem exists only at one or more corner point(s) of the feasible region.
- givens: Assertion: every point of the feasible region of an LPP is an optimal solution; Reason: the optimal solution of an LPP exists only at one or more corner point(s) of the feasible region
- unknown: truth of A and R and whether R explains A
- printed scoring lines (marks): (D) [1]

### 2025-6541-Q18
- chapter 12 · topic T-12-02 · q_type MCQ · marks_part - · q_marks 1 · 2025 MAIN · rel origin
- stem: The corner points of the feasible region of a Linear Programming Problem are (0, 2), (3, 0), (6, 0), (6, 8) and (0, 5). If Z = ax + by; (a, b > 0) be the objective function, and maximum value of Z is obtained at (0, 2) and (3, 0), then the relation between a and b is :
- givens: corner points (0, 2), (3, 0), (6, 0), (6, 8), (0, 5); Z = ax + by, a, b > 0; maximum of Z at (0, 2) and (3, 0)
- unknown: relation between a and b
- options: A) a = b | B) a = 3b | C) b = 6a | D) 3a = 2b
- printed scoring lines (marks): (D) [1]

### 2025-6561-Q14
- chapter 12 · topic T-12-02 · q_type MCQ · marks_part - · q_marks 1 · 2025 MAIN · rel origin
- stem: For a Linear Programming Problem (LPP), the given objective function is Z = x + 2y. The feasible region PQRS determined by the set of constraints is shown as a shaded region in the graph. [figure] (Note : The figure is not to scale) P = (3/13, 24/13), Q = (3/2, 15/4), R = (7/2, 3/4), S = (18/7, 2/7) Which of the following statements is correct ?
- givens: Z = x + 2y; feasible region PQRS shaded in graph F-2025-6561-02; P = (3/13, 24/13), Q = (3/2, 15/4), R = (7/2, 3/4), S = (18/7, 2/7)
- unknown: the correct statement about the extreme values of Z
- options: A) Z is minimum at S(18/7, 2/7) | B) Z is maximum at R(7/2, 3/4) | C) (Value of Z at P) > (Value of Z at Q) | D) (Value of Z at Q) < (Value of Z at R)
- figure (region, printed): Axes x and y with origin O. Four unlabelled lines with arrowheads: one rising through P and Q, one falling through P and S, one falling through Q and R, one rising through S and R; the quadrilateral PQRS between them is hatched, dots at P, Q, R, S. No line equation printed; note printed: the figure is not to scale. · values: P(3/13, 24/13); Q(3/2, 15/4); R(7/2, 3/4); S(18/7, 2/7); O; x; y
- printed scoring lines (marks): (A) [1]

### 2025-6561-Q15
- chapter 12 · topic T-12-02 · q_type MCQ · marks_part - · q_marks 1 · 2025 MAIN · rel origin
- stem: In a Linear Programming Problem (LPP), the objective function Z = 2x + 5y is to be maximised under the following constraints : x + y <= 4, 3x + 3y >= 18, x, y >= 0 Study the graph and select the correct option. [figure] (Note : The figure is not to scale) The solution of the given LPP :
- givens: maximise Z = 2x + 5y subject to x + y <= 4, 3x + 3y >= 18, x, y >= 0; graph F-2025-6561-03
- unknown: where the solution of the LPP lies
- options: A) lies in the shaded unbounded region. | B) lies in Delta AOB. | C) does not exist. | D) lies in the combined region of Delta AOB and unbounded shaded region.
- figure (region, printed): Axes X'X and Y'Y meeting at O. Line 3x + 3y = 18 meets the Y-axis at P and the X-axis at Q, hatched with horizontal strokes on its side away from O; line x + y = 4 meets the Y-axis at A and the X-axis at B, hatched with slanted strokes on its side towards O, the hatching running on past both axes. Dots at P, A, B, Q; note printed: the figure is not to scale. · values: 3x + 3y = 18; x + y = 4; P; Q; A; B; O; X, X', Y, Y'
- printed scoring lines (marks): (C) [1]

### 2026-6511-Q17
- chapter 12 · topic T-12-02 · q_type MCQ · marks_part - · q_marks 1 · 2026 MAIN · rel origin
- stem: The feasible region of a linear programming problem with objective function Z = 5x + 7y is shown below : [figure] The maximum value of Z - minimum value of Z is
- givens: Z = 5x + 7y; feasible region F-2026-6511-01 with dots at (0, 2), (3, 4) and (7, 0), and the origin O
- unknown: max Z - min Z over the region
- options: A) 8 | B) 29 | C) 35 | D) 43
- figure (region, printed): LPP feasible region on axes with arrowheads on the positive x- and y-axes, origin labelled 0; x-axis ticks 1 to 7, y-axis ticks 1 and 2. Vertically hatched quadrilateral: from the dot at y = 2 on the y-axis a rising edge to the dot labelled (3, 4), a falling edge to the dot at x = 7 on the x-axis, then along both axes back to O (no dot at O). No edge equations printed. · values: (3, 4); x-axis ticks 1, 2, 3, 4, 5, 6, 7; y-axis ticks 1, 2; origin 0
- printed scoring lines (marks): (D) [1]

### 2026C-6571-Q24
- chapter 12 · topic T-12-02 · q_type GRF · marks_part - · q_marks 2 · 2026 COMPT · rel origin
- stem: For an LPP with constraints 2x + y <= 70, x + y <= 40, x, y >= 0, shade the feasible region on the graph and write the coordinates of its corner points.
- givens: 2x + y <= 70; x + y <= 40; x, y >= 0
- unknown: feasible region and the coordinates of its corner points
- figure (region, demanded): Graph the candidate must draw: boundary lines 2x + y = 70 and x + y = 40 on the axes, the feasible region satisfying 2x + y <= 70, x + y <= 40, x, y >= 0 shaded, and the coordinates of its corner points written. · values: 
- printed scoring lines (marks): Graph (printed with no words beside its mark): two unlabelled lines, one through (0, 70) and (35, 0), one through (0, 40) and (40, 0), arrowed past both axes; region bounded by the y-axis from 0 to (0, 40), the second line down to B (30, 10), the first line down to C (35, 0) and the x-axis hatched; labels y, x, 0, (0, 70), A just above (0, 40), (0, 40) and (40, 0) with dots, B (30, 10), C, (35, 0); text 'Feasible region ABCO' [1] | Corner Points are (0, 0), (35, 0), (30, 10), (0, 40) [1]

### 2026C-6571-Q31
- chapter 12 · topic T-12-02 · q_type GRF · marks_part - · q_marks 3 · 2026 COMPT · rel origin
- stem: Solve the following Linear Programming Problem graphically : Minimize Z = 4x + y subject to x + y >= 3, x + 2y >= 4, x, y >= 0.
- givens: minimise Z = 4x + y; x + y >= 3; x + 2y >= 4; x, y >= 0
- unknown: minimum of Z and the point where it occurs
- figure (region, demanded): Graph the candidate must draw to solve the LPP: boundary lines x + y = 3 and x + 2y = 4 on the axes, the unbounded feasible region satisfying x + y >= 3, x + 2y >= 4, x, y >= 0 shaded, its corner points, and Z = 4x + y evaluated at them. · values: 
- printed scoring lines (marks): For correct graph and shading (printed in the marks cell with the 1½; no step labels printed for Q31): axes x, y, origin 0; line x + 2y = 4 through (0, 2) and (4, 0), line x + y = 3 through (0, 3) and (3, 0), dashed line 4x + y = 3 through (3/4, 0); unbounded feasible region hatched above both lines, labelled 'unbounded feasible region', with corners A at (0, 3), B (2, 1) and C at (4, 0); label Z = 4x + y [1.5] | For correct table (printed in the marks cell with the 1): Corner Point | Value of Z = 4x + y: A(0,3) 3; B(2,1) 9; C(4,0) 16 [1] | Since half plane 4x + y < 3 has no common point with the feasible region, so Z_min = 3 at (0,3) [0.5]

### 2026C-65B7-Q31
- chapter 12 · topic T-12-02 · q_type NUM · marks_part - · q_marks 3 · 2026 COMPT · rel origin
- stem: Determine the maximum and the minimum values of Z = 4x + 3y, if the feasible region for an LPP is a bounded region with corner points, A(25, 0), B(16, 16) and C(0, 24).
- givens: Z = 4x + 3y; bounded feasible region with corner points A(25, 0), B(16, 16) and C(0, 24)
- unknown: maximum and minimum values of Z
- printed scoring lines (marks): Here Z_A = 100, Z_B = 112, Z_C = 72 [1] | So, maximum value of Z = 112 at B(16,16) [1] | and minimum value of Z = 72 at C(0,24) [1]
