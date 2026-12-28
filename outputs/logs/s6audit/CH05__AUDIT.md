# CH05 · audit sheet · mat_audit.py

## 1 Questions asked more than once in this chapter (letters and digits compared)
- 2024-6511-Q27A 2024-6551-Q26B: MA-05-033 | MA-05-033 · (a) If sqrt(1 - x^2) + sqrt(1 - y^2) = a (x - y), prove that dy/dx = sqrt((1 - y^2)/(1 - x^2)).
- 2023-6521-Q15 2023-6513-Q04: MA-05-023 | MA-05-023 · The function f(x) = x|x| is

## 2 Raised by earlier readers (rule each one)

## 3 Codes used once, and look-alike names (mat_s6.py review)
- once: MA-05-008 NUM · Differentiate exponential and logarithmic functions · 2025-6571-Q23A
- once: MA-05-013 MCQ · Solve an inequality between a function and its derivative (MCQ) · SQP2627-041-Q10
- once: MA-05-015 PRF · Use a zero implicit derivative to prove the dependent variable's value · SQP2627-041-Q22
- once: MA-05-022 AR · Judge a claim about the differentiability of a function (A-R) · 2025C-65S1-Q20
- once: MA-05-024 MCQ · Relate the sets of continuous and differentiable functions (MCQ) · 2025-6521-Q14
- once: MA-05-025 MCQ · Compare a power function's derivatives at opposite points (MCQ) · 2025-6571-Q09
- once: MA-05-032 PRF · Prove an implicit derivative result by first solving for the dependent variable · 2025-6521-Q29B
- once: MA-05-034 MCQ · Simplify a logarithm with a variable base before differentiating (MCQ) · 2025-6543-Q04
- once: MA-05-041 PRF · Find the second derivative of an implicit function and show its form · 2026C-6571-Q22B
- once: MA-05-045 MCQ · Find a constant from the derivative of a determinant function (MCQ) · 2024-6553-Q07
- once: MA-05-048 MCQ · Take logarithms of an equation in both variables to differentiate (MCQ) · 2023C-65C1-Q14
- once: MA-05-049 NUM · Find the constant of a polynomial curve from a point on it · 2023-6511-Q38-i
- look-alike: MA-05-001 'Check continuity of a piecewise function at a point' · MA-05-004 'Check differentiability of a function at a point' (2 and 13 uses)
- look-alike: MA-05-002 'Find constants that make a piecewise function continuous where pieces meet' · MA-05-044 'Find constants making a piecewise function differentiable where its pieces meet' (4 and 2 uses)
- look-alike: MA-05-011 'Find a second derivative and show a relation or its value' · MA-05-041 'Find the second derivative of an implicit function and show its form' (6 and 1 uses)
- look-alike: MA-05-014 'Differentiate an inverse trigonometric function with respect to another (MCQ)' · MA-05-029 'Differentiate an inverse trigonometric function directly (MCQ)' (3 and 6 uses)
- look-alike: MA-05-014 'Differentiate an inverse trigonometric function with respect to another (MCQ)' · MA-05-036 'Differentiate one function with respect to another (MCQ)' (3 and 6 uses)
- look-alike: MA-05-017 'Judge a claim about continuity of a function at a point (A-R)' · MA-05-022 'Judge a claim about the differentiability of a function (A-R)' (2 and 1 uses)
- look-alike: MA-05-028 'Differentiate one inverse trigonometric function with respect to another' · MA-05-035 'Differentiate one function with respect to another function' (3 and 4 uses)
- look-alike: MA-05-031 'Find the derivative of an implicit function (MCQ)' · MA-05-038 'Find an expression in the second derivative of a function (MCQ)' (10 and 5 uses)
- look-alike: MA-05-031 'Find the derivative of an implicit function (MCQ)' · MA-05-045 'Find a constant from the derivative of a determinant function (MCQ)' (10 and 1 uses)
- look-alike: MA-05-038 'Find an expression in the second derivative of a function (MCQ)' · MA-05-039 'Find the second derivative of parametric functions at a point (MCQ)' (5 and 2 uses)
- look-alike: MA-05-038 'Find an expression in the second derivative of a function (MCQ)' · MA-05-045 'Find a constant from the derivative of a determinant function (MCQ)' (5 and 1 uses)
- look-alike: MA-05-039 'Find the second derivative of parametric functions at a point (MCQ)' · MA-05-046 'Find the derivative of functions given in parametric form (MCQ)' (2 and 3 uses)

## 4 Every code with every question on it (newest first; marks; [n more sets] = shuffles)

### MA-05-001 · CON · Check continuity of a piecewise function at a point · T-05-01 · 2 question(s)
skeleton: value at the point and the left-hand and right-hand limits found, a modulus piece first rewritten without the modulus (1 1/2); conclusion from comparing them (1/2)
- 2026-6511-Q21A · 2m · conf H [2 more] · Check whether function f(x) defined as f(x) = {|x - 3|/(2(x - 3)), x < 3; (x - 6)/6, x >= 3} is continuous at x = 3 or not ? · LINES f(x) = {-(x - 3)/(2(x - 3)), x < 3; (x - 6)/6, x >= 3} => f~ [1] / RHL = lim(x->3^+) f(x) = lim(x->3^+) (x - 6)/6 = -1/2 [0.5] / LHL = RHL = f(3), hence the function f(x) is continuous at ~ [0.5]
- 2026-6521-Q38A-iii · 2m · conf H [2 more] · (iii) (a) Test for continuity of f(x) at x = 3. · LINES (iii)(a) Here f(3) = 49; LHL : lim(x->3^-) (x^4 - 4x^2 + 4)~ [1.5] / Since lim(x->3^-) f(x) = lim(x->3^+) f(x) = f(3), so f(x) i~ [0.5]

### MA-05-002 · NUM · Find constants that make a piecewise function continuous where pieces meet · T-05-01 · 4 question(s)
skeleton: a modulus piece first rewritten without the modulus and the one-sided limits found (inside the next line, or 1); the limits equated with each other, and with the value where it is given separately, at each meeting point (1/2 for each point, or 1 to 1 1/2 at one point); constants found (1/2 to 1 in all)
- 2026C-6571-Q22A · 2m · conf H [2 more] · (a) Determine a and b if f(x) is a continuous function, where f(x) = {2, x <= 3; ax + b, 3 < x < 5; 5, x >= 5} · LINES (a) For getting 3a + b = 2 [0.5] / For getting 5a + b = 5 [0.5] / Thus, a = 3/2 and b = -5/2 (printed ½ + ½ in one cell; this~ [0.5] / Thus, a = 3/2 and b = -5/2 (printed ½ + ½ in one cell; this~ [0.5]
- 2024-6531-Q26B · 3m · conf M [2 more] · (b) Find the value of a and b so that function f defined as : f(x) = {(x - 2)/|x - 2| + a, if x < 2; a + b, if x = 2; (x - 2)/|x - 2| + b, if x > 2} is a continuous function. · LINES f(x) = {(x - 2)/(-(x - 2)) + a, x < 2; a + b, x = 2; (x - 2~ [1] / as f is continous (sic) at x = 2 therefore -1 + a = 1 + b =~ [1] / => a = 1, b = -1 (printed ½ + ½ in one cell) [0.5] / => a = 1, b = -1 (printed ½ + ½ in one cell) [0.5]
- 2023C-65C1-Q23 · 2m · conf H · Function f is defined as f(x) = {2x + 2, if x < 2; k, if x = 2; 3x, if x > 2}. Find the value of k for which the function f is continuous at x = 2. · LINES As f is continuous at x = 2 => lim(x->2+) f(x) = lim(x->2-)~ [1] / => k = 6 [1]
- 2023C-65C3-Q23 · 2m · conf H · The function f(x) = {3ax + b, if x > 1; 11, if x = 1; 5ax - 2b, if x < 1} is continuous at x = 1. Find the values of a and b. · LINES As f is continuous at x = 1 => lim(x->1+) f(x) = lim(x->1-)~ [1] / => 3a + b = 11 and 5a - 2b = 11 [0.5] / solving, we get a = 3, b = 2 [0.5]

### MA-05-003 · CON · Find the points where a function is not continuous · T-05-01 · 2 question(s)
skeleton: denominator factorised (1/2); not continuous where the denominator is zero (1/2); the points found (1); or, for a polynomial, the reason that a polynomial function is continuous, with the conclusion (2)
- 2023-6531-Q38-i · 2m · conf M [2 more] · (i) Is h(t) a continuous function ? Justify. · LINES (i) h(t) = -(7/2)t^2 + (13/2)t + 1; Clearly h(t) is a polyn~ [2]
- 2023C-65C2-Q22 · 2m · conf H · Find the points at which the function f(x) = (4 + x^2)/(4x - x^3) is discontinuous. · LINES f(x) = (4 + x^2)/(x(2 - x)(2 + x)) [0.5] / clearly f is not continuous when x(2 - x)(2 + x) = 0 [0.5] / => x = 0, 2, -2 [1]

### MA-05-004 · CON · Check differentiability of a function at a point · T-05-02 · 13 question(s)
skeleton: a modulus function first rewritten piecewise where needed (1/2 to 1); left-hand derivative from its limit (1/2 to 1); right-hand derivative (1/2 to 1); conclusion from comparing them (1/2 to 1, or 2 where both were found in earlier parts); or, for a root function, the derivative by the rule (1) and that it is not defined at the point (1)
- 2026-6521-Q38B-iii · 2m · conf H [2 more] · (iii) (b) Test for differentiability of f(x) at x = 3. · LINES (iii)(b) Here f(3) = 49; getting LHD = 84; getting RHD = 6 [1.5] / Since LHD != RHD at x = 3, so f(x) is not differentiable at~ [0.5]
- 2026-6541-Q22B · 2m · conf H [2 more] · (b) Find whether the function f(x) = {x - 1, x < 2; 2x - 3, x >= 2} at x = 2 is differentiable or not. · LINES Getting LHD = 1 [1] / Getting RHD = 2 [0.5] / Therefore LHD != RHD, so f(x) is not differentiable at x = ~ [0.5]
- 2025-6521-Q25B · 2m · conf H [2 more] · (b) If f(x) = {2x - 3, -3 <= x <= -2; x + 1, -2 < x <= 0} Check the differentiability of f(x) at x = -2. · LINES Lf'(-2) = lim(h->0) (f(-2 - h) - f(-2))/(-h) (h > 0) = lim(~ [1] / Rf'(-2) = lim(h->0) (f(-2 + h) - f(-2))/h (h > 0) = lim(h->~ [1]
- 2025-6541-Q27B · 3m · conf H [1 more] · (b) Check the differentiability of function f(x) = x|x| at x = 0. · LINES f(x) = x|x| = {-x^2, x <= 0; x^2, x > 0} [1] / LHD = lim(h->0) (f(0 - h) - f(0))/(-h) = lim(h->0) (-h^2 - ~ [1] / RHD = lim(h->0) (f(0 + h) - f(0))/h = lim(h->0) (h^2 - 0)/h~ [0.5] / Since LHD = RHD, f is differentiable at x = 0 [0.5]
- 2025-65B-Q22A · 2m · conf M · (a) Show that the function f(x) = (x - 1)^(1/3) is not differentiable at x = 1. · LINES (a) f'(x) = (1/3)(x - 1)^(-2/3) [1] / f'(1) is not defined [1]
- 2024-6511-Q21A · 2m · conf H · (a) Check whether the function f(x) = x^2 |x| is differentiable at x = 0 or not. · LINES f(x) = {x^3, x >= 0; -x^3, x <= 0} [0.5] / RHD = lim(h->0) (f(0 + h) - f(0))/h = lim(h->0) h^2 = 0 [0.5] / LHD = lim(h->0) (f(0 - h) - f(0))/(-h) = lim(h->0) (-h^2) =~ [0.5] / since RHD = LHD = 0, So f(x) is differentiable at x = 0 [0.5]
- 2024-6512-Q24B · 2m · conf H · (b) Show that the function f(x) = |x|^3 is differentiable at all points of its domain. · LINES (b) f(x) = {x^3, x >= 0; -x^3, x <= 0} [0.5] / At x = 0: LHD = lim(h->0) (f(0 - h) - f(0))/(-h) = lim(h->0~ [0.5] / RHD = lim(h->0) (f(0 + h) - f(0))/h = lim(h->0) (h^3/h) = l~ [0.5] / since LHD = RHD at x = 0; when x != 0, f(x) is a polynomial~ [0.5]
- 2024-6513-Q22A · 2m · conf H · (a) Check the differentiability of function f(x) = [x] at x = -3, where [.] denotes greatest integer function. · LINES f(x) = [x] at x = -3; RHD = lim(h->0) (f(-3 + h) - f(-3))/h~ [0.5] / LHD = lim(h->0) (f(-3 - h) - f(-3))/(-h) = lim(h->0) (-4 - ~ [0.5] / since LHD != RHD [0.5] / So f is not differentiable at x = -3 [0.5]
- 2024-6522-Q25A · 2m · conf H · (a) Check the differentiability of f(x) = |cos x| at x = pi/2. · LINES f(x) = |cos x| = {cos x, 0 <= x <= pi/2; -cos x, pi/2 <= x ~ [1] / RHD at pi/2 = lim(h->0) (f(pi/2 + h) - f(pi/2))/h = lim(h->~ [0.5] / LHD != RHD; therefore f is not differentiable at x = pi/2 [0.5]
- 2024-6531-Q22B · 2m · conf H [2 more] · (b) Check the differentiability of f(x) = {x^2 + 1, 0 <= x < 1; 3 - x, 1 <= x <= 2} at x = 1. · LINES LHD at x = 1 = lim(h->0) (f(1 - h) - f(1))/(-h) = lim(h->0)~ [1] / RHD at x = 1 = lim(h->0) (f(1 + h) - f(1))/h = lim(h->0) ([~ [0.5] / as LHD != RHD, so f(x) is not differentiable at x = 1 [0.5]
- 2024-6551-Q22B · 2m · conf H [2 more] · (b) Check for differentiability of the function f defined by f(x) = |x - 5|, at the point x = 5. · LINES (b) LHD = lim(x->5^-) (|x - 5| - 0)/(x - 5) = lim(x->5^-) (~ [1] / RHD = lim(x->5^+) (|x - 5| - 0)/(x - 5) = lim(x->5^+) (x - ~ [0.5] / LHD != RHD, therefore f is not differentiable at x = 5 [0.5]
- 2023-6541-Q36A-iii · 2m · conf H [2 more] · (iii) (a) Check if the function f(x) is differentiable at x = 1. · LINES (iii) (a) Since L.H.D. of f(x) at x = 1 is same as R.H.D. o~ [2]
- 2023-6551-Q22A · 2m · conf H [1 more] · (a) If f(x) = {x^2, if x >= 1; x, if x < 1}, then show that f is not differentiable at x = 1. · LINES Here RHD = lim(h->0) (f(1 + h) - f(1))/h = 2; LHD = lim(h->~ [1.5] / Since RHD != LHD, therefore f is not differentiable at x = 1 [0.5]

### MA-05-005 · NUM · Differentiate a composite function using the chain rule · T-05-03 · 14 question(s)
skeleton: function first rewritten as a root where that helps, as for a modulus (1/2 to 1); chain rule applied layer by layer, with the product or quotient rule where needed (1 to 2 1/2, often printed in one cell); derivative simplified, evaluated at a point or shown equal to the stated expression (1/2 to 1)
- 2026-6531-Q36-ii · 1m · conf M [2 more] · (ii) Find p'(x). · LINES (ii) p'(x) = (x - 20)/sqrt(x^2 - 40x + 884) + x/sqrt(x^2 + ~ [1]
- 2026C-6571-Q27 · 3m · conf H · Differentiate y = e^(cos^-1 sqrt(1 - x^2)) with respect to x and hence show that dy/dx = y/sqrt(1 - x^2). · LINES y = e^(cos^-1 sqrt(1 - x^2)); dy/dx = e^(cos^-1 sqrt(1 - x^~ [1.5] / => dy/dx = e^(cos^-1 sqrt(1 - x^2)) x 1/sqrt(1 - x^2) (no i~ [1] / => dy/dx = y/sqrt(1 - x^2) [0.5]
- 2026C-6572-Q27 · 3m · conf H · If y = {x + sqrt(x^2 - a^2)}^n, then prove that dy/dx = ny/sqrt(x^2 - a^2). · LINES dy/dx = n(x + sqrt(x^2 - a^2))^(n-1) x d/dx (x + sqrt(x^2 -~ [1] / dy/dx = n(x + sqrt(x^2 - a^2))^(n-1) x (1 + x/sqrt(x^2 - a^~ [1] / dy/dx = n(x + sqrt(x^2 - a^2))^n/sqrt(x^2 - a^2) = ny/sqrt(~ [1]
- 2026C-6573-Q27 · 3m · conf H · If y = sqrt(log {sin ((x^2)/3 + 1)}), then show that dy/dx = (x cot ((x^2)/3 + 1))/(3y). · LINES (a) dy/dx = 1/(2 sqrt(log {sin(x^2/3 + 1)})) . d/dx log {si~ [1] / = 1/(2 sqrt(log {sin(x^2/3 + 1)})) . 1/sin(x^2/3 + 1) . d/d~ [1] / = 1/(2 sqrt(log {sin(x^2/3 + 1)})) . 1/sin(x^2/3 + 1) . cos~ [0.5] / = x cot(x^2/3 + 1)/(3y) (no domain printed; as log {sin(x^2~ [0.5]
- 2025-6551-Q23A · 2m · conf H [2 more] · (a) Differentiate (sin x)/(sqrt(cos x)) with respect to x. · LINES Let y = sin x/sqrt(cos x); dy/dx = (sqrt(cos x) . cos x - s~ [1.5] / => dy/dx = (2cos^2 x + sin^2 x)/(2(cos x)^(3/2)) or (1 + co~ [0.5]
- 2025-6571-Q28 · 3m · conf H · Differentiate y = sqrt(log {sin ((x^3)/3 - 1)}) with respect to x. · LINES dy/dx = 1/(2 sqrt(log {sin ((x^3)/3 - 1)})) . 1/sin ((x^3)/~ [1] / dy/dx = 1/(2 sqrt(log {sin ((x^3)/3 - 1)})) . 1/sin ((x^3)/~ [1] / dy/dx = 1/(2 sqrt(log {sin ((x^3)/3 - 1)})) . 1/sin ((x^3)/~ [0.5] / = x^2 cot ((x^3)/3 - 1)/(2 sqrt(log {sin ((x^3)/3 - 1)})) [0.5]
- 2025-65B-Q22B · 2m · conf H · (b) Differentiate y = log (x + sqrt(x^2 + a^2)) w.r.t. x. · LINES (b) y = log(x + sqrt(x^2 + a^2)); dy/dx = (1 + x/sqrt(x^2 +~ [1] / = 1/sqrt(x^2 + a^2) [1]
- 2024-6511-Q21B · 2m · conf H · (b) If y = sqrt(tan sqrt(x)), prove that sqrt(x) dy/dx = (1 + y^4)/(4y). · LINES y = sqrt(tan sqrt(x)); dy/dx = (sec^2 sqrt(x))/(2 sqrt(tan ~ [1] / sqrt(x) dy/dx = (sec^2 sqrt(x))/(4 sqrt(tan sqrt(x))) = (1 ~ [1]
- 2024-6511-Q36-ii · 1m · conf M [2 more] · (ii) Find dtheta/dx. · LINES (ii) dtheta/dx = -5/(5^2 + x^2) [1]
- 2024-6521-Q22B · 2m · conf M [1 more] · (b) If y = cosec (cot^-1 x), then prove that sqrt(1 + x^2) dy/dx - x = 0. · LINES y = sqrt(1 + cot^2 (cot^-1 x)) = sqrt(1 + x^2) [0.5] / => dy/dx = x/sqrt(1 + x^2) [1] / => sqrt(1 + x^2) dy/dx - x = 0 [0.5]
- 2024-6521-Q26B · 3m · conf M · (b) Show that : d/dx (|x|) = x/|x|, x != 0 · LINES d(|x|)/dx = d(sqrt(x^2))/dx, x != 0 [1] / = (1/2)(x^2)^(-1/2) x d(x^2)/dx [1.5] / = (1/(2 sqrt(x^2))) 2x = x/|x| [0.5]
- 2024-6523-Q28B · 3m · conf H · (b) If y = sin (tan^-1 e^x), then find dy/dx at x = 0. · LINES dy/dx = cos (tan^-1 (e^x)) * e^x/(1 + e^(2x)) [2] / (dy/dx)_(x=0) = cos (pi/4) * (1/2) = 1/(2 sqrt(2)) [1]
- 2024-6541-Q22A · 2m · conf H [2 more] · (a) If y = cos^3 (sec^2 2t), find dy/dt. · LINES y = cos^3 (sec^2 2t) => dy/dt = 3cos^2 (sec^2 2t)[-sin(sec^~ [0.5] / => dy/dt = -3cos^2 (sec^2 2t).sin(sec^2 2t) x 2sec 2t.sec 2~ [1] / therefore dy/dt = -12cos^2 (sec^2 2t) x sin(sec^2 2t) x sec~ [0.5]
- 2023-6511-Q24 · 2m · conf H [1 more] · If y = (x + sqrt(x^2 - 1))^2, then show that (x^2 - 1)(dy/dx)^2 = 4y^2. · LINES dy/dx = 2(x + sqrt(x^2 - 1))(1 + x/sqrt(x^2 - 1)) = 2(x + s~ [1.5] / sqrt(x^2 - 1) dy/dx = 2y; (x^2 - 1)(dy/dx)^2 = 4y^2 (the la~ [0.5]

### MA-05-006 · NUM · Differentiate inverse trigonometric functions, often after a substitution · T-05-04 · 7 question(s)
skeleton: substitution chosen where one is needed (1/2 to 1); expression simplified with identities to a multiple of the new variable or to a linear function of x (1 to 3 in all); written back in x after a substitution (inside the line before, or 1/2); derivative (1/2 to 1)
- 2025-6561-Q27A · 3m · conf H [2 more] · (a) Differentiate y = sin^-1 (3x - 4x^3) w.r.t. x, if x in [-1/2, 1/2]. · LINES (a) x = sin t gives y = sin^-1 (sin 3t) = 3t = 3 sin^-1 x (~ [0.5] / (a) x = sin t gives y = sin^-1 (sin 3t) = 3t = 3 sin^-1 x (~ [1] / (a) x = sin t gives y = sin^-1 (sin 3t) = 3t = 3 sin^-1 x (~ [0.5] / dy/dx = 3/sqrt(1 - x^2) [1]
- 2025-6561-Q27B · 3m · conf H [2 more] · (b) Differentiate y = cos^-1 ((1 - x^2)/(1 + x^2)) with respect to x, when x in (0, 1). · LINES (b) x = tan t gives y = cos^-1 (cos 2t) = 2t = 2 tan^-1 x (~ [0.5] / (b) x = tan t gives y = cos^-1 (cos 2t) = 2t = 2 tan^-1 x (~ [1] / (b) x = tan t gives y = cos^-1 (cos 2t) = 2t = 2 tan^-1 x (~ [0.5] / dy/dx = 2/(1 + x^2) [1]
- 2025-6572-Q28 · 3m · conf H · Show that the derivative of tan^-1 (sec x + tan x), [-pi/2 < x < pi/2] with respect to x is equal to 1/2. · LINES tan^-1 (sec x + tan x) = tan^-1 ((1 + sin x)/cos x) = tan^-~ [0.5] / = tan^-1 ((2 cos^2 (pi/4 - x/2))/(2 sin (pi/4 - x/2) cos (p~ [1] / = tan^-1 (cot (pi/4 - x/2)) = tan^-1 (tan (pi/4 + x/2)) = p~ [1] / therefore (tan^-1 (sec x + tan x))' = 1/2 [0.5]
- 2025C-65BS-Q22B · 2m · conf H · (b) Find dy/dx, if y = tan^-1 ((1 + sin x)/(cos x)). · LINES y = tan^-1 ((1 + sin x)/(cos x)) = tan^-1 (tan (pi/4 + x/2)) [1] / = pi/4 + x/2 [0.5] / => dy/dx = 1/2 [0.5]
- 2025C-65BS-Q33A · 5m · conf H · (a) If y = tan^-1 [(sqrt(1 + x^2) + sqrt(1 - x^2))/(sqrt(1 + x^2) - sqrt(1 - x^2))], x^2 <= 1, then find dy/dx. · LINES y = tan^-1 [(sqrt(1 + x^2) + sqrt(1 - x^2))/(sqrt(1 + x^2) ~ [0.5] / Then y = tan^-1 [(sqrt(2) cos(theta/2) + sqrt(2) sin(theta/~ [1] / = tan^-1 [(1 + tan(theta/2))/(1 - tan(theta/2))] = tan^-1 [~ [2] / = pi/4 + (1/2) cos^-1 (x^2) [0.5] / => dy/dx = (1/2)(-1/sqrt(1 - x^4)) 2x = -x/sqrt(1 - x^4) [1]
- 2024-65B-Q22A · 2m · conf H · (a) Differentiate cot^-1 (sqrt(1 + x^2) + x) w.r.t. x. · LINES y = cot^-1(sqrt(1 + x^2) + x), (Put x = cot theta) [0.5] / = cot^-1(cosec theta + cot theta) = cot^-1((1 + cos theta)/~ [0.5] / = cot^-1(cot (theta/2)) = (1/2) cot^-1 x [0.5] / dy/dx = -1/(2(1 + x^2)) [0.5]
- 2024C-65S2-Q27A · 3m · conf H · (a) If y = cos^-1 ((1 - x^2)/(1 + x^2)), 0 < x < 1, then find dy/dx. · LINES (a) y = cos^-1 ((1 - x^2)/(1 + x^2)), Put x = tan theta => ~ [1] / => y = cos^-1 (cos 2theta) = 2theta = 2 tan^-1 x, therefore~ [2]

### MA-05-007 · NUM · Find the derivative of an implicit function · T-05-05 · 12 question(s)
skeleton: equation rewritten first where it helps, by squaring, removing an outer function, taking logarithms or writing y in terms of x (1/2); both sides differentiated with respect to x (1 to 2, or 2 + 2 at 5 marks); dy/dx collected and solved (1/2 to 1 1/2); value at the point or stated result where asked (1/2 to 1)
- 2026-6511-Q21B · 2m · conf H [2 more] · If sqrt(3)(x^2 + y^2) = 4xy, then find dy/dx at (1/2, sqrt(3)/2). · LINES Differentiating both sides w.r.to x, we get sqrt(3)(2x + 2y~ [1] / => dy/dx = (2y - sqrt(3)x)/(sqrt(3)y - 2x) [0.5] / => (dy/dx) at (1/2, sqrt(3)/2) = sqrt(3) [0.5]
- 2026-6541-Q28A · 3m · conf H [2 more] · (a) If xy = e^(x - y), then find dy/dx. · LINES xy = e^(x - y) => x dy/dx + y = e^(x - y) (1 - dy/dx) [1.5] / => (x + e^(x - y)) dy/dx = e^(x - y) - y => dy/dx = (e^(x -~ [1.5]
- 2026-6551-Q33A · 5m · conf M [2 more] · (a) If y sqrt(x^2 + 1) = log sqrt(x^2 + 1) - x (sic), show that (x^2 + 1) dy/dx + xy + 1 = 0. · LINES (a) Differentiating both sides with respect to x, we get sq~ [2] / (a) Differentiating both sides with respect to x, we get sq~ [2] / (x^2 + 1) dy/dx + y.x = x/sqrt(x^2 + 1) - sqrt(x^2 + 1) [1]
- 2025-6511-Q21B · 2m · conf H [2 more] · (b) If tan^-1 (x^2 + y^2) = a^2, then find dy/dx. · LINES tan^-1 (x^2 + y^2) = a^2 => x^2 + y^2 = tan a^2 [0.5] / Differentiate both sides wrt x, 2x + 2y dy/dx = 0 [1] / => dy/dx = -x/y [0.5]
- 2025-6571-Q23B · 2m · conf H [2 more] · (b) If -2x^2 - 5xy + y^3 = 76, then find dy/dx. · LINES (b) Differentiating -2x^2 - 5xy + y^3 = 76, with respect to~ [1.5] / => dy/dx = (4x + 5y)/(3y^2 - 5x) [0.5]
- 2025C-65S1-Q22 · 2m · conf M [1 more] · If e^y (x + 1) = 1, prove that dy/dx = -e^y. · LINES e^y (x + 1) = 1 => e^y = 1/(x + 1) => y = -log (x + 1) [0.5] / => dy/dx = -1/(x + 1) [1] / = -e^y [since 1/(x + 1) = e^y] [0.5]
- 2025C-65S2-Q21 · 2m · conf H · For the curve sqrt(x) + sqrt(y) = 1, find the value of dy/dx at the point (1/9, 1/9) (sic). · LINES Differentiating both sides w.r.t. x, we get 1/(2sqrt(x)) + ~ [1] / dy/dx = -sqrt(y)/sqrt(x) [0.5] / dy/dx at (1/9, 1/9) = -1 (printed without comment on the po~ [0.5]
- 2024-6512-Q24A · 2m · conf H · (a) If y = sqrt(cos x + y), prove that dy/dx = sin x/(1 - 2y). · LINES y^2 = cos x + y [0.5] / (2y - 1) dy/dx = -sin x [1] / => dy/dx = sin x/(1 - 2y) [0.5]
- 2024-6513-Q22B · 2m · conf H · (b) If x^(1/3) + y^(1/3) = 1, find dy/dx at the point (1/8, 1/8). · LINES (1/3) x^(-2/3) + (1/3) y^(-2/3) dy/dx = 0; dy/dx = -x^(-2/3~ [1.5] / (dy/dx)_(1/8, 1/8) = -4/4 = -1 [0.5]
- 2024-6522-Q30B · 3m · conf H · (b) Find dy/dx, if 5^x + 5^y = 5^(x+y). · LINES Differentiating both sides w.r.t. x, we get 5^x log5 + 5^y ~ [2] / => 5^x + 5^y dy/dx = (5^x + 5^y)(1 + dy/dx) => 5^x + 5^y dy~ [1]
- 2023-6541-Q22 · 2m · conf H [1 more] · If (x^2 + y^2)^2 = xy, then find dy/dx. · LINES (x^2 + y^2)^2 = xy gives 2(x^2 + y^2) [2x + 2y dy/dx] = x d~ [1] / => [4y(x^2 + y^2) - x] dy/dx = y - 4x(x^2 + y^2) [0.5] / => dy/dx = (y - 4x(x^2 + y^2))/(4y(x^2 + y^2) - x). [0.5]
- 2023-6543-Q21 · 2m · conf H · If xy = e^(x - y), then show that dy/dx = y(x - 1)/(x(y + 1)). · LINES Given xy = e^(x - y), gives x - y = log x + log y [0.5] / => 1 - dy/dx = 1/x + (1/y) dy/dx [1] / => (1/y + 1) dy/dx = 1 - 1/x => dy/dx = (x - 1)/x x y/(1 + ~ [0.5]

### MA-05-008 · NUM · Differentiate exponential and logarithmic functions · T-05-06 · 1 question(s)
skeleton: product or quotient rule set up with the exponential and power terms (1); derivative simplified (1)
- 2025-6571-Q23A · 2m · conf H [2 more] · (a) Differentiate ((5^x)/(x^5)) with respect to x. · LINES (a) Let, y = 5^x/x^5 = 5^x . x^-5 => dy/dx = (5^x)' . x^-5 ~ [1] / = (5^x/x^5) log 5 - 5^(x+1)/x^6 [1]

### MA-05-009 · NUM · Use logarithmic differentiation for a power of a function · T-05-07 · 12 question(s)
skeleton: terms named where y is a sum (inside the next line, or 1/2 to 1); for each power, its logarithm taken, differentiated and multiplied back by the power (1 to 3); each other term differentiated by the ordinary rules (1 to 2); all terms put together (1/2 to 1); value at the point where asked (1/2)
- SQP2627-041-Q28B · 3m · conf H · If y = x^(log x) + (log x)^x; x > 1, then evaluate dy/dx · LINES Let y = x^(log x) + (log x)^x = u + v where u = x^(log x) a~ [1] / du/dx = x^(log x)(2(log x).(1/x)) and dv/dx = (log x)^x (lo~ [1] / dy/dx = du/dx + dv/dx => dy/dx = (2/x) x^(log x) log x + (l~ [1]
- 2026-6551-Q33B · 5m · conf H [2 more] · (b) Find the differential of x^(cot x) + (2x^2 - 3)/(2x^2 - x + 2) with respect to x. · LINES (b) Let u = x^(cot x) and v = (2x^2 - 3)/(2x^2 - x + 2) [0.5] / log u = cot x.log x [0.5] / (1/u) du/dx = cot x/x + log x(-cosec^2 x) [1] / du/dx = x^(cot x) (cot x/x - cosec^2 x.log x) [0.5] / dv/dx = ((2x^2 - x + 2)(4x) - (2x^2 - 3)(4x - 1))/(2x^2 - x~ [1] / = (-2x^2 + 20x - 3)/(2x^2 - x + 2)^2 [1] / Required derivative = x^(cot x) (cot x/x - cosec^2 x.log x)~ [0.5]
- 2025-6512-Q32B · 5m · conf H · (b) Find dy/dx, if y = x^(tan x) + sqrt(x^2 + 1)/2. · LINES Let y = u + v => dy/dx = du/dx + dv/dx, where u = x^(tan x)~ [1] / u = x^(tan x) => log u = tan x log x, differentiating with ~ [1.5] / => du/dx = u(tan x/x + sec^2 x log x) = x^(tan x) (tan x/x ~ [0.5] / v = sqrt(x^2 + 1)/2 => dv/dx = 2x/(4 sqrt(x^2 + 1)) = x/(2 ~ [1.5] / => dy/dx = x^(tan x) (tan x/x + sec^2 x log x) + x/(2 sqrt(~ [0.5]
- 2025-6573-Q28 · 3m · conf M · Differentiate log (x^x + cosec^2 x) with respect to x. · LINES d/dx log(x^x + cosec^2 x) = 1/(x^x + cosec^2 x) . d/dx (e^(~ [1] / = 1/(x^x + cosec^2 x) [e^(x log x) (1 + log x) - 2 cosec^2 ~ [1.5] / = 1/(x^x + cosec^2 x) [x^x (1 + log x) - 2 cosec^2 x cot x] [0.5]
- 2025-65B-Q33A · 5m · conf H · (a) Differentiate x^(sin x) + (sin x)^x w.r.t. x. · LINES (a) Let y = x^(sin x) + (sin x)^x = u + v => dy/dx = du/dx ~ [1] / u = x^(sin x) => log u = sin x log x => du/dx = x^(sin x) [~ [2] / v = (sin x)^x => log v = x log(sin x) => dv/dx = (sin x)^x ~ [1.5] / => dy/dx = x^(sin x) [(sin x)/x + cos x log x] + (sin x)^x ~ [0.5]
- 2025C-65S1-Q33A · 5m · conf M [2 more] · (a) If y = cos x^2 + cos^2 x + cos^2 (x^2) + cos (x^x), find dy/dx. · LINES y = cos x^2 + cos^2 x + cos^2 (x^2) + cos (x^x); d/dx (cos ~ [1] / d/dx (cos^2 x) = 2 cos x (-sin x) = -2sinxcosx [1] / d/dx (cos^2 (x^2)) = 2 cos (x^2) (-sin (x^2))(2x) = -4x sin~ [1] / d/dx (cos (x^x)) = -sin (x^x) [x^x (1 + log x)] [1.5] / dy/dx = -2x sin x^2 - 2sinxcosx - 4x sin x^2 cos x^2 - sin ~ [0.5]
- 2024-6511-Q27B · 3m · conf H [2 more] · (b) If y = (tan x)^x, then find dy/dx. · LINES y = (tan x)^x; log y = x log (tan x) [0.5] / (1/y) dy/dx = x(sec^2 x/tan x) + log(tan x) [2] / dy/dx = (tan x)^x [(x sec^2 x/tan x) + log(tan x)] [0.5]
- 2024-6541-Q26 · 3m · conf H · Given that y = (sin x)^x . x^(sin x) + a^x, find dy/dx. · LINES As, y = (sin x)^x . x^(sin x) + a^x = u + a^x => dy/dx = du~ [0.5] / where u = (sin x)^x . x^(sin x) => log u = x log(sin x) + s~ [1.5] / Thus, dy/dx = (sin x)^x . x^(sin x) [log(sin x) + x cot x +~ [1]
- 2024-6543-Q26 · 3m · conf H · Find dy/dx, if y = (cos x)^x + cos^-1 sqrt(x) is given. · LINES Let u = (cos x)^x => du/dx = (cos x)^x (-x tan x + log(cos ~ [1] / v = cos^-1 sqrt(x) => dv/dx = -1/(2 sqrt(x - x^2)) [1] / Since, y = u + v => dy/dx = du/dx + dv/dx = (cos x)^x (-x t~ [1]
- 2024C-65S1-Q27B · 3m · conf H · (b) Find dy/dx, if y = (cos x)^x + cos^-1 sqrt(x). · LINES (b) Let y = u + v => dy/dx = du/dx + dv/dx (no mark of its ~ [0.5] / => du/dx = (cos x)^x [log cos x - x tan x] [1] / v = cos^-1 sqrt(x) => dv/dx = -1/(2 sqrt(x) sqrt(1 - x)) [1] / therefore dy/dx = (cos x)^x [log cos x - x tan x] - 1/(2 sq~ [0.5]
- 2024C-65S3-Q27B · 3m · conf H · (b) Find dy/dx, if y = x^(cos x) - 2^(sin x). · LINES (b) Let y = u - v => dy/dx = du/dx - dv/dx, where u = x^(co~ [1.5] / (b) Let y = u - v => dy/dx = du/dx - dv/dx, where u = x^(co~ [1] / dy/dx = x^(cos x) [cos x/x - sin x log x] - 2^(sin x) cos x~ [0.5]
- 2023-6531-Q25A · 2m · conf H [2 more] · (a) If y = x^(1/x), then find dy/dx at x = 1. · LINES (a) y = x^(1/x) => log y = (1/x) log x (the first line is p~ [0.5] / => (1/y) dy/dx = -(log x)/x^2 + 1/x^2 => dy/dx = x^(1/x) (1~ [1] / => (dy/dx)_(x=1) = 1 [0.5]

### MA-05-010 · NUM · Differentiate functions given in parametric form · T-05-08 · 13 question(s)
skeleton: derivatives of x and y with respect to the parameter (1/2 to 1); dy/dx as their ratio, simplified (1/2 to 1); value at the given parameter where asked (1/2)
- 2026-6521-Q22 · 2m · conf H · If x = a sin^3 t, y = b cos^3 t, then find dy/dx at t = pi/4. · LINES dx/dt = 3a sin^2 t cos t, dy/dt = -3b cos^2 t sin t [1] / dy/dx = -(b/a) cot t [0.5] / (dy/dx)_(t = pi/4) = -b/a [0.5]
- 2026-6522-Q25 · 2m · conf H · If x = sin t - cos t, y = sin t cos t, find dy/dx at t = pi/4. · LINES x = sin t - cos t => dx/dt = cos t + sin t [0.5] / y = sin t cos t => dy/dt = -sin^2 t + cos^2 t [0.5] / dy/dx = (-sin^2 t + cos^2 t)/(cos t + sin t) or cos t - sin~ [0.5] / Therefore (dy/dx)_(t = pi/4) = 0 [0.5]
- 2026-6523-Q23 · 2m · conf H · If x = e^(sin^-1 t), y = e^(cos^-1 t), find dy/dx at t = 1/sqrt(2) · LINES x = e^(sin^-1 t) => dx/dt = e^(sin^-1 t) * 1/sqrt(1 - t^2);~ [1] / Now, dy/dx = -e^(cos^-1 t)/e^(sin^-1 t) or -e^(cos^-1 t - s~ [0.5] / (dy/dx)_(t = 1/sqrt(2)) = -1 [0.5]
- 2026-6531-Q21 · 2m · conf H · If x = t + 1/t and y = t - 1/t, find dy/dx at t = 2. · LINES x = t + 1/t => dx/dt = 1 - 1/t^2 [0.5] / y = t - 1/t => dy/dt = 1 + 1/t^2 [0.5] / dy/dx = (t^2 + 1)/(t^2 - 1) [0.5] / (dy/dx)_(t = 2) = 5/3 [0.5]
- 2026-6532-Q24 · 2m · conf H · If x = e^(t + 1/t) and y = e^(t - 1/t), then find dy/dx at t = -2. · LINES x = e^(t + 1/t) => dx/dt = (1 - 1/t^2) e^(t + 1/t) [0.5] / y = e^(t - 1/t) => dy/dt = (1 + 1/t^2) e^(t - 1/t) [0.5] / dy/dx = ((t^2 + 1)/(t^2 - 1)) . e^(t - 1/t)/e^(t + 1/t) [0.5] / [dy/dx]_(t = -2) = 5e/3 [0.5]
- 2026-6533-Q22 · 2m · conf H · If x = e^(sin^-1 t) and y = e^(cos^-1 t), then find dy/dx at t = 1/sqrt(2). · LINES x = e^(sin^-1 t) => dx/dt = (1/sqrt(1 - t^2)) e^(sin^-1 t) [0.5] / y = e^(cos^-1 t) => dy/dt = -(1/sqrt(1 - t^2)) e^(cos^-1 t) [0.5] / dy/dx = -e^(cos^-1 t)/e^(sin^-1 t) [0.5] / [dy/dx]_(t = 1/sqrt(2)) = -1 [0.5]
- 2026-65B-Q37-i · 1m · conf H · (i) If x = at^3, y = at^5, then find dy/dx. · LINES (i) dx/dt = 3at^2, dy/dt = 5at^4 => dy/dx = (5/3) t^2 [1]
- 2026-65B-Q37-ii · 1m · conf H · (ii) If x = t + 1/t and y = t - 1/t, then find dy/dx. · LINES (ii) dx/dt = 1 - 1/t^2, dy/dt = 1 + 1/t^2 => dy/dx = (t^2 +~ [1]
- 2026-65B-Q37A-iii · 2m · conf H · (iii) (a) If x = 2 sin t + sin 2t and y = 2 cos t + cos 2t, then find dy/dx at t = pi/6. · LINES (iii)(a) dx/dt = 2 cos t + 2 cos 2t, dy/dt = -2 sin t - 2 s~ [1] / (dy/dx)_(t = pi/6) = (sin (pi/3) + sin (pi/6))/(cos (pi/6) ~ [1]
- 2026-65B-Q37B-iii · 2m · conf H · (iii) (b) If x = a (cos t + log tan (t/2)), y = a sin t, then find dy/dx. · LINES (iii)(b) dx/dt = a(-sin t + (sec^2 (t/2))/(tan (t/2)) . (1/~ [1] / dy/dt = a cos t; dy/dx = sin t/cos t = tan t [1]
- 2024-6521-Q26A · 3m · conf H · (a) If x = e^(cos 3t) and y = e^(sin 3t), prove that dy/dx = -(y log x)/(x log y). · LINES dx/dt = e^(cos 3t) x (-sin 3t) x 3 [1] / dy/dt = e^(sin 3t) x (cos 3t) x 3 [1] / dy/dx = (dy/dt)/(dx/dt) = (e^(sin 3t) x (cos 3t))/(-e^(cos ~ [1]
- 2023-6513-Q25 · 2m · conf H · If x = sqrt(a^(tan^-1 t)), y = sqrt(a^(cot^-1 t)), then show that x dy/dx + y = 0. · LINES dx/dt = (sqrt(a^(tan^-1 t))/2) (log a)/(1 + t^2) [1] / dy/dt = -(sqrt(a^(cot^-1 t))/2) (log a)/(1 + t^2) [0.5] / dy/dx = -sqrt(a^(cot^-1 t))/sqrt(a^(tan^-1 t)) = -y/x => x ~ [0.5]
- 2023-6531-Q25B · 2m · conf H [2 more] · (b) If x = a sin 2t, y = a(cos 2t + log tan t), then find dy/dx. · LINES Or: (b) dx/dt = 2a cos 2t [0.5] / dy/dt = 2a(-sin 2t + (sec^2 t)/(2 tan t)) = 2a (cos^2 2t)/(~ [1] / dy/dx = cot 2t [0.5]

### MA-05-011 · PRF · Find a second derivative and show a relation or its value · T-05-09 · 6 question(s)
skeleton: function rewritten or expanded first where needed (inside the first line, or 1/2); first derivative (1/2 to 2); second derivative (1/2 to 1); written in terms of the function, substituted, or evaluated at the point (1/2 to 1); stated relation shown where asked (1/2 to 1)
- 2026-6551-Q22B · 2m · conf H [2 more] · (b) If y = P cos ux + Q sin ux, show that d^2y/dx^2 + u^2y = 0. · LINES (b) dy/dx = -P u sin ux + Q u cos ux [0.5] / d^2y/dx^2 = -P u^2 cos ux - Q u^2 sin ux [0.5] / d^2y/dx^2 = -u^2 (P cos ux + Q sin ux) [0.5] / Therefore d^2y/dx^2 + u^2 y = 0 [0.5]
- 2025-6551-Q23B · 2m · conf H [2 more] · (b) If y = 5 cos x - 3 sin x, prove that d^2y/dx^2 + y = 0. · LINES y = 5cos x - 3sin x, then dy/dx = -5 . sin x - 3 . cos x [1] / => d^2y/dx^2 = -5 . cos x + 3 . sin x = -y [0.5] / => d^2y/dx^2 + y = 0 [0.5]
- 2025-65B-Q33B · 5m · conf H · (b) If y = x + tan x, then prove that cos^2 x d^2y/dx^2 - 2y + 2x = 0 · LINES (b) y = x + tan x => dy/dx = 1 + sec^2 x [2] / => d^2y/dx^2 = 2 sec^2 x tan x [1] / => cos^2 x d^2y/dx^2 = 2 tan x [1] / => cos^2 x d^2y/dx^2 = 2x + 2 tan x - 2x => cos^2 x d^2y/dx~ [1]
- 2024-6522-Q25B · 2m · conf H · (b) If y = A sin 2x + B cos 2x and d^2y/dx^2 - ky = 0, find the value of k. · LINES dy/dx = 2A cos2x - 2B sin2x [1] / => d^2y/dx^2 = -4A sin2x - 4B cos2x = -4y [0.5] / => d^2y/dx^2 + 4y = 0 => k = -4 (the first equation of this~ [0.5]
- 2023-6511-Q38-ii · 2m · conf H [2 more] · (ii) Find f''(x) at x = 1. · LINES (ii) f(x) = (1/27)(x + 9)(x + 1)(x - 3) = (1/27)(x^3 + 7x^2~ [0.5] / f'(x) = (1/27)(3x^2 + 14x - 21) [0.5] / f''(x) = (6x + 14)/27 [0.5] / f''(1) = 20/27 [0.5]
- 2023-6551-Q27B · 3m · conf H [2 more] · (b) If y = tan x + sec x, then prove that d^2y/dx^2 = cos x/(1 - sin x)^2. · LINES y = tan x + sec x = (sin x + 1)/cos x => dy/dx = [cos x (co~ [1.5] / => d^2y/dx^2 = [(1 - sin x) . 0 - 1 (0 - cos x)]/(1 - sin x~ [1.5]

### MA-05-012 · MCQ · Find constants making a piecewise function differentiable at a point (MCQ) · T-05-02 · 2 question(s)
skeleton: correct option from the key (1); no working is marked
- SQP2627-041-Q08 · 1m · conf H · If a, b, c are arbitrary constants such that the function defined by f(x) = {ax^2 + b, b != 0, x <= 1; bx^2 + ax + c, x > 1} is differentiable at x = 1, then which of the following could be a triplet for (a,b,c)? · OPTIONS A) (3,2,0) | B) (0,0,3) | C) (3/2,2,0) | D) (3,3/2,0)
- 2023-6531-Q15 · 1m · conf H [2 more] · The value of k for which function f(x) = {x^2, x >= 0; kx, x < 0} is differentiable at x = 0 is : · OPTIONS A) 1 | B) 2 | C) any real number | D) 0

### MA-05-013 · MCQ · Solve an inequality between a function and its derivative (MCQ) · T-05-02 · 1 question(s)
skeleton: correct option from the key (1); no working is marked
- SQP2627-041-Q10 · 1m · conf H · The values of x for which the derivative of the function y = x^4 is greater than the value of the function are · OPTIONS A) 0 < x < 4 | B) 0 < x <= 4 | C) x < 0 or x > 4 | D) x < 0 or x >= 4

### MA-05-014 · MCQ · Differentiate an inverse trigonometric function with respect to another (MCQ) · T-05-04 · 3 question(s)
skeleton: correct option from the key (1); no working is marked
- SQP2627-041-Q07 · 1m · conf H · The derivative of cos^-1(2x^2 - 1) with respect to cos^-1(x) is · OPTIONS A) 2 | B) +/-1 | C) 1/2 | D) -3
- 2025C-65S2-Q06 · 1m · conf H · The derivative of sin^-1 (2x^2 - 1) with respect to sin^-1 x is : · OPTIONS A) 2/x | B) 2 | C) sqrt(1 - x^2)/sqrt(1 - 4x^2) | D) 1 - x^2
- 2023C-65C2-Q01 · 1m · conf H · Derivative of tan^-1 (x/sqrt(1 - x^2)) with respect to sin^-1 (2x sqrt(1 - x^2)) is : · OPTIONS A) -1/4 | B) 1/2 | C) 2 | D) -1/2

### MA-05-015 · PRF · Use a zero implicit derivative to prove the dependent variable's value · T-05-05 · 1 question(s)
skeleton: equation rewritten with the inverse trigonometric function and differentiated with respect to y, giving dx/dy in terms of y (1); dy/dx as its reciprocal, set equal to zero, giving the values of y (1)
- SQP2627-041-Q22 · 2m · conf M · If y = sin(x + y) and dy/dx = 0, then prove that y = +/-1. · LINES y = sin(x + y) => sin^-1 y = x + y => 1/sqrt(1 - y^2) = dx/~ [1] / => dy/dx = sqrt(1 - y^2)/(1 - sqrt(1 - y^2)); so, dy/dx = 0~ [1]

### MA-05-016 · NUM · Find the second derivative of functions given in parametric form · T-05-09 · 7 question(s)
skeleton: dx/dt and dy/dt found and dy/dx as their ratio, simplified (1 to 3); d^2y/dx^2 = d/dt(dy/dx) . dt/dx worked out (1 to 2); parameter value found and d^2y/dx^2 evaluated, or the stated form reached, where asked (inside the line before, or 1/2 to 1)
- SQP2627-041-Q28A · 3m · conf H · If x = sin^3 t, y = cos^3 t, Evaluate d^2y/dx^2 at (1/(2sqrt(2)), 1/(2sqrt(2))). · LINES dx/dt = 3 sin^2 t cos t and dy/dt = -3 cos^2 t sin t; dy/dx~ [1] / d^2y/dx^2 = d/dt(dy/dx) . dt/dx = cosec^2 t (1/(3 sin^2 t c~ [1] / At the point (1/(2sqrt(2)), 1/(2sqrt(2))), sin^3 t = 1/(2sq~ [1]
- 2026-6512-Q32 · 5m · conf H · If x = 3 sin t - sin 3t, y = 3 cos t - cos 3t find dy/dx and prove that d^2y/dx^2 = (-cosec^3 2t * cosec t)/3 · LINES dx/dt = 3cos t - 3cos 3t [1] / dy/dt = -3sin t + 3sin 3t [1] / dy/dx = 3(sin 3t - sin t)/(3(cos t - cos 3t)) [0.5] / = (2cos 2t sin t)/(2sin 2t sin t) = cot 2t [0.5] / d^2y/dx^2 = -2cosec^2 2t * dt/dx [1] / = -(2cosec^2 2t)/(6sin 2t sin t) = -(cosec^3 2t cosec t)/3 [1]
- 2026-6513-Q35 · 5m · conf H · If x = a(sin t - t cos t) and y = b(cos t + t sin t), then find dy/dx and d^2y/dx^2. · LINES dx/dt = a(cos t + t sin t - cos t) = at sin t [1] / dy/dt = b(-sin t + t cos t + sin t) = bt cos t [1] / dy/dx = (bt cos t)/(at sin t) = (b/a) cot(t) [1] / d^2y/dx^2 = -(b/a) cosec^2 t * dt/dx [1] / = -(b/a) cosec^2 t * 1/(at sin t) or -(b cosec^3 t)/(a^2 t) [1]
- 2025-6511-Q32B · 5m · conf H [1 more] · (b) If x = a(cos theta + log tan (theta/2)) and y = sin theta, then find d^2y/dx^2 at theta = pi/4. · LINES x = a(cos theta + log tan (theta/2)) => dx/d theta = a(-sin~ [0.5] / = a(-sin theta + 1/sin theta) = a((1 - sin^2 theta)/sin the~ [0.5] / dx/d theta = a cot theta cos theta [0.5] / Also, y = sin theta => dy/d theta = cos theta [0.5] / therefore dy/dx = tan theta/a [1] / Differetiating (sic) wrt x, d^2y/dx^2 = (sec^2 theta/a) x d~ [1] / (d^2y/dx^2)_(at theta = pi/4) = (2sqrt(2))/a^2 [1]
- 2024-6551-Q27 · 3m · conf H · If x = a sin^3 theta, y = b cos^3 theta, then find d^2y/dx^2 at theta = pi/4. · LINES dx/dtheta = 3a sin^2 theta cos theta, dy/dtheta = -3b cos^2~ [1] / => dy/dx = (-3b cos^2 theta sin theta)/(3a sin^2 theta cos ~ [0.5] / => d^2y/dx^2 = (b/a) cosec^2 theta dtheta/dx = (b/a) cosec^~ [1] / => d^2y/dx^2 ]_(theta = pi/4) = 4 sqrt(2) b/(3a^2) [0.5]
- 2024-65B-Q26 · 3m · conf H · If x = a cos theta and y = b sin theta, then prove that d^2y/dx^2 = -b^4/(a^2 y^3). · LINES dx/dtheta = -a sin theta, dy/dtheta = b cos theta => dy/dx ~ [1.5] / d^2y/dx^2 = -(b/a)(-cosec^2 theta). dtheta/dx = (b/a) cosec~ [1] / = -b^4/(a^2 y^3) [0.5]
- 2023-6553-Q21B · 2m · conf H · (b) If x = a cos t and y = b sin t, then find d^2y/dx^2. · LINES Given x = a cos t and y = b sin t, we have dx/dt = -a sin t~ [1] / d^2y/dx^2 = d/dt (-(b/a) cot t) . dt/dx [0.5] / = (b/a) cosec^2 t . 1/(-a sin t) = -(b/a^2) . 1/(sin^3 t) o~ [0.5]

### MA-05-017 · AR · Judge a claim about continuity of a function at a point (A-R) · T-05-01 · 2 question(s)
skeleton: correct option from the key (1); no working is marked
- 2025-6511-Q20 · 1m · conf H [2 more] · Assertion (A): f(x) = {3x - 8, x <= 5; 2k, x > 5} is continuous at x = 5 for k = 5/2. Reason (R): For a function f to be continuous at x = a, lim(x->a^-) f(x) = lim(x->a^+) f(x) = f(a). · OPTIONS 
- 2025-6571-Q19 · 1m · conf H [2 more] · Assertion (A): f(x) = {x sin (1/x), x != 0; 0, x = 0} is continuous at x = 0. Reason (R): When x -> 0, sin (1/x) is a finite value between -1 and 1. · OPTIONS 

### MA-05-018 · NUM · Evaluate a limit to find or check the value for continuity · T-05-01 · 6 question(s)
skeleton: limit at the point evaluated by factorising, a standard trigonometric limit or a bounded factor (1 to 2); value of the function at the point (inside another line, or 1/2); constant found or continuity concluded from their equality (1/2)
- 2026-6541-Q22A · 2m · conf M [2 more] · (a) Show that the function f(x) = {(cos x)/(-x + pi/2), x != pi/2; 1, x = pi/2} is continuous at x = pi/2. · LINES For showing: lim(x->pi/2) f(x) = 1 [1] / For showing: f(pi/2) = 1 [0.5] / Therefore f(x) is continuous at x = pi/2. [0.5]
- 2025-6541-Q27A · 3m · conf H [1 more] · (a) Find k so that f(x) = {(x^2 - 2x - 3)/(x + 1), x != -1; k, x = -1} is continuous at x = -1. · LINES lim(x->-1) (x^2 - 2x - 3)/(x + 1) = lim(x->-1) ((x - 3)(x +~ [2] / Also, f(-1) = k [0.5] / as f is continuous, k = -4 [0.5]
- 2025C-65BS-Q22A · 2m · conf H · (a) Find the value of k, so that f(x) = {(k cos x)/(pi - 2x), if x != pi/2; 3, if x = pi/2} is continuous at x = pi/2. · LINES f(x) is continuous at x = pi/2 => lim_(x->pi/2^-) f(x) = li~ [1] / => (k/2) lim_(h->0) (sin h)/h = 3 [0.5] / => k/2 = 3 => k = 6 [0.5]
- 2024-6551-Q22A · 2m · conf M [2 more] · (a) Verify whether the function f defined by f(x) = {x sin(1/x), x != 0; 0, x = 0} is continuous at x = 0 or not. · LINES (a) lim(x->0) f(x) = lim(x->0) x.sin (1/x) = 0 x Finite val~ [1.5] / therefore f is a continuous function. [0.5]
- 2023-6551-Q22B · 2m · conf H [1 more] · (b) Find the value(s) of 'lambda', if the function f(x) = {sin^2 lambda x/x^2, if x != 0; 1, if x = 0} is continuous at x = 0. · LINES lim(x->0) f(x) = lim(x->0) (sin^2 lambda x/x^2) = lim(x->0)~ [1] / Since f(x) is continuous at x = 0, lim(x->0) f(x) = f(0) [0.5] / => lambda^2 = 1 => lambda = +/-1 [0.5]
- 2023-6553-Q21A · 2m · conf H · (a) Find the value of k for which the function f given as f(x) = {(1 - cos x)/(2x^2), if x != 0; k, if x = 0} is continuous at x = 0. · LINES Here, f(x) = (1 - cos x)/(2x^2) = (2 sin^2 (x/2))/(2x^2) = ~ [1] / => lim(x->0) f(x) = lim(x->0) (1/4) ((sin (x/2))/(x/2)) = 1~ [0.5] / So, if f is continuous at x = 0, then f(0) = lim(x->0) f(x)~ [0.5]

### MA-05-019 · MCQ · Find the value that makes a function continuous at a point (MCQ) · T-05-01 · 11 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6531-Q07 · 1m · conf H [2 more] · The value of k for which the function f(x) = {x^2 sin (1/x), x != 0; k(x + 1), x = 0} is a continuous function, is · OPTIONS A) 1/4 | B) 2 | C) 1/2 | D) 0
- 2026-6541-Q07 · 1m · conf H [2 more] · If f(x) = {(sin x)/x + cos x, x != 0; k, x = 0} is continuous at x = 0, then the value of k is : · OPTIONS A) 0 | B) -2 | C) -1 | D) 2
- 2026-6551-Q06 · 1m · conf H [2 more] · If f(x) = {(x^2 - 4x - 5)/(x + 1), x != -1; k, x = -1} is continuous at x = -1, then the value of k is : · OPTIONS A) Any real value | B) 6 | C) -1 | D) -6
- 2026-65B-Q06 · 1m · conf H · The value of k for which f(x) = {(sin 7x)/(5x), x != 0; k, x = 0} is continuous at x = 0 is : · OPTIONS A) 5/7 | B) 7/5 | C) 0 | D) 1/5
- 2025-6542-Q04 · 1m · conf H · If f(x) = {(1 - sin^3 x)/(3 cos^2 x), for x != pi/2; k, for x = pi/2} is continuous at x = pi/2, then the value of k is : · OPTIONS A) 3/2 | B) 1/6 | C) 1/2 | D) 1
- 2025-6551-Q05 · 1m · conf H [2 more] · If f(x) = {(sin^2 ax)/(x^2), x != 0; 1, x = 0} is continuous at x = 0, then the value of a is : · OPTIONS A) 1 | B) -1 | C) +/- 1 | D) 0
- 2025-6561-Q06 · 1m · conf H [2 more] · If f(x) = { (log (1 + ax) + log (1 - bx))/x , for x != 0 ; k , for x = 0 } is continuous at x = 0, then the value of k is : · OPTIONS A) a | B) a + b | C) a - b | D) b
- 2025-6572-Q08 · 1m · conf H · If f(x) = {(sin^2 ax)/(x^2), if x != 0; 1, if x = 0} is continuous at x = 0, then the value of 'a' is : · OPTIONS A) +/- 1 | B) -1 | C) 0 | D) 1
- 2024-6541-Q07 · 1m · conf H · For what value of k, the function given below is continuous at x = 0 ? f(x) = { (sqrt(4 + x) - 2)/x, x != 0 ; k, x = 0 } · OPTIONS A) 0 | B) 1/4 | C) 1 | D) 4
- 2024-65B-Q05 · 1m · conf H · The value of k, for which f(x) = {(sqrt(3) cos x + sin x)/(3x + pi/2) (sic), x != -pi/3; k, x = -pi/3} is continuous at x = -pi/3, is : · OPTIONS A) 2/3 | B) -2/3 | C) 3/2 | D) 6
- 2023-65B-Q07 · 1m · conf H · The value of k for which the function f given by f(x) = {k cos x/(pi - 2x), if x != pi/2; 5, if x = pi/2} is continuous at x = pi/2, is : · OPTIONS A) 6 | B) 5 | C) 5/2 | D) 10

### MA-05-020 · MCQ · Find constants that join the pieces of a function continuously (MCQ) · T-05-01 · 7 question(s)
skeleton: correct option from the key (1); no working is marked
- 2025-6541-Q08 · 1m · conf H [2 more] · If f(x) = {3x - 2, 0 < x <= 1; 2x^2 + ax, 1 < x < 2} is continuous for x in (0, 2), then a is equal to : · OPTIONS A) -4 | B) -7/2 | C) -2 | D) -1
- 2025-6571-Q08 · 1m · conf H · If f(x) = {1, if x <= 3; ax + b, if 3 < x < 5; 7, if 5 <= x} is continuous in R, then the values of a and b are : · OPTIONS A) a = 3, b = -8 | B) a = 3, b = 8 | C) a = -3, b = -8 | D) a = -3, b = 8
- 2025-6573-Q08 · 1m · conf H · If f(x) = {3ax - b, x > 1; 11, x = 1; -5ax - 2b, x < 1} is continuous at x = 1, then the values of a and b are : · OPTIONS A) a = 3, b = 5 | B) a = 8, b = -1 | C) a = 1, b = -8 | D) a = -3, b = 5
- 2024-6542-Q07 · 1m · conf H · The value of constant c that makes the function f defined by f(x) = { x^2 - c^2, if x < 4 ; cx + 20, if x >= 4 } continuous for all real numbers is : · OPTIONS A) -2 | B) -1 | C) 0 | D) 2
- 2023-6511-Q13 · 1m · conf H · The value of k for which f(x) = {3x + 5, x >= 2; kx^2, x < 2} is a continuous function, is : · OPTIONS A) -11/4 | B) 4/11 | C) 11 | D) 11/4
- 2023-6512-Q09 · 1m · conf H · For what value of k may the function f(x) = {k(3x^2 - 5x), x <= 0; cos x, x > 0} become continuous ? · OPTIONS A) 0 | B) 1 | C) -1/2 | D) No value
- 2023C-65BC-Q08 · 1m · conf H · The value of k for which the function f, given by f(x) = {kx + 1, if x <= pi; cos x, if x > pi} is continuous at x = pi, is : · OPTIONS A) 2/pi | B) -pi/2 | C) -2/pi | D) pi/2

### MA-05-021 · MCQ · Find where a function is or is not continuous (MCQ) · T-05-01 · 8 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026C-6571-Q05 · 1m · conf H [2 more] · If f(x) = {|x|/x, x != 0; 0, x = 0}, then which of the following statements is not correct ? · OPTIONS A) f is continuous for every x < 0. | B) f is continuous for every x in R. | C) f is continuous for every x > 0. | D) f is contin~
- 2026C-65B7-Q04 · 1m · conf H · The function f(x) = (3 - x)/(3x^2 - x^3) is : · OPTIONS A) discontinuous at only one point | B) discontinuous at exactly two points | C) discontinuous at exactly three points | D) conti~
- 2025-6541-Q12 · 1m · conf H [2 more] · The function f defined by f(x) = {x, if x <= 1; 5, if x > 1} is not continuous at : · OPTIONS A) x = 0 | B) x = 1 | C) x = 2 | D) x = 5
- 2024-6511-Q03 · 1m · conf M [1 more] · Which of the following statements is true for the function f(x) = {x^2 + 3, x != 0; 1, x = 0} ? · OPTIONS A) f(x) is continuous and differentiable for all x in R | B) f(x) is continuous for all x in R | C) f(x) is continuous and differ~
- 2024-6521-Q04 · 1m · conf H [2 more] · The number of points of discontinuity of f(x) = {|x| + 3, if x <= -3; -2x, if -3 < x < 3; 6x + 2, if x >= 3} is : · OPTIONS A) 0 | B) 1 | C) 2 | D) infinite
- 2024-6531-Q04 · 1m · conf H [2 more] · A function f(x) = |1 - x + |x|| is : · OPTIONS A) discontinuous at x = 1 only | B) discontinuous at x = 0 only | C) discontinuous at x = 0, 1 | D) continuous everywhere
- 2024C-65S1-Q04 · 1m · conf H [2 more] · The number of discontinuities of the function f given by f(x) = {x + 2, if x < 0; e^x, if 0 <= x <= 1; 2 - x, if x > 1} is : · OPTIONS A) 0 | B) 1 | C) 2 | D) 3
- 2023-6551-Q07 · 1m · conf H [2 more] · The function f(x) = [x], where [x] denotes the greatest integer less than or equal to x, is continuous at · OPTIONS A) x = 1 | B) x = 1.5 | C) x = -2 | D) x = 4

### MA-05-022 · AR · Judge a claim about the differentiability of a function (A-R) · T-05-02 · 1 question(s)
skeleton: correct option from the key (1); no working is marked
- 2025C-65S1-Q20 · 1m · conf H [2 more] · Assertion (A): f(x) = [x], x in R, the greatest integer function is not differentiable at x = 2. Reason (R): The greatest integer function is not continuous at any integral value. · OPTIONS 

### MA-05-023 · MCQ · Decide where a modulus or greatest integer function is differentiable (MCQ) · T-05-02 · 14 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6541-Q08 · 1m · conf H [2 more] · The greatest integer function, f(x) = [x], 0 < x < 3 is not differentiable at how many points ? · OPTIONS A) At only one point | B) At only two points | C) At no point | D) At three points
- 2025-6511-Q05 · 1m · conf H [2 more] · If f(x) = |x| + |x - 1|, then which of the following is correct ? · OPTIONS A) f(x) is both continuous and differentiable, at x = 0 and x = 1. | B) f(x) is differentiable but not continuous, at x = 0 and x~
- 2025-6551-Q09 · 1m · conf H [2 more] · If f(x) = {[x], x in R} is the greatest integer function, then the correct statement is : · OPTIONS A) f is continuous but not differentiable at x = 2. | B) f is neither continuous nor differentiable at x = 2. | C) f is continuou~
- 2025-6561-Q09 · 1m · conf H · Let f(x) = |x|, x in R. Then, which of the following statements is incorrect ? · OPTIONS A) f has a minimum value at x = 0. | B) f has no maximum value in R. | C) f is continuous at x = 0. | D) f is differentiable at x~
- 2025C-65BS-Q08 · 1m · conf H · If f(x) = |x - 1|, then f'(1) : · OPTIONS A) is -1 | B) is +1 | C) is 0 | D) does not exist
- 2024-6512-Q15 · 1m · conf H · The number of points, where f(x) = [x], 0 < x < 3 ([.] denotes greatest integer function) is not differentiable is : · OPTIONS A) 1 | B) 2 | C) 3 | D) 4
- 2024-6543-Q07 · 1m · conf H · The function f(x) = |x| + |x - 2| is · OPTIONS A) continuous, but not differentiable at x = 0 and x = 2. | B) differentiable but not continuous at x = 0 and x = 2. | C) continu~
- 2024C-65S1-Q09 · 1m · conf H [2 more] · The greatest integer function defined by f(x) = [x], 1 < x < 3 is not differentiable at x = · OPTIONS A) 0 | B) 1 | C) 2 | D) 3/2
- 2024C-65S2-Q08 · 1m · conf H · The function f(x) = |x| - x where x in R is : · OPTIONS A) continuous and differentiable at x = 0 | B) continuous but not differentiable at x = 0 | C) not continuous but differentiable ~
- 2023-6513-Q04 · 1m · conf H · The function f(x) = |x| - x is : · OPTIONS A) continuous but not differentiable at x = 0. | B) continuous and differentiable at x = 0. | C) neither continuous nor different~
- 2023-6521-Q15 · 1m · conf H [2 more] · The function f(x) = x|x| is · OPTIONS A) continuous and differentiable at x = 0. | B) continuous but not differentiable at x = 0. | C) differentiable but not continuou~
- 2023-6541-Q06 · 1m · conf H [1 more] · The function f(x) = |x| is · OPTIONS A) continuous and differentiable everywhere. | B) continuous and differentiable nowhere. | C) continuous everywhere, but differen~
- 2023-6543-Q03 · 1m · conf M · If f(x) = 2|x| + 3|sin x| + 6, then the right hand derivative of f(x) at x = 0 is : · OPTIONS A) 6 | B) 5 | C) 3 | D) 2
- 2023-6552-Q09 · 1m · conf H · The function f(x) = x | x |, x in R is differentiable · OPTIONS A) only at x = 0 | B) only at x = 1 | C) in R | D) in R - {0}

### MA-05-024 · MCQ · Relate the sets of continuous and differentiable functions (MCQ) · T-05-02 · 1 question(s)
skeleton: correct option from the key (1); no working is marked
- 2025-6521-Q14 · 1m · conf H [2 more] · If A denotes the set of continuous functions and B denotes set of differentiable functions, then which of the following depicts the correct relation between set A and B ? [figure] · OPTIONS A) diagram F-2025-6521-01 | B) diagram F-2025-6521-02 | C) diagram F-2025-6521-03 | D) diagram F-2025-6521-04

### MA-05-025 · MCQ · Compare a power function's derivatives at opposite points (MCQ) · T-05-02 · 1 question(s)
skeleton: correct option from the key (1); no working is marked
- 2025-6571-Q09 · 1m · conf M [2 more] · If f(x) = -2x^8, then the correct statement is : · OPTIONS A) f'(1/2) = f'(-1/2) | B) f'(1/2) = -f'(-1/2) | C) -f'(1/2) = f(-1/2) | D) f(1/2) = -f(-1/2)

### MA-05-026 · NUM · Differentiate one piece of a piecewise function on its interval · T-05-02 · 5 question(s)
skeleton: the piece that holds there chosen, a modulus first opened with its sign (inside the next line, or 1); differentiated, with the value where asked (1 for each point or interval asked, or 1/2 + 1/2 after a modulus)
- 2026-6521-Q38-i · 1m · conf H [2 more] · (i) Find f'(x) for 0 < x < 3. · LINES (i) For 0 < x < 3, f(x) = x^4 - 4x^2 + 4; Therefore f'(x) =~ [1]
- 2026-6521-Q38-ii · 1m · conf H [2 more] · (ii) Find f'(4) · LINES (ii) For x >= 3, f(x) = x^2 + 40; Therefore f'(x) = 2x; Hen~ [1]
- 2024-6521-Q22A · 2m · conf M [1 more] · (a) If f(x) = |tan 2x|, then find the value of f'(x) at x = pi/3. · LINES f(x) = -tan 2x, pi/4 < x < pi/2 [1] / f'(x) = -2 sec^2 2x, pi/4 < x < pi/2 [0.5] / f'(pi/3) = -2(-2)^2 = -8 [0.5]
- 2023-6541-Q36B-iii · 2m · conf H [1 more] · (iii) (b) Find f'(2) and f'(-1). · LINES Or: (iii) (b) f(x) = {x - 3, x >= 3; 3 - x, 1 <= x < 3; x^2~ [1] / [f'(x)]_(x=-1) = 2(-1)/4 - 3/2 = -2 [1]
- 2023-6543-Q37B-iii · 2m · conf H · (iii) (b) Find the f'(2) and f'(-1). · LINES Or: (iii) (b) f(x) = {x - 3, x >= 3; 3 - x, 1 <= x < 3; x^2~ [1] / [f'(x)]_(x=-1) = 2(-1)/4 - 3/2 = -2 [1]

### MA-05-027 · MCQ · Differentiate a composite function by the chain rule (MCQ) · T-05-03 · 14 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6541-Q05 · 1m · conf H [2 more] · Differential of e^(e^x) with respect to x is : · OPTIONS A) log x | B) e^(e^x) | C) e^x e^(e^x) | D) (e^x)^2
- 2026C-6571-Q14 · 1m · conf H · If y = log sqrt(tan x), then the value of dy/dx at x = pi/4 is : · OPTIONS A) 1/sqrt(2) | B) 0 | C) 1 | D) 1/2
- 2026C-65B7-Q05 · 1m · conf H · If y = e^(sin sqrt(x)), then dy/dx is equal to : · OPTIONS A) e^(sin sqrt(x)) . 1/(2 sqrt(x)) | B) e^(cos sqrt(x)) | C) e^(sin sqrt(x)) . (cos sqrt(x))/(2 sqrt(x)) | D) e^(cos sqrt(x))/(2 ~
- 2025C-65BS-Q07 · 1m · conf H · If y = log cos^2 sqrt(x), then dy/dx is : · OPTIONS A) (tan sqrt(x))/(sqrt(x)) | B) 2 tan sqrt(x) | C) (-tan sqrt(x))/(sqrt(x)) | D) (-sqrt(x))/(tan sqrt(x))
- 2024-6511-Q13 · 1m · conf H [1 more] · The derivative of sin (x^2) w.r.t. x, at x = sqrt(pi) is : · OPTIONS A) 1 | B) -1 | C) -2 sqrt(pi) | D) 2 sqrt(pi)
- 2024-6522-Q07 · 1m · conf H · d/dx [cos (log x + e^x)] at x = 1 is : · OPTIONS A) -sin e | B) sin e | C) -(1 + e) sin e | D) (1 + e) sin e
- 2024C-65S1-Q05 · 1m · conf M [2 more] · Let y = f(1/x) and f'(x) = x^3. What is the value of dy/dx at x = 1/2 ? · OPTIONS A) -1/64 | B) -1/32 | C) -32 | D) -64
- 2024C-65S1-Q06 · 1m · conf H [2 more] · If y = log sqrt(sec sqrt(x)), then the value of dy/dx at x = pi^2/16 is : · OPTIONS A) 1/pi | B) pi | C) 1/2 | D) 1/4
- 2023-6531-Q16 · 1m · conf M [2 more] · If y = (cos x - sin x)/(cos x + sin x), then dy/dx is : · OPTIONS A) -sec^2(pi/4 - x) | B) sec^2(pi/4 - x) | C) log |sec(pi/4 - x)| | D) -log |sec(pi/4 - x)|
- 2023-6541-Q07 · 1m · conf H [1 more] · If y = sin^2 (x^3), then dy/dx is equal to : · OPTIONS A) 2 sin x^3 cos x^3 | B) 3x^3 sin x^3 cos x^3 | C) 6x^2 sin x^3 cos x^3 | D) 2x^2 sin^2 (x^3)
- 2023-6542-Q07 · 1m · conf H · If y = log (sin e^x), then dy/dx is : · OPTIONS A) cot e^x | B) cosec e^x | C) e^x cot e^x | D) e^x cosec e^x
- 2023-65B-Q06 · 1m · conf M · If y = sec (tan^-1 x), then dy/dx at x = 1 is equal to : · OPTIONS A) sqrt(2) | B) 1/sqrt(2) | C) 1 | D) 1/2
- 2023C-65BC-Q06 · 1m · conf H · If y = 3 log sqrt(sin x), then dy/dx at x = pi/4 is : · OPTIONS A) 3 | B) 2/3 | C) 3/2 | D) -3/2
- 2023C-65C3-Q15 · 1m · conf H · If y = log [tan (pi/4 + x/2)], then dy/dx is : · OPTIONS A) sec x | B) cosec x | C) tan x | D) sec x tan x

### MA-05-028 · NUM · Differentiate one inverse trigonometric function with respect to another · T-05-04 · 3 question(s)
skeleton: substitution made and the first expression simplified to the new variable (1 to 2); where the second is not the new variable itself, it is simplified the same way and each derivative written (1 to 2 1/2 in all); derivative of one with respect to the other (1/2 to 1)
- 2026-6541-Q28B · 3m · conf H [2 more] · (b) Differentiate tan^-1 ((sqrt(1 + x^2) - sqrt(1 - x^2))/(sqrt(1 + x^2) + sqrt(1 - x^2))) with respect to cos^-1 x^2. · LINES Let y = tan^-1 ((sqrt(1 + x^2) - sqrt(1 - x^2))/(sqrt(1 + x~ [0.5] / y = tan^-1 ((cos (theta/2) - sin (theta/2))/(cos (theta/2) ~ [1.5] / Thus, y = (pi/4 - theta/2) => dy/dtheta = -1/2 [1]
- 2025-6512-Q32A · 5m · conf H · (a) Differentiate tan^-1 (sqrt(1 - x^2)/x) w.r.t. cos^-1 (2x sqrt(1 - x^2)), x in (1/sqrt(2), 1) · LINES Put x = cos theta => theta = cos^-1 x [0.5] / Let u = tan^-1 (sqrt(1 - x^2)/x) = tan^-1 (sin theta/cos th~ [1.5] / => du/dx = -1/sqrt(1 - x^2) [0.5] / Let v = cos^-1 (2x sqrt(1 - x^2)) = cos^-1 (sin 2theta) = c~ [1.5] / => dv/dx = 2/sqrt(1 - x^2) [0.5] / therefore du/dv = (du/dx)/(dv/dx) = -1/2 [0.5]
- 2023-6551-Q27A · 3m · conf H [2 more] · (a) Differentiate sec^-1 (1/sqrt(1 - x^2)) w.r.t. sin^-1 (2x sqrt(1 - x^2)). · LINES Let x = sin theta. Then U = sec^-1 (1/sqrt(1 - sin^2 theta)~ [1] / => dU/dx = 1/sqrt(1 - x^2) and V = sin^-1 {2 sin theta sqrt~ [1] / => dU/dV = (dU/dx)/(dV/dx) = 1/2 [1]

### MA-05-029 · MCQ · Differentiate an inverse trigonometric function directly (MCQ) · T-05-04 · 6 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6531-Q08 · 1m · conf H · If sin^-1 x = y, then dy/dx is · OPTIONS A) cos^-1 x | B) cos y | C) 1/(1 - x^2) | D) sec y
- 2026-6532-Q01 · 1m · conf H · If tan^-1 x = y, then dy/dx is equal to · OPTIONS A) (sec^-1 x)^2 | B) sec^2 y | C) 1/sqrt(1 + x^2) | D) cos^2 y
- 2026-6533-Q12 · 1m · conf H · If 2 cos^-1 x = y, then dy/dx is · OPTIONS A) -2 sin^-1 x | B) -(1/2) sin (y/2) | C) -1/sqrt(1 - 2x^2) | D) -2 cosec (y/2)
- 2026C-6571-Q10 · 1m · conf H [2 more] · Differential of cos^-1 (e^x) with respect to x is : · OPTIONS A) e^x/sqrt(1 - e^(2x)) | B) -e^x/sqrt(1 + e^x) | C) -e^x/sqrt(1 - e^(2x)) | D) e^x/sqrt(1 + e^(2x))
- 2024-6521-Q13 · 1m · conf H · The derivative of tan^-1 (x^2) w.r.t. x is : · OPTIONS A) x/(1 + x^4) | B) 2x/(1 + x^4) | C) -2x/(1 + x^4) | D) 1/(1 + x^4)
- 2024-6523-Q01 · 1m · conf H · If y = cos^-1 (e^x), then dy/dx is : · OPTIONS A) 1/sqrt(e^(-2x) + 1) | B) -1/sqrt(e^(-2x) + 1) | C) 1/sqrt(e^(-2x) - 1) | D) -1/sqrt(e^(-2x) - 1)

### MA-05-030 · MCQ · Simplify an inverse trigonometric expression and then differentiate it (MCQ) · T-05-04 · 4 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6551-Q08 · 1m · conf H [2 more] · Derivative of cos^-1 ((sin x + cos x)/sqrt(2)), -pi/4 < x < pi/4 with respect to x is : · OPTIONS A) -1 | B) 1 | C) pi/4 | D) -pi/4
- 2026-65B-Q07 · 1m · conf H · If y = tan^-1 ((1 - cos x)/sin x), then dy/dx is equal to : · OPTIONS A) 1 | B) 2 | C) 1/2 | D) -1/2
- 2025-65B-Q09 · 1m · conf H · If y = tan^-1 ((1 - cos x)/(sin x)), then dy/dx is · OPTIONS A) 1 | B) 1/2 | C) -1/2 | D) -1
- 2023C-65BC-Q09 · 1m · conf H · If y = sin^-1(2x sqrt(1 - x^2)), -1/sqrt(2) < x < 1/sqrt(2), then dy/dx is : · OPTIONS A) 2 | B) 2/sqrt(1 - x^2) | C) -2/sqrt(1 - x^2) | D) sqrt(1 - x^2)

### MA-05-031 · MCQ · Find the derivative of an implicit function (MCQ) · T-05-05 · 10 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6521-Q07 · 1m · conf H · If e^-x + e^-y = 2, then dy/dx is · OPTIONS A) e^(x - y) | B) e^(y - x) | C) -e^(x - y) | D) -e^(y - x)
- 2026-6522-Q18 · 1m · conf H · If e^(x + y) = 3x, then dy/dx is · OPTIONS A) 3/e^(x + y) | B) 1/e^(x + y) | C) (1 - e^(x + y))/e^(x + y) | D) (3 - e^(x + y))/e^(x + y)
- 2026-6523-Q11 · 1m · conf H · If x + y = xy, then dy/dx is · OPTIONS A) y/(x - 1) | B) 1/(x - 1) | C) (y - 1)/(x - 1) | D) (1 - y)/(x - 1)
- 2026C-6572-Q14 · 1m · conf H · If y = sqrt(y + cos x), then dy/dx is equal to : · OPTIONS A) 1/(2 sqrt(y + cos x)) | B) cos x/(2y - 1) | C) -sin x/(2 sqrt(y + cos x)) | D) sin x/(1 - 2y)
- 2025-6561-Q07 · 1m · conf H [2 more] · If tan^-1 (x^2 - y^2) = a, where 'a' is a constant, then dy/dx is : · OPTIONS A) x/y | B) -x/y | C) a/x | D) a/y
- 2025-65B-Q08 · 1m · conf H · If sqrt(x) + sqrt(y) = sqrt(a), then dy/dx is · OPTIONS A) (-sqrt(x))/(sqrt(y)) | B) -(1/2) (sqrt(y))/(sqrt(x)) | C) -(sqrt(y))/(sqrt(x)) | D) (-2 sqrt(y))/(sqrt(x))
- 2024-6542-Q06 · 1m · conf H · If e^(x^2 y) = c, then dy/dx is : · OPTIONS A) x e^(x^2 y)/(2y) | B) -2y/x | C) 2y/x | D) x/(2y)
- 2024-6551-Q07 · 1m · conf H · If x e^y = 1, then the value of dy/dx at x = 1 is : · OPTIONS A) -1 | B) 1 | C) -e | D) -1/e
- 2024-6552-Q07 · 1m · conf H · If sin(xy) = 1, then dy/dx is equal to : · OPTIONS A) x/y | B) -x/y | C) y/x | D) -y/x
- 2023-6521-Q16 · 1m · conf H [2 more] · If tan((x + y)/(x - y)) = k, then dy/dx is equal to · OPTIONS A) -y/x | B) y/x | C) sec^2(y/x) | D) -sec^2(y/x)

### MA-05-032 · PRF · Prove an implicit derivative result by first solving for the dependent variable · T-05-05 · 1 question(s)
skeleton: equation rearranged and squared (1/2); factorised (1); excluded factor discarded and y written in terms of x (1/2); derivative found equal to the stated result (1)
- 2025-6521-Q29B · 3m · conf H [2 more] · (b) If x sqrt(1 + y) + y sqrt(1 + x) = 0, -1 < x < 1, x != y, then prove that dy/dx = -1/(1 + x)^2. · LINES x sqrt(1 + y) + y sqrt(1 + x) = 0 => x sqrt(1 + y) = -y sqr~ [0.5] / => (x - y)(x + y) + xy(x - y) = 0 => (x - y)(x + y + xy) = 0 [1] / x != y => x + y + xy = 0 => y = -x/(1 + x) [0.5] / => dy/dx = -1/(1 + x)^2 [1]

### MA-05-033 · PRF · Prove an implicit derivative result with a trigonometric substitution · T-05-05 · 3 question(s)
skeleton: both variables written as sines of new angles (1/2 to 1); equation turned with sum to product formulas (1/2 to 1); simplified to a relation between the angles and written in inverse sines (1/2 to 1 1/2); differentiated and solved for the derivative (1 to 1 1/2)
- 2025-6511-Q32A · 5m · conf H [1 more] · (a) If sqrt(1 - x^2) + sqrt(1 - y^2) = a(x - y), then prove that dy/dx = sqrt((1 - y^2)/(1 - x^2)). · LINES Let x = sin A, y = sin B => A = sin^-1 x, B = sin^-1 y [1] / therefore sqrt(1 - x^2) + sqrt(1 - y^2) = a(x - y) => cos A~ [1] / => cot((A - B)/2) = a => A - B = 2cot^-1 a [1] / => sin^-1 x - sin^-1 y = 2cot^-1 a [0.5] / differentiate both sides wrt x, 1/sqrt(1 - x^2) - (1/sqrt(1~ [1.5]
- 2024-6511-Q27A · 3m · conf H [2 more] · (a) If sqrt(1 - x^2) + sqrt(1 - y^2) = a (x - y), prove that dy/dx = sqrt((1 - y^2)/(1 - x^2)). · LINES sqrt(1 - x^2) + sqrt(1 - y^2) = a(x - y); Put x = sin theta~ [0.5] / => cos theta + cos phi = a(sin theta - sin phi) => 2cos((th~ [0.5] / => cot((theta - phi)/2) = a => theta - phi = 2cot^-1 a => s~ [0.5] / => 1/sqrt(1 - x^2) - (1/sqrt(1 - y^2)) dy/dx = 0 (the 1 is ~ [1] / => dy/dx = sqrt((1 - y^2)/(1 - x^2)) [0.5]
- 2024-6551-Q26B · 3m · conf H [2 more] · (b) If sqrt(1 - x^2) + sqrt(1 - y^2) = a(x - y), prove that dy/dx = sqrt((1 - y^2)/(1 - x^2)). · LINES (b) Let x = sin A, y = sin B therefore A = sin^-1 x, B = si~ [0.5] / sqrt(1 - x^2) + sqrt(1 - y^2) = a(x - y) => cos A + cos B =~ [1] / => cot((A - B)/2) = a => A - B = 2cot^-1 a, therefore sin^-~ [0.5] / 1/sqrt(1 - x^2) - (1/sqrt(1 - y^2)) dy/dx = 0 => dy/dx = sq~ [1]

### MA-05-034 · MCQ · Simplify a logarithm with a variable base before differentiating (MCQ) · T-05-06 · 1 question(s)
skeleton: correct option from the key (1); no working is marked
- 2025-6543-Q04 · 1m · conf H · If y = log_(2x) (sqrt(2x)), then dy/dx is equal to : · OPTIONS A) 0 | B) 1 | C) 1/x | D) 1/sqrt(2x)

### MA-05-035 · NUM · Differentiate one function with respect to another function · T-05-06 · 4 question(s)
skeleton: each function named and differentiated with respect to the common variable (1/2 to 2 each); derivative of one with respect to the other as the ratio (1/2 to 1); or, where one is a function of the other, both named (1/2), differentiated directly (1) and the answer written in the variable (1/2)
- 2026-6551-Q22A · 2m · conf M [2 more] · (a) Differentiate x^x with respect to x log x. · LINES (a) Let u = x^x and v = x log x [0.5] / du/dx = x^x (1 + log x) [0.5] / dv/dx = 1 + log x [0.5] / Therefore du/dv = x^x [0.5]
- 2025-6511-Q21A · 2m · conf H [2 more] · (a) Differentiate 2^(cos^2 x) w.r.t cos^2 x. · LINES Let u = 2^(cos^2 x) => du/dx = 2^(cos^2 x) (-2cos x sin x) ~ [1] / Let v = cos^2 x => dv/dx = -2cos x sin x [0.5] / Now du/dv = (du/dx)/(dv/dx) = 2^(cos^2 x) log 2 [0.5]
- 2025-6551-Q34A · 5m · conf H [2 more] · (a) For a positive constant 'a', differentiate a^(t + 1/t) with respect to (t + 1/t)^a, where t is a non-zero real number. · LINES Let u = a^(t + 1/t) => du/dt = a^(t + 1/t) . log a . (1 - 1~ [2] / v = (t + 1/t)^a => dv/dt = a(t + 1/t)^(a - 1) . (1 - 1/t^2) [2] / du/dv = (du/dt)/(dv/dt) = (a^(t + 1/t) . log a)/(a(t + 1/t)~ [1]
- 2025-6561-Q22A · 2m · conf H [2 more] · (a) Differentiate sqrt(e^(sqrt(2x))) with respect to e^(sqrt(2x)) for x > 0. · LINES (a) Let u = sqrt(e^(sqrt(2x))) and v = e^(sqrt(2x)) [0.5] / Derivative of sqrt(v) w.r.t. v = 1/(2 sqrt(v)) [1] / Required derivative = 1/(2 sqrt(e^(sqrt(2x)))) [0.5]

### MA-05-036 · MCQ · Differentiate one function with respect to another (MCQ) · T-05-08 · 6 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026C-6573-Q14 · 1m · conf H · Differential of log sin x with respect to sqrt(cos x) is : · OPTIONS A) -2 sqrt(cos x) . cot x . cosec x | B) sqrt(cos x) . cot x . cosec x | C) (2 sqrt(cos x))/(sin x) | D) 1/(sin x sqrt(cos x))
- 2024-6531-Q14 · 1m · conf H · The derivative of 2^x w.r.t. 3^x is : · OPTIONS A) (3/2)^x (log 2)/(log 3) | B) (2/3)^x (log 3)/(log 2) | C) (2/3)^x (log 2)/(log 3) | D) (3/2)^x (log 3)/(log 2)
- 2024-6532-Q02 · 1m · conf H · The derivative of 5^x w.r.t. e^x is : · OPTIONS A) (5/e)^x (1/(log 5)) | B) (e/5)^x (1/(log 5)) | C) (5/e)^x log 5 | D) (e/5)^x log 5
- 2024-6541-Q06 · 1m · conf H · Derivative of e^(2x) with respect to e^x, is : · OPTIONS A) e^x | B) 2e^x | C) 2e^(2x) | D) 2e^(3x)
- 2024-6543-Q06 · 1m · conf H · Derivative of x^2 with respect to x^3, is : · OPTIONS A) 2/(3x) | B) 3x/2 | C) 2x/3 | D) 6x^5
- 2024-6551-Q08 · 1m · conf H [2 more] · Derivative of e^(sin^2 x) with respect to cos x is : · OPTIONS A) sin x e^(sin^2 x) | B) cos x e^(sin^2 x) | C) -2 cos x e^(sin^2 x) | D) -2 sin^2 x cos x e^(sin^2 x)

### MA-05-037 · NUM · Take logarithms of an equation in both variables to find the derivative · T-05-07 · 10 question(s)
skeleton: logarithms taken of both sides (1/2 to 1); both sides differentiated with the product rule (1 to 1 1/2); dy/dx collected and simplified or shown equal to the stated result (1/2 to 1); or, where the logarithms give y in terms of x (1), the quotient rule and the stated result (1 to 2)
- 2026-6531-Q30 · 3m · conf H [2 more] · If (sin x)^y = y^(cos x), then find dy/dx. · LINES (sin x)^y = y^(cos x) => y log sin x = cos x log y [1] / On diff. wrt x both sides, we get (y cos x)/(sin x) + log s~ [1.5] / => dy/dx = y(y cos x + log y . sin^2 x)/(sin x (cos x - y l~ [0.5]
- 2025-6521-Q25A · 2m · conf M [2 more] · (a) If x = e^(x/y), then prove that dy/dx = (x - y)/(x log x). · LINES x = e^(x/y) => log x = x/y => y log x = x [0.5] / Differentiating both sides w.r.to x, we get y/x + log x dy/~ [1] / => dy/dx = (x - y)/(x log x) [0.5]
- 2025-6561-Q22B · 2m · conf H [2 more] · (b) If (x)^y = (y)^x, then find dy/dx. · LINES Taking log on both sides, we get y log x = x log y. Differe~ [0.5] / y/x + log x dy/dx = (x/y) dy/dx + log y [1] / => dy/dx = y(x log y - y)/(x(y log x - x)) [0.5]
- 2024-6522-Q30A · 3m · conf H · (a) If x^30 y^20 = (x + y)^50, prove that dy/dx = y/x. · LINES (a) Taking log of both sides, we get 30 log x + 20 log y = ~ [1] / Differentiating both sides w.r.t. x, we get 30/x + (20/y) d~ [1] / => (dy/dx)((20x - 30y)/(y(x + y))) = (20x - 30y)/(x(x + y))~ [1]
- 2024-6531-Q22A · 2m · conf H [2 more] · (a) If x = e^(x/y), prove that dy/dx = (log x - 1)/(log x)^2 · LINES x = e^(x/y) => log x = x/y => y = x/(log x) [1] / => dy/dx = ((log x)(1) - x(1/x))/(log x)^2 = (log x - 1)/(l~ [1]
- 2024-6541-Q22B · 2m · conf H [2 more] · (b) If x^y = e^(x - y), prove that dy/dx = (log x)/(1 + log x)^2. · LINES As, x^y = e^(x - y) => log(x^y) = log(e^(x - y)) => y log x~ [1] / Now, Differentiating both the sides wrt x: dy/dx = ((log x ~ [1]
- 2024-6551-Q26A · 3m · conf H [2 more] · (a) Find dy/dx, if (cos x)^y = (cos y)^x. · LINES (a) Taking 'log' on both sides of (cos x)^y = (cos y)^x, we~ [1] / => (dy/dx) log cos x + y(-tan x) = log cos y + x(-tan y) dy~ [1.5] / => dy/dx = (log cos y + y tan x)/(log cos x + x tan y) [0.5]
- 2024-65B-Q22B · 2m · conf H · (b) If (cos x)^y = (cos y)^x, find dy/dx. · LINES (cos x)^y = (cos y)^x => y log cos x = x log cos y [0.5] / Differentiating, (dy/dx) log cos x + y (-tan x) = log cos y~ [1] / dy/dx = (y tan x + log cos y)/(x tan y + log cos x) [0.5]
- 2024C-65S1-Q22B · 2m · conf H [2 more] · (b) If y^x = x^y, then find dy/dx. · LINES (b) y^x = x^y => x log y = y log x; Differentiating with re~ [0.5] / (x/y) dy/dx + log y = y/x + (dy/dx) log x [1] / => dy/dx = (y/x)((y - x log y)/(x - y log x)) [0.5]
- 2024C-65S2-Q27B · 3m · conf H · (b) If x^y = e^(x - y), prove that dy/dx = log x/{log (xe)}^2. · LINES (b) x^y = e^(x - y) => y log x = x - y => y = x/(log x + 1). [1] / => dy/dx = log x/(log x + 1)^2 = log x/{log (xe)}^2 [2]

### MA-05-038 · MCQ · Find an expression in the second derivative of a function (MCQ) · T-05-09 · 5 question(s)
skeleton: correct option from the key (1); no working is marked
- 2025-6541-Q04 · 1m · conf H · If y = sin^-1 x, then (1 - x^2) d^2y/dx^2 is equal to : · OPTIONS A) x dy/dx | B) -x dy/dx | C) x^2 dy/dx | D) -x^2 dy/dx
- 2025-6561-Q08 · 1m · conf H [2 more] · If y = a cos (log x) + b sin (log x), then x^2 y_2 + x y_1 is : · OPTIONS A) cot(log x) | B) y | C) -y | D) tan(log x)
- 2024-6533-Q02 · 1m · conf H · If y = sin^-1 x, then d^2y/dx^2 is : · OPTIONS A) sec y | B) sec y tan y | C) sec^2 y tan y | D) tan^2 y sec y
- 2023-6551-Q08 · 1m · conf H [1 more] · If x = A cos 4t + B sin 4t, then d^2x/dt^2 is equal to · OPTIONS A) x | B) -x | C) 16x | D) -16x
- 2023C-65C1-Q17 · 1m · conf M [2 more] · If x = a cos theta + b sin theta, y = a sin theta - b cos theta, then which one of the following is true ? · OPTIONS A) y^2 d^2y/dx^2 - x dy/dx + y = 0 | B) y^2 d^2y/dx^2 + x dy/dx + y = 0 | C) y^2 d^2y/dx^2 + x dy/dx - y = 0 | D) y^2 d^2y/dx^2 -~

### MA-05-039 · MCQ · Find the second derivative of parametric functions at a point (MCQ) · T-05-09 · 2 question(s)
skeleton: correct option from the key (1); no working is marked
- 2025C-65S1-Q07 · 1m · conf H · If x = t^3 and y = t^2, then d^2y/dx^2 at t = 1 is : · OPTIONS A) 3/2 | B) -2/9 | C) -3/2 | D) -2/3
- 2025C-65S3-Q08 · 1m · conf H · If x = sin t and y = cos t, then d^2y/dx^2 at t = pi/4 is : · OPTIONS A) -1 | B) 2 | C) 2 sqrt(2) | D) -2 sqrt(2)

### MA-05-040 · PRF · Prove a second order relation by clearing the first derivative and differentiating · T-05-09 · 11 question(s)
skeleton: first derivative found, directly, by logarithms or from the parametric derivatives (1 to 2); cleared by a factor or by squaring where needed (inside a neighbouring line, or 1/2 to 1); that equation differentiated again (1/2 to 2); rearranged to the stated relation or value (inside the line before, or 1/2 to 1)
- 2026-6511-Q34 · 5m · conf H · If x = cos t, y = cos mt, prove that (1 - x^2) d^2y/dx^2 - x dy/dx + m^2y = 0. · LINES dx/dt = -sin t, dy/dt = -m * sin(mt) [1] / dy/dx = (m * sin(mt))/(sin t) or sin t dy/dx = m * sin(mt) [1] / => sin t d^2y/dx^2 + (dy/dx) cos t * dt/dx = m^2 cos(mt) * ~ [2] / => (1 - cos^2 t) d^2y/dx^2 - x dy/dx = -m^2 cos(mt) => (1 -~ [1]
- 2026C-65B7-Q33 · 5m · conf H · If x = sin t and y = sin pt, then prove that (1 - x^2) d^2y/dx^2 - x dy/dx + p^2 y = 0. · LINES Given x = sin t and y = sin pt => dx/dt = cos t and dy/dt =~ [1] / So, dy/dx = (dy/dt)/(dx/dt) = (p cos pt)/(cos t) [1] / => cos t dy/dx = p cos pt [0.5] / Differentiating both sides w.r.t. x, we get cos t d^2y/dx^2~ [1.5] / => cos^2 t d^2y/dx^2 + (-sin t) dy/dx = p^2 (-sin pt) [0.5] / => (1 - x^2) d^2y/dx^2 - x dy/dx + p^2 y = 0 [0.5]
- 2025-6521-Q29A · 3m · conf H [2 more] · (a) If y = log (sqrt(x) + 1/sqrt(x))^2, then show that x(x + 1)^2 y_2 + (x + 1)^2 y_1 = 2. · LINES The given function can be written as y = 2 log(x + 1) - log~ [1] / => (x + 1)y_2 + y_1 = 1/x^2 [1] / => x(x + 1)^2 y_2 + x(x + 1)y_1 = 1 + 1/x => x(x + 1)^2 y_2~ [1]
- 2025C-65BS-Q33B · 5m · conf H · (b) If y = (x + sqrt(1 + x^2))^n, then show that (1 + x^2) d^2y/dx^2 + x dy/dx = n^2 y. · LINES y = (x + sqrt(1 + x^2))^n => dy/dx = n(x + sqrt(1 + x^2))^(~ [2] / => sqrt(1 + x^2) dy/dx = n(x + sqrt(1 + x^2))^n = ny [1] / Again, differentiating both sides w.r.t. x, we get sqrt(1 +~ [1] / => (1 + x^2) d^2y/dx^2 + x dy/dx = n sqrt(1 + x^2) dy/dx = ~ [1]
- 2024-6523-Q28A · 3m · conf H · (a) If y = (log x)^2, prove that x^2 y'' + xy' = 2. · LINES Differentiating both sides w.r.t. x, we get y' = 2logx/x [1] / => xy' = 2logx => xy'' + y' = 2/x [1.5] / => x^2 y'' + xy' = 2 [0.5]
- 2024-6553-Q27 · 3m · conf H · If y = (tan^-1 x)^2, show that (x^2 + 1)^2 d^2y/dx^2 + 2x(x^2 + 1) dy/dx = 2. · LINES y = (tan^-1 x)^2 => dy/dx = 2tan^-1 x/(1 + x^2) [1.5] / => (1 + x^2) dy/dx = 2tan^-1 x, differentiating with respec~ [1.5]
- 2024C-65S1-Q22A · 2m · conf H [2 more] · (a) If y = (sin^-1 x)^2, then find (1 - x^2) d^2y/dx^2 - x dy/dx. · LINES (a) dy/dx = 2 sin^-1 x/sqrt(1 - x^2) => (1 - x^2)(dy/dx)^2 ~ [1] / Differentiating with respect to 'x', we get (1 - x^2) 2 (dy~ [0.5] / => (1 - x^2) d^2y/dx^2 - x dy/dx = 2 [0.5]
- 2024C-65S3-Q27A · 3m · conf H · (a) If y = e^(a cos^-1 x), then show that (1 - x^2) d^2y/dx^2 - x dy/dx - a^2 y = 0. · LINES (a) dy/dx = e^(a cos^-1 x) (-a)/sqrt(1 - x^2) = -ay/sqrt(1 ~ [1.5] / (dy/dx)^2 (1 - x^2) = a^2 y^2, differentiating again with r~ [1.5]
- 2023-6521-Q25A · 2m · conf H [1 more] · (a) If y = sqrt(ax + b), prove that y (d^2y/dx^2) + (dy/dx)^2 = 0. · LINES (a) y = sqrt(ax + b) => y^2 = ax + b; Differentiate with re~ [1] / Differentiate with respect to 'x', 2y d^2y/dx^2 + 2(dy/dx)^~ [1]
- 2023-6523-Q25A · 2m · conf H · (a) If y = sqrt(ax + b), then prove that y (d^2y/dx^2) + (dy/dx)^2 = 0. · LINES (a) y = sqrt(ax + b) => y^2 = ax + b; Differentiate with re~ [1] / Differentiate with respect to 'x', 2y d^2y/dx^2 + 2(dy/dx)^~ [1]
- 2023C-65BC-Q23 · 2m · conf H · If y = x^x, prove that d^2y/dx^2 - (1/y)(dy/dx)^2 - y/x = 0. · LINES y = x^x => log y = x log x, differentiating with respect to~ [1] / d^2y/dx^2 = y/x + (1 + log x) dy/dx => d^2y/dx^2 = y/x + (1~ [1]

### MA-05-041 · PRF · Find the second derivative of an implicit function and show its form · T-05-09 · 1 question(s)
skeleton: equation differentiated (1/2); first derivative in terms of y (1/2); differentiated again with the chain rule (1/2); first derivative substituted to give the stated expression (1/2)
- 2026C-6571-Q22B · 2m · conf H [2 more] · (b) If 2y^3 + y = 2x, then show d^2y/dx^2 = -48y/(6y^2 + 1)^3. · LINES (b) As, 2y^3 + y = 2x => (6y^2 + 1) dy/dx = 2 [0.5] / Thus, dy/dx = 2/(6y^2 + 1) [0.5] / On again Differentiating w.r.t. x, we get d^2y/dx^2 = (-24y~ [0.5] / d^2y/dx^2 = (-24y)/(6y^2 + 1)^2 x 2/(6y^2 + 1) = (-48y)/(6y~ [0.5]

### MA-05-043 · PRF · Prove an implicit derivative by solving for one variable and inverting · T-05-05 · 3 question(s)
skeleton: x written in terms of y (1); dx/dy found (1); dy/dx as its reciprocal (1/2); stated result shown (1/2)
- 2024-6531-Q26A · 3m · conf H [2 more] · (a) If x cos (p + y) + cos p sin (p + y) = 0, prove that cos p dy/dx = -cos^2 (p + y), where p is a constant. · LINES x cos(p + y) + cos p sin(p + y) = 0 => x = (-cos p sin(p + ~ [1] / => dx/dy = -cos p . sec^2 (p + y) [1] / => dy/dx = -1/(cos p . sec^2 (p + y)) [0.5] / => cos p dy/dx = -cos^2 (p + y) [0.5]
- 2024C-65S1-Q27A · 3m · conf H · (a) If x sin (a + y) - sin y = 0, prove that dy/dx = sin^2 (a + y)/sin a. · LINES (a) x = sin y/sin (a + y) => dx/dy = (sin (a + y) cos y - s~ [2] / => dx/dy = sin a/sin^2 (a + y), therefore dy/dx = sin^2 (a ~ [1]
- 2023-65B-Q22 · 2m · conf H · If cos y = x cos (a + y), and cos a != +/-1, prove that dy/dx = cos^2 (a + y)/sin a. · LINES x = cos y/cos (a + y) [0.5] / => dx/dy = (cos (a + y).(-sin y) - cos y.[-sin (a + y)])/co~ [1] / => dx/dy = sin (a + y - y)/cos^2 (a + y) => dy/dx = cos^2 (~ [0.5]

### MA-05-044 · NUM · Find constants making a piecewise function differentiable where its pieces meet · T-05-02 · 2 question(s)
skeleton: continuity at the meeting point used to equate the one-sided limits (1 in all); left and right derivatives there equated (inside the constants' line, or 1); each constant (1/2 + 1/2)
- 2024-6552-Q27 · 3m · conf H · Find the values of a and b so that the following function is differentiable for all values of x : f(x) = {ax + b, x > -1; bx^2 - 3, x <= -1} · LINES Since Differentiability => Continuity; f(x) is continuous a~ [1] / => b - 3 = -a + b, therefore a = 3 [0.5] / f(x) is differentiable at x = -1 => lim(x->-1^-) ((bx^2 - 3~ [1] / => lim(x->-1^-) b(x - 1) = lim(x->-1^+) 3(x + 1)/(x + 1), t~ [0.5]
- 2023-6521-Q25B · 2m · conf H [2 more] · (b) If f(x) = {ax + b ; 0 < x <= 1, 2x^2 - x ; 1 < x < 2} is a differentiable function in (0, 2), then find the values of a and b. · LINES (b) f(x) is differentiable in (0, 2) => f(x) is continuous ~ [0.5] / => f(x) is continuous at x = 1 therefore lim(x->1^-)(ax + b~ [0.5] / Also, f(x) is differentiable at x = 1, therefore L.H.D.(x =~ [0.5] / Also, f(x) is differentiable at x = 1, therefore L.H.D.(x =~ [0.5]

### MA-05-045 · MCQ · Find a constant from the derivative of a determinant function (MCQ) · T-05-03 · 1 question(s)
skeleton: correct option from the key (1); no working is marked
- 2024-6553-Q07 · 1m · conf H · Let f(x) = det[[x^2, sin x], [p, -1]], where p is a constant. The value of p for which f'(0) = 1 is : · OPTIONS A) R | B) 1 | C) 0 | D) -1

### MA-05-046 · MCQ · Find the derivative of functions given in parametric form (MCQ) · T-05-08 · 3 question(s)
skeleton: correct option from the key (1); no working is marked
- 2024-6513-Q01 · 1m · conf H · If x = at, y = a/t, then dy/dx is : · OPTIONS A) t^2 | B) -t^2 | C) 1/t^2 | D) -1/t^2
- 2024C-65S1-Q07 · 1m · conf H · If x = 3 cos theta and y = 5 sin theta, then dy/dx is equal to : · OPTIONS A) -(3/5) tan theta | B) -(5/3) cot theta | C) -(5/3) tan theta | D) -(3/5) cot theta
- 2024C-65S2-Q07 · 1m · conf H · If x = at^2 and y = 2at, then dy/dx is equal to : · OPTIONS A) 2at | B) 1/t | C) -1/t^2 | D) -1/(2at^3)

### MA-05-047 · MCQ · Differentiate a function raised to a function by logarithms (MCQ) · T-05-07 · 2 question(s)
skeleton: correct option from the key (1); no working is marked
- 2024C-65S3-Q07 · 1m · conf H · If f(x) = x^x, then f'(e) is equal to : · OPTIONS A) 0 | B) 2 | C) e^e | D) 2e^e
- 2023-6551-Q06 · 1m · conf H [1 more] · The derivative of x^(2x) w.r.t. x is · OPTIONS A) x^(2x - 1) | B) 2x^(2x) log x | C) 2x^(2x)(1 + log x) | D) 2x^(2x)(1 - log x)

### MA-05-048 · MCQ · Take logarithms of an equation in both variables to differentiate (MCQ) · T-05-07 · 1 question(s)
skeleton: correct option from the key (1); no working is marked
- 2023C-65C1-Q14 · 1m · conf H · If (cos x)^y = (cos y)^x, then dy/dx is equal to : · OPTIONS A) (y tan x + log (cos y))/(x tan y - log (cos x)) | B) (x tan y + log (cos x))/(y tan x + log (cos y)) | C) (y tan x - log (cos ~

### MA-05-049 · NUM · Find the constant of a polynomial curve from a point on it · T-05-09 · 1 question(s)
skeleton: point substituted into the equation (1); value of the constant (1)
- 2023-6511-Q38-i · 2m · conf H [2 more] · (i) Find the value of 'a'. · LINES (i) -1 = a(-27) => a = 1/27 (printed 1 + 1 in one cell; thi~ [1] / (i) -1 = a(-27) => a = 1/27 (printed 1 + 1 in one cell; thi~ [1]

### MA-05-051 · NUM · Find a one-sided derivative at a point from its limit · T-05-02 · 2 question(s)
skeleton: one-sided derivative written as its limit with the value at the point, the piece on that side substituted, any modulus opened, and the limit evaluated (1)
- 2023-6541-Q36-i · 1m · conf H [2 more] · (i) What is R.H.D. of f(x) at x = 1 ? · LINES (i) R.H.D. of f(x) at x = 1 = lim(h->0) (f(1 + h) - f(1))/h~ [1]
- 2023-6541-Q36-ii · 1m · conf H [2 more] · (ii) What is L.H.D. of f(x) at x = 1 ? · LINES (ii) L.H.D. of f(x) at x = 1 = lim(h->0) (f(1 - h) - f(1))/~ [1]

### MA-05-052 · NUM · Differentiate a sum of powers in both variables equal to a constant · T-05-07 · 2 question(s)
skeleton: each power named and the sum of their derivatives set equal to zero (inside the last line, or 1); logarithm of each power taken and differentiated, with dy/dx kept inside where y is in the power (1 each); all terms put together and dy/dx collected (1)
- 2025-6551-Q34B · 5m · conf H [2 more] · (b) Find dy/dx if y^x + x^y + x^x = a^b, where a and b are constants. · LINES Let u = y^x, v = x^y and w = x^x => du/dx + dv/dx + dw/dx =~ [1] / u = y^x => log u = x . log y => (1/u) . du/dx = (x/y) . dy/~ [1] / v = x^y => log v = y . log x => (1/v) . dv/dx = y/x + log x~ [1] / w = x^x => log w = x . log x => (1/w) . dw/dx = 1 + log x =~ [1] / Therefore From (i), we get xy^(x - 1) . dy/dx + y^x . log y~ [1]
- 2024-6542-Q26 · 3m · conf H · Given that x^y + y^x = a^b, where a and b are positive constants, find dy/dx. · LINES Let u = x^y => du/dx = x^y (y/x + log x . dy/dx), v = y^x =~ [1] / Let u = x^y => du/dx = x^y (y/x + log x . dy/dx), v = y^x =~ [1] / Since, u + v = a^b => du/dx + dv/dx = 0 (printed with no ma~ [1]
