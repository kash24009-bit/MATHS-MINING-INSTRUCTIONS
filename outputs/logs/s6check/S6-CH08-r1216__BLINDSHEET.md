# S6-CH08-r1216 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 18; sample 8 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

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
- MA-08-017 [VERIFIED] NUM · FAM-08-02 Areas split into parts at a crossing or corner · Find the area of a triangle using integration · Asks you to find the vertices or the side equations of a triangle, split its area at a vertex and add or subtract the integrals under its sides. · skeleton: correct figure of the triangle (1); vertices found by solving the side equations, or side equations written from the given vertices (1 to 3); area written as integrals under the sides split at a vertex, added and subtracted (0 to 2); antiderivatives evaluated at the limits (0 to 1); value of the area (1/2 to 1)

## Rows

### 2023-6512-Q33
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 5 · 2023 MAIN · rel origin
- stem: Find the area of the region {(x, y) : x^2 + y^2 <= 1 <= x + y}, using integration.
- givens: region {(x, y) : x^2 + y^2 <= 1 <= x + y}
- unknown: area of the region
- printed scoring lines (marks): Correct figure: circle with centre O and radius 1 and the line through (0, 1) and (1, 0) (no equations printed on the figure), meeting at (0, 1) and (1, 0); axes with ticks at -0.5 and 0.5 on both axes; the segment between the chord and the arc in the first quadrant shaded [1.5] | x coordinates of point of intersection are 1, 0 [0.5] | Required area = int_0^1 sqrt(1 - x^2) dx - int_0^1 (1 - x) dx [1.5] | = [(x/2) sqrt(1 - x^2) + (1/2) sin^-1 x] |_0^1 + [(1 - x)^2/2] |_0^1 [1] | = pi/4 - 1/2 [0.5]

### 2023-6513-Q34
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 5 · 2023 MAIN · rel origin
- stem: Find the area of the region bounded by the lines y = 4x + 5, x + y = 5 and 4y = x + 5, using integration.
- givens: lines y = 4x + 5, x + y = 5 and 4y = x + 5
- unknown: area of the region
- printed scoring lines (marks): Correct Figure: three lines (no equations printed on the figure) on axes with x ticks -2, -1, 0, 1, 2, ..., 12 and y ticks 1 to 9; vertices A, B, C labelled with no coordinates; the triangle ABC shaded [1] | Vertices are A(0, 5), B(-1, 1), C(3, 2) [1.5] | Required area = int_(-1)^0 (4x + 5) dx + int_0^3 (5 - x) dx - int_(-1)^3 (x + 5)/4 dx [1] | = (4x + 5)^2/8 |_(-1)^0 + (5 - x)^2/(-2) |_0^3 - (x + 5)^2/8 |_(-1)^3 [1] | = 3 + 21/2 - 6 = 15/2 [0.5]

### 2023-6541-Q33
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 5 · 2023 MAIN · rel origin
- stem: Using integration, find the area of the region bounded by the parabola y^2 = 4ax and its latus rectum.
- givens: parabola y^2 = 4ax; its latus rectum
- unknown: area of the region
- printed scoring lines (marks): Figure (printed: parabola y^2 = 4ax with vertex O, axes X and Y, the vertical line x = a marked "Latus Rectum", the region between the parabola and x = a shaded; one mark beside the figure) [1] | Required area = 2 int_0^a 2 sqrt(ax) dx [1.5] | = 4 sqrt(a) int_0^a sqrt(x) dx [0.5] | = 4 sqrt(a) | 2x^(3/2)/3 |_0^a [1] | = (8/3) a sqrt(a) sqrt(a) = (8/3) a^2 (the first line is printed with no mark of its own) [1]

### 2023-6542-Q32
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 5 · 2023 MAIN · rel origin
- stem: Using integration, find the area of the region bounded by the circle x^2 + y^2 = 16, line y = x and y-axis, but lying in the 1st quadrant.
- givens: circle x^2 + y^2 = 16; line y = x; y-axis; first quadrant
- unknown: area of the region
- printed scoring lines (marks): Figure (printed: circle x^2 + y^2 = 16 and line x = y, points (0, 4), (0, 2 sqrt(2)), (2 sqrt(2), 2 sqrt(2)), (0, 0), (4, 0), 2 sqrt(2) marked on the x-axis, the region between the y-axis, the line and the circle in the first quadrant shaded) [1] | Required area = int_0^(2 sqrt(2)) y dy + int_(2 sqrt(2))^4 sqrt(16 - y^2) dy [1] | = |y^2/2|_0^(2 sqrt(2)) + |(y/2) sqrt(16 - y^2) + (16/2) sin^-1 (y/4)|_(2 sqrt(2))^4 [1.5] | = 4 + {8 sin^-1 (1) - sqrt(2) . sqrt(8) - 8 sin^-1 (1/sqrt(2))} [0.5] | = 4 + 8(pi/2) - 4 - 8(pi/4) = 8(pi/4) or 2pi (the first line is printed with no mark of its own) [1]

### 2023-6551-Q23
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 2 · 2023 MAIN · rel origin
- stem: Sketch the region bounded by the lines 2x + y = 8, y = 2, y = 4 and the y-axis. Hence, obtain its area using integration.
- givens: lines 2x + y = 8, y = 2, y = 4; the y-axis
- unknown: sketch of the region; area by integration
- figure (region, demanded): Sketch the candidate must draw: the lines 2x + y = 8, y = 2 and y = 4 with the y-axis, and the region they bound (a trapezium between y = 2 and y = 4, left of 2x + y = 8; corners follow from the equations, not printed), whose area is then found by integration. · values: 
- printed scoring lines (marks): Sketch: lines 2x + y = 8, y = 4, y = 2 and the y-axis, region B(0, 4), F, E, C(0, 2) shaded (A = (0, 8), D = (4, 0) marked); ½ for correct figure [0.5] | Required area = int_2^4 (1/2)(8 - y) dy [0.5] | = (1/2) |8y - y^2/2|_2^4 [0.5] | = 5 [0.5]

### 2023-6551-Q29
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 3 · 2023 MAIN · rel origin
- stem: Find the area of the following region using integration : {(x, y) : y^2 <= 2x and y >= x - 4}
- givens: region {(x, y) : y^2 <= 2x and y >= x - 4}
- unknown: area of the region
- printed scoring lines (marks): Figure: parabola y^2 = 2x and line y = x - 4 meeting at A(2, -2) and (8, 4), C = (4, 0), O = (0, 0), region between them shaded; 1 mark for correct figure [1] | Solving y^2 = 2x and y = x - 4, we get y = 4 or -2 [0.5] | Required area = int_(-2)^4 [(y + 4) - y^2/2] dy [1] | = |y^2/2 + 4y - (1/6) y^3|_(-2)^4 = 18 [0.5]

### 2023-6552-Q29
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 3 · 2023 MAIN · rel origin
- stem: Find the area of the minor segment of the circle x^2 + y^2 = 4 cut off by the line x = 1, using integration.
- givens: circle x^2 + y^2 = 4; line x = 1
- unknown: area of the minor segment cut off by x = 1
- printed scoring lines (marks): Figure: circle x^2 + y^2 = 4 and line x = 1, B = (0, 2), A = (2, 0), the minor segment between x = 1 and the circle shaded; 1 for correct figure [1] | Required area = 2 int_1^2 sqrt(4 - x^2) dx [0.5] | = 2 [(x/2) sqrt(4 - x^2) + (4/2) sin^-1 (x/2)]_1^2 [0.5] | = 2 [{0 + 2(pi/2)} - {(1/2) sqrt(3) + 2 . pi/6}] [0.5] | = 2(pi - sqrt(3)/2 - pi/3) = (4pi/3 - sqrt(3)) (the first form printed with no mark of its own) [0.5]

### 2023C-65C2-Q35
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 5 · 2023 COMPT · rel origin
- stem: Using integration, find the area of the region bounded by the triangle ABC when its sides are given by the lines 4x - y + 5 = 0, x + y - 5 = 0 and x - 4y + 5 = 0.
- givens: 4x - y + 5 = 0; x + y - 5 = 0; x - 4y + 5 = 0
- unknown: area of triangle ABC
- printed scoring lines (marks): Correct figure 1 mark: lines 4x - y + 5 = 0, x + y - 5 = 0 and x - 4y + 5 = 0 on squared axes x (-3 to 4) and y (0 to 5), vertices A(0, 5), B(-1, 1) and C(3, 2) labelled, the triangle ABC shaded, ordinates drawn from B to (-1, 0) and from C to (3, 0) [1] | solving the given equations, the vertices of triangle are A(0, 5), B(-1, 1) and C(3, 2) [1] | ar(triangle ABC) = int_(-1)^0 (4x + 5) dx + int_0^3 (-x + 5) dx - int_(-1)^3 (5 + x)/4 dx [2] | = [4x^2/2 + 5x]_(-1)^0 + [-x^2/2 + 5x]_0^3 - [5x/4 + x^2/8]_(-1)^3 [0.5] | = 15/2 [0.5]
