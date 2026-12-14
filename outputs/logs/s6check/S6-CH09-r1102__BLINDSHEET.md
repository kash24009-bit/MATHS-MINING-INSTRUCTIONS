# S6-CH09-r1102 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 34; sample 8 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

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
- MA-09-019 [VERIFIED] MCQ · FAM-09-05 Linear equations · Identify the type of a given differential equation (MCQ) · Asks you to choose, from four options, whether a given equation is variable separable, homogeneous, first order linear or of undefined degree. · skeleton: correct option from the key (1); no working is marked
- MA-09-020 [VERIFIED] MCQ · FAM-09-02 Solutions · Count the arbitrary constants or solutions of a differential equation (MCQ) · Asks you to choose, from four options, the number of arbitrary constants in a general or particular solution, or the number of solutions meeting a given condition. · skeleton: correct option from the key (1); no working is marked

## Rows

### 2024-6513-Q02
- chapter 09 · topic T-09-02 · q_type MCQ · marks_part - · q_marks 1 · 2024 MAIN · rel origin
- stem: The solution of the differential equation dy/dx = 1/log y is :
- givens: dy/dx = 1/log y
- unknown: solution of the differential equation
- options: A) log y = x + c | B) y log y - y = x + c | C) log y - y = x + c | D) y log y + y = x + c
- printed scoring lines (marks): (B) [1]

### 2024-6521-Q07
- chapter 09 · topic T-09-03 · q_type MCQ · marks_part - · q_marks 1 · 2024 MAIN · rel origin
- stem: The differential equation dy/dx = F(x, y) will not be a homogeneous differential equation, if F(x, y) is :
- givens: dy/dx = F(x, y)
- unknown: the F(x, y) for which the equation is not homogeneous
- options: A) cos x - sin (y/x) | B) y/x | C) (x^2 + y^2)/(xy) | D) cos^2 (x/y)
- printed scoring lines (marks): (A) [1]

### 2024-6542-Q09
- chapter 09 · topic T-09-01 · q_type MCQ · marks_part - · q_marks 1 · 2024 MAIN · rel origin
- stem: The number of arbitrary constants in the particular solution of the differential equation log (dy/dx) = 3x + 4y; y(0) = 0 is/are
- givens: log (dy/dx) = 3x + 4y; y(0) = 0
- unknown: number of arbitrary constants in the particular solution
- options: A) 2 | B) 1 | C) 0 | D) 3
- printed scoring lines (marks): (C) [1]

### 2024-6543-Q09
- chapter 09 · topic T-09-04 · q_type MCQ · marks_part - · q_marks 1 · 2024 MAIN · rel origin
- stem: The integrating factor of the differential equation dy/dx + (2/x) y = 0, x != 0 is :
- givens: dy/dx + (2/x) y = 0; x != 0
- unknown: integrating factor
- options: A) 2/x | B) x^2 | C) e^(2/x) | D) e^(log (2x))
- printed scoring lines (marks): (B) [1]

### 2024-6551-Q14
- chapter 09 · topic T-09-01 · q_type MCQ · marks_part - · q_marks 1 · 2024 MAIN · rel origin
- stem: The order of the differential equation d^4y/dx^4 - sin(d^2y/dx^2) = 5 is :
- givens: d^4y/dx^4 - sin(d^2y/dx^2) = 5
- unknown: order of the differential equation
- options: A) 4 | B) 3 | C) 2 | D) not defined
- printed scoring lines (marks): (A) [1]

### 2024-6552-Q14
- chapter 09 · topic T-09-02 · q_type MCQ · marks_part - · q_marks 1 · 2024 MAIN · rel origin
- stem: The general solution of the differential equation dy/dx = e^(x+y) is :
- givens: dy/dx = e^(x+y)
- unknown: general solution
- options: A) e^x + e^(-y) = c | B) e^(-x) + e^(-y) = c | C) e^(x+y) = c | D) 2e^(x+y) = c
- printed scoring lines (marks): (A) [1]

### 2024-65B-Q29B
- chapter 09 · topic T-09-04 · q_type NUM · marks_part - · q_marks 3 · 2024 MAIN · rel origin
- stem: (b) Solve the differential equation dy/dx + 2y tan x = sin x, given that y = 0, when x = pi/3.
- givens: dy/dx + 2y tan x = sin x; y = 0 when x = pi/3
- unknown: particular solution
- printed scoring lines (marks): dy/dx + 2y tan x = sin x; I.F. = e^(int 2 tan x dx) = e^(2 log sec x) = sec^2 x [1] | therefore y sec^2 x = int sin x sec^2 x dx = int sec x tan x dx = sec x + c [1.5] | y = 0, x = pi/3 => 0 = 2 + c => c = -2; => y sec^2 x = sec x - 2 Or y = cos x - 2cos^2 x (the last line is printed with no mark of its own) [0.5]

### 2024C-65S1-Q14
- chapter 09 · topic T-09-01 · q_type MCQ · marks_part - · q_marks 1 · 2024 COMPT · rel origin
- stem: The number of arbitrary constants in the general solution of the differential equation dy/dx + y = 0 is :
- givens: dy/dx + y = 0
- unknown: number of arbitrary constants
- options: A) 0 | B) 1 | C) 2 | D) 3
- printed scoring lines (marks): (B) [1]
