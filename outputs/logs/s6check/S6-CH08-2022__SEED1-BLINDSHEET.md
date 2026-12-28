# S6-CH08-2022 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 19; sample 8 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

Decide each row's code by MAT-10's pattern test (§3.1 to §3.4): pick the one code below whose scoring skeleton a student who has mastered it would use to score full marks on this row with no new idea. If no code passes, write NEW and describe the pattern.
The decisions already made are hidden on purpose; do not open j/CLASSIFY.csv, work/, work/done/ or any S6 file.

## Codebook (chapters 08; VERIFIED codes; DRAFT seeds listed for reference only, never to be chosen)
- MA-08-001 [VERIFIED] NUM · FAM-08-01 Area under curves · Find the area under a curve between given limits · Asks you to set up and evaluate the integral that gives the area between a curve and an axis. · skeleton: correct figure of the region, when the scheme credits one (1/2 to 2); curve identified and the region between the curve, the axis and the given lines described (0 to 1/2); area written as the integral of y in x, or of x in y, between the given limits (1 to 2); antiderivative substituted at the limits (1 to 1 1/2); area in square units (1)
- MA-08-002 [VERIFIED] NUM · FAM-08-01 Area under curves · Find the area enclosed by a circle, parabola or ellipse · Asks you to find the area of a standard curve or a part of it using symmetry and integration. · skeleton: correct sketch of the curve, when the scheme credits one (1/2 to 1 1/2); equation in standard form and y written as a function of x (0 to 1); area written by symmetry as a multiple of the integral over one quadrant or between the given lines (1/2 to 2); standard antiderivative substituted at the limits (1/2 to 1 1/2); area in square units (1/2 to 1)
- MA-08-003 [DRAFT] GRF · FAM-08-01 Area under curves · Sketch the region and set up the integral for an area · Asks you to draw the region bounded by the given lines and curves and write the integral for its area. · skeleton: sketch with points of intersection; integral
- MA-08-004 [VERIFIED] NUM · FAM-08-01 Area under curves · Find the area of the region between a curve and a line · Asks you to sketch the region bounded by a curve and a line, find their points of intersection, and integrate the difference of the two functions between them. · skeleton: correct figure of the curve and the line with the region between them shaded (0 to 1 1/2); points of intersection found, or the curve and line identified with them (0 to 1); area written as the integral of the upper function minus the lower between the intersection points (1/2 to 2); antiderivative substituted at the limits (1/2 to 1 1/2); area in square units (0 to 1)
- MA-08-005 [VERIFIED] NUM · FAM-08-02 Areas split into parts at a crossing or corner · Find an area where part of the region lies below the x-axis · Asks you to find where the curve or line meets the x-axis, integrate each part separately and count the part below the axis as positive. · skeleton: correct graph with the region shaded (1 to 2); area split at the point where the curve meets the x-axis, the part below the axis taken with a minus sign or a modulus (1 to 2); each part integrated and evaluated at its limits (1 to 2); total area in square units (1 to 2)
- MA-08-006 [VERIFIED] MCQ · FAM-08-02 Areas split into parts at a crossing or corner · Find an area lying partly below the x-axis (MCQ) · Asks you to choose, from four options, the area of a region lying wholly or partly below the x-axis, counting that part as positive. · skeleton: correct option from the key (1); no working is marked
- MA-08-007 [VERIFIED] NUM · FAM-08-02 Areas split into parts at a crossing or corner · Find the area under a modulus function between given lines · Asks you to sketch a modulus function, open the modulus on each side of its corner and add the two integrals between the given lines. · skeleton: correct graph of the modulus function with the region shaded (1 to 2); modulus opened on each side of its corner and the area written as a sum of integrals, or twice one by symmetry (1/2 to 2); each integral evaluated at its limits (1/2 to 1); area (1/2 to 2)
- MA-08-008 [VERIFIED] NUM · FAM-08-02 Areas split into parts at a crossing or corner · Find an area whose upper boundary changes where two curves meet · Asks you to find where two curves meet and split the area at that point, each part lying under its own curve, then add the parts. · skeleton: correct graph (1); equations of the curves written and their meeting point found (0 to 1 1/2); area written as a sum of integrals split at the meeting point, each under its own curve (1 to 2); antiderivatives evaluated at the limits (1); area in square units (1/2 to 1)
- MA-08-009 [VERIFIED] NUM · FAM-08-01 Area under curves · Find an unknown constant from a condition on an area · Asks you to write an area as an integral holding an unknown constant, equate it to the given or half area, and solve for the constant. · skeleton: figure of the region with its boundaries (0 to 1); meeting point of the boundaries written in terms of the unknown, where one is needed (0 to 1); area written as an integral in terms of the unknown, to be set equal to the given area or half area (1/2 to 2); antiderivative evaluated at the limits (1/2 to 2); value of the unknown (1/2 to 1)
- MA-08-010 [VERIFIED] NUM · FAM-08-01 Area under curves · Find the intercepts of a boundary and its triangle area by integration · Asks you to read where a boundary meets the axes from the case, write the line through those points and integrate it for the triangle area. · skeleton: coordinates of the points on the axes (1); equation of the line through them and the area written as its integral (1/2); area (1/2)
- MA-08-011 [VERIFIED] MCQ · FAM-08-01 Area under curves · Find the area under a curve between given limits (MCQ) · Asks you to choose, from four options, the area between a simple curve or line and an axis between given limits. · skeleton: correct option from the key (1); no working is marked
- MA-08-012 [VERIFIED] MCQ · FAM-08-01 Area under curves · Find the area of a circle or ellipse or part (MCQ) · Asks you to choose, from four options, the area of a circle or ellipse, or of one quadrant of it. · skeleton: correct option from the key (1); no working is marked
- MA-08-013 [VERIFIED] MCQ · FAM-08-01 Area under curves · Choose the integral that gives the area of a region (MCQ) · Asks you to choose, from four integrals, the one that gives the area of a described or shaded region, using vertical or horizontal strips. · skeleton: correct option from the key (1); no working is marked
- MA-08-014 [VERIFIED] NUM · FAM-08-03 Curves and lines set up before an area · Write y as a function of x from a circle or ellipse · Asks you to solve the equation of a circle or ellipse for y, giving the root needed for the area. · skeleton: y written in terms of x, with the positive root or both roots, for each curve (1 for one curve; 1/2 for each of two)
- MA-08-015 [VERIFIED] NUM · FAM-08-03 Curves and lines set up before an area · Write the equation of a boundary line through two given points · Asks you to write the equation of a side of a region from the two corner points the case gives. · skeleton: equation of the line (1)
- MA-08-016 [VERIFIED] GRF · FAM-08-03 Curves and lines set up before an area · Draw the given curves on one labelled diagram · Asks you to draw the curves of the case on one pair of axes, with their centres and axis crossings marked. · skeleton: diagram of the curves on labelled axes with their axis crossings marked (1)
- MA-08-017 [VERIFIED] NUM · FAM-08-02 Areas split into parts at a crossing or corner · Find the area of a triangle using integration · Asks you to find the vertices or the side equations of a triangle, split its area at a vertex and add or subtract the integrals under its sides. · skeleton: correct figure of the triangle (1); vertices found by solving the side equations, or side equations written from the given vertices (1 to 3); area written as integrals under the sides split at a vertex, added and subtracted (0 to 2); antiderivatives evaluated at the limits (0 to 1); value of the area (1/2 to 1)
- MA-08-018 [VERIFIED] NUM · FAM-08-02 Areas split into parts at a crossing or corner · Find the area between a modulus function and a line · Asks you to find where a modulus function meets a line, open the modulus on each side of its corner, and add the integrals of upper minus lower. · skeleton: correct figure of the modulus function and the line with the region between them shaded (1); modulus opened on each side of its corner and the area written as the sum of two integrals of the line minus the modulus, between the meeting points (1); each integral evaluated at its limits (1); area (1)

## Rows

### T2-2022-6513-Q13A
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 4 · 2022 T2 · rel origin
- stem: Using integration, find the area of the region enclosed by the curve y = x^2, the x-axis and the ordinates x = -2 and x = 1.
- givens: curve y = x^2; x-axis; ordinates x = -2 and x = 1
- unknown: area of the region
- printed scoring lines (marks): Correct figure: parabola y = x^2 with its vertex at O, vertical lines at x = -2 and x = 1 from the X axis up to the curve; the two regions between the curve and the X axis shaded, from x = -2 to O and from O to x = 1 [1] | A = int_(-2)^1 x^2 dx [1] | = x^3/3 ]_(-2)^1 [1] | = 1/3 - (-8/3) = 3 [1]

### T2-2022-6513-Q13B
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 4 · 2022 T2 · rel origin
- stem: Using integration, find the area of the region enclosed by line y = sqrt(3) x, semi-circle y = sqrt(4 - x^2) and x-axis in first quadrant.
- givens: line y = sqrt(3) x; semi-circle y = sqrt(4 - x^2); x-axis; first quadrant
- unknown: area of the region
- printed scoring lines (marks): Correct figure: upper semi-circle from -2 to 2 on the X axis with centre O, line y = sqrt(3) x through O, vertical line at x = 1 through their point of intersection; the region between the line, the arc and the X axis in the first quadrant shaded, from O to 2 [1] | x coordinate of point of intersection is 1 [0.5] | Required area = int_0^1 sqrt(3) x dx + int_1^2 sqrt(4 - x^2) dx [1] | = sqrt(3) x^2/2 |_0^1 + (x/2) sqrt(4 - x^2) + 2 sin^-1 (x/2) |_1^2 [1] | = sqrt(3)/2 + pi - sqrt(3)/2 - pi/3 = 2pi/3 (the first line is printed with no mark of its own) [0.5]

### T2-2022-6533-Q13
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 4 · 2022 T2 · rel origin
- stem: Find the area of the region enclosed by the curves y^2 = x, x = 1/4, y = 0 and x = 1, using integration.
- givens: curves y^2 = x, x = 1/4, y = 0 and x = 1
- unknown: area of the region
- printed scoring lines (marks): Correct Figure: parabola opening to the right with its vertex at the origin o on axes X'X, YY', both branches drawn and the curve not labelled; vertical lines labelled x = 1 / 4 and x = 1 cutting both branches; the region above the X axis and under the upper branch from x = 1 / 4 to x = 1 shaded [1] | I = int_(1/4)^1 sqrt(x) dx [1] | = (2/3)x^(3/2)]_(1/4)^1 [1] | = (2/3)[1 - 1/8] = 7/12 [1]

### T2-2022-6541-Q07
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 3 · 2022 T2 · rel origin
- stem: Find the area of the region {(x, y) : x^2 <= y <= x + 2}, using integration.
- givens: region {(x, y) : x^2 <= y <= x + 2}
- unknown: area of the region
- printed scoring lines (marks): (for correct figure): parabola labelled x^2 = y and line labelled y = x + 2 on x and y axes, x = -1 and x = 2 marked on the x axis with verticals up to the two meeting points; the region between the line and the parabola hatched (a free sketch: the lowest point of the parabola is drawn a little to the right of the y axis; for y = x^2 it is the origin) [1] | x-coordinates of points of intersection are -1, 2. [0.5] | Required area = int_(-1)^2 [(x + 2) - x^2] dx [0.5] | = ((x + 2)^2)/2 - x^3/3 |_(-1)^2 [0.5] | = 16/3 - 5/6 = 9/2 [0.5]

### T2-2022-6542-Q07
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 3 · 2022 T2 · rel origin
- stem: Using integration, find the area of the region {(x, y) : y^2 <= x <= y}.
- givens: region {(x, y) : y^2 <= x <= y}
- unknown: area of the region
- printed scoring lines (marks): (for correct figure): curve labelled y^2 = x (its part above the x axis only) and line labelled y = x on x and y axes, meeting at the origin (marked 0) and at a second point joined by a dashed vertical to 1 on the x axis; the region between the curve and the line shaded [1] | Clearly x coordinates of point of intersection are 0, 1 [0.5] | Required area = int_0^1 (sqrt(x) - x) dx [0.5] | = [(2x^(3/2))/3 - (x^2)/2]_0^1 [0.5] | = 1/6 [0.5]

### T2-2022-6543-Q07
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 3 · 2022 T2 · rel origin
- stem: If the area of the region bounded by the line y = mx and the curve x^2 = y is 32/3 sq. units, then find the positive value of m, using integration.
- givens: region bounded by the line y = mx and the curve x^2 = y; area 32/3 sq. units; m positive
- unknown: m
- printed scoring lines (marks): (for correct figure): parabola labelled x^2 = y with its lowest point at the origin O and line labelled y = mx on X and Y axes, meeting at the origin and at a second point joined by a dashed vertical to m on the X axis; the region between the line and the parabola shaded [1] | x-coordinates of points of intersection are 0, m. [0.5] | According to question = int_0^m (mx - x^2) dx = 32/3 [0.5] | => m (x^2)/2 - (x^3)/3 |_0^m = 32/3 (one bar at the end of the line; its lower limit 0 is printed as a letter o) [0.5] | (m^3)/6 = 32/3 => m^3 = 64 => m = 4 (the ½ is printed beside m = 4; the m^3 line above it carries no mark of its own) [0.5]

### T2-2022-65B5-Q12B
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 4 · 2022 T2 · rel origin
- stem: (b) Find the area of the region {(x, y) : x^2 <= y <= x}, using integration.
- givens: region {(x, y) : x^2 <= y <= x}
- unknown: area of the region
- printed scoring lines (marks): Getting x = 0, x = 1 for the point of intersection (the figure below carries no mark of its own: parabola labelled y = x^2 and line labelled y = x meeting at 0 and at a second dotted point with a vertical down to the X axis; the region between them shaded) [1] | A = int_0^1 x dx - int_0^1 x^2 dx [1] | = x^2/2 - x^3/3 ]_0^1 [1] | = 1/2 - 1/3 = 1/6 (no square units printed) [1]

### T2-2022C-65B6-Q12A
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 4 · 2022 COMPT · rel origin
- stem: (a) Using integration, find the area of the region of the ellipse x^2/16 + y^2/9 = 1 bounded by the ordinates x = 0, x = 2.
- givens: ellipse x^2/16 + y^2/9 = 1; ordinates x = 0 and x = 2
- unknown: area of the region of the ellipse between the two ordinates
- printed scoring lines: none in the vault
