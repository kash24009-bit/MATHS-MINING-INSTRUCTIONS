# S6-B0-PILOT · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 58; sample 8 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

Decide each row's code by MAT-10's pattern test (§3.1 to §3.4): pick the one code below whose scoring skeleton a student who has mastered it would use to score full marks on this row with no new idea. If no code passes, write NEW and describe the pattern.
The decisions already made are hidden on purpose; do not open j/CLASSIFY.csv, work/, work/done/ or any S6 file.

## Codebook (chapters 03, 05, 07, 08, 13; VERIFIED codes; DRAFT seeds listed for reference only, never to be chosen)
- MA-03-001 [DRAFT] NUM · FAM-03-01 Types and order · Find the order or a general element of a matrix · Asks you to build a matrix from a rule for its elements or find its possible orders. · skeleton: rule applied; matrix or orders
- MA-03-002 [DRAFT] NUM · FAM-03-02 Matrix operations · Add, subtract and multiply matrices · Asks you to carry out matrix operations and find unknown entries from equal matrices. · skeleton: operation; result; unknowns
- MA-03-003 [DRAFT] PRF · FAM-03-03 Symmetric and skew symmetric · Express a matrix as a sum of symmetric and skew symmetric matrices · Asks you to split a square matrix into a symmetric part and a skew symmetric part and check the sum. · skeleton: symmetric part; skew part; check
- MA-03-004 [DRAFT] PRF · FAM-03-04 Matrix equations · Show a matrix satisfies a given polynomial equation · Asks you to compute powers of a matrix and show that it satisfies a given equation, often to find its inverse. · skeleton: powers; substitution; result
- MA-03-005 [DRAFT] CON · FAM-03-05 Properties of multiplication · Show matrix multiplication is not commutative · Asks you to give or check matrices whose products differ in order or give a zero product. · skeleton: products in both orders; conclusion
- MA-03-006 [DRAFT] NUM · FAM-03-06 Invertible matrices · Find unknown matrices from equations with transposes or products · Asks you to solve a matrix equation using transposes, products or inverses. · skeleton: rearrangement; result
- MA-03-007 [DRAFT] APP · FAM-03-07 Matrix applications · Use matrices to represent and solve a real-life situation · Asks you to write data from a situation as matrices and use operations to answer the question. · skeleton: matrices from data; operation; answer
- MA-03-008 [VERIFIED] MCQ · FAM-03-02 Matrix operations · Find an unknown entry from a matrix product equation (MCQ) · Asks you to choose, from four options, the value of an unknown entry that makes a given product of matrices equal to the stated matrix. · skeleton: correct option from the key (1); no working is marked
- MA-03-009 [VERIFIED] NUM · FAM-03-02 Matrix operations · Find whichever products of two matrices are defined and test invertibility · Asks you to find the products PQ and QP, whichever is defined, and the inverse of each product matrix when it exists, checking whether it is singular. · skeleton: product A = PQ worked out (1); product B = QP worked out (1); |A| non-zero, so A is non-singular and its inverse exists, A^-1 = (1/|A|) adj A (1/2); |B| = 0, so B is singular and its inverse does not exist (1/2)
- MA-03-010 [VERIFIED] MCQ · FAM-03-03 Symmetric and skew symmetric · Find unknown entries of a symmetric matrix (MCQ) · Asks you to choose, from four options, the value of an expression in unknown entries, found by equating the entries of a symmetric matrix with those of its transpose. · skeleton: correct option from the key (1); no working is marked
- MA-05-001 [DRAFT] CON · FAM-05-01 Continuity · Check continuity of a piecewise function at a point · Asks you to compare the left-hand limit, right-hand limit and value of a function at a point and conclude. · skeleton: left-hand limit; right-hand limit; value; conclusion
- MA-05-002 [DRAFT] NUM · FAM-05-01 Continuity · Find constants that make a function continuous · Asks you to set the limits equal to the value of the function and solve for the unknown constants. · skeleton: limits; equation; constants
- MA-05-003 [DRAFT] CON · FAM-05-01 Continuity · Find the points where a function is not continuous · Asks you to find every point where a given function fails to be continuous, with reasons. · skeleton: points checked; conclusion
- MA-05-004 [DRAFT] CON · FAM-05-02 Differentiability · Check differentiability of a function at a point · Asks you to compare the left and right derivatives at a point and decide whether the function is differentiable there. · skeleton: left derivative; right derivative; conclusion
- MA-05-005 [DRAFT] NUM · FAM-05-03 Chain rule · Differentiate a composite function using the chain rule · Asks you to find the derivative of a function of a function using the chain rule. · skeleton: outer derivative; inner derivative; product
- MA-05-006 [DRAFT] NUM · FAM-05-04 Inverse trigonometric derivatives · Differentiate inverse trigonometric functions, often after a substitution · Asks you to simplify an inverse trigonometric expression with a substitution and then differentiate it. · skeleton: substitution; simplification; derivative
- MA-05-007 [DRAFT] NUM · FAM-05-05 Implicit differentiation · Find the derivative of an implicit function · Asks you to differentiate both sides of an equation in x and y and solve for the derivative. · skeleton: differentiation of each term; collecting terms; derivative
- MA-05-008 [DRAFT] NUM · FAM-05-06 Exponential and logarithmic · Differentiate exponential and logarithmic functions · Asks you to differentiate expressions with exponential and logarithmic functions using the rules. · skeleton: rules applied; derivative
- MA-05-009 [VERIFIED] NUM · FAM-05-07 Logarithmic differentiation · Use logarithmic differentiation for a power of a function · Asks you to take logarithms of both sides to differentiate a function raised to a function. · skeleton: function split as u + v, logarithm of each power taken and differentiated to (1/u) du/dx and (1/v) dv/dx (1); du/dx and dv/dx written out (1); dy/dx = du/dx + dv/dx with both terms (1)
- MA-05-010 [DRAFT] NUM · FAM-05-08 Parametric differentiation · Differentiate functions given in parametric form · Asks you to find the derivative of y with respect to x when both are given in terms of a parameter. · skeleton: derivatives with respect to the parameter; ratio
- MA-05-011 [DRAFT] PRF · FAM-05-09 Second order derivatives · Find a second derivative and show it satisfies an equation · Asks you to find the second derivative of a function and show it fits a given differential relation. · skeleton: first derivative; second derivative; substitution; result
- MA-05-012 [VERIFIED] MCQ · FAM-05-02 Differentiability · Find constants making a piecewise function differentiable at a point (MCQ) · Asks you to choose, from four options, values of the constants that make a piecewise function continuous and differentiable at the point where its pieces meet. · skeleton: correct option from the key (1); no working is marked
- MA-05-013 [VERIFIED] MCQ · FAM-05-02 Differentiability · Solve an inequality between a function and its derivative (MCQ) · Asks you to choose, from four options, the values of x for which the derivative of a power function is greater than the function itself. · skeleton: correct option from the key (1); no working is marked
- MA-05-014 [VERIFIED] MCQ · FAM-05-04 Inverse trigonometric derivatives · Differentiate an inverse trigonometric function with respect to another (MCQ) · Asks you to choose, from four options, the derivative of one inverse trigonometric expression with respect to another inverse trigonometric expression. · skeleton: correct option from the key (1); no working is marked
- MA-05-015 [VERIFIED] PRF · FAM-05-05 Implicit differentiation · Use a zero implicit derivative to prove the dependent variable's value · Asks you to differentiate an implicit equation in x and y, set the derivative equal to zero and prove the stated values of y. · skeleton: equation rewritten with the inverse trigonometric function and differentiated with respect to y, giving dx/dy in terms of y (1); dy/dx as its reciprocal, set equal to zero, giving the values of y (1)
- MA-05-016 [VERIFIED] NUM · FAM-05-09 Second order derivatives · Find the second derivative of parametric functions at a point · Asks you to find the first derivative from parametric equations, differentiate it again with respect to the parameter, divide by dx/dt and evaluate at a point. · skeleton: dx/dt and dy/dt found, dy/dx = (dy/dt)/(dx/dt) simplified (1); d^2y/dx^2 = d/dt(dy/dx) . dt/dx worked out (1); parameter value at the given point found and d^2y/dx^2 evaluated there (1)
- MA-07-001 [DRAFT] NUM · FAM-07-01 Standard integrals · Integrate using standard formulae after simplification · Asks you to simplify an expression and integrate it using standard results. · skeleton: simplification; standard integrals; constant
- MA-07-002 [VERIFIED] NUM · FAM-07-02 Substitution · Integrate by substitution · Asks you to choose a substitution that turns the integral into a standard form and integrate it. · skeleton: integrand rearranged and a substitution chosen with its differential (1/2); integral rewritten in the new variable as a standard form and integrated (1); result back in the original variable with the constant of integration (1/2)
- MA-07-003 [DRAFT] NUM · FAM-07-03 Trigonometric integrals · Integrate trigonometric functions using identities · Asks you to rewrite a trigonometric expression with identities so that it can be integrated. · skeleton: identity used; integration; result
- MA-07-004 [DRAFT] NUM · FAM-07-04 Partial fractions · Integrate using partial fractions · Asks you to split a rational function into partial fractions and integrate each part. · skeleton: partial fractions; constants; integration; result
- MA-07-005 [DRAFT] NUM · FAM-07-05 Integration by parts · Integrate by parts · Asks you to choose the two parts well and apply integration by parts, sometimes twice. · skeleton: choice of parts; formula; result
- MA-07-006 [DRAFT] NUM · FAM-07-05 Integration by parts · Integrate exponential times a function plus its derivative · Asks you to spot the form where the exponential multiplies a function plus its derivative and integrate it quickly. · skeleton: recognising the form; result
- MA-07-007 [VERIFIED] NUM · FAM-07-06 Special forms · Integrate expressions with a quadratic in the denominator or a root · Asks you to rewrite the integrand, by completing the square or a substitution, as a special standard integral of a quadratic or its root and integrate it. · skeleton: integrand rewritten, by an identity or by completing the square, so that a square plus or minus a constant appears (1/2); substitution with its differential (1/2); special standard integral applied (1/2); result back in the original variable, simplified, with the constant of integration (1/2)
- MA-07-008 [DRAFT] NUM · FAM-07-06 Special forms · Integrate a linear expression over a quadratic · Asks you to write the numerator as a multiple of the derivative of the quadratic plus a constant and integrate both parts. · skeleton: splitting the numerator; two integrals; result
- MA-07-009 [DRAFT] NUM · FAM-07-07 Definite integrals · Evaluate a definite integral using the fundamental theorem · Asks you to find an antiderivative and evaluate it between the given limits. · skeleton: antiderivative; limits substituted; value
- MA-07-010 [VERIFIED] NUM · FAM-07-08 Properties of definite integrals · Evaluate a definite integral using its properties · Asks you to use properties of definite integrals, such as even and odd functions or replacing x by the sum of limits minus x, to evaluate it. · skeleton: integrand rationalised (1/2); integral split into two parts (1); first part even, so int_(-a)^a f(x) dx = 2 int_0^a f(x) dx used (1); first part evaluated by the standard inverse sine integral between the limits (1); second part odd, so its integral is zero (1); value of the integral (1/2)
- MA-07-011 [DRAFT] PRF · FAM-07-08 Properties of definite integrals · Prove a result about a definite integral using properties · Asks you to show a definite integral equals a given value using the properties of definite integrals. · skeleton: property; steps; result
- MA-07-012 [VERIFIED] MCQ · FAM-07-02 Substitution · Integrate by substitution to find an unknown coefficient (MCQ) · Asks you to choose, from four options, the value of an unknown coefficient in an indefinite integral worked out by substitution. · skeleton: correct option from the key (1); no working is marked
- MA-07-013 [VERIFIED] AR · FAM-07-08 Properties of definite integrals · Judge a definite integral value and the even function property (A-R) · Asks you to judge whether a stated value of a definite integral and the even function property are true, and whether the property explains the value. · skeleton: correct option from the key (1); no working is marked
- MA-08-001 [VERIFIED] NUM · FAM-08-01 Area under curves · Find the area under a curve between given limits · Asks you to set up and evaluate the integral that gives the area between a curve and an axis. · skeleton: curve identified and the region above the x-axis, below the curve, between the given lines described (1/2); area written as the integral of y between the given limits (2); antiderivative substituted at the limits (1 1/2); area in square units (1)
- MA-08-002 [VERIFIED] NUM · FAM-08-01 Area under curves · Find the area enclosed by a circle, parabola or ellipse · Asks you to find the area of a standard curve or a part of it using symmetry and integration. · skeleton: equation rewritten in standard form and the curve identified (1/2); y written as a function of x for the part above the axis (1); area written by symmetry as a multiple of the integral over one quadrant (1); standard antiderivative substituted at the limits (1 1/2); area in square units (1)
- MA-08-003 [DRAFT] GRF · FAM-08-01 Area under curves · Sketch the region and set up the integral for an area · Asks you to draw the region bounded by the given lines and curves and write the integral for its area. · skeleton: sketch with points of intersection; integral
- MA-08-004 [VERIFIED] NUM · FAM-08-01 Area under curves · Find the area of the region between a curve and a line · Asks you to sketch the region bounded by a curve and a line, find their points of intersection, and integrate the difference of the two functions between them. · skeleton: correct figure of the curve and the line with the region between them shaded (1); curve and line identified and their points of intersection found (1); area written as the integral of the upper function minus the lower between the intersection points (1); antiderivative substituted at the limits (1); area in square units (1)
- MA-13-001 [DRAFT] NUM · FAM-13-01 Conditional probability · Find the conditional probability of an event · Asks you to find the probability of an event given that another has happened. · skeleton: formula; probabilities; value
- MA-13-002 [DRAFT] NUM · FAM-13-02 Multiplication theorem · Use the multiplication theorem for events · Asks you to find the probability that several events happen together, with or without replacement. · skeleton: formula; probabilities; value
- MA-13-003 [DRAFT] PRF · FAM-13-03 Independent events · Show whether two events are independent · Asks you to check whether the probability of both events equals the product of their probabilities. · skeleton: probabilities; check; conclusion
- MA-13-004 [VERIFIED] APP · FAM-13-04 Total probability · Use the theorem of total probability · Asks you to define the causes as a partition, write the probability of the event under each cause, and add the products to find the probability of the event. · skeleton: events defined: each cause and the event of interest, the causes forming a partition of the sample space, with the probability of each cause (1); conditional probability of the event under each cause written (1); theorem of total probability: sum over the causes of the probability of the cause times the conditional probability of the event, evaluated to its value (1 1/2)
- MA-13-005 [VERIFIED] APP · FAM-13-05 Bayes' theorem · Use Bayes' theorem to find the probability of a cause · Asks you to find the probability that an observed event came from a particular cause, using Bayes' theorem with the probabilities of the causes and of the event under each. · skeleton: Bayes' theorem: probability of the chosen cause times the conditional probability of the event under it, over the total probability of the event, evaluated to the fraction (1 1/2); in SQP2627-041-Q35 the events, their probabilities and the total probability are marked in the shared set-up and part (i)
- MA-13-006 [DRAFT] NUM · FAM-13-06 Probability distributions · Find the probability distribution and mean of a random variable · Asks you to list the values of a random variable with their probabilities and find its mean. · skeleton: values; probabilities; mean
- MA-13-007 [DRAFT] APP · FAM-13-07 Case-based probability · Answer a probability case study from a real situation · Asks you to read a described situation and answer linked questions on conditional or total probability. · skeleton: events defined; each part solved
- MA-13-008 [VERIFIED] MCQ · FAM-13-01 Conditional probability · Find a conditional probability from equally likely outcomes (MCQ) · Asks you to choose, from four options, the probability of an event given that another has happened, by counting outcomes of the given event and those common to both. · skeleton: correct option from the key (1); no working is marked
- MA-13-009 [VERIFIED] MCQ · FAM-13-03 Independent events · Find the probability that independent events all happen (MCQ) · Asks you to choose, from four options, the probability that several independent events all happen, by multiplying their probabilities. · skeleton: correct option from the key (1); no working is marked
- MA-13-010 [VERIFIED] MCQ · FAM-13-03 Independent events · Find an unknown probability when exactly one independent event occurs (MCQ) · Asks you to choose, from four options, an unknown probability, given the probability that exactly one of two independent events occurs, using the complements and the product rule. · skeleton: correct option from the key (1); no working is marked

## Rows

### SQP2627-041-Q06
- chapter 03 · topic T-03-02 · q_type MCQ · marks_part - · q_marks 1 · 2027 SQP · rel origin
- stem: If [1 x] [[1, 0], [0, 2]] [[4], [-1]] = O, then value of x is
- givens: [1 x] [[1, 0], [0, 2]] [[4], [-1]] = O
- unknown: x
- options: A) -2 | B) -1 | C) 1 | D) 2
- printed scoring lines (marks): (D) [1]

### SQP2627-041-Q10
- chapter 05 · topic T-05-02 · q_type MCQ · marks_part - · q_marks 1 · 2027 SQP · rel origin
- stem: The values of x for which the derivative of the function y = x^4 is greater than the value of the function are
- givens: y = x^4; derivative greater than the value of the function
- unknown: values of x with dy/dx > y
- options: A) 0 < x < 4 | B) 0 < x <= 4 | C) x < 0 or x > 4 | D) x < 0 or x >= 4
- printed scoring lines (marks): (A) [1]

### SQP2627-041-Q17
- chapter 13 · topic T-13-01 · q_type MCQ · marks_part - · q_marks 1 · 2027 SQP · rel origin
- stem: A die is thrown twice. What is the probability that at least one number is 4, given the sum of the numbers appearing is a multiple of 5?
- givens: a die thrown twice; condition: sum of the numbers is a multiple of 5
- unknown: P(at least one number is 4 | sum is a multiple of 5)
- options: A) 3/5 | B) 4/5 | C) 3/7 | D) 4/7
- printed scoring lines (marks): (D) [1]

### SQP2627-041-Q18
- chapter 13 · topic T-13-03 · q_type MCQ · marks_part - · q_marks 1 · 2027 SQP · rel origin
- stem: A and B are two independent events such that P(A) = 1/6, P(B) = k. If the probability of occurrence of exactly one of them is 1/3, then find the value of k.
- givens: A, B independent; P(A) = 1/6; P(B) = k; P(exactly one of A, B) = 1/3
- unknown: k
- options: A) 1/4 | B) 2/3 | C) 3/4 | D) 5/6
- printed scoring lines (marks): (A) [1]

### SQP2627-041-Q19
- chapter 07 · topic T-07-07 · q_type AR · marks_part - · q_marks 1 · 2027 SQP · rel origin
- stem: Assertion: The value of the integral int_(-1)^1 |x - 2| dx is 4. Reason: If f(-x) = f(x) then int_(-a)^a f(x)dx = 2 int_0^a f(x)dx
- givens: Assertion: int_(-1)^1 |x - 2| dx = 4; Reason: f(-x) = f(x) => int_(-a)^a f(x) dx = 2 int_0^a f(x) dx
- unknown: truth of A and R and whether R explains A
- printed scoring lines (marks): (B) [1]

### SQP2627-041-Q28B
- chapter 05 · topic T-05-07 · q_type NUM · marks_part - · q_marks 3 · 2027 SQP · rel origin
- stem: If y = x^(log x) + (log x)^x; x > 1, then evaluate dy/dx
- givens: y = x^(log x) + (log x)^x; x > 1
- unknown: dy/dx
- printed scoring lines (marks): Let y = x^(log x) + (log x)^x = u + v where u = x^(log x) and v = (log x)^x; log u = (log x)^2 and log v = x.log(log x); (1/u) du/dx = 2(log x).(1/x) and (1/v) dv/dx = log(log x) + 1/(log x) [1] | du/dx = x^(log x)(2(log x).(1/x)) and dv/dx = (log x)^x (log(log x) + 1/(log x)) [1] | dy/dx = du/dx + dv/dx => dy/dx = (2/x) x^(log x) log x + (log x)^x (log(log x) + 1/(log x)) [1]

### SQP2627-041-Q33
- chapter 07 · topic T-07-07 · q_type NUM · marks_part - · q_marks 5 · 2027 SQP · rel origin
- stem: Evaluate int_(-a)^a sqrt((a - x)/(a + x)) dx
- givens: int_(-a)^a sqrt((a - x)/(a + x)) dx
- unknown: value of the integral
- printed scoring lines (marks): I = int_(-a)^a sqrt((a - x)/(a + x) x (a - x)/(a - x)) dx [0.5] | = int_(-a)^a (a - x)/sqrt(a^2 - x^2) dx = int_(-a)^a a/sqrt(a^2 - x^2) dx - int_(-a)^a x/sqrt(a^2 - x^2) dx = I_1 - I_2 [1] | I_1 = a int_(-a)^a 1/sqrt(a^2 - x^2) dx = 2a int_0^a 1/sqrt(a^2 - x^2) dx using int_(-a)^a f(x) dx = 2 int_0^a f(x) dx if f(-x) = f(x) [1] | I_1 = 2a [sin^-1(x/a)]_0^a = 2a(pi/2) = pi*a [1] | and I_2 = int_(-a)^a x/sqrt(a^2 - x^2) dx = 0 using int_(-a)^a f(x) dx = 0 if f(-x) = -f(x) [1] | I = I_1 - I_2 = pi*a [0.5]

### SQP2627-041-Q34B
- chapter 08 · topic T-08-01 · q_type NUM · marks_part - · q_marks 5 · 2027 SQP · rel origin
- stem: Using Integration, find the area of the region bounded by the curve y^2 = 2x and the line x - 2y = 0.
- givens: curve y^2 = 2x; line x - 2y = 0
- unknown: area of the region bounded by the curve and the line
- printed scoring lines (marks): 1 mark for correct figure: parabola y^2 = 2x and line x = 2y, region between them shaded from (0,0) to (8, 4) [1] | y^2 = 2x represents a parabola, whose points of intersection with the given line x = 2y are (0, 0), (8, 4) [1] | Area = int_0^8 (sqrt(2x) - x/2) dx [1] | = [sqrt(2)(2/3) x^(3/2) - x^2/4]_0^8 [1] | = 64/3 - 16 = 16/3 sq. units [1]
