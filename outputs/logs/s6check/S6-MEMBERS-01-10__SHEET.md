# S6-MEMBERS-01-10 · repeat-group member check · check_s6.py
Members (non-leader rows of the repeat groups) in chapters 01, 02, 03, 04, 05, 06, 07, 08, 09, 10: 19.
For each member decide by MAT-10 §3.1 whether its current code passes (KEEP) or not (WRONG, with the VERIFIED code that passes).
Write the file <unit>__CHECK.csv: group_id,instance_id,code_now,verdict,code_right,reason.

## Codebook of the chapters (VERIFIED)
- MA-07-002 NUM · Integrate by substitution · Asks you to choose a substitution that turns the integral into a standard form and integrate it. · skeleton: integrand rearranged and a substitution chosen with its differential (1/2); integral rewritten in the new variable as a standard form and integrated (1); result back in the original variable with the constant of integration (1/2)
- MA-07-003 NUM · Integrate trigonometric functions using identities · Asks you to rewrite a trigonometric expression with identities so that it can be integrated. · skeleton: integrand rewritten with a double-angle or half-angle identity (1); simplified to a form with a standard antiderivative, such as a derivative over its function (1/2 to 1); result with the constant of integration, or the value between the limits (1)
- MA-07-004 NUM · Integrate a rational function with distinct linear factors by partial fractions · Asks you to split a rational function whose denominator has distinct linear factors into partial fractions and integrate each part as a logarithm. · skeleton: partial fractions with the constants found (1 1/2); each part integrated as a logarithm, with the constant of integration (1 1/2)
- MA-07-005 NUM · Integrate by parts · Asks you to choose the two parts well and apply integration by parts, sometimes twice, for an indefinite integral or between limits. · skeleton: integration by parts applied with the two parts chosen (1); the remaining integral rewritten, by splitting the fraction or a substitution, and integrated (1); result with the constant of integration, or the value between the limits (1)
- MA-07-006 NUM · Integrate exponential times a function plus its derivative · Asks you to spot the form where the exponential multiplies a function plus its derivative and integrate it quickly. · skeleton: integrand rewritten as the exponential times a function plus its derivative, with an identity where needed (1); the function and its derivative identified (1/2 to 1); result as the exponential times the function, with the constant of integration or between the limits (1/2 to 1)
- MA-07-007 NUM · Integrate expressions with a quadratic in the denominator or a root · Asks you to rewrite the integrand, by completing the square or a substitution, as a special standard integral of a quadratic or its root and integrate it. · skeleton: integrand rewritten, by an identity or by completing the square, so that a square plus or minus a constant appears (1/2); substitution with its differential (1/2); special standard integral applied (1/2); result back in the original variable, simplified, with the constant of integration (1/2)
- MA-07-008 NUM · Integrate a linear expression over a quadratic or its square root · Asks you to write the numerator as a multiple of the derivative of the quadratic plus a constant, then integrate both parts, one by completing the square. · skeleton: numerator written as A times the derivative of the quadratic plus B, with A and B found (1); the two integrals separated, one by substitution and one by completing the square (1); result with the constant of integration (1)
- MA-07-010 NUM · Evaluate a definite integral using even, odd or symmetry properties · Asks you to use the even and odd function properties, or the matching properties over 0 to 2a, to split or simplify a definite integral and evaluate it. · skeleton: integrand rationalised (1/2); integral split into two parts (1); first part even, so int_(-a)^a f(x) dx = 2 int_0^a f(x) dx used (1); first part evaluated by the standard inverse sine integral between the limits (1); second part odd, so its integral is zero (1); value of the integral (1/2)
- MA-07-011 PRF · Prove a result about a definite integral using properties · Asks you to show a definite integral equals a given value using the properties of definite integrals. · skeleton: the property that the integral from 0 to a of f(x) equals that of f(a - x) applied (1); the given relations substituted (1); the two forms added and the result shown (1)
- MA-07-012 MCQ · Integrate by substitution and choose the result or a coefficient (MCQ) · Asks you to choose, from four options, an indefinite integral worked out by substitution, or the value of an unknown coefficient in it. · skeleton: correct option from the key (1); no working is marked
- MA-07-013 AR · Judge a definite integral value and the even function property (A-R) · Asks you to judge whether a stated value of a definite integral and the even function property are true, and whether the property explains the value. · skeleton: correct option from the key (1); no working is marked
- MA-07-014 NUM · Find a function from its derivative and a given value · Asks you to integrate a given derivative, often by a substitution, and use a given value of the function to find the constant of integration. · skeleton: function written as the integral of the given derivative (1); integrand rearranged and integrated (1); constant found from the given value (1/2); function stated (1/2)
- MA-07-015 MCQ · Find a function from its derivative and a given value (MCQ) · Asks you to choose, from four options, the function whose derivative is given, using a given value of the function to fix the constant. · skeleton: correct option from the key (1); no working is marked
- MA-07-016 MCQ · Simplify with identities or log laws, then integrate (MCQ) · Asks you to choose, from four options, an indefinite integral found by simplifying the integrand with trigonometric identities or laws of logarithms into standard integrals. · skeleton: correct option from the key (1); no working is marked
- MA-07-017 MCQ · Integrate a special standard form of a quadratic or its root (MCQ) · Asks you to choose, from four options, an indefinite integral that becomes a special standard form of a quadratic or its root, directly, by completing the square or by substitution. · skeleton: correct option from the key (1); no working is marked
- MA-07-018 MCQ · Recognise an integrand as the derivative of a product (MCQ) · Asks you to choose, from four options, an integral of the exponential times a function plus its derivative, or a similar product form, recognised as a derivative. · skeleton: correct option from the key (1); no working is marked
- MA-07-019 MCQ · Evaluate a definite integral or find an unknown in it (MCQ) · Asks you to choose, from four options, the value of a definite integral, or an unknown constant or limit that makes it take a given value. · skeleton: correct option from the key (1); no working is marked
- MA-07-020 MCQ · Use a property of definite integrals to evaluate or rewrite one (MCQ) · Asks you to choose, from four options, a value or an equal form of a definite integral by using a property, such as an odd or even integrand. · skeleton: correct option from the key (1); no working is marked
- MA-07-021 NUM · Rationalise a root of a quotient, then integrate the standard parts · Asks you to rationalise the square root of a quotient, split the result into standard integrals with a quadratic root and integrate each. · skeleton: integrand rationalised so that a square root of a quadratic is in the denominator (1); split into standard integrals (1/2 to 1); each part integrated by a substitution or a special standard integral, with the constant of integration (1 to 2)
- MA-07-022 NUM · Integrate a rational function with a repeated linear factor by partial fractions · Asks you to split a rational function with a repeated linear factor into partial fractions, including the squared term, and integrate each part. · skeleton: partial fractions with a term for each power of the repeated factor, constants found (2 1/2 to 3); each part integrated, the squared term as a power, with the constant of integration (2 to 2 1/2)
- MA-07-023 NUM · Integrate a rational function with linear and quadratic factors by partial fractions · Asks you to split a rational function with a linear and an irreducible quadratic factor into partial fractions and integrate to logarithms and an inverse tangent. · skeleton: partial fractions A over the linear factor plus Bx + C over the quadratic (1/2 to 2); constants found (1 to 1 1/2); parts integrated as logarithms and an inverse tangent, with the constant of integration (1 1/2 to 2 1/2)
- MA-07-024 NUM · Integrate a rational function in x squared using partial fractions · Asks you to put x squared equal to t to split a product of two quadratics in x squared into partial fractions and integrate to inverse tangents. · skeleton: x squared put equal to t and the partial fractions set up (1/2 to 1); constants found (1); parts written back in x and integrated as inverse tangents, with the constant of integration (1 to 2 1/2)
- MA-07-025 NUM · Substitute, then integrate the resulting rational function by partial fractions · Asks you to substitute for a trigonometric function or x squared so that the integrand becomes a rational function, then integrate it by partial fractions. · skeleton: integrand rearranged, with an identity where needed, and the substitution with its differential (1/2 to 2); partial fractions with the constants (1 to 2); parts integrated (1 to 1 1/2); result in the original variable with the constant of integration (1/2)
- MA-07-026 NUM · Split using half-angle identities and integrate by parts so terms cancel · Asks you to rewrite the integrand with half-angle identities, split it, and integrate one part by parts so that the remaining integral cancels the other part. · skeleton: integrand rewritten with half-angle identities and split into two integrals (1/2 to 1); one part integrated by parts (1 to 1 1/2); the remaining integrals cancel (1); result with the constant of integration (1/2)
- MA-07-027 NUM · Simplify an inverse trigonometric integrand by substitution, then integrate by parts · Asks you to simplify an inverse trigonometric integrand by a trigonometric substitution or identity, then integrate the result by parts. · skeleton: substitution or identity, with its differential, that simplifies the inverse trigonometric function (1 to 2); integral rewritten in the new variable (1 to 2); integration by parts (1 to 1 1/2); result in the original variable with the constant, or the value between the limits (1/2 to 1)
- MA-07-028 NUM · Evaluate a definite integral of a modulus function by splitting the interval · Asks you to split the interval at the points where each expression inside a modulus changes sign, remove the moduli and evaluate each part. · skeleton: interval split at the zeros of the expressions inside the moduli, with the signs removed (1 to 1 1/2); each part integrated between its limits (1); value (1/2 to 1)
- MA-07-029 NUM · Evaluate a definite integral using the sum of limits minus variable property · Asks you to replace x by the sum of the limits minus x, add the two forms of the integral, and evaluate the simpler integral that results. · skeleton: property that the integral of f(x) from a to b equals that of f(a + b - x) applied (1 to 2); the two forms added (1/2 to 1); the simpler integral evaluated, by a substitution or identity where needed (1 to 3); value (1/2 to 1 1/2)
- MA-07-030 NUM · Find unknown limits from given values of definite integrals · Asks you to evaluate definite integrals with unknown limits and solve the equations their given values make for the limits. · skeleton: first integral evaluated and equated to its value (1); second integral evaluated and equated to its value (1); limits found (1)
- MA-09-001 NUM · Find the order and degree of a differential equation · Asks you to find the highest derivative and its power in a differential equation, or say the degree is not defined. · skeleton: order of the equation (1/2); degree of the equation (1/2)
- MA-09-003 NUM · Solve a differential equation by separating variables · Asks you to separate the variables, integrate both sides and write the general solution with its constant. · skeleton: equation rearranged so the variables can be separated (1/2); both sides set up as integrals with the variables separated (1); both sides integrated to the general solution with the constant (1 1/2)
- MA-09-004 NUM · Solve a homogeneous differential equation · Asks you to write the equation as a function of y over x, substitute y equals vx, separate the variables, integrate and write the general solution. · skeleton: dy/dx (or dx/dy) written as a function of y/x (1/2); y = vx (or x = vy) substituted with dy/dx = v + x dv/dx (1/2 to 1); equation reduced to separable form in v and x (1/2 to 1); both sides integrated, by partial fractions where needed (1 to 2); v replaced by y/x to give the general solution (1/2)
- MA-09-005 NUM · Solve a linear differential equation using an integrating factor · Asks you to write the equation in standard linear form, find the integrating factor and integrate to the general solution with its constant. · skeleton: equation written in the linear form dy/dx + Py = Q or dx/dy + Px = Q (1/2 to 1); integrating factor found (1); solution written as y (or x) times the I.F. equals the integral of Q times the I.F. (1); integral evaluated, by parts where needed, to the general solution with the constant (1/2 to 3)
- MA-09-006 NUM · Find the particular solution of a separable differential equation · Asks you to separate the variables, integrate both sides, then use the given condition to find the constant and state the particular solution. · skeleton: variables separated (1/2 to 1); both sides integrated to the general solution with the constant (1 to 1 1/2); constant found from the given condition and the particular solution stated (1/2)
- MA-09-007 APP · Solve a rate equation from a real situation with its starting value · Asks you to solve the rate equation a real situation gives, by separating the variables, and use the starting value to write the quantity as a function of time. · skeleton: variables separated (1/2); both sides integrated with the constant (1/2 to 1); constant found from the starting value and the function of time stated (1/2)
- MA-09-008 AR · Judge a general solution as a family of curves (A-R) · Asks you to judge whether a general solution represents a family of curves, whether an arbitrary constant has zero derivative, and whether the reason explains the assertion. · skeleton: correct option from the key (1); no working is marked
- MA-09-009 MCQ · Find the order and degree of a differential equation (MCQ) · Asks you to choose, from four options, the order and degree of a differential equation, or their sum, product or difference, read from its highest order derivative and its power. · skeleton: correct option from the key (1); no working is marked
- MA-09-010 NUM · Find the particular solution of a homogeneous differential equation · Asks you to show the equation is homogeneous, substitute y equals vx, separate the variables and integrate, then use the given condition to find the constant. · skeleton: dy/dx written as a homogeneous function, y = vx substituted with dy/dx = v + x dv/dx and the equation reduced to separable form in v and x (1); both sides integrated and v replaced by y/x to give the general solution with the constant (1); constant found from the given condition and the particular solution stated (1)
- MA-09-011 NUM · Find the particular solution of a linear differential equation · Asks you to write the equation in standard linear form, find the integrating factor, integrate to the general solution, then use the given condition to find the constant. · skeleton: equation written in the linear form dy/dx + Py = Q (1/2); integrating factor I.F. = e^(int P dx) found (1/2); solution y times I.F. = int Q times I.F. dx written and the integral begun, by parts where needed (1/2); integration completed with the constant of integration (1/2); constant found from the given condition (1/2); particular solution stated (1/2)
- MA-09-012 APP · Find a constant or a time from a rate equation solution · Asks you to put a given or measured value into the solution of a rate equation to find its constant, then the time a stated value is reached. · skeleton: constant put into the solution, given or found from a stated condition (1); target value substituted and the time found (1)
- MA-09-013 AR · Judge a general and a particular solution of a separable equation (A-R) · Asks you to judge whether a stated general solution of a separable equation is right, whether a stated particular solution can occur, and whether the reason explains the assertion. · skeleton: correct option from the key (1); no working is marked
- MA-09-014 MCQ · Solve a separable differential equation and choose its general solution (MCQ) · Asks you to choose, from four options, the general solution of a separable differential equation, or the family of curves that solution represents. · skeleton: correct option from the key (1); no working is marked
- MA-09-015 AR · Judge whether a differential equation is homogeneous (A-R) · Asks you to judge whether a given equation is homogeneous, whether the stated test of the form dy/dx equals F of y over x is right, and whether it explains. · skeleton: correct option from the key (1); no working is marked
- MA-09-016 MCQ · Identify a homogeneous function or homogeneous differential equation (MCQ) · Asks you to choose, from four options, the function that is, or is not, homogeneous in x and y, or that makes dy/dx equal to it homogeneous. · skeleton: correct option from the key (1); no working is marked
- MA-09-017 MCQ · Find the integrating factor of a linear differential equation (MCQ) · Asks you to choose, from four options, the integrating factor of a linear equation in y or in x, after writing it in standard linear form. · skeleton: correct option from the key (1); no working is marked
- MA-09-018 MCQ · Identify the differential equation that is not linear (MCQ) · Asks you to choose, from four options, the differential equation that cannot be written in linear form in y or in x. · skeleton: correct option from the key (1); no working is marked

## Members

G0001 · leader 2025-6572-Q32B · code now MA-07-029
### 2025C-65S1-Q27B
- chapter 07 · topic T-07-07 · q_type NUM · marks_part - · q_marks 3 · 2025 COMPT · rel origin
- stem: (b) Evaluate : int_0^pi (x sin x)/(1 + cos^2 x) dx
- givens: int_0^pi (x sin x)/(1 + cos^2 x) dx
- unknown: value of the integral
- printed scoring lines (marks): I = int_0^pi (x sin x)/(1 + cos^2 x) dx ...(i) = int_0^pi ((pi - x) sin (pi - x))/(1 + cos^2 (pi - x)) dx; I = int_0^pi ((pi - x) sin x)/(1 + cos^2 x) dx ...(ii) [0.5] | Adding (i) and (ii): 2I = int_0^pi (pi sin x)/(1 + cos^2 x) dx [0.5] | => I = (pi/2) int_0^pi (sin x)/(1 + cos^2 x) dx; Put cos x = t => -sin x dx = dt (½ printed between these two lines) [0.5] | I = -(pi/2) int_1^-1 dt/(1 + t^2) [0.5] | = pi [tan^-1 t]_0^1 = pi^2/4 [1]

G0002 · leader 2025-6552-Q28 · code now MA-09-010
### 2025C-65S1-Q29B
- chapter 09 · topic T-09-03 · q_type NUM · marks_part - · q_marks 3 · 2025 COMPT · rel origin
- stem: (b) For the differential equation dy/dx - y/x + cosec (y/x) = 0, find the particular solution, given that y = 0 when x = 1.
- givens: dy/dx - y/x + cosec (y/x) = 0; y = 0 when x = 1
- unknown: particular solution
- printed scoring lines (marks): dy/dx = y/x - cosec (y/x); Put y/x = v i.e. y = vx => dy/dx = v + x dv/dx [0.5] | The differential equation reduces to v + x dv/dx = v - cosec v [0.5] | sin v dv = -(1/x) dx => int sin v dv = -int dx/x => -cos v = -log |x| - C [1] | or, cos v = log |x| + C' => cos (y/x) = log |x| + C'; y = 0, x = 1 gives C' = 1 (½ printed between the cos (y/x) line and the C' = 1 line) [0.5] | therefore Solution is given by cos (y/x) = log |x| + 1 [0.5]

G0003 · leader 2026-6511-Q29A · code now MA-09-004
### 2026-6513-Q30A
- chapter 09 · topic T-09-03 · q_type NUM · marks_part - · q_marks 3 · 2026 MAIN · rel origin
- stem: Find the general solution of the differential equation (y^2 - x^2) dx = 2xy dy
- givens: (y^2 - x^2) dx = 2xy dy
- unknown: general solution
- printed scoring lines (marks): Given differential equation is dy/dx = (1/2)[y/x - x/y] [0.5] | Put y = vx => dy/dx = v + x dv/dx [0.5] | The given differential equation becomes v + x dv/dx = (1/2)[v - 1/v] => 2v dv/(1 + v^2) = -dx/x [0.5] | => int 2v dv/(1 + v^2) = -int dx/x => log(1 + v^2) = -log|x| + log C [1] | => log(1 + v^2)|x| = log C => (1 + v^2)x = C => x^2 + y^2 = Cx [0.5]

G0003 · leader 2026-6511-Q29A · code now MA-09-005
### 2026-6521-Q29B
- chapter 09 · topic T-09-04 · q_type NUM · marks_part - · q_marks 3 · 2026 MAIN · rel origin
- stem: Find the general solution of the differential equation : y log y dx/dy + x = 2/y.
- givens: y log y dx/dy + x = 2/y
- unknown: general solution
- printed scoring lines (marks): Given differential equation can be written as dx/dy + (1/(y log y)) * x = 2/(y^2 log y) [1] | I.F. = e^(int 1/(y log y) dy) = e^(log(log y)) = log y [1] | Solution is given by x * log y = int (2/(y^2 log y)) * log y dy = int (2/y^2) dy [0.5] | => x log y = -2/y + C or xy log y = -2 + Cy [0.5]

G0003 · leader 2026-6511-Q29A · code now MA-09-004
### 2026-6531-Q29A
- chapter 09 · topic T-09-03 · q_type NUM · marks_part - · q_marks 3 · 2026 MAIN · rel origin
- stem: (a) Find the general solution of the differential equation 2x^2 dy/dx = y^2 + 2xy.
- givens: 2x^2 dy/dx = y^2 + 2xy
- unknown: general solution
- printed scoring lines (marks): 2x^2 dy/dx = y^2 + 2xy => dy/dx = (1/2)(y/x)^2 + y/x [0.5] | Put y = vx and dy/dx = v + x dv/dx [0.5] | Hence, v + x dv/dx = (1/2)v^2 + v => int (1/v^2) dv = int (1/(2x)) dx [1] | => -1/v = (1/2) log x + c => -x/y = (1/2) log x + c [1]

G0003 · leader 2026-6511-Q29A · code now MA-09-004
### 2026-6532-Q27A
- chapter 09 · topic T-09-03 · q_type NUM · marks_part - · q_marks 3 · 2026 MAIN · rel origin
- stem: (a) Find the general solution of the differential equation (x^2 + y^2) dy = xy dx.
- givens: (x^2 + y^2) dy = xy dx
- unknown: general solution
- printed scoring lines (marks): dy/dx = xy/(x^2 + y^2) [0.5] | Put y = vx and dy/dx = v + x dv/dx [0.5] | Hence, v + x dv/dx = v/(1 + v^2) => x dv/dx = -v^3/(1 + v^2) => int (v^2 + 1)/v^3 dv = -int dx/x [1] | => log|v| - 1/(2v^2) = -log|x| + c => log|y/x| - x^2/(2y^2) = -log|x| + c or log y = x^2/(2y^2) + c [1]

G0003 · leader 2026-6511-Q29A · code now MA-09-005
### 2025C-65S1-Q29A
- chapter 09 · topic T-09-04 · q_type NUM · marks_part - · q_marks 3 · 2025 COMPT · rel origin
- stem: (a) Find the general solution of the differential equation (2x^2 + y) dx = x dy.
- givens: (2x^2 + y) dx = x dy
- unknown: general solution
- printed scoring lines (marks): (2x^2 + y) dx = x dy => dy/dx - (1/x) . y = 2x [1] | I.F. = e^(-int (1/x) dx) = 1/x [1] | Solution is given by, y . (1/x) = int 2x . (1/x) dx [0.5] | => y/x = 2x + C or y = 2x^2 + Cx [0.5]

G0003 · leader 2026-6511-Q29A · code now MA-09-004
### 2025C-65S2-Q28A
- chapter 09 · topic T-09-03 · q_type NUM · marks_part - · q_marks 3 · 2025 COMPT · rel origin
- stem: (a) Find the general solution of the differential equation x^2 dy/dx = x^2 + xy + y^2.
- givens: x^2 dy/dx = x^2 + xy + y^2
- unknown: general solution
- printed scoring lines (marks): dy/dx = y^2/x^2 + y/x + 1 [0.5] | Put y/x = v i.e. y = vx => dy/dx = v + x dv/dx [1] | Equation becomes v + x dv/dx = v^2 + v + 1 [0.5] | 1/(v^2 + 1) dv = dx/x (printed with no mark of its own). Integrating, we get tan^-1 v = log |x| + C => tan^-1 (y/x) = log|x| + C [1]

G0004 · leader 2026-6512-Q05 · code now MA-09-009
### 2025-6541-Q16
- chapter 09 · topic T-09-01 · q_type MCQ · marks_part - · q_marks 1 · 2025 MAIN · rel origin
- stem: The order and degree of the differential equation (d^2y/dx^2)^2 + (dy/dx)^2 = x sin(dy/dx) are :
- givens: (d^2y/dx^2)^2 + (dy/dx)^2 = x sin(dy/dx)
- unknown: order and degree
- options: A) order 2, degree 2 | B) order 2, degree 1 | C) order 2, degree not defined | D) order 1, degree not defined
- printed scoring lines (marks): (C) [1]

G0004 · leader 2026-6512-Q05 · code now MA-09-009
### 2025-6563-Q12
- chapter 09 · topic T-09-01 · q_type MCQ · marks_part - · q_marks 1 · 2025 MAIN · rel origin
- stem: The order and degree of the differential equation [(d^2y)/(dx^2) - 1]^2 = dy/dx are, respectively :
- givens: [(d^2y)/(dx^2) - 1]^2 = dy/dx
- unknown: order and degree
- options: A) 2, 2 | B) 2, not defined | C) 1, 2 | D) 1, not defined
- printed scoring lines (marks): (A) [1]

G0005 · leader 2026-6512-Q27A · code now MA-09-004
### 2026-6533-Q30A
- chapter 09 · topic T-09-03 · q_type NUM · marks_part - · q_marks 3 · 2026 MAIN · rel origin
- stem: (a) Find the general solution of the differential equation (x^2 - y^2) dx + 2xy dy = 0.
- givens: (x^2 - y^2) dx + 2xy dy = 0
- unknown: general solution
- printed scoring lines (marks): dy/dx = (y^2 - x^2)/(2xy); Put y = vx and dy/dx = v + x dv/dx [1] | Thus, v + x dv/dx = (v^2 - 1)/(2v) => x dv/dx = -(1 + v^2)/(2v) => int 2v/(1 + v^2) dv = -int dx/x [0.5] | => log|1 + v^2| = -log|x| + log |c| [1] | => 1 + v^2 = c/x => x^2 + y^2 = cx [0.5]

G0006 · leader 2026-6532-Q27B · code now MA-09-011
### 2025C-65S2-Q28B
- chapter 09 · topic T-09-04 · q_type NUM · marks_part - · q_marks 3 · 2025 COMPT · rel origin
- stem: (b) Find the particular solution of the differential equation dy/dx - 3y cot x = sin 2x, given that y = 2 when x = pi/2.
- givens: dy/dx - 3y cot x = sin 2x; y = 2 when x = pi/2
- unknown: particular solution
- printed scoring lines (marks): I.F. = e^(int -3cotx dx) = sin^-3 x [1] | Solution is y. sin^-3 x = int sin2x . sin^-3 x dx + C; y. sin^-3 x = 2 int cosecx . cotx dx + C [1] | y. sin^-3 x = -2cosecx + C; putting y = 2, x = pi/2 gives C = 4 (printed with no mark of its own below the ½) [0.5] | Particular solution is y. sin^-3 x = -2cosecx + 4 or y = -2sin^2 x + 4sin^3 x [0.5]

G0007 · leader 2026-6543-Q12 · code now MA-09-009
### 2026-6551-Q13
- chapter 09 · topic T-09-01 · q_type MCQ · marks_part - · q_marks 1 · 2026 MAIN · rel origin
- stem: The order and degree of the differential equation 1 + (d^3y/dx^3)^3 = lambda (d^2y/dx^2) is :
- givens: 1 + (d^3y/dx^3)^3 = lambda (d^2y/dx^2)
- unknown: order and degree
- options: A) Order = 3, Degree = 3 | B) Order = 2, Degree = 2 | C) Order = 3, Degree = 1 | D) Order = 2, Degree = 1
- printed scoring lines (marks): (A) [1]

G0007 · leader 2026-6543-Q12 · code now MA-09-009
### 2026-6552-Q13
- chapter 09 · topic T-09-01 · q_type MCQ · marks_part - · q_marks 1 · 2026 MAIN · rel origin
- stem: The order and degree of differential equation d^2y/dx^2 = 1 - (d^3y/dx^3)^2 is :
- givens: d^2y/dx^2 = 1 - (d^3y/dx^3)^2
- unknown: order and degree
- options: A) Order = 3, Degree = 3 | B) Order = 2, Degree = 2 | C) Order = 3, Degree = 2 | D) Order = 2, Degree = 1
- printed scoring lines (marks): (C) [1]

G0008 · leader 2026-6553-Q28 · code now MA-09-011
### 2025-6573-Q34
- chapter 09 · topic T-09-04 · q_type NUM · marks_part - · q_marks 5 · 2025 MAIN · rel origin
- stem: Solve the differential equation (x - sin y) dy + (tan y) dx = 0, given y(0) = 0.
- givens: (x - sin y) dy + (tan y) dx = 0; y(0) = 0
- unknown: particular solution
- printed scoring lines (marks): The differential equation can be written as: dx/dy + cot y . x = cos y, which is a linear order differential equation [1] | Here, P = cot y, Q = cos y, I.F. (Integrating Factor) = e^(int cot y dy) = e^(log sin y) = sin y [1.5] | The solution is, x(sin y) = int cos y . sin y dy [1] | => x(sin y) = (sin y)^2/2 + C, For x = 0, y = 0, C = 0. [1] | therefore The Particular solution is: x sin y = (sin^2 y)/2 or sin y = 2x or y = sin^-1 2x [0.5]

G0009 · leader SQP2627-041-Q29A · code now MA-09-006
### 2026-6513-Q30B
- chapter 09 · topic T-09-02 · q_type NUM · marks_part - · q_marks 3 · 2026 MAIN · rel origin
- stem: Find the particular solution of the differential equation (1 + e^(2x)) dy + (1 + y^2) e^x dx = 0, given that y(1) = 0.
- givens: (1 + e^(2x)) dy + (1 + y^2) e^x dx = 0; y(1) = 0
- unknown: particular solution
- printed scoring lines (marks): Given differential equation is dy/(1 + y^2) = e^x/(1 + e^(2x)) dx (sic; the minus sign is missing: (1 + e^(2x)) dy + (1 + y^2) e^x dx = 0 gives dy/(1 + y^2) = -e^x/(1 + e^(2x)) dx, as the next printed line has it) [1] | => int dy/(1 + y^2) = -int e^x/(1 + e^(2x)) dx => tan^-1 y = -int 1/(1 + t^2) dt, [e^x = t => e^x dx = dt] => tan^-1 y + tan^-1(e^x) = C [1] | When x = 1, y = 0 => C = tan^-1(e); hence, the required particular solution is tan^-1 y + tan^-1(e^x) = tan^-1(e) [1]

G0009 · leader SQP2627-041-Q29A · code now MA-09-006
### 2026-6531-Q29B
- chapter 09 · topic T-09-02 · q_type NUM · marks_part - · q_marks 3 · 2026 MAIN · rel origin
- stem: (b) Find a particular solution of the differential equation (x + 1) dy/dx = 2 e^-y - 1, given that y = 0 when x = 0.
- givens: (x + 1) dy/dx = 2 e^-y - 1; y = 0 when x = 0
- unknown: particular solution
- printed scoring lines (marks): (x + 1) dy/dx = 2e^-y - 1 => int e^y/(2 - e^y) dy = int 1/(x + 1) dx [1] | Put 2 - e^y = t => e^y dy = -dt [0.5] | Hence, -int dt/t = log |x + 1| => -log|t| = log|x + 1| - log |c| => (x + 1)(2 - e^y) = c [1] | Put x = y = 0; c = 1; Hence, particular solution is given by (x + 1)(2 - e^y) = 1 or log|x + 1| + log|2 - e^-y| = 0 (sic; (x + 1)(2 - e^y) = 1 gives log|x + 1| + log|2 - e^y| = 0; the printed e^-y form does not satisfy the equation) [0.5]

G0009 · leader SQP2627-041-Q29A · code now MA-09-006
### 2026C-65B7-Q30B
- chapter 09 · topic T-09-02 · q_type NUM · marks_part - · q_marks 3 · 2026 COMPT · rel origin
- stem: (b) Find the particular solution of the differential equation x (1 + y^2) dx - y (1 + x^2) dy = 0, given that y(1) = 0.
- givens: x (1 + y^2) dx - y (1 + x^2) dy = 0; y(1) = 0
- unknown: particular solution
- printed scoring lines (marks): (b) Given equation is x(1 + y^2) dx - y(1 + x^2) dy = 0 => y/(1 + y^2) dy = x/(1 + x^2) dx [0.5] | Integrating both sides (1/2) log(1 + y^2) = (1/2) log(1 + x^2) + log C [1] | => (1 + y^2) = C^2 (1 + x^2) [0.5] | Now as y(1) = 0, So 1 = C^2 (1 + 1) => C^2 = 1/2. Thus, particular solution is 2(1 + y^2) = (1 + x^2) [1]

G0009 · leader SQP2627-041-Q29A · code now MA-09-006
### 2025-65B-Q28A
- chapter 09 · topic T-09-02 · q_type NUM · marks_part - · q_marks 3 · 2025 MAIN · rel origin
- stem: (a) Find the particular solution of the differential equation, dy/dx = 1 + x^2 + y^2 + x^2 y^2, given that y = 1 when x = 0.
- givens: dy/dx = 1 + x^2 + y^2 + x^2 y^2; y = 1 when x = 0
- unknown: particular solution
- printed scoring lines (marks): (a) dy/dx = 1 + x^2 + y^2 + x^2 y^2; dy/dx = (1 + x^2)(1 + y^2) [0.5] | int dy/(1 + y^2) = int (1 + x^2) dx => tan^-1 y = x + x^3/3 + C [1.5] | y = 1 when x = 0 => C = pi/4 [0.5] | Particular solution is : tan^-1 y = x + x^3/3 + pi/4 [0.5]
