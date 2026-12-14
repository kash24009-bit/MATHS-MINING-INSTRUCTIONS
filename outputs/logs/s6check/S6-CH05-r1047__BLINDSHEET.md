# S6-CH05-r1047 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 76; sample 8 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

Decide each row's code by MAT-10's pattern test (§3.1 to §3.4): pick the one code below whose scoring skeleton a student who has mastered it would use to score full marks on this row with no new idea. If no code passes, write NEW and describe the pattern.
The decisions already made are hidden on purpose; do not open j/CLASSIFY.csv, work/, work/done/ or any S6 file.

## Codebook (chapters 05; VERIFIED codes; DRAFT seeds listed for reference only, never to be chosen)
- MA-05-001 [VERIFIED] CON · FAM-05-01 Continuity · Check continuity of a piecewise function at a point · Asks you to compare the left-hand limit, right-hand limit and value of a function at a point and conclude. · skeleton: value at the point and the left-hand and right-hand limits found, a modulus piece first rewritten without the modulus (1 1/2); conclusion from comparing them (1/2)
- MA-05-002 [VERIFIED] NUM · FAM-05-01 Continuity · Find constants that make a piecewise function continuous where pieces meet · Asks you to equate the pieces of a piecewise function at each point where they meet and solve for the unknown constants. · skeleton: equation from continuity at the first meeting point (1/2); equation at the second meeting point (1/2); each constant (1/2 + 1/2)
- MA-05-003 [DRAFT] CON · FAM-05-01 Continuity · Find the points where a function is not continuous · Asks you to find every point where a given function fails to be continuous, with reasons. · skeleton: points checked; conclusion
- MA-05-004 [VERIFIED] CON · FAM-05-02 Differentiability · Check differentiability of a function at a point · Asks you to compare the left and right derivatives at a point and decide whether the function is differentiable there. · skeleton: a modulus function first rewritten piecewise where needed (1); left-hand derivative from its limit (1/2 to 1); right-hand derivative (1/2 to 1); conclusion from comparing them (1/2 to 1)
- MA-05-005 [VERIFIED] NUM · FAM-05-03 Chain rule · Differentiate a composite function using the chain rule · Asks you to find the derivative of a function of a function using the chain rule, and where asked show it equals a given expression. · skeleton: chain rule applied layer by layer with each layer differentiated (1 to 2 1/2, often printed in one cell); derivative simplified or shown equal to the stated expression (1/2 to 1)
- MA-05-006 [VERIFIED] NUM · FAM-05-04 Inverse trigonometric derivatives · Differentiate inverse trigonometric functions, often after a substitution · Asks you to simplify an inverse trigonometric expression with a substitution and then differentiate it. · skeleton: substitution chosen (1/2 to 1); expression simplified with an identity to a multiple of the new variable (1 to 2); written back in x (1/2); derivative (1/2 to 1)
- MA-05-007 [VERIFIED] NUM · FAM-05-05 Implicit differentiation · Find the derivative of an implicit function · Asks you to differentiate both sides of an equation in x and y and solve for the derivative, at a point or as a stated result where asked. · skeleton: both sides differentiated with respect to x (1 to 1 1/2); dy/dx collected and solved (1/2); value at the point or stated result where asked (1/2)
- MA-05-008 [VERIFIED] NUM · FAM-05-06 Exponential and logarithmic · Differentiate exponential and logarithmic functions · Asks you to differentiate expressions with exponential and logarithmic functions using the rules. · skeleton: product or quotient rule set up with the exponential and power terms (1); derivative simplified (1)
- MA-05-009 [VERIFIED] NUM · FAM-05-07 Logarithmic differentiation · Use logarithmic differentiation for a power of a function · Asks you to take logarithms of both sides to differentiate a function raised to a function. · skeleton: function split as u + v, logarithm of each power taken and differentiated to (1/u) du/dx and (1/v) dv/dx (1); du/dx and dv/dx written out (1); dy/dx = du/dx + dv/dx with both terms (1)
- MA-05-010 [VERIFIED] NUM · FAM-05-08 Parametric differentiation · Differentiate functions given in parametric form · Asks you to find the derivative of y with respect to x when both are given in terms of a parameter, at a given parameter value where asked. · skeleton: derivatives of x and y with respect to the parameter (1/2 to 1); dy/dx as their ratio, simplified (1/2 to 1); value at the given parameter where asked (1/2)
- MA-05-011 [VERIFIED] PRF · FAM-05-09 Second order derivatives · Find a second derivative and show it satisfies an equation · Asks you to find the second derivative of a function and show it fits a given differential relation. · skeleton: first derivative (1/2 to 2); second derivative (1/2 to 1); written in terms of the function or substituted (1/2 to 1); stated relation shown (1/2 to 1)
- MA-05-012 [VERIFIED] MCQ · FAM-05-02 Differentiability · Find constants making a piecewise function differentiable at a point (MCQ) · Asks you to choose, from four options, values of the constants that make a piecewise function continuous and differentiable at the point where its pieces meet. · skeleton: correct option from the key (1); no working is marked
- MA-05-013 [VERIFIED] MCQ · FAM-05-02 Differentiability · Solve an inequality between a function and its derivative (MCQ) · Asks you to choose, from four options, the values of x for which the derivative of a power function is greater than the function itself. · skeleton: correct option from the key (1); no working is marked
- MA-05-014 [VERIFIED] MCQ · FAM-05-04 Inverse trigonometric derivatives · Differentiate an inverse trigonometric function with respect to another (MCQ) · Asks you to choose, from four options, the derivative of one inverse trigonometric expression with respect to another inverse trigonometric expression. · skeleton: correct option from the key (1); no working is marked
- MA-05-015 [VERIFIED] PRF · FAM-05-05 Implicit differentiation · Use a zero implicit derivative to prove the dependent variable's value · Asks you to differentiate an implicit equation in x and y, set the derivative equal to zero and prove the stated values of y. · skeleton: equation rewritten with the inverse trigonometric function and differentiated with respect to y, giving dx/dy in terms of y (1); dy/dx as its reciprocal, set equal to zero, giving the values of y (1)
- MA-05-016 [VERIFIED] NUM · FAM-05-09 Second order derivatives · Find the second derivative of parametric functions at a point · Asks you to find the first derivative from parametric equations, differentiate it again with respect to the parameter, divide by dx/dt and evaluate at a point. · skeleton: dx/dt and dy/dt found, dy/dx = (dy/dt)/(dx/dt) simplified (1); d^2y/dx^2 = d/dt(dy/dx) . dt/dx worked out (1); parameter value at the given point found and d^2y/dx^2 evaluated there (1)
- MA-05-017 [VERIFIED] AR · FAM-05-01 Continuity · Judge a claim about continuity of a function at a point (A-R) · Asks you to judge a claim that a function is continuous at a point, a reason about limits or bounded values, and whether the reason explains the claim. · skeleton: correct option from the key (1); no working is marked
- MA-05-018 [VERIFIED] NUM · FAM-05-01 Continuity · Evaluate a limit to find or check the value for continuity · Asks you to evaluate a function's limit at the point where it is defined separately, by factorising or a standard limit, and equate it to the value there. · skeleton: limit at the point evaluated by factorising or a standard trigonometric limit (1 to 2); value of the function at the point (1/2); constant found or continuity concluded from their equality (1/2)
- MA-05-019 [VERIFIED] MCQ · FAM-05-01 Continuity · Find the value that makes a function continuous at a point (MCQ) · Asks you to choose, from four options, the constant that makes a function continuous at a point, found from a standard or factorised limit there. · skeleton: correct option from the key (1); no working is marked
- MA-05-020 [VERIFIED] MCQ · FAM-05-01 Continuity · Find constants that join the pieces of a function continuously (MCQ) · Asks you to choose, from four options, the constants that make a piecewise function continuous where its pieces meet. · skeleton: correct option from the key (1); no working is marked
- MA-05-021 [VERIFIED] MCQ · FAM-05-01 Continuity · Find where a function is not continuous (MCQ) · Asks you to choose, from four options, the points where a given function is not continuous, or a statement about its continuity that is not correct. · skeleton: correct option from the key (1); no working is marked
- MA-05-022 [VERIFIED] AR · FAM-05-02 Differentiability · Judge a claim about the differentiability of a function (A-R) · Asks you to judge a claim that a function is not differentiable at a point, a reason about its continuity there, and whether the reason explains the claim. · skeleton: correct option from the key (1); no working is marked
- MA-05-023 [VERIFIED] MCQ · FAM-05-02 Differentiability · Decide where a modulus or greatest integer function is differentiable (MCQ) · Asks you to choose, from four options, the correct or incorrect statement, or the count, about where a modulus or greatest integer function is continuous or differentiable. · skeleton: correct option from the key (1); no working is marked
- MA-05-024 [VERIFIED] MCQ · FAM-05-02 Differentiability · Relate the sets of continuous and differentiable functions (MCQ) · Asks you to choose, from four diagrams, the one that shows the relation between the set of continuous functions and the set of differentiable functions. · skeleton: correct option from the key (1); no working is marked
- MA-05-025 [VERIFIED] MCQ · FAM-05-02 Differentiability · Compare a power function's derivatives at opposite points (MCQ) · Asks you to choose, from four options, the true relation between the values of a power function and its derivative at two opposite points. · skeleton: correct option from the key (1); no working is marked
- MA-05-026 [VERIFIED] NUM · FAM-05-02 Differentiability · Differentiate one piece of a piecewise function on its interval · Asks you to pick the piece of a piecewise function that holds on an interval, differentiate it, and evaluate the derivative at a point where asked. · skeleton: piece that holds on the interval chosen and differentiated, with the value at the point where asked (1)
- MA-05-027 [VERIFIED] MCQ · FAM-05-03 Chain rule · Differentiate a composite function by the chain rule (MCQ) · Asks you to choose, from four options, the derivative of a function of another function, such as an exponential, logarithmic or trigonometric one, or its value at a point. · skeleton: correct option from the key (1); no working is marked
- MA-05-028 [VERIFIED] NUM · FAM-05-04 Inverse trigonometric derivatives · Differentiate one inverse trigonometric function with respect to another · Asks you to simplify inverse trigonometric expressions with a substitution and find the derivative of one with respect to the other as a ratio of derivatives. · skeleton: substitution made (1/2); first expression simplified to the new variable (1 1/2); where the second is not the new variable itself, it is simplified the same way (1 1/2) and each derivative written (1/2 + 1/2); derivative of one with respect to the other (1/2 to 1)
- MA-05-029 [VERIFIED] MCQ · FAM-05-04 Inverse trigonometric derivatives · Differentiate an inverse trigonometric function directly (MCQ) · Asks you to choose, from four options, the derivative of an inverse trigonometric function of x or of a simple function, written in x or in y. · skeleton: correct option from the key (1); no working is marked
- MA-05-030 [VERIFIED] MCQ · FAM-05-04 Inverse trigonometric derivatives · Simplify an inverse trigonometric expression and then differentiate it (MCQ) · Asks you to choose, from four options, the derivative of an inverse trigonometric expression that a trigonometric identity reduces to a linear function of x. · skeleton: correct option from the key (1); no working is marked
- MA-05-031 [VERIFIED] MCQ · FAM-05-05 Implicit differentiation · Find the derivative of an implicit function (MCQ) · Asks you to choose, from four options, dy/dx for an equation in x and y, found by differentiating both sides. · skeleton: correct option from the key (1); no working is marked
- MA-05-032 [VERIFIED] PRF · FAM-05-05 Implicit differentiation · Prove an implicit derivative result by first solving for the dependent variable · Asks you to rearrange an implicit equation, square and factorise it, discard the excluded factor, write y in terms of x and differentiate to the stated result. · skeleton: equation rearranged and squared (1/2); factorised (1); excluded factor discarded and y written in terms of x (1/2); derivative found equal to the stated result (1)
- MA-05-033 [VERIFIED] PRF · FAM-05-05 Implicit differentiation · Prove an implicit derivative result with a trigonometric substitution · Asks you to substitute sines for both variables in an implicit equation, simplify with sum to product formulas, and differentiate the resulting inverse sine relation. · skeleton: both variables written as sines of new angles (1); equation turned with sum to product formulas (1); simplified to a relation between the angles (1); relation written in inverse sines (1/2); differentiated and solved for the derivative (1 1/2)
- MA-05-034 [VERIFIED] MCQ · FAM-05-06 Exponential and logarithmic · Simplify a logarithm with a variable base before differentiating (MCQ) · Asks you to choose, from four options, the derivative of a logarithm whose base is a function of x, after simplifying it with logarithm rules. · skeleton: correct option from the key (1); no working is marked
- MA-05-035 [VERIFIED] NUM · FAM-05-08 Parametric differentiation · Differentiate one function with respect to another function · Asks you to differentiate two functions of the same variable and divide the derivatives to find the derivative of one with respect to the other. · skeleton: each function named and differentiated with respect to the common variable (1/2 to 2 each); derivative of one with respect to the other as the ratio (1/2 to 1)
- MA-05-036 [VERIFIED] MCQ · FAM-05-08 Parametric differentiation · Differentiate one function with respect to another (MCQ) · Asks you to choose, from four options, the derivative of one function of x, such as a power, exponential, trigonometric or logarithmic one, with respect to another function of x. · skeleton: correct option from the key (1); no working is marked
- MA-05-037 [VERIFIED] NUM · FAM-05-07 Logarithmic differentiation · Take logarithms of an equation in both variables to find the derivative · Asks you to take logarithms of both sides of an equation with powers in x and y, differentiate implicitly and solve for dy/dx. · skeleton: logarithms taken of both sides (1/2 to 1); both sides differentiated with the product rule (1 to 1 1/2); dy/dx collected and simplified or shown equal to the stated result (1/2)
- MA-05-038 [VERIFIED] MCQ · FAM-05-09 Second order derivatives · Find an expression in the second derivative of a function (MCQ) · Asks you to choose, from four options, the value of an expression in the first and second derivatives of a given function, in terms of x or y. · skeleton: correct option from the key (1); no working is marked
- MA-05-039 [VERIFIED] MCQ · FAM-05-09 Second order derivatives · Find the second derivative of parametric functions at a point (MCQ) · Asks you to choose, from four options, the value of the second derivative of y with respect to x at a given value of the parameter. · skeleton: correct option from the key (1); no working is marked
- MA-05-040 [VERIFIED] PRF · FAM-05-09 Second order derivatives · Prove a second order relation by clearing the first derivative and differentiating · Asks you to write the first derivative so that a factor clears it, differentiate that equation again and rearrange it to the stated second order relation. · skeleton: first derivative found, directly or from the parametric derivatives (1 to 2); multiplied by a factor to give a simple equation (1/2 to 1); that equation differentiated again (1 1/2 to 2); rearranged to the stated relation (1/2 to 1)
- MA-05-041 [VERIFIED] PRF · FAM-05-09 Second order derivatives · Find the second derivative of an implicit function and show its form · Asks you to differentiate an implicit equation for the first derivative, differentiate that again using the chain rule, and show the stated expression. · skeleton: equation differentiated (1/2); first derivative in terms of y (1/2); differentiated again with the chain rule (1/2); first derivative substituted to give the stated expression (1/2)
- MA-05-042 [VERIFIED] NUM · FAM-05-01 Continuity · Find two constants making a modulus quotient function continuous at a point · Asks you to rewrite the modulus quotient pieces without the modulus, equate the left-hand limit, right-hand limit and value at the point, and find both constants. · skeleton: pieces rewritten without the modulus and the left-hand and right-hand limits found (1); left-hand limit, right-hand limit and value equated (1); each constant (1/2 + 1/2)
- MA-05-043 [VERIFIED] PRF · FAM-05-05 Implicit differentiation · Prove an implicit derivative by solving for one variable and inverting · Asks you to solve an implicit trigonometric equation for x in terms of y, differentiate it with respect to y and take the reciprocal to prove the stated dy/dx. · skeleton: x written in terms of y (1); dx/dy found (1); dy/dx as its reciprocal (1/2); stated result shown (1/2)
- MA-05-044 [VERIFIED] NUM · FAM-05-02 Differentiability · Find constants making a piecewise function differentiable where its pieces meet · Asks you to equate the pieces at the meeting point for continuity, then equate the left and right derivatives there, and solve for both constants. · skeleton: continuity at the meeting point used to equate the one-sided limits (1); first constant (1/2); left and right derivatives at the meeting point equated (1); second constant (1/2)
- MA-05-045 [VERIFIED] MCQ · FAM-05-03 Chain rule · Find a constant from the derivative of a determinant function (MCQ) · Asks you to choose, from four options, the constant for which the derivative of a function given as a determinant takes a stated value at a point. · skeleton: correct option from the key (1); no working is marked
- MA-05-046 [VERIFIED] MCQ · FAM-05-08 Parametric differentiation · Find the derivative of functions given in parametric form (MCQ) · Asks you to choose, from four options, dy/dx when x and y are both given in terms of a parameter. · skeleton: correct option from the key (1); no working is marked
- MA-05-047 [VERIFIED] MCQ · FAM-05-07 Logarithmic differentiation · Differentiate a function raised to a function by logarithms (MCQ) · Asks you to choose, from four options, the derivative of a function raised to a function, or its value at a point, found by taking logarithms. · skeleton: correct option from the key (1); no working is marked

## Rows

### 2024-6511-Q13
- chapter 05 · topic T-05-03 · q_type MCQ · marks_part - · q_marks 1 · 2024 MAIN · rel origin
- stem: The derivative of sin (x^2) w.r.t. x, at x = sqrt(pi) is :
- givens: sin (x^2); x = sqrt(pi)
- unknown: derivative of sin (x^2) at x = sqrt(pi)
- options: A) 1 | B) -1 | C) -2 sqrt(pi) | D) 2 sqrt(pi)
- printed scoring lines (marks): (C) [1]

### 2024-6513-Q22B
- chapter 05 · topic T-05-05 · q_type NUM · marks_part - · q_marks 2 · 2024 MAIN · rel origin
- stem: (b) If x^(1/3) + y^(1/3) = 1, find dy/dx at the point (1/8, 1/8).
- givens: x^(1/3) + y^(1/3) = 1; point (1/8, 1/8)
- unknown: dy/dx at (1/8, 1/8)
- printed scoring lines (marks): (1/3) x^(-2/3) + (1/3) y^(-2/3) dy/dx = 0; dy/dx = -x^(-2/3)/y^(-2/3) [1.5] | (dy/dx)_(1/8, 1/8) = -4/4 = -1 [0.5]

### 2024-6522-Q25A
- chapter 05 · topic T-05-02 · q_type CON · marks_part - · q_marks 2 · 2024 MAIN · rel origin
- stem: (a) Check the differentiability of f(x) = |cos x| at x = pi/2.
- givens: f(x) = |cos x|; x = pi/2
- unknown: whether f is differentiable at x = pi/2
- printed scoring lines (marks): f(x) = |cos x| = {cos x, 0 <= x <= pi/2; -cos x, pi/2 <= x <= pi}; LHD at pi/2 = lim(h->0) (f(pi/2 - h) - f(pi/2))/(-h) = lim(h->0) (cos(pi/2 - h) - 0)/(-h) = lim(h->0) sinh/(-h) = -1 (the piecewise definition is printed with no mark of its own) [1] | RHD at pi/2 = lim(h->0) (f(pi/2 + h) - f(pi/2))/h = lim(h->0) (-cos(pi/2 + h) - 0)/h = lim(h->0) sinh/h = 1 [0.5] | LHD != RHD; therefore f is not differentiable at x = pi/2 [0.5]

### 2024-6533-Q02
- chapter 05 · topic T-05-09 · q_type MCQ · marks_part - · q_marks 1 · 2024 MAIN · rel origin
- stem: If y = sin^-1 x, then d^2y/dx^2 is :
- givens: y = sin^-1 x
- unknown: d^2y/dx^2 in terms of y
- options: A) sec y | B) sec y tan y | C) sec^2 y tan y | D) tan^2 y sec y
- printed scoring lines (marks): (C) [1]

### 2024-6541-Q07
- chapter 05 · topic T-05-01 · q_type MCQ · marks_part - · q_marks 1 · 2024 MAIN · rel origin
- stem: For what value of k, the function given below is continuous at x = 0 ? f(x) = { (sqrt(4 + x) - 2)/x, x != 0 ; k, x = 0 }
- givens: f(x) = (sqrt(4 + x) - 2)/x for x != 0; f(x) = k for x = 0
- unknown: k for continuity at x = 0
- options: A) 0 | B) 1/4 | C) 1 | D) 4
- printed scoring lines (marks): (B) [1]

### 2024-6541-Q22B
- chapter 05 · topic T-05-06 · q_type PRF · marks_part - · q_marks 2 · 2024 MAIN · rel origin
- stem: (b) If x^y = e^(x - y), prove that dy/dx = (log x)/(1 + log x)^2.
- givens: x^y = e^(x - y)
- unknown: dy/dx = log x/(1 + log x)^2
- printed scoring lines (marks): As, x^y = e^(x - y) => log(x^y) = log(e^(x - y)) => y log x = (x - y) => y = x/(1 + log x) [1] | Now, Differentiating both the sides wrt x: dy/dx = ((log x + 1).1 - x(1/x))/(log x + 1)^2 = log x/(1 + log x)^2 [1]

### 2024C-65S1-Q06
- chapter 05 · topic T-05-03 · q_type MCQ · marks_part - · q_marks 1 · 2024 COMPT · rel origin
- stem: If y = log sqrt(sec sqrt(x)), then the value of dy/dx at x = pi^2/16 is :
- givens: y = log sqrt(sec sqrt(x)); x = pi^2/16
- unknown: dy/dx at x = pi^2/16
- options: A) 1/pi | B) pi | C) 1/2 | D) 1/4
- printed scoring lines (marks): (A) [1]

### 2024C-65S2-Q07
- chapter 05 · topic T-05-08 · q_type MCQ · marks_part - · q_marks 1 · 2024 COMPT · rel origin
- stem: If x = at^2 and y = 2at, then dy/dx is equal to :
- givens: x = at^2; y = 2at
- unknown: dy/dx
- options: A) 2at | B) 1/t | C) -1/t^2 | D) -1/(2at^3)
- printed scoring lines (marks): (B) [1]
