# S6-CH07-r1213 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 72; sample 8 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

Decide each row's code by MAT-10's pattern test (§3.1 to §3.4): pick the one code below whose scoring skeleton a student who has mastered it would use to score full marks on this row with no new idea. If no code passes, write NEW and describe the pattern.
The decisions already made are hidden on purpose; do not open j/CLASSIFY.csv, work/, work/done/ or any S6 file.

## Codebook (chapters 07; VERIFIED codes; DRAFT seeds listed for reference only, never to be chosen)
- MA-07-001 [DRAFT] NUM · FAM-07-01 Standard integrals · Integrate using standard formulae after simplification · Asks you to simplify an expression and integrate it using standard results. · skeleton: simplification; standard integrals; constant
- MA-07-002 [VERIFIED] NUM · FAM-07-02 Substitution · Integrate by substitution · Asks you to choose a substitution that turns the integral into a standard form and integrate it. · skeleton: integrand rearranged and a substitution chosen with its differential (1/2); integral rewritten in the new variable as a standard form and integrated (1); result back in the original variable with the constant of integration (1/2)
- MA-07-003 [VERIFIED] NUM · FAM-07-03 Trigonometric integrals · Integrate trigonometric functions using identities · Asks you to rewrite a trigonometric expression with identities so that it can be integrated. · skeleton: integrand rewritten with a double-angle or half-angle identity (1); simplified to a form with a standard antiderivative, such as a derivative over its function (1/2 to 1); result with the constant of integration, or the value between the limits (1)
- MA-07-004 [VERIFIED] NUM · FAM-07-04 Partial fractions · Integrate a rational function with distinct linear factors by partial fractions · Asks you to split a rational function whose denominator has distinct linear factors into partial fractions and integrate each part as a logarithm. · skeleton: partial fractions with the constants found (1 1/2); each part integrated as a logarithm, with the constant of integration (1 1/2)
- MA-07-005 [VERIFIED] NUM · FAM-07-05 Integration by parts · Integrate by parts · Asks you to choose the two parts well and apply integration by parts, sometimes twice, for an indefinite integral or between limits. · skeleton: integration by parts applied with the two parts chosen (1); the remaining integral rewritten, by splitting the fraction or a substitution, and integrated (1); result with the constant of integration, or the value between the limits (1)
- MA-07-006 [VERIFIED] NUM · FAM-07-05 Integration by parts · Integrate exponential times a function plus its derivative · Asks you to spot the form where the exponential multiplies a function plus its derivative and integrate it quickly. · skeleton: integrand rewritten as the exponential times a function plus its derivative, with an identity where needed (1); the function and its derivative identified (1/2 to 1); result as the exponential times the function, with the constant of integration or between the limits (1/2 to 1)
- MA-07-007 [VERIFIED] NUM · FAM-07-06 Special forms · Integrate expressions with a quadratic in the denominator or a root · Asks you to rewrite the integrand, by completing the square or a substitution, as a special standard integral of a quadratic or its root and integrate it. · skeleton: integrand rewritten, by an identity or by completing the square, so that a square plus or minus a constant appears (1/2); substitution with its differential (1/2); special standard integral applied (1/2); result back in the original variable, simplified, with the constant of integration (1/2)
- MA-07-008 [VERIFIED] NUM · FAM-07-06 Special forms · Integrate a linear expression over a quadratic or its square root · Asks you to write the numerator as a multiple of the derivative of the quadratic plus a constant, then integrate both parts, one by completing the square. · skeleton: numerator written as A times the derivative of the quadratic plus B, with A and B found (1); the two integrals separated, one by substitution and one by completing the square (1); result with the constant of integration (1)
- MA-07-009 [VERIFIED] NUM · FAM-07-07 Definite integrals · Evaluate a definite integral using the fundamental theorem · Asks you to simplify the integrand, for example by rationalising, find an antiderivative and evaluate it between the given limits. · skeleton: integrand simplified into standard powers by rationalising (1); antiderivative found and the limits shown (1 1/2); limits substituted and the value simplified (1/2)
- MA-07-010 [VERIFIED] NUM · FAM-07-08 Properties of definite integrals · Evaluate a definite integral using even, odd or symmetry properties · Asks you to use the even and odd function properties, or the matching properties over 0 to 2a, to split or simplify a definite integral and evaluate it. · skeleton: integrand rationalised (1/2); integral split into two parts (1); first part even, so int_(-a)^a f(x) dx = 2 int_0^a f(x) dx used (1); first part evaluated by the standard inverse sine integral between the limits (1); second part odd, so its integral is zero (1); value of the integral (1/2)
- MA-07-011 [VERIFIED] PRF · FAM-07-08 Properties of definite integrals · Prove a result about a definite integral using properties · Asks you to show a definite integral equals a given value using the properties of definite integrals. · skeleton: the property that the integral from 0 to a of f(x) equals that of f(a - x) applied (1); the given relations substituted (1); the two forms added and the result shown (1)
- MA-07-012 [VERIFIED] MCQ · FAM-07-02 Substitution · Integrate by substitution and choose the result or a coefficient (MCQ) · Asks you to choose, from four options, an indefinite integral worked out by substitution, or the value of an unknown coefficient in it. · skeleton: correct option from the key (1); no working is marked
- MA-07-013 [VERIFIED] AR · FAM-07-08 Properties of definite integrals · Judge a definite integral value and the even function property (A-R) · Asks you to judge whether a stated value of a definite integral and the even function property are true, and whether the property explains the value. · skeleton: correct option from the key (1); no working is marked
- MA-07-014 [VERIFIED] NUM · FAM-07-09 Antiderivative with a given value · Find a function from its derivative and a given value · Asks you to integrate a given derivative, often by a substitution, and use a given value of the function to find the constant of integration. · skeleton: function written as the integral of the given derivative (1); integrand rearranged and integrated (1); constant found from the given value (1/2); function stated (1/2)
- MA-07-015 [VERIFIED] MCQ · FAM-07-09 Antiderivative with a given value · Find a function from its derivative and a given value (MCQ) · Asks you to choose, from four options, the function whose derivative is given, using a given value of the function to fix the constant. · skeleton: correct option from the key (1); no working is marked
- MA-07-016 [VERIFIED] MCQ · FAM-07-01 Standard integrals · Simplify with identities or log laws, then integrate (MCQ) · Asks you to choose, from four options, an indefinite integral found by simplifying the integrand with trigonometric identities or laws of logarithms into standard integrals. · skeleton: correct option from the key (1); no working is marked
- MA-07-017 [VERIFIED] MCQ · FAM-07-06 Special forms · Integrate a special standard form of a quadratic or its root (MCQ) · Asks you to choose, from four options, an indefinite integral that becomes a special standard form of a quadratic or its root, directly, by completing the square or by substitution. · skeleton: correct option from the key (1); no working is marked
- MA-07-018 [VERIFIED] MCQ · FAM-07-05 Integration by parts · Recognise an integrand as the derivative of a product (MCQ) · Asks you to choose, from four options, an integral of the exponential times a function plus its derivative, or a similar product form, recognised as a derivative. · skeleton: correct option from the key (1); no working is marked
- MA-07-019 [VERIFIED] MCQ · FAM-07-07 Definite integrals · Evaluate a definite integral or find an unknown in it (MCQ) · Asks you to choose, from four options, the value of a definite integral, or an unknown constant or limit that makes it take a given value. · skeleton: correct option from the key (1); no working is marked
- MA-07-020 [VERIFIED] MCQ · FAM-07-08 Properties of definite integrals · Use a property of definite integrals to evaluate or rewrite one (MCQ) · Asks you to choose, from four options, a value or an equal form of a definite integral by using a property, such as an odd or even integrand. · skeleton: correct option from the key (1); no working is marked
- MA-07-021 [VERIFIED] NUM · FAM-07-06 Special forms · Rationalise a root of a quotient, then integrate the standard parts · Asks you to rationalise the square root of a quotient, split the result into standard integrals with a quadratic root and integrate each. · skeleton: integrand rationalised so that a square root of a quadratic is in the denominator (1); split into standard integrals (1/2 to 1); each part integrated by a substitution or a special standard integral, with the constant of integration (1 to 2)
- MA-07-022 [VERIFIED] NUM · FAM-07-04 Partial fractions · Integrate a rational function with a repeated linear factor by partial fractions · Asks you to split a rational function with a repeated linear factor into partial fractions, including the squared term, and integrate each part. · skeleton: partial fractions with a term for each power of the repeated factor, constants found (2 1/2 to 3); each part integrated, the squared term as a power, with the constant of integration (2 to 2 1/2)
- MA-07-023 [VERIFIED] NUM · FAM-07-04 Partial fractions · Integrate a rational function with linear and quadratic factors by partial fractions · Asks you to split a rational function with a linear and an irreducible quadratic factor into partial fractions and integrate to logarithms and an inverse tangent. · skeleton: partial fractions A over the linear factor plus Bx + C over the quadratic (1/2 to 2); constants found (1 to 1 1/2); parts integrated as logarithms and an inverse tangent, with the constant of integration (1 1/2 to 2 1/2)
- MA-07-024 [VERIFIED] NUM · FAM-07-04 Partial fractions · Integrate a rational function in x squared using partial fractions · Asks you to put x squared equal to t to split a product of two quadratics in x squared into partial fractions and integrate to inverse tangents. · skeleton: x squared put equal to t and the partial fractions set up (1/2 to 1); constants found (1); parts written back in x and integrated as inverse tangents, with the constant of integration (1 to 2 1/2)
- MA-07-025 [VERIFIED] NUM · FAM-07-04 Partial fractions · Substitute, then integrate the resulting rational function by partial fractions · Asks you to substitute for a trigonometric function or x squared so that the integrand becomes a rational function, then integrate it by partial fractions. · skeleton: integrand rearranged, with an identity where needed, and the substitution with its differential (1/2 to 2); partial fractions with the constants (1 to 2); parts integrated (1 to 1 1/2); result in the original variable with the constant of integration (1/2)
- MA-07-026 [VERIFIED] NUM · FAM-07-05 Integration by parts · Split using half-angle identities and integrate by parts so terms cancel · Asks you to rewrite the integrand with half-angle identities, split it, and integrate one part by parts so that the remaining integral cancels the other part. · skeleton: integrand rewritten with half-angle identities and split into two integrals (1/2 to 1); one part integrated by parts (1 to 1 1/2); the remaining integrals cancel (1); result with the constant of integration (1/2)
- MA-07-027 [VERIFIED] NUM · FAM-07-05 Integration by parts · Simplify an inverse trigonometric integrand by substitution, then integrate by parts · Asks you to simplify an inverse trigonometric integrand by a trigonometric substitution or identity, then integrate the result by parts. · skeleton: substitution or identity, with its differential, that simplifies the inverse trigonometric function (1 to 2); integral rewritten in the new variable (1 to 2); integration by parts (1 to 1 1/2); result in the original variable with the constant, or the value between the limits (1/2 to 1)
- MA-07-028 [VERIFIED] NUM · FAM-07-08 Properties of definite integrals · Evaluate a definite integral of a modulus function by splitting the interval · Asks you to split the interval at the points where each expression inside a modulus changes sign, remove the moduli and evaluate each part. · skeleton: interval split at the zeros of the expressions inside the moduli, with the signs removed (1 to 1 1/2); each part integrated between its limits (1); value (1/2 to 1)
- MA-07-029 [VERIFIED] NUM · FAM-07-08 Properties of definite integrals · Evaluate a definite integral using the sum of limits minus variable property · Asks you to replace x by the sum of the limits minus x, add the two forms of the integral, and evaluate the simpler integral that results. · skeleton: property that the integral of f(x) from a to b equals that of f(a + b - x) applied (1 to 2); the two forms added (1/2 to 1); the simpler integral evaluated, by a substitution or identity where needed (1 to 3); value (1/2 to 1 1/2)
- MA-07-030 [VERIFIED] NUM · FAM-07-07 Definite integrals · Find unknown limits from given values of definite integrals · Asks you to evaluate definite integrals with unknown limits and solve the equations their given values make for the limits. · skeleton: first integral evaluated and equated to its value (1); second integral evaluated and equated to its value (1); limits found (1)
- MA-07-031 [VERIFIED] MCQ · FAM-07-05 Integration by parts · Integrate a simple function by parts and choose the result (MCQ) · Asks you to choose, from four options, the function whose derivative is given, where the integral needs integration by parts, such as that of log x. · skeleton: correct option from the key (1); no working is marked
- MA-07-032 [VERIFIED] AR · FAM-07-08 Properties of definite integrals · Judge a definite integral value and the sum of limits property (A-R) · Asks you to judge whether a stated definite integral value and the sum of limits minus x property are true, and whether the property explains it. · skeleton: correct option from the key (1); no working is marked

## Rows

### 2023-6511-Q06
- chapter 07 · topic T-07-06 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: int_0^(pi/6) sec^2 (x - pi/6) dx is equal to :
- givens: int_0^(pi/6) sec^2 (x - pi/6) dx
- unknown: value of the integral
- options: A) 1/sqrt(3) | B) -1/sqrt(3) | C) sqrt(3) | D) -sqrt(3)
- printed scoring lines (marks): (a) [1]

### 2023-6521-Q05
- chapter 07 · topic T-07-01 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: If d/dx [f(x)] = ax + b and f(0) = 0, then f(x) is equal to
- givens: d/dx [f(x)] = ax + b; f(0) = 0
- unknown: f(x)
- options: A) a + b | B) (ax^2)/2 + bx | C) (ax^2)/2 + bx + c | D) b
- printed scoring lines (marks): (B) [1]

### 2023-6521-Q26A
- chapter 07 · topic T-07-07 · q_type NUM · marks_part - · q_marks 3 · 2023 MAIN · rel origin
- stem: (a) Evaluate int_0^(pi/4) log(1 + tan x) dx.
- givens: int_0^(pi/4) log(1 + tan x) dx
- unknown: value of the integral
- printed scoring lines (marks): (a) Let I = int_0^(pi/4) log(1 + tan x) dx ---(i) => I = int_0^(pi/4) log(1 + tan(pi/4 - x)) dx = int_0^(pi/4) log(2/(1 + tan x)) dx ---(ii) (the line (i) is printed with no mark of its own) [1] | Add (i) and (ii), 2I = int_0^(pi/4) log 2 dx = log 2 . x]_0^(pi/4) = (pi/4) log 2 [1.5] | => I = (pi/8) log 2 [0.5]

### 2023-6523-Q04
- chapter 07 · topic T-07-07 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: If int_0^(2pi) cos^2 x dx = k int_0^(pi/2) cos^2 x dx, then the value of k is
- givens: int_0^(2pi) cos^2 x dx = k int_0^(pi/2) cos^2 x dx
- unknown: k
- options: A) 4 | B) 2 | C) 1 | D) 0
- printed scoring lines (marks): (A) [1]

### 2023-6533-Q28
- chapter 07 · topic T-07-07 · q_type NUM · marks_part - · q_marks 3 · 2023 MAIN · rel origin
- stem: Evaluate : int_0^(pi/4) log (1 + tan x) dx
- givens: int_0^(pi/4) log (1 + tan x) dx
- unknown: value of the integral
- printed scoring lines (marks): Let I = int_0^(pi/4) log(1 + tan x) dx; = int_0^(pi/4) log(1 + tan(pi/4 - x)) dx [Using int_0^a f(x) dx = int_0^a f(a - x) dx] (the first line is printed with no mark of its own) [1] | = int_0^(pi/4) log(1 + (1 - tan x)/(1 + tan x)) dx = int_0^(pi/4) log (2/(1 + tan x)) dx (the first line is printed with no mark of its own) [1] | 2I = int_0^(pi/4) log 2 dx = (pi/4) log 2; I = (pi/8) log 2 (the first line is printed with no mark of its own) [1]

### 2023-6541-Q08
- chapter 07 · topic T-07-01 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: int e^(5 log x) dx is equal to :
- givens: int e^(5 log x) dx
- unknown: the integral
- options: A) x^5/5 + C | B) x^6/6 + C | C) 5x^4 + C | D) 6x^5 + C
- printed scoring lines (marks): (b) [1]

### 2023-6541-Q26
- chapter 07 · topic T-07-03 · q_type NUM · marks_part - · q_marks 3 · 2023 MAIN · rel origin
- stem: Find : int (x^2 + x + 1)/((x + 1)^2 (x + 2)) dx
- givens: int (x^2 + x + 1)/((x + 1)^2 (x + 2)) dx
- unknown: the integral
- printed scoring lines (marks): Let I = int (x^2 + x + 1)/((x + 1)^2 (x + 2)) dx; Here (x^2 + x + 1)/((x + 1)^2 (x + 2)) = A/(x + 1) + B/(x + 1)^2 + C/(x + 2) => x^2 + x + 1 = A(x + 1) (x + 2) + B(x + 2) + C(x + 1)^2 (the first lines are printed with no mark of their own) [0.5] | On comparing, we get A = -2, B = 1 and C = 3. (the words are printed with no mark of their own) [1.5] | therefore I = int -2 dx/(x + 1) + int dx/(x + 1)^2 + 3 int dx/(x + 2) = -2 log |x + 1| - 1/(x + 1) + 3 log |x + 2| + C (the first line is printed with no mark of its own) [1]

### 2023C-65BC-Q27
- chapter 07 · topic T-07-04 · q_type NUM · marks_part - · q_marks 3 · 2023 COMPT · rel origin
- stem: Find : int ((x - 5)/(x - 2)^4) e^x dx
- givens: int ((x - 5)/(x - 2)^4) e^x dx
- unknown: the integral
- printed scoring lines (marks): int e^x (x - 5)/(x - 2)^4 dx = int e^x [((x - 2) - 3)/(x - 2)^4] dx [1] | = int e^x [1/(x - 2)^3 - 3/(x - 2)^4] dx [1] | = e^x/(x - 2)^3 + C [1]
