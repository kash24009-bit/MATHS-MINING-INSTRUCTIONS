# S6-CH07-r1026 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 134; sample 14 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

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
- MA-07-009 [DRAFT] NUM · FAM-07-07 Definite integrals · Evaluate a definite integral using the fundamental theorem · Asks you to find an antiderivative and evaluate it between the given limits. · skeleton: antiderivative; limits substituted; value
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

## Rows

### 2025-6511-Q28B
- chapter 07 · topic T-07-07 · q_type NUM · marks_part - · q_marks 3 · 2025 MAIN · rel origin
- stem: (b) Evaluate : int_0^(pi/4) dx/(cos^3 x sqrt(2 sin 2x))
- givens: int_0^(pi/4) dx/(cos^3 x sqrt(2 sin 2x))
- unknown: value of the definite integral
- printed scoring lines (marks): int_0^(pi/4) dx/(cos^3 x sqrt(2sin 2x)) = (1/2) int_0^(pi/4) dx/(cos^4 x sqrt(tan x)) [0.5] | = (1/2) int_0^(pi/4) ((1 + tan^2 x) sec^2 x)/sqrt(tan x) dx; Put tan x = t => sec^2 x dx = dt [0.5] | therefore I = (1/2) int_0^1 (1 + t^2)/sqrt(t) dt [0.5] | = (1/2) int_0^1 (1/sqrt(t) + t^(3/2)) dt = (1/2)[2sqrt(t) + (2/5) t^(5/2)]_0^1 [1] | = 6/5 [0.5]

### 2025-6523-Q31
- chapter 07 · topic T-07-06 · q_type NUM · marks_part - · q_marks 3 · 2025 MAIN · rel origin
- stem: If int_a^b x^3 dx = 0 and int_a^b x^2 dx = 2/3, then find the values of a and b.
- givens: int_a^b x^3 dx = 0; int_a^b x^2 dx = 2/3
- unknown: a and b
- printed scoring lines (marks): int_a^b x^3 dx = 0 => (b^4 - a^4)/4 = 0 => b^4 - a^4 = 0 => a = -b (a != b) [1] | int_a^b x^2 dx = 2/3 => (b^3 - a^3)/3 = 2/3 => b^3 - a^3 = 2 [1] | => b^3 = 1 => b = 1 => b = 1, a = -1 [1]

### 2025-6541-Q28
- chapter 07 · topic T-07-04 · q_type NUM · marks_part - · q_marks 3 · 2025 MAIN · rel origin
- stem: Evaluate : int_(pi/2)^pi e^x ((1 - sin x)/(1 - cos x)) dx
- givens: int_(pi/2)^pi e^x ((1 - sin x)/(1 - cos x)) dx
- unknown: value of the integral
- printed scoring lines (marks): I = int_(pi/2)^pi e^x ((1 - sin x)/(1 - cos x)) dx = int_(pi/2)^pi e^x ((1 - 2sin(x/2) cos(x/2))/(2sin^2 (x/2))) dx [1] | = int_(pi/2)^pi e^x ((1/2) cosec^2 (x/2) - cot (x/2)) dx. Therefore I = -[e^x cot (x/2)]_(pi/2)^pi [1] | = -[e^pi cot (pi/2) - e^(pi/2) cot (pi/4)] = e^(pi/2) [1]

### 2025-6543-Q26
- chapter 07 · topic T-07-02 · q_type NUM · marks_part - · q_marks 3 · 2025 MAIN · rel origin
- stem: Find : int sqrt(x)/(1 + sqrt(x^(3/2))) dx
- givens: int sqrt(x)/(1 + sqrt(x^(3/2))) dx
- unknown: the integral
- printed scoring lines (marks): I = int sqrt(x)/(1 + sqrt(x^(3/2))) dx. Put x^(3/2) = t => (3/2) sqrt(x) dx = dt => I = (2/3) int dt/(1 + sqrt(t)) [0.5] | Put sqrt(t) = z => (1/(2 sqrt(t))) dt = dz => I = (2/3) int 2z/(1 + z) dz [0.5] | = (4/3)[int 1 dz - int 1/(1 + z) dz] [0.5] | = (4/3)[z - log|1 + z|] + C [1] | = (4/3)[sqrt(t) - log|1 + sqrt(t)|] + C = (4/3)[sqrt(x^(3/2)) - log|1 + sqrt(x^(3/2))|] + C [0.5]

### 2025-6552-Q11
- chapter 07 · topic T-07-01 · q_type MCQ · marks_part - · q_marks 1 · 2025 MAIN · rel origin
- stem: int (cos 2x)/(sin^2 x cos^2 x) dx is equal to :
- givens: int (cos 2x)/(sin^2 x cos^2 x) dx
- unknown: the integral
- options: A) cot x + tan x + C | B) -(cot x + tan x) + C | C) -cot x + tan x + C | D) cot x - tan x + C
- printed scoring lines (marks): (B) [1]

### 2025-65B-Q11
- chapter 07 · topic T-07-02 · q_type MCQ · marks_part - · q_marks 1 · 2025 MAIN · rel origin
- stem: int (2x^3)/(4 + x^8) dx is equal to
- givens: int (2x^3)/(4 + x^8) dx
- unknown: the indefinite integral
- options: A) (1/4) tan^-1 ((x^4)/2) + C | B) (1/2) tan^-1 ((x^4)/2) + C | C) (1/4) tan^-1 ((x^4)/4) + C | D) (1/4) tan^-1 x^4 + C
- printed scoring lines (marks): (A) [1]

### 2025C-65S1-Q27A
- chapter 07 · topic T-07-05 · q_type NUM · marks_part - · q_marks 3 · 2025 COMPT · rel origin
- stem: (a) Find : int sqrt(4x^2 - 4x + 10) dx
- givens: integrand sqrt(4x^2 - 4x + 10)
- unknown: int sqrt(4x^2 - 4x + 10) dx
- printed scoring lines (marks): I = int sqrt(4x^2 - 4x + 10) dx = int sqrt((2x - 1)^2 + (3)^2) dx [1] | = (1/2)[((2x - 1)/2) sqrt(4x^2 - 4x + 10) + (9/2) log |(2x - 1) + sqrt(4x^2 - 4x + 10)|] + C (printed 1+1 in one cell; this row the first term, ((2x - 1)/2) sqrt(4x^2 - 4x + 10)) [1] | = (1/2)[((2x - 1)/2) sqrt(4x^2 - 4x + 10) + (9/2) log |(2x - 1) + sqrt(4x^2 - 4x + 10)|] + C (printed 1+1 in one cell; this row the second term, (9/2) log |(2x - 1) + sqrt(4x^2 - 4x + 10)|) [1]

### 2025C-65S2-Q26B
- chapter 07 · topic T-07-03 · q_type NUM · marks_part - · q_marks 3 · 2025 COMPT · rel origin
- stem: (b) Find : int dx/((x + 2)(x^2 + 1))
- givens: int dx/((x + 2)(x^2 + 1))
- unknown: the integral
- printed scoring lines (marks): Let 1/((x + 2)(x^2 + 1)) = A/(x + 2) + (Bx + C)/(x^2 + 1) = (1/5)/(x + 2) + (-x)/(5(x^2 + 1)) + (2/5)/(x^2 + 1) (printed ½ + 1 in one cell; this row the ½) [0.5] | Let 1/((x + 2)(x^2 + 1)) = A/(x + 2) + (Bx + C)/(x^2 + 1) = (1/5)/(x + 2) + (-x)/(5(x^2 + 1)) + (2/5)/(x^2 + 1) (printed ½ + 1 in one cell; this row the 1) [1] | I = (1/5) log|x+2| - (1/10) log (x^2 + 1) + (2/5) tan^-1 x + C [1.5]

### 2026-6511-Q27A
- chapter 07 · topic T-07-05 · q_type NUM · marks_part - · q_marks 3 · 2026 MAIN · rel origin
- stem: Find int sqrt((x + 2)/(x - 2)) dx
- givens: int sqrt((x + 2)/(x - 2)) dx
- unknown: the integral
- printed scoring lines (marks): I = int sqrt((x + 2)/(x - 2)) dx = int sqrt((x + 2)/(x - 2) * (x + 2)/(x + 2)) dx = int (x + 2)/sqrt(x^2 - 4) dx [1] | = (1/2) int 2x/sqrt(x^2 - 4) dx + 2 int 1/sqrt(x^2 - 4) dx [1] | I_1 = (1/2) int 2x/sqrt(x^2 - 4) dx = (1/2) int dt/sqrt(t) [(x^2 - 4) = t => 2x dx = dt] = sqrt(t) = sqrt(x^2 - 4) [0.5] | I_2 = 2 int 1/sqrt(x^2 - 4) dx = 2log|x + sqrt(x^2 - 4)|; I = I_1 + I_2 = sqrt(x^2 - 4) + 2log|x + sqrt(x^2 - 4)| + C [0.5]

### 2026-6531-Q11
- chapter 07 · topic T-07-07 · q_type MCQ · marks_part - · q_marks 1 · 2026 MAIN · rel origin
- stem: int_(-1)^1 (1 - |x|) dx is equal to
- givens: int_(-1)^1 (1 - |x|) dx
- unknown: an expression equal to the integral
- options: A) 2 int_0^1 (1 + x) dx | B) 2 int_(-1)^0 (1 + x) dx | C) 0 | D) 2 int_(-1)^0 (1 - x) dx
- printed scoring lines (marks): (B) [1]

### 2026-6531-Q27
- chapter 07 · topic T-07-07 · q_type NUM · marks_part - · q_marks 3 · 2026 MAIN · rel origin
- stem: Evaluate : int_0^pi (sin^2026 x)/(sin^2026 x + cos^2026 x) dx
- givens: int_0^pi (sin^2026 x)/(sin^2026 x + cos^2026 x) dx
- unknown: value of the definite integral
- printed scoring lines (marks): Let I = int_0^pi sin^2026 x/(sin^2026 x + cos^2026 x) dx = 2 int_0^(pi/2) sin^2026 x/(sin^2026 x + cos^2026 x) dx [1] | Getting I = 2 int_0^(pi/2) cos^2026 x/(sin^2026 x + cos^2026 x) dx [1] | On adding, we get 2I = 2 int_0^(pi/2) 1 dx => I = pi/2 [1]

### 2026-65B-Q27A
- chapter 07 · topic T-07-05 · q_type NUM · marks_part - · q_marks 3 · 2026 MAIN · rel origin
- stem: (a) Find : int x/sqrt(7 - 6x - x^2) dx
- givens: int x/sqrt(7 - 6x - x^2) dx
- unknown: the integral
- printed scoring lines (marks): Let I = int x/sqrt(7 - 6x - x^2) dx; I = (-1/2) int (-2x - 6)/sqrt(7 - 6x - x^2) dx - 3 int 1/sqrt(7 - 6x - x^2) dx [1] | I = (-1/2)(2 sqrt(7 - 6x - x^2)) - 3 int 1/sqrt(4^2 - (x + 3)^2) dx [1] | I = -sqrt(7 - 6x - x^2) - 3 sin^-1 ((x + 3)/4) + c [1]

### 2026C-6571-Q32
- chapter 07 · topic T-07-05 · q_type NUM · marks_part - · q_marks 5 · 2026 COMPT · rel origin
- stem: Evaluate : int_(pi/6)^(pi/3) (sin x + cos x)/sqrt(sin 2x) dx
- givens: int_(pi/6)^(pi/3) (sin x + cos x)/sqrt(sin 2x) dx
- unknown: value of the integral
- printed scoring lines (marks): Let I = int_(pi/6)^(pi/3) (sin x + cos x)/sqrt(sin 2x) dx. Put sin x - cos = t (sic; sin x - cos x = t) => (sin x + cos x) dx = dt [1] | when x = pi/6, t = (1 - sqrt(3))/2 and when x = pi/3, t = (sqrt(3) - 1)/2 [1] | Now cos x - sin x = t (sic; t = sin x - cos x was put; squaring either gives sin 2x = 1 - t^2) on squaring gives sin 2x = 1 - t^2. Therefore I = int_((1 - sqrt(3))/2)^((sqrt(3) - 1)/2) dt/sqrt(1 - t^2) [1] | = [sin^-1 t]_((1 - sqrt(3))/2)^((sqrt(3) - 1)/2) [1] | = 2 sin^-1 ((sqrt(3) - 1)/2) [1]

### 2026C-6572-Q32
- chapter 07 · topic T-07-07 · q_type NUM · marks_part - · q_marks 5 · 2026 COMPT · rel origin
- stem: Evaluate : int_0^(pi/2) (sin^2 x)/(1 + sin x cos x) dx
- givens: int_0^(pi/2) (sin^2 x)/(1 + sin x cos x) dx
- unknown: value of the integral
- printed scoring lines (marks): Let I = int_0^(pi/2) (sin^2 x)/(1 + sin x cos x) dx = int_0^(pi/2) (cos^2 x)/(1 + sin x cos x) dx [1] | 2I = int_0^(pi/2) 1/(1 + sin x cos x) dx [1] | I = (1/2) int_0^(pi/2) (sec^2 x)/(1 + tan x + tan^2 x) dx [0.5] | Put tan x = p => sec^2 x dx = dp; I = (1/2) int_0^inf 1/(p^2 + p + 1) dp [1] | I = (1/2) int_0^inf 1/((p + 1/2)^2 + (sqrt(3)/2)^2) dp = [(1/sqrt(3)) tan^-1 ((2p + 1)/sqrt(3))]_0^inf [1] | I = (1/sqrt(3))(pi/3) = pi/(3 sqrt(3)) [0.5]
