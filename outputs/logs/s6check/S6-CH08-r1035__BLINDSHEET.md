# S6-CH08-r1035 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 49; sample 8 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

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

### 2025-6551-Q13
- chapter 08 · topic T-08-01 · q_type MCQ · marks_part - · q_marks 1 · 2025 MAIN · rel origin
- stem: The area of the region enclosed between the curve y = x|x|, x-axis, x = -2 and x = 2 is :
- givens: y = x|x|; x-axis; x = -2; x = 2
- unknown: area of the region
- options: A) 8/3 | B) 16/3 | C) 0 | D) 8
- printed scoring lines (marks): (B) [1]

### 2025-6561-Q17
- chapter 08 · topic T-08-01 · q_type MCQ · marks_part - · q_marks 1 · 2025 MAIN · rel origin
- stem: The area of the region bounded by the curve y^2 = x between x = 0 and x = 1 is :
- givens: curve y^2 = x; x = 0; x = 1
- unknown: area of the region
- options: A) 3/2 sq units | B) 2/3 sq units | C) 3 sq units | D) 4/3 sq units
- printed scoring lines (marks): (D) [1]

### 2025C-65BS-Q12
- chapter 08 · topic T-08-01 · q_type MCQ · marks_part - · q_marks 1 · 2025 COMPT · rel origin
- stem: The area enclosed by the curve y = sqrt(4 - x^2) and the coordinate axes in the first quadrant is :
- givens: y = sqrt(4 - x^2); coordinate axes; first quadrant
- unknown: area of the region
- options: A) 2pi sq. units | B) pi sq. units | C) pi/2 sq. units | D) 4pi sq. units
- printed scoring lines (marks): (B) [1]

### 2025C-65BS-Q34
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 5 · 2025 COMPT · rel origin
- stem: Using integration, find the area of the region bounded between the lines x = -2, x = 2 and the circle x^2 + y^2 = 16.
- givens: x = -2; x = 2; circle x^2 + y^2 = 16
- unknown: area of the region
- printed scoring lines (marks): Required Area = 4 int_0^2 sqrt(16 - x^2) dx [figure printed beside, with no mark of its own: circle x^2 + y^2 = 16 crossing the x-axis at -4 and 4, vertical lines x = -2 and x = 2, the part of the disc between them hatched, ticks -4, -2, 0, 2, 4] [2] | = 4[(x/2) sqrt(4^2 - x^2) + (4^2/2) sin^-1 (x/4)]_0^2 [2] | = 4[(sqrt(12) - 0) + 8(sin^-1 (1/2) - sin^-1 0)] = 4(2sqrt(3) + 8 x pi/6) = (8sqrt(3) + 16pi/3) [1]

### 2025C-65S1-Q08
- chapter 08 · topic T-08-01 · q_type MCQ · marks_part - · q_marks 1 · 2025 COMPT · rel origin
- stem: The area bounded by the parabola x^2 = y and the line y = 1 is :
- givens: parabola x^2 = y; line y = 1
- unknown: area bounded by the parabola and the line
- options: A) 2/3 sq unit | B) 1/3 sq unit | C) 4/3 sq units | D) 2 sq units
- printed scoring lines (marks): (C) [1]

### 2026-6521-Q37B-iii
- chapter 08 · topic T-08-01 · q_type NUM · marks_part 2 · q_marks 4 · 2026 MAIN · rel origin
- stem: (iii) (b) Write the co-ordinates of the points P and Q where the outer edge of the track cuts x axis and y axis in first quadrant and find the area of the triangle formed by points P, O, Q using integration.
- givens: elliptical ground 9x^2 + 16y^2 = 144; track width 3 m; figure F-2026-6521-10 labels 3 and 4 on the inner ellipse, 3 m between the ellipses, O, P, Q
- unknown: co-ordinates of P and Q; area of triangle POQ
- case passage: A racing track 3 m wide is built round an elliptical ground 9x^2 + 16y^2 = 144, drawn with the inner ellipse labelled 3 and 4 and the outer edge meeting the axes at P and Q. The sub-parts ask for y as a function of x, the integral of that function, and either the area of the ground excluding the track by integration or the co-ordinates of P and Q and the area of triangle POQ by integration.
- figure (diagram, printed): Same figure as F-2026-6521-10 (shared case figure of Q37: stadium picture and two concentric ellipses labelled 3, 4, 3 m, O, P, Q). · values: 3 m (left picture); 3; 4; 3 m (gap on the x-axis); labels O, P, Q
- printed scoring lines (marks): (iii)(b) The track has a width of 3 m. Clearly P(7, 0) and Q(0, 6) [1] | The equation of line passing through P(7, 0) and Q(0, 6) is x/7 + y/6 = 1; Here, y = (6/7)(7 - x); Required area = int_0^7 y dx = int_0^7 (6/7)(7 - x) dx [0.5] | = (6/7)[(7 - x)^2/(-2)]_0^7 = 21 [0.5]

### 2026-6543-Q33
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 5 · 2026 MAIN · rel origin
- stem: Using integration, find the area of the region bounded by y = 5x + 4, y = 0, x = -1 and x = 1.
- givens: y = 5x + 4; y = 0; x = -1 and x = 1
- unknown: area of the region
- printed scoring lines (marks): For correct graph (printed in the marks cell with the 1): graph of the line (no equation printed on it) and two vertical lines (no equation printed on them), the right one meeting the x-axis at the dot labelled (1, 0); dots on the x-axis where the left vertical line meets it and where the line meets it (labelled A); axes marked -2, 0, 2 (x) and 5, 10 (y); the region between the line and the x-axis shaded, a small part below the x-axis left of A and the rest above it from A to (1, 0) [1] | Required Area = |int_(-1)^(-4/5) y dx| + int_(-4/5)^1 y dx [1] | Area = -int_(-1)^(-4/5) (5x + 4) dx + int_(-4/5)^1 (5x + 4) dx [1] | Area = -((5x + 4)^2/10)_(-1)^(-4/5) + ((5x + 4)^2/10)_(-4/5)^1 = 1/10 + 81/10 = 41/5 or 41/5 sq. units [2]

### 2026-6551-Q12
- chapter 08 · topic T-08-01 · q_type MCQ · marks_part - · q_marks 1 · 2026 MAIN · rel origin
- stem: An ant is observed crawling on a sheet of paper along a straight line given by equation y = 2x - 4. Area of the surface covered by the ant bounded by y-axis, x-axis and x = 1 is :
- givens: ant crawling along the line y = 2x - 4; region bounded by y-axis, x-axis and x = 1
- unknown: area of the region
- options: A) 1 sq. unit | B) 3 sq. units | C) 2 sq. units | D) 4 sq. units
- printed scoring lines (marks): (B) [1]
