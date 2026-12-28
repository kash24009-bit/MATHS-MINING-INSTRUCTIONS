# S6-CH09-2022 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 31; sample 8 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

Decide each row's code by MAT-10's pattern test (§3.1 to §3.4): pick the one code below whose scoring skeleton a student who has mastered it would use to score full marks on this row with no new idea. If no code passes, write NEW and describe the pattern.
The decisions already made are hidden on purpose; do not open j/CLASSIFY.csv, work/, work/done/ or any S6 file.

## Codebook (chapters 09; VERIFIED codes; DRAFT seeds listed for reference only, never to be chosen)
- MA-09-001 [VERIFIED] NUM · FAM-09-01 Order and degree · Find the order and degree of a differential equation · Asks you to find the highest derivative and its power in a differential equation, or say the degree is not defined, and combine the two where asked. · skeleton: equation expanded, or a derivative of a product worked out, first where needed (no mark of its own); order of the equation (1/2 to 1); degree of the equation (1/2); the sum, product or other combination, where one is asked (1/2 to 1); neighbouring lines sometimes share one mark
- MA-09-002 [DRAFT] PRF · FAM-09-02 Solutions · Verify a function is a solution of a differential equation · Asks you to differentiate a given function and show it satisfies the differential equation. · skeleton: derivatives; substitution; result
- MA-09-003 [VERIFIED] NUM · FAM-09-03 Variable separable · Solve a differential equation by separating variables · Asks you to separate the variables, integrate both sides and write the general solution with its constant. · skeleton: equation rearranged so the variables can be separated, a log or an exponential undone first where there is one (1/2 to 1); both sides set up as integrals with the variables separated (0 to 1); both sides integrated to the general solution with the constant (1/2 to 2); neighbouring lines sometimes share one mark
- MA-09-004 [VERIFIED] NUM · FAM-09-04 Homogeneous equations · Solve a homogeneous differential equation · Asks you to write the equation as a function of y over x, substitute y equals vx, separate the variables, integrate and write the general solution. · skeleton: dy/dx (or dx/dy) written as a function of y/x (0 to 1); y = vx (or x = vy) substituted with dy/dx = v + x dv/dx (1/2 to 1); equation reduced to separable form in v and x (1/2 to 2); both sides integrated, by partial fractions where needed (1/2 to 2); v replaced by y/x to give the general solution (1/2 to 1); neighbouring lines sometimes share one mark
- MA-09-005 [VERIFIED] NUM · FAM-09-05 Linear equations · Solve a linear differential equation using an integrating factor · Asks you to write the equation in standard linear form, find the integrating factor and integrate to the general solution with its constant. · skeleton: equation written in the linear form dy/dx + Py = Q or dx/dy + Px = Q (0 to 1 1/2); integrating factor found (1/2 to 1); solution written as y (or x) times the I.F. equals the integral of Q times the I.F. (1/2 to 1 1/2); integral evaluated, by parts or by substitution where needed, to the general solution with the constant (1/2 to 3); neighbouring lines sometimes share one mark
- MA-09-006 [VERIFIED] NUM · FAM-09-03 Variable separable · Find the particular solution of a separable differential equation · Asks you to separate the variables, integrate both sides, then use the given condition to find the constant and state the particular solution. · skeleton: variables separated (1/2 to 1); both sides integrated to the general solution with the constant (1 to 1 1/2); constant found from the given condition and the particular solution stated (1/2)
- MA-09-007 [VERIFIED] APP · FAM-09-07 Applications · Solve a rate equation from a real situation with its starting value · Asks you to solve the rate equation a real situation gives, by separating the variables, and use the starting value to write the quantity as a function of time. · skeleton: variables separated (1/2); both sides integrated with the constant (1/2 to 1); constant found from the starting value and the function of time stated (1/2)
- MA-09-008 [VERIFIED] AR · FAM-09-02 Solutions · Judge a general solution as a family of curves (A-R) · Asks you to judge whether a general solution represents a family of curves, whether an arbitrary constant has zero derivative, and whether the reason explains the assertion. · skeleton: correct option from the key (1); no working is marked
- MA-09-009 [VERIFIED] MCQ · FAM-09-01 Order and degree · Find the order and degree of a differential equation (MCQ) · Asks you to choose, from four options, the order and degree of a differential equation, or their sum, product or difference, read from its highest order derivative and its power. · skeleton: correct option from the key (1); no working is marked
- MA-09-010 [VERIFIED] NUM · FAM-09-04 Homogeneous equations · Find the particular solution of a homogeneous differential equation · Asks you to show the equation is homogeneous, substitute y equals vx, separate the variables and integrate, then use the given condition to find the constant. · skeleton: dy/dx written as a homogeneous function, y = vx substituted with dy/dx = v + x dv/dx and the equation reduced to separable form in v and x (1); both sides integrated and v replaced by y/x to give the general solution with the constant (1); constant found from the given condition and the particular solution stated (1)
- MA-09-011 [VERIFIED] NUM · FAM-09-05 Linear equations · Find the particular solution of a linear differential equation · Asks you to write the equation in standard linear form, find the integrating factor, integrate to the general solution, then use the given condition to find the constant. · skeleton: equation written in the linear form dy/dx + Py = Q or dx/dy + Px = Q (0 to 1); integrating factor I.F. = e^(int P dx) found (1/2 to 1 1/2); solution y times I.F. = int Q times I.F. dx written (1/2 to 1); integral evaluated, by parts where needed, to the general solution with the constant (1/2 to 1 1/2); constant found from the given condition (0 to 1); particular solution stated (1/2 to 1); neighbouring lines sometimes share one mark
- MA-09-012 [VERIFIED] APP · FAM-09-07 Applications · Find a constant or a time from a rate equation solution · Asks you to put a given or measured value into the solution of a rate equation to find its constant, then the time a stated value is reached. · skeleton: constant put into the solution, given or found from a stated condition (1); target value substituted and the time found (1)
- MA-09-013 [VERIFIED] AR · FAM-09-03 Variable separable · Judge a general and a particular solution of a separable equation (A-R) · Asks you to judge whether a stated general solution of a separable equation is right, whether a stated particular solution can occur, and whether the reason explains the assertion. · skeleton: correct option from the key (1); no working is marked
- MA-09-014 [VERIFIED] MCQ · FAM-09-03 Variable separable · Solve a separable differential equation and choose its general solution (MCQ) · Asks you to choose, from four options, the general solution of a separable differential equation, or the family of curves that solution represents. · skeleton: correct option from the key (1); no working is marked
- MA-09-015 [VERIFIED] AR · FAM-09-04 Homogeneous equations · Judge whether a differential equation is homogeneous (A-R) · Asks you to judge whether a given equation is homogeneous, whether the stated test of the form dy/dx equals F of y over x is right, and whether it explains. · skeleton: correct option from the key (1); no working is marked
- MA-09-016 [VERIFIED] MCQ · FAM-09-04 Homogeneous equations · Identify a homogeneous function or homogeneous differential equation (MCQ) · Asks you to choose, from four options, the function that is, or is not, homogeneous in x and y, or that makes dy/dx equal to it homogeneous. · skeleton: correct option from the key (1); no working is marked
- MA-09-017 [VERIFIED] MCQ · FAM-09-05 Linear equations · Find the integrating factor of a linear differential equation (MCQ) · Asks you to choose, from four options, the integrating factor of a linear equation in y or in x, after writing it in standard linear form. · skeleton: correct option from the key (1); no working is marked
- MA-09-018 [VERIFIED] MCQ · FAM-09-05 Linear equations · Recognise a linear differential equation (MCQ) · Asks you to choose, from four options, the type of a given differential equation or the one that is not linear. · skeleton: correct option from the key (1); no working is marked
- MA-09-020 [VERIFIED] MCQ · FAM-09-02 Solutions · Count the arbitrary constants or solutions of a differential equation (MCQ) · Asks you to choose, from four options, the number of arbitrary constants in a general or particular solution, or the number of solutions meeting a given condition. · skeleton: correct option from the key (1); no working is marked
- MA-09-021 [VERIFIED] MCQ · FAM-09-03 Variable separable · Find the particular solution of a separable differential equation (MCQ) · Asks you to choose, from four options, the particular solution of a separable differential equation that meets a given condition. · skeleton: correct option from the key (1); no working is marked
- MA-09-022 [VERIFIED] PRF · FAM-09-04 Homogeneous equations · Show a differential equation is homogeneous · Asks you to rewrite a given differential equation as dy/dx and show that its right side is a function of y over x alone. · skeleton: equation rewritten as dy/dx equal to a quotient in x and y (1); right side written as a function of y over x (1)

## Rows

### T2-2022-6513-Q09
- chapter 09 · topic T-09-03 · q_type NUM · marks_part - · q_marks 3 · 2022 T2 · rel origin
- stem: Solve the differential equation : dy/dx = (x^2 + y^2)/(xy).
- givens: dy/dx = (x^2 + y^2)/(xy)
- unknown: general solution
- printed scoring lines (marks): Let y = vx, dy/dx = v + x dv/dx [1] | v + x dv/dx = (1 + v^2)/v; Gives x dv/dx = 1/v (the first line is printed with no mark of its own) [1] | v dv = dx/x; Integrating we get v^2/2 = log |x| + C (the first line is printed with no mark of its own) [0.5] | y^2/(2x^2) = log |x| + C [0.5]

### T2-2022-6521-Q09
- chapter 09 · topic T-09-04 · q_type NUM · marks_part - · q_marks 3 · 2022 T2 · rel origin
- stem: Find the particular solution of the differential equation (y + 3x^2) dx/dy = x, given that y = 1, when x = 1.
- givens: (y + 3x^2) dx/dy = x; y = 1 when x = 1
- unknown: particular solution
- printed scoring lines (marks): Given differential equation can be written as x dy/dx - y = 3x^2 or dy/dx - (1/x) y = 3x [0.5] | I.F = e^(int -(1/x) dx) = e^(-log x) = -x^-1 (sic; x^-1, since e^(-log x) = x^-1) = 1/x [1] | Solution is y . (1/x) = int 3x (1/x) dx + C [0.5] | y/x = 3x + C [0.5] | x = 1, y = 1 gives C = -2; Particular solution is y/x = 3x - 2 or y = 3x^2 - 2x [0.5]

### T2-2022-6523-Q09
- chapter 09 · topic T-09-03 · q_type NUM · marks_part - · q_marks 3 · 2022 T2 · rel origin
- stem: Solve the following differential equation : (1 + e^(y/x)) dy + e^(y/x)(1 - y/x) dx = 0
- givens: (1 + e^(y/x)) dy + e^(y/x)(1 - y/x) dx = 0
- unknown: general solution
- printed scoring lines (marks): Given differential equation can be written as dy/dx = (e^(y/x) (y/x - 1))/(1 + e^(y/x)) [0.5] | put y = vx and dy/dx = v + x dv/dx, we get [0.5] | v + x dv/dx = (e^v (v - 1))/(1 + e^v); x dv/dx = (-e^v - v)/(1 + e^v) (the ½ is printed beside x dv/dx; the line above it carries no mark of its own) [0.5] | int (e^v + 1)/(e^v + v) dv = -int dx/x; log |e^v + v| = -log |x| + log C; e^v + v = C/x (the 1 is printed between the last two lines; the line of integrals carries no mark of its own) [1] | e^(y/x) + y/x = C/x or x e^(y/x) + y = C [0.5]

### T2-2022-6531-Q02
- chapter 09 · topic T-09-02 · q_type NUM · marks_part - · q_marks 2 · 2022 T2 · rel origin
- stem: Find the general solution of the differential equation : e^(dy/dx) = x^2.
- givens: e^(dy/dx) = x^2
- unknown: general solution
- printed scoring lines (marks): e^(dy/dx) = x^2; dy/dx = log x^2 = 2 log x [0.5] | int dy = 2 int log x dx [0.5] | y = 2[log x x x - int 1 dx] (a cross printed between log x and x: log x times x) [0.5] | y = 2[x log x - x] + C [0.5]

### T2-2022-6541-Q12A
- chapter 09 · topic T-09-04 · q_type NUM · marks_part - · q_marks 4 · 2022 T2 · rel origin
- stem: (a) Find the particular solution of the differential equation x dy/dx + y + 1/(1 + x^2) = 0, given that y(1) = 0.
- givens: x dy/dx + y + 1/(1 + x^2) = 0; y(1) = 0
- unknown: particular solution
- printed scoring lines (marks): (a) Given differential equation can be written as dy/dx + (1/x) y = -1/(x(1 + x^2)) [0.5] | I.F. = e^(int (1/x) dx) = e^(log x) = x [1] | Solution is y.x = int -1/(1 + x^2) dx + C [1] | => xy = -tan^-1 x + C [1] | Now y(1) = 0 => C = pi/4; therefore Particular solution is xy = pi/4 - tan^-1 x (the ½ is printed beside the particular solution; the line for C carries no mark of its own) [0.5]

### T2-2022-65B5-Q02
- chapter 09 · topic T-09-02 · q_type NUM · marks_part - · q_marks 2 · 2022 T2 · rel origin
- stem: Find the general solution of the following differential equation : (4 + y^2) (3 + log x) dx + x dy = 0
- givens: (4 + y^2) (3 + log x) dx + x dy = 0
- unknown: general solution
- printed scoring lines (marks): Given diff. equation can be written as ((3 + log x)/x) dx + (1/(4 + y^2)) dy = 0 [1] | Integrating to get (1/2)(3 + log x)^2 + (1/2) tan^-1 (y/2) = C_1 (the 1 is printed beside this line); Or, (3 + log x)^2 + tan^-1 (y/2) = C [1]

### T2-2022-65B5-Q08B
- chapter 09 · topic T-09-04 · q_type NUM · marks_part - · q_marks 3 · 2022 T2 · rel origin
- stem: (b) Find the particular solution of the differential equation (2x^2 + y) . dx/dy = x; given that y = 2 when x = 1.
- givens: (2x^2 + y) . dx/dy = x; y = 2 when x = 1
- unknown: particular solution
- printed scoring lines (marks): Given diff. equation can be written as x dy/dx - y = 2x^2 or dy/dx - (1/x) y = 2x [1] | IF = e^(f -(1/x) dx) (sic; the integral sign is printed as a letter f: e^(int -(1/x) dx)) = e^(-log x) = e^(log (1/x)) = 1/x [0.5] | therefore Solution is y . (1/x) = int 2x . (1/x) dx = 2x + C => y = 2x^2 + Cx (the ½ is printed level with the exponent of this last line; the line above it carries no mark of its own) [0.5] | when x = 1, y = 2 => 2 = 2 + C => C = 0 [0.5] | => Particular Solution is y = 2x^2 [0.5]

### T2-2022C-65B6-Q08A
- chapter 09 · topic T-09-03 · q_type NUM · marks_part - · q_marks 3 · 2022 COMPT · rel origin
- stem: (a) Find the particular solution of the differential equation : (x cos^2 (y/x) - y) dx + x dy = 0, given that y = pi/4 when x = 1.
- givens: (x cos^2 (y/x) - y) dx + x dy = 0; y = pi/4 when x = 1
- unknown: particular solution
- printed scoring lines: none in the vault
