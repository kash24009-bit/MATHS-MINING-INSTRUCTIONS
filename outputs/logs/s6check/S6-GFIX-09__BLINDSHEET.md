# S6-GFIX-09 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 7; sample 7 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

Decide each row's code by MAT-10's pattern test (§3.1 to §3.4): pick the one code below whose scoring skeleton a student who has mastered it would use to score full marks on this row with no new idea. If no code passes, write NEW and describe the pattern.
The decisions already made are hidden on purpose; do not open j/CLASSIFY.csv, work/, work/done/ or any S6 file.

## Codebook (chapters 09; VERIFIED codes; DRAFT seeds listed for reference only, never to be chosen)
- MA-09-001 [VERIFIED] NUM · FAM-09-01 Order and degree · Find the order and degree of a differential equation · Asks you to find the highest derivative and its power in a differential equation, or say the degree is not defined. · skeleton: order of the equation (1/2); degree of the equation (1/2)
- MA-09-002 [DRAFT] PRF · FAM-09-02 Solutions · Verify a function is a solution of a differential equation · Asks you to differentiate a given function and show it satisfies the differential equation. · skeleton: derivatives; substitution; result
- MA-09-003 [VERIFIED] NUM · FAM-09-03 Variable separable · Solve a differential equation by separating variables · Asks you to separate the variables, integrate both sides and write the general solution with its constant. · skeleton: equation rearranged so the variables can be separated (1/2); both sides set up as integrals with the variables separated (1); both sides integrated to the general solution with the constant (1 1/2)
- MA-09-004 [VERIFIED] NUM · FAM-09-04 Homogeneous equations · Solve a homogeneous differential equation · Asks you to write the equation as a function of y over x, substitute y equals vx, separate the variables, integrate and write the general solution. · skeleton: dy/dx (or dx/dy) written as a function of y/x (1/2); y = vx (or x = vy) substituted with dy/dx = v + x dv/dx (1/2 to 1); equation reduced to separable form in v and x (1/2 to 1); both sides integrated, by partial fractions where needed (1 to 2); v replaced by y/x to give the general solution (1/2)
- MA-09-005 [VERIFIED] NUM · FAM-09-05 Linear equations · Solve a linear differential equation using an integrating factor · Asks you to write the equation in standard linear form, find the integrating factor and integrate to the general solution with its constant. · skeleton: equation written in the linear form dy/dx + Py = Q or dx/dy + Px = Q (1/2 to 1); integrating factor found (1); solution written as y (or x) times the I.F. equals the integral of Q times the I.F. (1); integral evaluated, by parts where needed, to the general solution with the constant (1/2 to 3)
- MA-09-006 [VERIFIED] NUM · FAM-09-03 Variable separable · Find the particular solution of a separable differential equation · Asks you to separate the variables, integrate both sides, then use the given condition to find the constant and state the particular solution. · skeleton: variables separated (1/2 to 1); both sides integrated to the general solution with the constant (1 to 1 1/2); constant found from the given condition and the particular solution stated (1/2)
- MA-09-007 [VERIFIED] APP · FAM-09-07 Applications · Solve a rate equation from a real situation with its starting value · Asks you to solve the rate equation a real situation gives, by separating the variables, and use the starting value to write the quantity as a function of time. · skeleton: variables separated (1/2); both sides integrated with the constant (1/2 to 1); constant found from the starting value and the function of time stated (1/2)
- MA-09-008 [VERIFIED] AR · FAM-09-02 Solutions · Judge a general solution as a family of curves (A-R) · Asks you to judge whether a general solution represents a family of curves, whether an arbitrary constant has zero derivative, and whether the reason explains the assertion. · skeleton: correct option from the key (1); no working is marked
- MA-09-009 [VERIFIED] MCQ · FAM-09-01 Order and degree · Find the order and degree of a differential equation (MCQ) · Asks you to choose, from four options, the order and degree of a differential equation, or their sum, product or difference, read from its highest order derivative and its power. · skeleton: correct option from the key (1); no working is marked
- MA-09-010 [VERIFIED] NUM · FAM-09-04 Homogeneous equations · Find the particular solution of a homogeneous differential equation · Asks you to show the equation is homogeneous, substitute y equals vx, separate the variables and integrate, then use the given condition to find the constant. · skeleton: dy/dx written as a homogeneous function, y = vx substituted with dy/dx = v + x dv/dx and the equation reduced to separable form in v and x (1); both sides integrated and v replaced by y/x to give the general solution with the constant (1); constant found from the given condition and the particular solution stated (1)
- MA-09-011 [VERIFIED] NUM · FAM-09-05 Linear equations · Find the particular solution of a linear differential equation · Asks you to write the equation in standard linear form, find the integrating factor, integrate to the general solution, then use the given condition to find the constant. · skeleton: equation written in the linear form dy/dx + Py = Q (1/2); integrating factor I.F. = e^(int P dx) found (1/2); solution y times I.F. = int Q times I.F. dx written and the integral begun, by parts where needed (1/2); integration completed with the constant of integration (1/2); constant found from the given condition (1/2); particular solution stated (1/2)
- MA-09-012 [VERIFIED] APP · FAM-09-07 Applications · Find a constant or a time from a rate equation solution · Asks you to put a given or measured value into the solution of a rate equation to find its constant, then the time a stated value is reached. · skeleton: constant put into the solution, given or found from a stated condition (1); target value substituted and the time found (1)
- MA-09-013 [VERIFIED] AR · FAM-09-03 Variable separable · Judge a general and a particular solution of a separable equation (A-R) · Asks you to judge whether a stated general solution of a separable equation is right, whether a stated particular solution can occur, and whether the reason explains the assertion. · skeleton: correct option from the key (1); no working is marked
- MA-09-014 [VERIFIED] MCQ · FAM-09-03 Variable separable · Solve a separable differential equation and choose its general solution (MCQ) · Asks you to choose, from four options, the general solution of a separable differential equation, or the family of curves that solution represents. · skeleton: correct option from the key (1); no working is marked
- MA-09-015 [VERIFIED] AR · FAM-09-04 Homogeneous equations · Judge whether a differential equation is homogeneous (A-R) · Asks you to judge whether a given equation is homogeneous, whether the stated test of the form dy/dx equals F of y over x is right, and whether it explains. · skeleton: correct option from the key (1); no working is marked
- MA-09-016 [VERIFIED] MCQ · FAM-09-04 Homogeneous equations · Identify a homogeneous function or homogeneous differential equation (MCQ) · Asks you to choose, from four options, the function that is, or is not, homogeneous in x and y, or that makes dy/dx equal to it homogeneous. · skeleton: correct option from the key (1); no working is marked
- MA-09-017 [VERIFIED] MCQ · FAM-09-05 Linear equations · Find the integrating factor of a linear differential equation (MCQ) · Asks you to choose, from four options, the integrating factor of a linear equation in y or in x, after writing it in standard linear form. · skeleton: correct option from the key (1); no working is marked
- MA-09-018 [VERIFIED] MCQ · FAM-09-05 Linear equations · Identify the differential equation that is not linear (MCQ) · Asks you to choose, from four options, the differential equation that cannot be written in linear form in y or in x. · skeleton: correct option from the key (1); no working is marked

## Rows

### 2025-6573-Q34
- chapter 09 · topic T-09-04 · q_type NUM · marks_part - · q_marks 5 · 2025 MAIN · rel origin
- stem: Solve the differential equation (x - sin y) dy + (tan y) dx = 0, given y(0) = 0.
- givens: (x - sin y) dy + (tan y) dx = 0; y(0) = 0
- unknown: particular solution
- printed scoring lines (marks): The differential equation can be written as: dx/dy + cot y . x = cos y, which is a linear order differential equation [1] | Here, P = cot y, Q = cos y, I.F. (Integrating Factor) = e^(int cot y dy) = e^(log sin y) = sin y [1.5] | The solution is, x(sin y) = int cos y . sin y dy [1] | => x(sin y) = (sin y)^2/2 + C, For x = 0, y = 0, C = 0. [1] | therefore The Particular solution is: x sin y = (sin^2 y)/2 or sin y = 2x or y = sin^-1 2x [0.5]

### 2025-65B-Q28A
- chapter 09 · topic T-09-02 · q_type NUM · marks_part - · q_marks 3 · 2025 MAIN · rel origin
- stem: (a) Find the particular solution of the differential equation, dy/dx = 1 + x^2 + y^2 + x^2 y^2, given that y = 1 when x = 0.
- givens: dy/dx = 1 + x^2 + y^2 + x^2 y^2; y = 1 when x = 0
- unknown: particular solution
- printed scoring lines (marks): (a) dy/dx = 1 + x^2 + y^2 + x^2 y^2; dy/dx = (1 + x^2)(1 + y^2) [0.5] | int dy/(1 + y^2) = int (1 + x^2) dx => tan^-1 y = x + x^3/3 + C [1.5] | y = 1 when x = 0 => C = pi/4 [0.5] | Particular solution is : tan^-1 y = x + x^3/3 + pi/4 [0.5]

### 2025C-65S1-Q29A
- chapter 09 · topic T-09-04 · q_type NUM · marks_part - · q_marks 3 · 2025 COMPT · rel origin
- stem: (a) Find the general solution of the differential equation (2x^2 + y) dx = x dy.
- givens: (2x^2 + y) dx = x dy
- unknown: general solution
- printed scoring lines (marks): (2x^2 + y) dx = x dy => dy/dx - (1/x) . y = 2x [1] | I.F. = e^(-int (1/x) dx) = 1/x [1] | Solution is given by, y . (1/x) = int 2x . (1/x) dx [0.5] | => y/x = 2x + C or y = 2x^2 + Cx [0.5]

### 2026-6513-Q30B
- chapter 09 · topic T-09-02 · q_type NUM · marks_part - · q_marks 3 · 2026 MAIN · rel origin
- stem: Find the particular solution of the differential equation (1 + e^(2x)) dy + (1 + y^2) e^x dx = 0, given that y(1) = 0.
- givens: (1 + e^(2x)) dy + (1 + y^2) e^x dx = 0; y(1) = 0
- unknown: particular solution
- printed scoring lines (marks): Given differential equation is dy/(1 + y^2) = e^x/(1 + e^(2x)) dx (sic; the minus sign is missing: (1 + e^(2x)) dy + (1 + y^2) e^x dx = 0 gives dy/(1 + y^2) = -e^x/(1 + e^(2x)) dx, as the next printed line has it) [1] | => int dy/(1 + y^2) = -int e^x/(1 + e^(2x)) dx => tan^-1 y = -int 1/(1 + t^2) dt, [e^x = t => e^x dx = dt] => tan^-1 y + tan^-1(e^x) = C [1] | When x = 1, y = 0 => C = tan^-1(e); hence, the required particular solution is tan^-1 y + tan^-1(e^x) = tan^-1(e) [1]

### 2026-6521-Q29B
- chapter 09 · topic T-09-04 · q_type NUM · marks_part - · q_marks 3 · 2026 MAIN · rel origin
- stem: Find the general solution of the differential equation : y log y dx/dy + x = 2/y.
- givens: y log y dx/dy + x = 2/y
- unknown: general solution
- printed scoring lines (marks): Given differential equation can be written as dx/dy + (1/(y log y)) * x = 2/(y^2 log y) [1] | I.F. = e^(int 1/(y log y) dy) = e^(log(log y)) = log y [1] | Solution is given by x * log y = int (2/(y^2 log y)) * log y dy = int (2/y^2) dy [0.5] | => x log y = -2/y + C or xy log y = -2 + Cy [0.5]

### 2026-6531-Q29B
- chapter 09 · topic T-09-02 · q_type NUM · marks_part - · q_marks 3 · 2026 MAIN · rel origin
- stem: (b) Find a particular solution of the differential equation (x + 1) dy/dx = 2 e^-y - 1, given that y = 0 when x = 0.
- givens: (x + 1) dy/dx = 2 e^-y - 1; y = 0 when x = 0
- unknown: particular solution
- printed scoring lines (marks): (x + 1) dy/dx = 2e^-y - 1 => int e^y/(2 - e^y) dy = int 1/(x + 1) dx [1] | Put 2 - e^y = t => e^y dy = -dt [0.5] | Hence, -int dt/t = log |x + 1| => -log|t| = log|x + 1| - log |c| => (x + 1)(2 - e^y) = c [1] | Put x = y = 0; c = 1; Hence, particular solution is given by (x + 1)(2 - e^y) = 1 or log|x + 1| + log|2 - e^-y| = 0 (sic; (x + 1)(2 - e^y) = 1 gives log|x + 1| + log|2 - e^y| = 0; the printed e^-y form does not satisfy the equation) [0.5]

### 2026C-65B7-Q30B
- chapter 09 · topic T-09-02 · q_type NUM · marks_part - · q_marks 3 · 2026 COMPT · rel origin
- stem: (b) Find the particular solution of the differential equation x (1 + y^2) dx - y (1 + x^2) dy = 0, given that y(1) = 0.
- givens: x (1 + y^2) dx - y (1 + x^2) dy = 0; y(1) = 0
- unknown: particular solution
- printed scoring lines (marks): (b) Given equation is x(1 + y^2) dx - y(1 + x^2) dy = 0 => y/(1 + y^2) dy = x/(1 + x^2) dx [0.5] | Integrating both sides (1/2) log(1 + y^2) = (1/2) log(1 + x^2) + log C [1] | => (1 + y^2) = C^2 (1 + x^2) [0.5] | Now as y(1) = 0, So 1 = C^2 (1 + 1) => C^2 = 1/2. Thus, particular solution is 2(1 + y^2) = (1 + x^2) [1]
