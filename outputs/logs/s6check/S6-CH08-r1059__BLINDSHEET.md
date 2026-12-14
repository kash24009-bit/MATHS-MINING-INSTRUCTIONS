# S6-CH08-r1059 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 15; sample 8 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

Decide each row's code by MAT-10's pattern test (§3.1 to §3.4): pick the one code below whose scoring skeleton a student who has mastered it would use to score full marks on this row with no new idea. If no code passes, write NEW and describe the pattern.
The decisions already made are hidden on purpose; do not open j/CLASSIFY.csv, work/, work/done/ or any S6 file.

## Codebook (chapters 08; VERIFIED codes; DRAFT seeds listed for reference only, never to be chosen)
- MA-08-001 [VERIFIED] NUM · FAM-08-01 Area under curves · Find the area under a curve between given limits · Asks you to set up and evaluate the integral that gives the area between a curve and an axis. · skeleton: correct figure of the region, when the scheme credits one (1/2 to 2); curve identified and the region between the curve, the axis and the given lines described (0 to 1/2); area written as the integral of y in x, or of x in y, between the given limits (1 to 2); antiderivative substituted at the limits (1 to 1 1/2); area in square units (1)
- MA-08-002 [VERIFIED] NUM · FAM-08-01 Area under curves · Find the area enclosed by a circle, parabola or ellipse · Asks you to find the area of a standard curve or a part of it using symmetry and integration. · skeleton: correct sketch of the curve, when the scheme credits one (1/2 to 1 1/2); equation in standard form and y written as a function of x (0 to 1); area written by symmetry as a multiple of the integral over one quadrant or between the given lines (1/2 to 2); standard antiderivative substituted at the limits (1/2 to 1 1/2); area in square units (1/2 to 1)
- MA-08-003 [DRAFT] GRF · FAM-08-01 Area under curves · Sketch the region and set up the integral for an area · Asks you to draw the region bounded by the given lines and curves and write the integral for its area. · skeleton: sketch with points of intersection; integral
- MA-08-004 [VERIFIED] NUM · FAM-08-01 Area under curves · Find the area of the region between a curve and a line · Asks you to sketch the region bounded by a curve and a line, find their points of intersection, and integrate the difference of the two functions between them. · skeleton: correct figure of the curve and the line with the region between them shaded (1); curve and line identified and their points of intersection found (1); area written as the integral of the upper function minus the lower between the intersection points (1); antiderivative substituted at the limits (1); area in square units (1)
- MA-08-005 [VERIFIED] NUM · FAM-08-02 Areas split into parts at a crossing or corner · Find an area where part of the region lies below the x-axis · Asks you to find where the curve or line meets the x-axis, integrate each part separately and count the part below the axis as positive. · skeleton: correct graph with the region shaded (1 to 2); area split at the point where the curve meets the x-axis, the part below the axis taken with a minus sign or a modulus (1 to 2); each part integrated and evaluated at its limits (1 to 2); total area in square units (1 to 2)
- MA-08-006 [VERIFIED] MCQ · FAM-08-02 Areas split into parts at a crossing or corner · Find an area lying partly below the x-axis (MCQ) · Asks you to choose, from four options, the area of a region lying wholly or partly below the x-axis, counting that part as positive. · skeleton: correct option from the key (1); no working is marked
- MA-08-007 [VERIFIED] NUM · FAM-08-02 Areas split into parts at a crossing or corner · Find the area under a modulus function between given lines · Asks you to sketch a modulus function, open the modulus on each side of its corner and add the two integrals between the given lines. · skeleton: correct graph of the modulus function with the region shaded (1 to 2); modulus opened on each side of its corner and the area written as a sum of integrals, or twice one by symmetry (1/2 to 2); each integral evaluated at its limits (1/2 to 1); area (1/2 to 2)
- MA-08-008 [VERIFIED] NUM · FAM-08-02 Areas split into parts at a crossing or corner · Find an area whose upper boundary changes where two curves meet · Asks you to find where two curves meet and split the area at that point, each part lying under its own curve, then add the parts. · skeleton: correct graph (1); equations of the curves written and their meeting point found (0 to 1 1/2); area written as a sum of integrals split at the meeting point, each under its own curve (1 to 2); antiderivatives evaluated at the limits (1); area in square units (1/2 to 1)
- MA-08-009 [VERIFIED] NUM · FAM-08-01 Area under curves · Find the line that divides a region into two equal areas · Asks you to write the area up to an unknown line as an integral, set it equal to half the whole region, and solve for the line. · skeleton: figure of the region with the dividing line, with no mark of its own, and the two areas written as integrals and set equal (2); both sides integrated and evaluated at their limits (2); value of the unknown (1)
- MA-08-010 [VERIFIED] NUM · FAM-08-01 Area under curves · Find the intercepts of a boundary and its triangle area by integration · Asks you to read where a boundary meets the axes from the case, write the line through those points and integrate it for the triangle area. · skeleton: coordinates of the points on the axes (1); equation of the line through them and the area written as its integral (1/2); area (1/2)
- MA-08-011 [VERIFIED] MCQ · FAM-08-01 Area under curves · Find the area under a curve between given limits (MCQ) · Asks you to choose, from four options, the area between a simple curve or line and an axis between given limits. · skeleton: correct option from the key (1); no working is marked
- MA-08-012 [VERIFIED] MCQ · FAM-08-01 Area under curves · Find the area of a circle or ellipse or part (MCQ) · Asks you to choose, from four options, the area of a circle or ellipse, or of one quadrant of it. · skeleton: correct option from the key (1); no working is marked
- MA-08-013 [VERIFIED] MCQ · FAM-08-01 Area under curves · Choose the integral that gives the area of a region (MCQ) · Asks you to choose, from four integrals, the one that gives the area of a described or shaded region, using vertical or horizontal strips. · skeleton: correct option from the key (1); no working is marked
- MA-08-014 [VERIFIED] NUM · FAM-08-03 Curves and lines set up before an area · Write y as a function of x from a circle or ellipse · Asks you to solve the equation of a circle or ellipse for y, giving the root needed for the area. · skeleton: y written in terms of x, with the positive root or both roots, for each curve (1 for one curve; 1/2 for each of two)
- MA-08-015 [VERIFIED] NUM · FAM-08-03 Curves and lines set up before an area · Write the equation of a boundary line through two given points · Asks you to write the equation of a side of a region from the two corner points the case gives. · skeleton: equation of the line (1)
- MA-08-016 [VERIFIED] GRF · FAM-08-03 Curves and lines set up before an area · Draw the given curves on one labelled diagram · Asks you to draw the curves of the case on one pair of axes, with their centres and axis crossings marked. · skeleton: diagram of the curves on labelled axes with their axis crossings marked (1)

## Rows

### 2024-6511-Q34
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 5 · 2024 MAIN · rel origin
- stem: Using integration, find the area of the ellipse x^2/16 + y^2/4 = 1, included between the lines x = -2 and x = 2.
- givens: ellipse x^2/16 + y^2/4 = 1; lines x = -2 and x = 2
- unknown: area of the ellipse between x = -2 and x = 2, by integration
- printed scoring lines (marks): Correct graph (printed in the marks cell as "Correct graph-1"): the ellipse on axes X and Y (x ticks -4 to 5, y ticks -2 to 4), crossing the x-axis at -4 and 4 and the y-axis at 2 and -2, the region inside it between the vertical lines at x = -2 and x = 2 shaded [1] | Area = 4 int_0^2 y dx [1] | = 4[(1/2) int_0^2 sqrt(4^2 - x^2) dx] = 2[(x/2) sqrt(4^2 - x^2) + 8 sin^-1 (x/4)]_0^2 [2] | = 2[sqrt(12) + 8pi/6] = 4 sqrt(3) + 8pi/3 [1]

### 2024-6521-Q35
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 5 · 2024 MAIN · rel origin
- stem: If A_1 denotes the area of region bounded by y^2 = 4x, x = 1 and x-axis in the first quadrant and A_2 denotes the area of region bounded by y^2 = 4x, x = 4, find A_1 : A_2.
- givens: A_1 the area bounded by y^2 = 4x, x = 1 and the x-axis in the first quadrant; A_2 the area bounded by y^2 = 4x, x = 4
- unknown: A_1 : A_2
- printed scoring lines (marks): Correct graph (printed 2 beside the figure, with no words): parabola y^2 = 4x with the vertical lines x = 1 and x = 4 labelled; points O, A (on the x-axis at x = 1), B and C (on x = 1), D and E (on x = 4) marked with dots; region OABO cross-hatched, the region between y^2 = 4x and x = 4 (ODEO, both sides of the x-axis) hatched; x ticks -5 to 13, y ticks -6 to 4 [2] | A_1 = Area (region OABO) = int_0^1 2 sqrt(x) dx = 2[x^(3/2)/(3/2)]_0^1 = 4/3 [1] | A_2 = Area (region ODEO) = 2 int_0^4 2 sqrt(x) dx = 4 x (2/3)[2^3] = 64/3 [1] | A_1 : A_2 = 4/3 : 64/3 = 1 : 16 [1]

### 2024-6531-Q34
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 5 · 2024 MAIN · rel origin
- stem: Using integration, find the area of the region enclosed between the circle x^2 + y^2 = 16 and the lines x = -2 and x = 2.
- givens: x^2 + y^2 = 16; x = -2; x = 2
- unknown: area enclosed between the circle and the two lines
- printed scoring lines (marks): Correct figure (printed in the marks cell as "For correct figure 1 mark"): the circle on a grid with integer tick labels on both axes and the point (4,0) labelled, the vertical lines x = -2 and x = 2 labelled, the region inside the circle between them shaded [1] | Required area = 4 int_0^2 sqrt(16 - x^2) dx [1] | = 4[(x/2) sqrt(16 - x^2) + 8 sin^-1 (x/4)]_0^2 [2] | = 8 sqrt(3) + 16 pi/3 [1]

### 2024-6533-Q35
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 5 · 2024 MAIN · rel origin
- stem: Using integration, find the area of the region enclosed between the curve y = sqrt(4 - x^2) and the lines x = -1, x = 1 and the x-axis.
- givens: y = sqrt(4 - x^2); x = -1; x = 1; x-axis
- unknown: area enclosed between the curve, the two lines and the x-axis
- printed scoring lines (marks): Correct figure (printed in the marks cell as "For correct figure 1 mark"): the curve y = sqrt(4 - x^2) (the upper half of the circle) on a grid with x ticks -2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2 and y ticks 0.5, 1, 1.5, 2, the vertical lines x = -1 and x = 1 labelled, points A, B, C, D, E marked, the region under the curve between x = -1 and x = 1 shaded [1] | Required area = 2 int_0^1 sqrt(4 - x^2) dx [1] | = 2[(x/2) sqrt(4 - x^2) + 2 sin^-1 (x/2)]_0^1 [2] | = sqrt(3) + 2pi/3 [1]

### 2024-6551-Q13
- chapter 08 · topic T-08-01 · q_type MCQ · marks_part - · q_marks 1 · 2024 MAIN · rel origin
- stem: Area of the region bounded by curve y^2 = 4x and the X-axis between x = 0 and x = 1 is :
- givens: curve y^2 = 4x; X-axis; x = 0 and x = 1
- unknown: area of the region
- options: A) 2/3 | B) 8/3 | C) 3 | D) 4/3
- printed scoring lines (marks): (D) [1]

### 2024-6551-Q33
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 5 · 2024 MAIN · rel origin
- stem: Find the area of the region bounded by the curve 4x^2 + y^2 = 36 using integration.
- givens: curve 4x^2 + y^2 = 36
- unknown: area of the region bounded by the ellipse, by integration
- printed scoring lines (marks): The given equation can be written as: x^2/9 + y^2/36 = 1, which is an ellipse. Correct Graph (printed beside the graph): the ellipse on axes X, X', Y, Y' with origin O (ticks -7 to 7 on both axes), crossing the x-axis at -3 and 3 and the y-axis at 6 and -6, the part in the first quadrant hatched (the first sentence is printed with no mark of its own) [1] | Area of the region bounded by the curve = 4 x (6/3) int_0^3 sqrt(9 - x^2) dx [1.5] | = 8[(x/2) sqrt(9 - x^2) + (9/2) sin^-1 (x/3)]_0^3 [1.5] | = 18 pi [1]

### 2024C-65S1-Q33A
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 5 · 2024 COMPT · rel origin
- stem: (a) Using integration, find the area of the region bounded by the curve y = sqrt(4 - x^2), the lines x = -sqrt(2) and x = sqrt(3) and the x-axis.
- givens: y = sqrt(4 - x^2); x = -sqrt(2); x = sqrt(3); x-axis
- unknown: area of the region
- printed scoring lines (marks): Correct Graph (printed beside the graph): the semicircle y = sqrt(4 - x^2) on axes X'X and YY' (x ticks -3 to 3 by 0.5, y ticks -0.5 to 3 by 0.5), vertical lines labelled x = -sqrt(2) and x = sqrt(3), the region under the arc between them hatched [1] | Area of the region bounded by the curve = int_(-sqrt(2))^(sqrt(3)) sqrt(4 - x^2) dx [1.5] | = [(x/2) sqrt(4 - x^2) + 2 sin^-1 (x/2)]_(-sqrt(2))^(sqrt(3)) [1.5] | = sqrt(3)/2 + 2 . pi/3 + 1 + 2 . pi/4 = sqrt(3)/2 + 1 + 7pi/6 [1]

### 2024C-65S1-Q33B
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 5 · 2024 COMPT · rel origin
- stem: (b) Using integration, evaluate the area of the region bounded by the curve y = x^2, the lines y = 1 and y = 3 and the y-axis.
- givens: y = x^2; y = 1; y = 3; y-axis
- unknown: area of the region
- printed scoring lines (marks): Correct Graph (printed beside the graph): the parabola y = x^2 with the horizontal lines y = 1 and y = 3 on axes X'X and the y-axis (its upper end labelled Y' as printed; x ticks -6 to 5, y ticks 1 to 5), the region between y = 1 and y = 3 from the y-axis to the right branch of the parabola hatched (first quadrant only) [1] | Area of the region bounded by the curve = int_1^3 sqrt(y) dy [2] | = [2y^(3/2)/3]_1^3 = (2/3)(3 sqrt(3) - 1) [2]
