# S6-CH09-r1221 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 32; sample 8 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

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
- MA-09-018 [VERIFIED] MCQ · FAM-09-05 Linear equations · Recognise a linear differential equation (MCQ) · Asks you to choose, from four options, the type of a given differential equation or the one that is not linear. · skeleton: correct option from the key (1); no working is marked
- MA-09-020 [VERIFIED] MCQ · FAM-09-02 Solutions · Count the arbitrary constants or solutions of a differential equation (MCQ) · Asks you to choose, from four options, the number of arbitrary constants in a general or particular solution, or the number of solutions meeting a given condition. · skeleton: correct option from the key (1); no working is marked
- MA-09-021 [VERIFIED] MCQ · FAM-09-03 Variable separable · Find the particular solution of a separable differential equation (MCQ) · Asks you to choose, from four options, the particular solution of a separable differential equation that meets a given condition. · skeleton: correct option from the key (1); no working is marked
- MA-09-022 [VERIFIED] PRF · FAM-09-04 Homogeneous equations · Show a differential equation is homogeneous · Asks you to rewrite a given differential equation as dy/dx and show that its right side is a function of y over x alone. · skeleton: equation rewritten as dy/dx equal to a quotient in x and y (1); right side written as a function of y over x (1)

## Rows

### 2023-6512-Q26A
- chapter 09 · topic T-09-03 · q_type NUM · marks_part - · q_marks 3 · 2023 MAIN · rel origin
- stem: (a) Find the general solution of the differential equation : dx/dy = (e^(x/y)(x/y - 1))/(1 + e^(x/y)).
- givens: dx/dy = e^(x/y)(x/y - 1)/(1 + e^(x/y))
- unknown: general solution
- printed scoring lines (marks): (a) Let x = vy => dx/dy = v + y dv/dy [0.5] | Substituting in the given differential equation, we get v + y dv/dy = e^v (v - 1)/(e^v + 1) => y dv/dy = -(e^v + v)/(e^v + 1) [0.5] | => (e^v + 1)/(e^v + v) dv = -dy/y [0.5] | Integrating we get log |e^v + v| = -log |y| + log C [1] | => e^(x/y) + x/y = C/y or y e^(x/y) + x = C [0.5]

### 2023-6513-Q29A
- chapter 09 · topic T-09-04 · q_type NUM · marks_part - · q_marks 3 · 2023 MAIN · rel origin
- stem: (a) Find the general solution of the differential equation : dy/dx - 2y/x = sin (1/x).
- givens: dy/dx - 2y/x = sin (1/x)
- unknown: general solution
- printed scoring lines (marks): (a) Integrating factor = e^(int -(2/x) dx) = e^(-2 log x) = 1/x^2 [1] | Solution is y . 1/x^2 = int (1/x^2) . sin (1/x) dx + C; Let 1/x = t, -(1/x^2) dx = dt (the ½ is printed beside the Solution line; the substitution line below has no mark of its own) [0.5] | therefore int (1/x^2) . sin (1/x) dx = -int sin t dt = cos t = cos (1/x) [0.5] | therefore y . 1/x^2 = cos (1/x) + C [1]

### 2023-6521-Q29B
- chapter 09 · topic T-09-04 · q_type NUM · marks_part - · q_marks 3 · 2023 MAIN · rel origin
- stem: (b) Find the general solution of the differential equation : (x^2 + 1) dy/dx + 2xy = sqrt(x^2 + 4)
- givens: (x^2 + 1) dy/dx + 2xy = sqrt(x^2 + 4)
- unknown: general solution
- printed scoring lines (marks): Or: Rewriting the given differential equation as: dy/dx + (2x/(1 + x^2)) y = sqrt(x^2 + 4)/(1 + x^2) [0.5] | Integrating factor = e^(int 2x/(1 + x^2) dx) = e^(log(1 + x^2)) = 1 + x^2 [1] | therefore solution of the differential equation is y(1 + x^2) = int (sqrt(x^2 + 4)/(1 + x^2)) . (1 + x^2) dx + c (the words are printed at the foot of p10, the equation and its mark on p11) [0.5] | = int sqrt(x^2 + 4) dx + c; therefore y(1 + x^2) = (x sqrt(x^2 + 4))/2 + 2 log|x + sqrt(x^2 + 4)| + c (the first equation is printed with no mark of its own) [1]

### 2023-6541-Q29B
- chapter 09 · topic T-09-02 · q_type NUM · marks_part - · q_marks 3 · 2023 MAIN · rel origin
- stem: (b) Find the general solution of the differential equation e^x tan y dx + (1 - e^x) sec^2 y dy = 0.
- givens: e^x tan y dx + (1 - e^x) sec^2 y dy = 0
- unknown: general solution
- printed scoring lines (marks): Or: (b) The given D.E. is (sec^2 y/tan y) dy = -(e^x/(1 - e^x)) dx (the first line is printed with no mark of its own) [1] | Integrating => log | tan y | = log | 1 - e^x | + log C (the word is printed with no mark of its own) [1.5] | => tan y = C (1 - e^x) [0.5]

### 2023-6551-Q12
- chapter 09 · topic T-09-01 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: The sum of the order and the degree of the differential equation d/dx((dy/dx)^3) is
- givens: differential equation d/dx((dy/dx)^3) (printed with no right-hand side)
- unknown: order + degree
- options: A) 2 | B) 3 | C) 5 | D) 0
- printed scoring lines (marks): Due to error in the question, 1 mark should be awarded to each student who attempted the question (no key letter printed) [1]

### 2023-65B-Q10
- chapter 09 · topic T-09-02 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: The general solution of the differential equation dy/dx = e^(x - y) is :
- givens: dy/dx = e^(x - y)
- unknown: general solution
- options: A) e^x + e^y = C | B) e^x - e^(-y) = C | C) -e^x - e^y = C | D) e^x - e^y = C
- printed scoring lines (marks): (d) [1]

### 2023-65B-Q29A
- chapter 09 · topic T-09-04 · q_type NUM · marks_part - · q_marks 3 · 2023 MAIN · rel origin
- stem: (a) Find a particular solution of the differential equation dy/dx + y cot x = 4x cosec x, (x != 0), given that y = 0 when x = pi/2.
- givens: dy/dx + y cot x = 4x cosec x, x != 0; y = 0 when x = pi/2
- unknown: particular solution
- printed scoring lines (marks): dy/dx + y.cot x = 4x cosec x; I.F. = e^(int cot x dx) = e^(log (sin x)) = sin x (the first equation of this line is printed with no mark of its own) [1] | Solution is given by: y.(sin x) = int (4x.cosec x).sin x dx [0.5] | => y.sin x = int 4x dx => y.sin x = 2x^2 + C (the first equation of this line is printed with no mark of its own) [1] | Now, y = 0, x = pi/2 gives C = -pi^2/2; Required solution is: y.sin x = 2x^2 - pi^2/2 (the last equation of this line is printed with no mark of its own) [0.5]

### 2023C-65C2-Q04
- chapter 09 · topic T-09-02 · q_type MCQ · marks_part - · q_marks 1 · 2023 COMPT · rel origin
- stem: Solution of the differential equation (1 + y^2) (1 + log x) dx + x dy = 0 is :
- givens: (1 + y^2) (1 + log x) dx + x dy = 0
- unknown: general solution
- options: A) tan^-1 y + log |x| + (log |x|)^2/2 = C | B) tan^-1 y - log |x| + (log |x|)^2/2 = C | C) tan^-1 y - log |x| - (log |x|)^2/2 = C | D) tan^-1 y + log |x| - (log |x|)^2/2 = C
- printed scoring lines (marks): (a) [1]
