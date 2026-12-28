# CH07 · blind twist sheet · 33 of 324 questions · seed 20261212
Give each question marked >> one twist from the list in the brief. The other questions of the pattern are there only to show its usual form.

### MA-07-002 · NUM · Integrate by substitution
asks: Asks you to choose a substitution that turns the integral into powers of the new variable, one over a linear expression in it, or a sine, and integrate it. · skeleton: integrand rearranged where needed, by an identity, a division or a power taken out, and a substitution chosen with its differential, sometimes a second one (1/2 to 2); integral in the new variable, with powers, one over a linear expression or a sine, integrated (1/2 to 2); result back in the original variable with the constant of integration, or t~
>> 2025-6542-Q34B · 5m · (b) Find : int sqrt(x^2 + 1)[log(x^2 + 1) - 2 log x]/x^2 dx · LINES Due to printing error, the given function is not integ~ [5]
- 2026-6531-Q26A · 3m · (a) Find : int dx/(x^(1/2) + x^(1/3))
- 2026C-65B7-Q23 · 2m · Find : int sec^3 (3x + 2) tan (3x + 2) dx
- 2025-6511-Q28B · 3m · (b) Evaluate : int_0^(pi/4) dx/(cos^3 x sqrt(2 sin 2x))
- 2025-6543-Q26 · 3m · Find : int sqrt(x)/(1 + sqrt(x^(3/2))) dx
- 2025C-65BS-Q27A · 3m · (a) Find : int sin^3 x . cos^4 x dx
- 2024-6511-Q23A · 2m · (a) Find : int x sqrt(1 + 2x) dx
- 2024-6511-Q23B · 2m · (b) Evaluate : int_0^(pi^2/4) (sin sqrt(x))/(sqrt(x)) dx
- 2024-6521-Q24 · 2m · Find : int (e^(4x) - 1)/(e^(4x) + 1) dx

### MA-07-005 · NUM · Integrate by parts
asks: Asks you to choose the two parts well and apply integration by parts, sometimes twice, for an indefinite integral or between limits. · skeleton: a substitution first where the integrand needs one (1); integration by parts applied with the two parts chosen (1 to 1 1/2); the remaining integral found, by splitting the fraction, a substitution or by parts again (1/2 to 1); result with the constant of integration, or the value between the limits (1/2 to 1, or in one line with by parts)
>> 2026-6513-Q26 · 3m · Evaluate : int_0^1 log(1 + x^2) dx · LINES int_0^1 log(1 + x^2) dx = [log(1 + x^2) * x]_0^1 - int~ [1] / = log2 - 2 int_0^1 (1 + x^2 - 1)/(1 + x^2) dx = log2 -~ [1] / = log2 - 2 + pi/2 [1]
>> T2-2022-6541-Q06 · 2m · Evaluate : int_0^1 x^2 e^x dx · LINES int_0^1 x^2 e^x dx = [x^2 e^x]_0^1 - int_0^1 2x e^x dx [1] / = [x^2 e^x - 2x e^x + 2e^x]_0^1 [0.5] / = e - 2 [0.5]
- 2026-6511-Q26 · 3m · Evaluate : int_0^1 x tan^-1 x dx.
- 2026-6512-Q30 · 3m · Evaluate : int_0^1 x sin^-1 x dx
- 2025-6523-Q22 · 2m · Find : int 2x^3 e^(x^2) dx.
- 2024-6523-Q27 · 3m · Find : int x^2 log (x^2 - 1) dx
- 2023-6531-Q29B · 3m · (b) Find : int x^2 log (x^2 + 1) dx
- T2-2022-6521-Q08A · 3m · (a) Evaluate : int_0^1 tan^-1 x dx
- T2-2022C-6562-Q09 · 3m · Find : int sin^-1 x dx

### MA-07-006 · NUM · Integrate exponential times a function plus its derivative
asks: Asks you to spot the form where the exponential multiplies a function plus its derivative and integrate it quickly. · skeleton: a substitution first where the integrand needs one, so that the exponential has the new variable as its power (1/2 to 1); integrand rewritten, with an identity where needed, as the exponential times a function plus its derivative, the two identified (1/2 to 2 1/2); result as the exponential times the function, back in the original variable with th~
>> T2-2022C-65B6-Q02B · 2m · (b) Find : int (e^x . x)/(x + 1)^2 dx · LINES I = int (e^x . x)/(x + 1)^2 dx = int (((x + 1) - 1)/(x~ [0.5] / = int [1/(x + 1) - 1/(x + 1)^2] e^x dx [0.5] / = int [f(x) + f'(x)] e^x dx = f(x).e^x + C, where f(x)~ [1]
- 2026-65B-Q23 · 2m · Find : int ((x - 4) e^x)/((x - 2)^3) dx
- 2025-6541-Q28 · 3m · Evaluate : int_(pi/2)^pi e^x ((1 - sin x)/(1 - cos x)) dx
- 2024-6512-Q32A · 5m · (a) Evaluate : int_0^(pi/2) e^x ((1 + sin x)/(1 + cos x)) dx
- 2024-6531-Q29A · 3m · (a) Find : int (2 + sin 2x)/(1 + cos 2x) e^x dx
- 2024-6541-Q27B · 3m · (b) Find : int e^x [1/(1 + x^2)^(3/2) + x/sqrt(1 + x^2)] dx
- 2024-65B-Q28B · 3m · (b) Find : int ((4 - x)/x^5) e^x dx
- 2023-6521-Q27 · 3m · Find int e^(cot^-1 x) ((1 - x + x^2)/(1 + x^2)) dx.
- 2023-6522-Q31 · 3m · Find int e^x ((1 - sin x)/(1 - cos x)) dx

### MA-07-007 · NUM · Integrate expressions with a quadratic in the denominator or a root
asks: Asks you to rewrite the integrand, by completing the square or a substitution, as a special standard integral of a quadratic or its root and integrate it. · skeleton: integrand rewritten where needed, by an identity, a division, a split or completing the square, so that a square plus or minus a constant appears (1/2 to 2); a part that is a derivative over its function integrated first as a logarithm, where there is one (inside the next line); substitution with its differential and the integral in the new variab~
>> 2023C-65BC-Q28B · 3m · (b) Find : int sqrt(3 - 2x - x^2) dx · LINES (b) int sqrt(3 - 2x - x^2) dx = int sqrt(2^2 - (x + 1)~ [1.5] / = ((x + 1) sqrt(3 - 2x - x^2))/2 + 2 sin^-1 ((x + 1)/2~ [1.5]
>> T2-2022-6521-Q02B · 2m · (b) Evaluate : int_0^((1/2) log 3) (e^x)/(e^(2x) + 1) dx · LINES Let e^x = t, e^x dx = dt [0.5] / therefore int_0^((1/2) log 3) (e^x)/(e^(2x) + 1) dx = ~ [0.5] / = tan^-1 t |_1^(sqrt(3)) [0.5] / = pi/3 - pi/4 = pi/12 [0.5]
>> T2-2022-6531-Q12B · 4m · Evaluate : int_(-2)^1 sqrt(5 - 4x - x^2) dx · LINES int_(-2)^1 sqrt(5 - 4x - x^2) dx = int_(-2)^1 sqrt(9 -~ [1.5] / = ((x + 2)/2) sqrt(9 - (x + 2)^2) + (9/2) sin^-1 ((x +~ [1.5] / = 0 + (9/2).(pi/2) - 0 = 9pi/4 [1]
- SQP2627-041-Q21A · 2m · Evaluate int 1/(x sqrt(x^6 - 1)) dx
- SQP2627-041-Q21B · 2m · Evaluate int (cos x - sin x)/sqrt(sin(2x)) dx
- 2026-6521-Q37-ii · 1m · (ii) Integrate the function obtained in (i) with respect to x. · CASE A racing track 3 m wide is built round an elliptical ground 9x^2 + 16y^2 = 144, drawn with the inner ellipse labelled 3 and 4 and the outer edge meeting the axes at P and Q. The sub-parts ask for y a~ · FIGURE Same figure as F-2026-6521-10 (shared case figure of Q37: stadium picture and two concentric ellipses labelled 3, 4, 3 ~
- 2026-6551-Q27B · 3m · (b) Evaluate : int_0^2 1/sqrt(x^2 + 2x + 3) dx
- 2026C-6571-Q32 · 5m · Evaluate : int_(pi/6)^(pi/3) (sin x + cos x)/sqrt(sin 2x) dx
- 2026C-65B7-Q28A · 3m · (a) Find : int e^x/sqrt(5 - 4e^x - e^(2x)) dx
- 2025-6523-Q33 · 5m · Find : int (sqrt(tan x) + sqrt(cot x)) dx.
- 2025-6542-Q34A · 5m · (a) Evaluate : int_0^(pi/4) (sin x cos x)/(cos^4 x + sin^4 x) dx

### MA-07-008 · NUM · Integrate a linear expression over a quadratic or its square root
asks: Asks you to write the numerator as a multiple of the derivative of the quadratic plus a constant, then integrate both parts, one by completing the square. · skeleton: an improper fraction divided first, where there is one (1); numerator written as A times the derivative of the quadratic plus B, with A and B found (1); the two integrals separated, one by substitution and one by completing the square (1/2 to 1 1/2, or in one line with the numerator, 1 1/2 to 2); result with the constant of integration (1/2 to 1 1~
>> 2024C-65S1-Q28B · 3m · (b) Find : int ((5x - 3)/sqrt(1 + 4x - 2x^2)) dx · LINES (b) int (5x - 3)/sqrt(1 + 4x - 2x^2) dx = -(5/4) int (~ [1.5] / = -(5/2) sqrt(1 + 4x - 2x^2) + sqrt(2) sin^-1 (sqrt(2/~ [1.5]
- 2026-6521-Q26 · 3m · Find : int (x + 2)/sqrt(9x - x^2) dx
- 2026-6522-Q30 · 3m · Find : int (2x + 1)/sqrt(6x + x^2) dx
- 2026-6523-Q27 · 3m · Find : int (3x - 1)/sqrt(x^2 - 4x) dx
- 2026-6531-Q28B · 3m · (b) Find : int (x + 3)/(x^2 + 4x + 5) dx
- 2026-65B-Q27A · 3m · (a) Find : int x/sqrt(7 - 6x - x^2) dx
- 2024-6541-Q28 · 3m · Find : int (3x + 5)/sqrt(x^2 + 2x + 4) dx
- 2023-6523-Q27A · 3m · (a) Find int (x + 2)/sqrt(x^2 - 4x - 5) dx.
- 2023-6542-Q26 · 3m · Find : int x^2/(x^2 + 6x + 12) dx

### MA-07-010 · NUM · Evaluate a definite integral using even, odd or symmetry properties
asks: Asks you to use the even and odd function properties, or the matching properties over 0 to 2a, to split or simplify a definite integral and evaluate it. · skeleton: integrand rationalised, expanded or split where needed into parts seen to be even or odd (1/2 to 1 1/2); property used: an odd part is zero, an even part is twice the integral from 0 to a, or an integral from 0 to 2a is twice that from 0 to a (1/2 to 2); the part left integrated by standard forms or a substitution (1/2 to 3 1/2); value, or the rel~
>> 2024-6521-Q27A · 3m · (a) Evaluate : int_-2^2 sqrt((2 - x)/(2 + x)) dx · LINES (a) int_(-2)^2 sqrt((2 - x)/(2 + x)) dx = int_(-2)^2 (~ [0.5] / = int_(-2)^2 2/sqrt(4 - x^2) dx - int_(-2)^2 x/sqrt(4 ~ [0.5] / = 2 int_0^2 2/sqrt(4 - x^2) dx - 0 [2/sqrt(4 - x^2) is~ [1] / = 4 int_0^2 1/sqrt(4 - x^2) dx = 4 sin^-1 (x/2)]_0^2 (~ [0.5] / = 2pi [0.5]
>> SQP2627-041-Q33 · 5m · Evaluate int_(-a)^a sqrt((a - x)/(a + x)) dx · LINES I = int_(-a)^a sqrt((a - x)/(a + x) x (a - x)/(a - x))~ [0.5] / = int_(-a)^a (a - x)/sqrt(a^2 - x^2) dx = int_(-a)^a a~ [1] / I_1 = a int_(-a)^a 1/sqrt(a^2 - x^2) dx = 2a int_0^a 1~ [1] / I_1 = 2a [sin^-1(x/a)]_0^a = 2a(pi/2) = pi*a [1] / and I_2 = int_(-a)^a x/sqrt(a^2 - x^2) dx = 0 using in~ [1] / I = I_1 - I_2 = pi*a [0.5]
- 2026-6511-Q28 · 3m · If I_1 = int_(-pi/4)^(pi/4) dx/(1 + cos 2x) and I_2 = int_(-1/2)^(1/2) |x| dx, then show that I_1 - 4I_2 = 0.
- 2025-6541-Q34B · 5m · (b) Evaluate : int_0^pi dx/(a^2 cos^2 x + b^2 sin^2 x)
- 2024-6513-Q34B · 5m · (b) Evaluate : int_(-2)^2 (x^3 + |x| + 1)/(x^2 + 4|x| + 4) dx
- 2024-6542-Q25 · 2m · Evaluate : int_(-1/2)^(1/2) cos x . log ((1 + x)/(1 - x)) dx
- 2023-6552-Q28A · 3m · (a) Evaluate : int_(-pi/4)^(pi/4) cos 2x/(1 + cos 2x) dx
- T2-2022-6512-Q09B · 3m · (b) Evaluate, using properties : int_(-pi)^pi (3 sin x - 2)^2 dx.
- T2-2022-6533-Q10 · 3m · Evaluate : int_(-pi/2)^(pi/2) (sin |x| + cos |x|) dx

### MA-07-012 · MCQ · Integrate by substitution and choose the result or a coefficient (MCQ)
asks: Asks you to choose, from four options, an indefinite integral worked out by substitution, or the value of an unknown coefficient in it. · skeleton: correct option from the key (1); no working is marked
>> 2024-6551-Q11 · 1m · int 1/(x(log x)^2) dx is equal to : · OPTIONS A) 2 log (log x) + c | B) -1/(log x) + c | C) (log x)^3/3 + c | D) 3/(log x)^3 + c
- SQP2627-041-Q12 · 1m · If int 1/(1 + e^(2x)) dx = x - P log(1 + e^(2x)) + C, then 'P' is equal to · OPTIONS A) -1/2 | B) -1/3 | C) 1/3 | D) 1/2
- 2026-6511-Q08 · 1m · If int (3ax)/(b^2 + c^2x^2) dx = A log|b^2 + c^2x^2| + K, then the value of A is · OPTIONS A) 3a | B) (3a)/(2b^2) | C) (3a)/(b^2c^2) | D) (3a)/(2c^2)
- 2026C-65B7-Q06 · 1m · int x sin^3 x^2 cos x^2 dx is equal to : · OPTIONS A) (1/8) sin^4 x^2 + C | B) (1/4) sin^4 x^2 + C | C) (1/2) sin^4 x^2 + C | D) (1/8) sin^4 x + C
- 2025-6511-Q10 · 1m · If int (2^(1/x))/(x^2) dx = k . 2^(1/x) + C, then k is equal to · OPTIONS A) (-1)/(log 2) | B) -log 2 | C) -1 | D) 1/2
- 2025C-65S1-Q10 · 1m · int (3 cos sqrt(x))/sqrt(x) dx is equal to : · OPTIONS A) -6 sin sqrt(x) + C | B) -6 cos sqrt(x) + C | C) 6 cos sqrt(x) + C | D) 6 sin sqrt(x) + C
- 2025C-65S2-Q12 · 1m · int (tan^2 sqrt(x))/sqrt(x) dx is equal to : · OPTIONS A) sec sqrt(x) + C | B) 2 sqrt(x) tan x - x + C | C) 2 (tan sqrt(x) - sqrt(x)) + C | D) 2 tan sqrt(x) - x + C
- 2025C-65S3-Q13 · 1m · int (cot sqrt(x))/sqrt(x) dx is equal to : · OPTIONS A) log sin sqrt(x) + C | B) (log sin sqrt(x))/(2 sqrt(x)) + C | C) 2 log sin sqrt(x) + C | D) (log sin sqrt(x))/sqrt(x) + C
- 2024C-65S2-Q11 · 1m · int e^(3 log x) (x^4 + 1)^-1 dx is equal to : · OPTIONS A) (1/4) log (x^4 + 1) + C | B) (1/4) log (1/(x^4 + 1)) + C | C) x^3/(x^4 + 1) + C | D) e^x/(x^4 + 1) + C

### MA-07-016 · MCQ · Simplify with identities, log or exponent laws, then integrate (MCQ)
asks: Asks you to choose, from four options, an indefinite integral found by simplifying the integrand with trigonometric identities or laws of logarithms or exponents into standard integrals. · skeleton: correct option from the key (1); no working is marked
>> 2025-6512-Q03 · 1m · int (1 - 2 sin x)/(cos^2 x) dx is equal to : · OPTIONS A) tan x - 2 sec x + C | B) -tan x + 2 sec x + C | C) -tan x - 2 sec x + C | D) tan x + 2 sec x + C
>> 2025-6551-Q11 · 1m · int sqrt(1 + sin x) dx is equal to : · OPTIONS A) 2(-sin(x/2) + cos(x/2)) + C | B) 2(sin(x/2) - cos(x/2)) + C | C) -2(sin(x/2) + cos(x/2)) + C | D) 2(sin(x/2) + cos(x/2)) + C
>> 2025-6571-Q12 · 1m · int (e^(9 log x) - e^(8 log x))/(e^(6 log x) - e^(5 log x)) dx is equal to : · OPTIONS A) x + C | B) (x^2)/2 + C | C) (x^4)/4 + C | D) (x^3)/3 + C
>> 2026-6552-Q10 · 1m · int sqrt((1 - cos 2x)/(1 + cos 2x)) dx is equal to : · OPTIONS A) log |sec^2 x| + C | B) log |cos x| + C | C) log |1 + cos 2x| + C | D) log |sec x| + C
- 2026-6522-Q01 · 1m · int dx/(1 + cos x) is equal to · OPTIONS A) (1/2) tan(x/2) + C | B) (-1/2) cot(x/2) + C | C) -cot(x/2) + C | D) tan(x/2) + C
- 2026-6523-Q12 · 1m · int dx/(sec x + tan x) is equal to · OPTIONS A) log |sec x + tan x| + C | B) log |sec x - tan x| + C | C) log |1 + cos x| + C | D) log |1 + sin x| + C
- 2026-6551-Q10 · 1m · int 1/sqrt(1 + cos 2x) dx is equal to : · OPTIONS A) log cos x + C | B) (1/sqrt(2)) log |sec x + tan x| + C | C) (1/sqrt(2)) log |sec x - tan x| + C | D) log sin 2x + C
- 2026-6553-Q10 · 1m · int sqrt((1 + cos x)/(1 - cos x)) dx is equal to : · OPTIONS A) 2 log |sin (x/2)| + C | B) (1/2) log |sin 2x| + C | C) log |1 - cos 2x| + C | D) log |1 + cos 2x| + C
- 2026-65B-Q08 · 1m · int (cos 2x)/(sin^2 x cos^2 x) dx is equal to : · OPTIONS A) cot x + tan x + C | B) -cot x + sec x + C | C) -cot x + tan x + C | D) -(tan x + cot x) + C
- 2025-6522-Q03 · 1m · int dx/(sin^2 x cos^2 x) is equal to · OPTIONS A) tan x + cot x + C | B) (tan x + cot x)^2 + C | C) tan x - cot x + C | D) (tan x - cot x)^2 + C
- 2025-6541-Q14 · 1m · int (cos 2x - cos 2alpha)/(cos x - cos alpha) dx is equal to : · OPTIONS A) 2(sin x + x cos alpha) + C | B) 2(sin x - x cos alpha) + C | C) 2(sin x + 2x cos alpha) + C | D) 2(sin x + sin alpha) + C
- 2025-6543-Q14 · 1m · If int e^(-3 log x) dx = f(x) + C, then f(x) is : · OPTIONS A) e^(-3 log x) | B) e^(log(1/x^3)) | C) -1/(2x^2) | D) -1/(4x^4)

### MA-07-017 · MCQ · Integrate a special standard form of a quadratic or its root (MCQ)
asks: Asks you to choose, from four options, an indefinite integral that becomes a special standard form of a quadratic or its root, directly, by completing the square or by substitution. · skeleton: correct option from the key (1); no working is marked
>> 2025-6572-Q14 · 1m · int (a^x)/(sqrt(1 - a^(2x))) dx is equal to : · OPTIONS A) (sin^-1 (a^x))/(log_e a) + C | B) log_e (1 - a^(2x)) + C | C) (cos^-1 (a^x))/(log_e a) + C | D) (sin^-1 (a^x))/(a^x) + C
- 2026-6531-Q10 · 1m · int dx/(2^x + 2^-x) is equal to · OPTIONS A) tan^-1 (2^x) + C | B) tan^-1 (2^-x) + C | C) (tan^-1 (2^x))/(log 2) + C | D) (log 2) tan^-1 (2^x) + C
- 2026-6532-Q03 · 1m · int dx/sqrt(e^(-2x) - 1) is equal to · OPTIONS A) sin^-1 e^-x + C | B) log|e^-x + sqrt(e^(-2x) - 1)| + C | C) sin^-1 e^x + C | D) log|e^-x - sqrt(e^(-2x) - 1)| + C
- 2026-6533-Q14 · 1m · int cos x/sqrt(sin^2 x + 1) dx is equal to · OPTIONS A) tan^-1 (sin x) + C | B) sin^-1 (sin x) + C | C) log|sin x + sqrt(1 + sin^2 x)| + C | D) log|sin x - sqrt(sin^2 x + 1)| + C
- 2026-6541-Q09 · 1m · int dx/sqrt(25 - 16x^2) is equal to : · OPTIONS A) (1/5) sin^-1 4x + C | B) (1/25) sin^-1 16x + C | C) (1/4) sin^-1 (4x/5) + C | D) (1/16) sin^-1 (4x/5) + C
- 2026-65B-Q09 · 1m · int dx/(x^2 + 6x + 10) is equal to : · OPTIONS A) x tan^-1 (x + 3) + C | B) tan^-1 (x + 3) + C | C) (1/3) tan^-1 (x + 3) + C | D) tan^-1 x + C
- 2025-6571-Q14 · 1m · int (e^x)/(sqrt(4 - e^(2x))) dx is equal to : · OPTIONS A) (1/2) cos^-1 (e^x) + C | B) (1/2) sin^-1 (e^x) + C | C) (e^x)/2 + C | D) sin^-1 ((e^x)/2) + C
- 2025-6573-Q14 · 1m · int (e^(-x))/(16 + 9e^(-2x)) dx is equal to : · OPTIONS A) (16/9) tan^-1 (e^(-x)) + C | B) -(1/12) tan^-1 ((3e^(-x))/4) + C | C) tan^-1 ((e^(-x))/4) + C | D) -(1/3) tan^-1 ((e^(-x))/4) + C
- 2025-65B-Q11 · 1m · int (2x^3)/(4 + x^8) dx is equal to · OPTIONS A) (1/4) tan^-1 ((x^4)/2) + C | B) (1/2) tan^-1 ((x^4)/2) + C | C) (1/4) tan^-1 ((x^4)/4) + C | D) (1/4) tan^-1 x^4 + C

### MA-07-019 · MCQ · Evaluate a definite integral or find an unknown in it (MCQ)
asks: Asks you to choose, from four options, the value of a definite integral, or an unknown constant or limit that makes it take a given value. · skeleton: correct option from the key (1); no working is marked
>> 2023-6542-Q09 · 1m · int_0^4 (e^(2x) + x) dx is equal to : · OPTIONS A) (15 + e^8)/2 | B) (16 - e^8)/2 | C) (e^8 - 15)/2 | D) (-e^8 - 15)/2
>> 2025-6523-Q03 · 1m · If int_0^a x dx <= a/2 + 6, then · OPTIONS A) -4 <= a <= 3 | B) a >= 4, a <= -3 | C) -3 <= a <= 4 | D) -3 <= a <= 0
>> 2026-6552-Q11 · 1m · The value of int_0^1 1/(3x - 4) dx is : · OPTIONS A) (1/3) log 4 | B) -(1/3) log 4 | C) log (-4) | D) log 4
- 2026-6521-Q09 · 1m · If int_0^(2a) 1/(1 + 4x^2) dx = pi/6, then the value of a is · OPTIONS A) sqrt(3)/4 | B) sqrt(3)/2 | C) sqrt(3) | D) 2*sqrt(3)
- 2026-6541-Q10 · 1m · If int_0^1 dx/(e^x + e^-x) = tan^-1 e + k, then the value of k is : · OPTIONS A) e | B) pi/4 | C) 0 | D) -pi/4
- 2026-6551-Q11 · 1m · The value of int_(-5)^(-1) (1/x) dx is equal to : · OPTIONS A) -log 5 | B) x^6 | C) log (-5) | D) x^-6
- 2026-6553-Q11 · 1m · If int_0^1 (6x^2 - 4x + k) dx = 0, then the value of k is : · OPTIONS A) 1 | B) 0 | C) 2 | D) -1
- 2026C-6571-Q12 · 1m · If int_0^1 (9x^2 - 4x - 2k) dx = 0, then the value of 'k' is : · OPTIONS A) 1 | B) 0 | C) 1/2 | D) -1/2
- 2026C-6571-Q16 · 1m · If int_0^4 1/(x + sqrt(x)) dx = k log 3, then the value of k is : · OPTIONS A) 4 | B) -2 | C) -4 | D) 2
- 2025-6541-Q15 · 1m · The value of int_0^1 dx/(e^x + e^-x) is : · OPTIONS A) -pi/4 | B) pi/4 | C) tan^-1 e - pi/4 | D) tan^-1 e
- 2025-6551-Q12 · 1m · int_0^(pi/2) cos x . e^(sin x) dx is equal to : · OPTIONS A) 0 | B) 1 - e | C) e - 1 | D) e

### MA-07-020 · MCQ · Use a property of definite integrals to evaluate or rewrite one (MCQ)
asks: Asks you to choose, from four options, a definite integral's value, equal form or unknown, by a property, such as odd or even, or a modulus's sign between the limits. · skeleton: correct option from the key (1); no working is marked
>> 2023-6533-Q17 · 1m · The value of int_0^(pi/2) log tan x dx is : · OPTIONS A) pi/2 | B) 0 | C) -pi/2 | D) 1
>> 2023-6551-Q11 · 1m · int_(-1)^1 |x - 2|/(x - 2) dx, x != 2 is equal to · OPTIONS A) 1 | B) -1 | C) 2 | D) -2
- 2026-6511-Q09 · 1m · The value of int_(-1)^1 x^3/(x^2 + 2|x| + 1) dx is · OPTIONS A) 0 | B) log 2 | C) 2 log 2 | D) (1/2) log 2
- 2026-6531-Q11 · 1m · int_(-1)^1 (1 - |x|) dx is equal to · OPTIONS A) 2 int_0^1 (1 + x) dx | B) 2 int_(-1)^0 (1 + x) dx | C) 0 | D) 2 int_(-1)^0 (1 - x) dx
- 2025-6511-Q03 · 1m · int_(-1)^1 |x|/x dx, x != 0 is equal to · OPTIONS A) -1 | B) 0 | C) 1 | D) 2
- 2025-6521-Q03 · 1m · If f(2a - x) = f(x), then int_0^(2a) f(x) dx is · OPTIONS A) int_0^(2a) f(x/2) dx | B) int_0^a f(x) dx | C) 2 int_a^0 f(x) dx | D) 2 int_0^a f(x) dx
- 2025-6571-Q13 · 1m · For a function f(x), which of the following holds true ? · OPTIONS A) int_a^b f(x) dx = int_a^b f(a + b - x) dx | B) int_(-a)^a f(x) dx = 0, if f is an even function | C) int_(-a)^a f(x) dx = 2 int_0^a f(x) dx, if f ~
- 2025C-65BS-Q11 · 1m · The value of int_-2^2 sin^5 x cos x dx is : · OPTIONS A) 64/3 | B) 0 | C) 2 sin^6 2 | D) sin^6 (-2) - sin^6 2
- 2024-6511-Q06 · 1m · int_a^b f(x) dx is equal to : · OPTIONS A) int_a^b f(a - x) dx | B) int_a^b f(a + b - x) dx | C) int_a^b f(x - (a + b)) dx | D) int_a^b f((a - x) + (b - x)) dx
- 2024-6513-Q12 · 1m · If f(x) is an odd function, then int_(-pi/2)^(pi/2) f(x) cos^3 x dx equals : · OPTIONS A) 2 int_0^(pi/2) f(x) cos^3 x dx | B) 0 | C) 2 int_0^(pi/2) f(x) dx | D) 2 int_0^(pi/2) cos^3 x dx

### MA-07-023 · NUM · Integrate a rational function with linear and quadratic factors by partial fractions
asks: Asks you to split a rational function with a linear and an irreducible quadratic factor into partial fractions and integrate to logarithms and an inverse tangent. · skeleton: an improper fraction divided first, where there is one (1); partial fractions A over the linear factor plus Bx + C over the quadratic (1/2 to 2); constants found (1 to 1 1/2); parts integrated as logarithms and an inverse tangent, with the constant of integration (1/2 to 2 1/2)
>> 2023-6551-Q28B · 3m · (b) Find : int x^4/((x - 1)(x^2 + 1)) dx · LINES I = int x^4/((x - 1)(x^2 + 1)) dx = int [x + 1 + 1/((x~ [1] / = x^2/2 + x + int [1/(2(x - 1)) - (1/2)(x + 1)/(x^2 + ~ [0.5] / = x^2/2 + x + int [1/(2(x - 1)) - (1/2)(x + 1)/(x^2 + ~ [1] / = x^2/2 + x + (1/2) log |x - 1| - (1/4) log |x^2 + 1| ~ [0.5]
>> 2025-6521-Q33 · 5m · Find : int (x^2 + x + 1)/((x + 2)(x^2 + 1)) dx. · LINES (x^2 + x + 1)/((x + 2)(x^2 + 1)) = A/(x + 2) + (Bx + c~ [2] / Getting A = 3/5, B = 2/5, C = 1/5 [1.5] / Given integral = (3/5) int 1/(x + 2) dx + (1/5) int 2x~ [1.5]
- 2026-6541-Q32A · 5m · (a) Find : int x/((x - 1)(x^2 + 4)) dx
- 2026-65B-Q27B · 3m · (b) Find : int 2/((1 - x)(1 + x^2)) dx
- 2025-6522-Q33 · 5m · Find : int 5x/((x + 1)(x^2 + 9)) dx.
- 2025-6572-Q32A · 5m · (a) Find : int x/((x - 1)(x^2 + 4)) dx
- 2025-65B-Q27A · 3m · (a) Find : int (x^2 - x + 1)/((x - 1)(x^2 + 1)) dx
- 2025C-65S2-Q26B · 3m · (b) Find : int dx/((x + 2)(x^2 + 1))
- 2023-6543-Q26 · 3m · Find : int 2/((1 - x)(1 + x^2)) dx
- 2023-65B-Q28 · 3m · Find : int x/((x^2 + 1) (x - 1)) dx

### MA-07-025 · NUM · Substitute, then integrate the resulting rational function by partial fractions
asks: Asks you to substitute for a trigonometric or exponential function, or a power or root of x, so the integrand becomes rational, then integrate by partial fractions. · skeleton: integrand rearranged, with an identity where needed, and the substitution with its differential (1/2 to 2); partial fractions with the constants (1/2 to 2); parts integrated (1/2 to 2, or inside the line above); result in the original variable with the constant of integration, or the value between the limits (1/2)
>> 2026-6531-Q28A · 3m · (a) Find : int cos x/((2 + sin x)(4 + sin x)) dx · LINES Put sin x = t => cos x dx = dt [1] / int cos x/((2 + sin x)(4 + sin x)) dx = int 1/((2 + t)~ [1.5] / = (1/2) log |(2 + sin x)/(4 + sin x)| + c [0.5]
>> T2-2022-6511-Q09B · 3m · (b) Evaluate : int_0^(pi/2) (cos x)/((1 + sin x)(4 + sin x)) dx. · LINES (b) Let sin x = t, then cos x dx = dt [0.5] / therefore int_0^(pi/2) (cos x)/((1 + sin x)(4 + sin x)~ [0.5] / = (1/3)[int_0^1 1/(1 + t) dt - int_0^1 1/(4 + t) dt] [1] / = (1/3)[log (1 + t) |_0^1 - log (4 + t) |_0^1] [0.5] / = (1/3)[log 2 - log 5 + log 4] or = (1/3) log (8/5) [0.5]
- 2025-6541-Q34A · 5m · (a) Find : int cos x/((4 + sin^2 x)(5 - 4cos^2 x)) dx
- 2025-6543-Q34B · 5m · (b) Find : int dx/(sin x + sin 2x)
- 2025-6551-Q27A · 3m · (a) Find : int 2x/((x^2 + 3)(x^2 - 5)) dx
- 2024-6513-Q34A · 5m · (a) Find : int ((3 cos x - 2) sin x)/(5 - sin^2 x - 4 cos x) dx
- 2024-6533-Q30 · 3m · Find : int sqrt(x)/((x + 1)(x - 1)) dx
- 2024-6543-Q25 · 2m · Find : int 2x/((x^2 + 1)(x^2 - 4)) dx.
- 2024-65B-Q27 · 3m · Find : int 2x/((x^2 + 1)(x^2 + 3)) dx
- 2023-6511-Q27 · 3m · Find : int 1/(sqrt(x) (sqrt(x) + 1) (sqrt(x) + 2)) dx

### MA-07-026 · NUM · Split using half-angle identities and integrate by parts so terms cancel
asks: Asks you to rewrite the integrand with half-angle identities, split it, and integrate one part by parts so that the remaining integral cancels the other part. · skeleton: integrand split into two integrals and rewritten with half-angle identities (1 1/2); one part integrated by parts, so that its remaining integral cancels the other part (1); result with the constant of integration (1/2)
>> 2026-6551-Q27A · 3m · (a) Find : int (x - sin x)/(1 - cos x) dx · LINES (a) Let I = int (x - sin x)/(1 - cos x) dx = int x/(1 ~ [0.5] / = int x/(2 sin^2 (x/2)) dx - int (2 sin (x/2) cos (x/2~ [1] / = -(x/2).2 cot (x/2) - (1/2) int -2 cot (x/2) dx - int~ [1] / = -x cot (x/2) + C [0.5]
- 2025-6511-Q28A · 3m · (a) Find : int (x + sin x)/(1 + cos x) dx

### MA-07-027 · NUM · Simplify an inverse trigonometric integrand by substitution, then integrate by parts
asks: Asks you to simplify an integrand that holds an inverse trigonometric function, by a substitution or an identity, then integrate the result by parts. · skeleton: substitution with its differential, or an identity, that simplifies the inverse trigonometric function (1/2 to 2); integral rewritten in the new variable where there is one (1/2 to 2, or inside the first line); integration by parts, with the remaining integral found (1 to 3); result in the original variable with the constant of integration, or the~
>> T2-2022C-6561-Q12A · 4m · (a) Find : int cos x . tan^-1 (sin x) dx · LINES I = int cos x . tan^-1 (sin x) dx; Put sin x = t => co~ [1] / therefore I = int tan^-1 t . 1 dt = tan^-1 t . t - (1/~ [1.5] / = t . tan^-1 t - (1/2) log |1 + t^2| + C [1] / = sin x . tan^-1 (sin x) - (1/2) log |1 + sin^2 x| + C [0.5]
- 2026-6531-Q26B · 3m · (b) Find : int tan^-1 ((1 - x)/(1 + x)) dx
- 2026-6541-Q32B · 5m · (b) Evaluate : int_0^1 (x tan^-1 x)/(1 + x^2)^(3/2) dx
- 2025-6513-Q33 · 5m · Find : int sin^-1 sqrt(x/(a + x)) dx.
- 2024-6511-Q33B · 5m · (b) Evaluate : int_0^(pi/2) sin 2x tan^-1 (sin x) dx
- 2024-6521-Q31 · 3m · Find : int x^2 . sin^-1 (x^(3/2)) dx
- 2023-6522-Q30B · 3m · (b) Find int (sin^-1 x)/(1 - x^2)^(3/2) dx.
- 2023-6551-Q33 · 5m · Evaluate : int_0^(pi/2) sin 2x tan^-1 (sin x) dx

### MA-07-028 · NUM · Evaluate a definite integral of a modulus function by splitting the interval
asks: Asks you to split the interval at the points where each expression inside a modulus changes sign, remove the moduli and evaluate each part. · skeleton: interval split at the zeros of the expressions inside the moduli, with the signs removed (1 to 2); each part integrated between its limits (1/2 to 1 1/2; 3 where the part itself needs by parts); value (1/2 to 1)
>> 2023-6512-Q30 · 3m · Evaluate : int_0^(pi/2) |sin x - cos x| dx · LINES Let I = int_0^(pi/2) |sin x - cos x| dx = int_0^(pi/4)~ [1] / = (cos x + sin x) |_0^(pi/4) + (-cos x - sin x) |_(pi/~ [1] / = (sqrt(2) - 1) - 1 + sqrt(2) [0.5] / = 2 sqrt(2) - 2 [0.5]
>> 2023-6543-Q27B · 3m · (b) Evaluate : int_1^3 {|(x - 1)| + |(x - 2)|} dx · LINES Or: (b) int_1^3 (|x - 1| + |x - 2|) dx = int_1^3 (x - ~ [1.5] / = |(x - 1)^2/2|_1^3 - |(x - 2)^2/2|_1^2 + |(x - 2)^2/2~ [0.5] / = (2) - (0 - 1/2) + 1/2 = 3 [1]
>> 2024-6511-Q28B · 3m · (b) Evaluate : int_1^3 (|x - 1| + |x - 2| + |x - 3|) dx · LINES int_1^3 (|x - 1| + |x - 2| + |x - 3|) dx = int_1^3 (x ~ [1.5] / = int_1^3 2 dx + int_1^2 (2 - x) dx + int_2^3 (x - 2) ~ [1.5]
>> 2024C-65S1-Q24B · 2m · (b) Evaluate : int_(-4)^0 |x + 2| dx · LINES (b) int_(-4)^0 |x + 2| dx = int_(-4)^(-2) -(x + 2) dx ~ [1] / = -[(x + 2)^2/2]_(-4)^(-2) + [(x + 2)^2/2]_(-2)^0 = 2 ~ [1]
>> 2025-6513-Q27B · 3m · (b) Evaluate : int_0^5 (|x - 1| + |x - 2| + |x - 5|) dx · LINES I = int_0^5 (|x - 1| + |x - 2| + |x - 5|) dx; therefor~ [1.5] / = -[(x - 1)^2/2]_0^1 + [(x - 1)^2/2]_1^5 - [(x - 2)^2/~ [1] / = 17/2 + 13/2 + 25/2 = 55/2 [0.5]
- 2026-6521-Q27B · 3m · Evaluate : int_(-pi/6)^(pi/2) (sin |x| + cos |x|) dx
- 2026C-65B7-Q29 · 3m · Evaluate : int_1^3 (|x - 1| + |x - 2| + |x - 3|) dx
- 2025-6543-Q34A · 5m · (a) Evaluate : int_0^(3/2) |x cos pi x| dx
- 2025-6551-Q27B · 3m · (b) Evaluate : int_1^4 (|x - 2| + |x - 4|) dx
- 2025-65B-Q27B · 3m · (b) Evaluate : int_1^4 (|x| + |3 - x|) dx
- 2025C-65BS-Q27B · 3m · (b) Evaluate : int_-2^1 |x^3 - x| dx
- 2025C-65S2-Q26A · 3m · (a) Evaluate : I = int_2^4 (|x - 2| + |x - 3| + |x - 4|) dx
- 2024-65B-Q28A · 3m · (a) Evaluate : int_-6^6 |x + 2| dx

### MA-07-029 · NUM · Evaluate a definite integral using the sum of limits minus variable property
asks: Asks you to replace x by the sum of the limits minus x, add the two forms of the integral or cancel equal parts, and evaluate what is left. · skeleton: interval halved, or an odd part dropped, by the even, odd or 0 to 2a properties where the limits allow it (1/2 to 1); integrand rewritten where needed (1/2 to 1 1/2); property that the integral of f(x) from a to b equals that of f(a + b - x) applied (1/2 to 2); the two forms added, or equal parts cancelled (1/2 to 1 1/2, or inside a neighbouring l~
>> 2026-65B-Q29 · 3m · Evaluate : int_0^pi x dx/(1 + sin x) · LINES Let, I = int_0^pi x dx/(1 + sin x) = int_0^pi (pi - x)~ [0.5] / 2I = pi int_0^pi 1/(1 + sin x) dx = pi int_0^pi (1 - s~ [1] / 2I = pi int_0^pi (sec^2 x - sec x tan x) dx = pi (tan ~ [1] / therefore I = pi [0.5]
- 2026-6521-Q27A · 3m · Evaluate : int_(pi/12)^(5*pi/12) dx/(1 + sqrt(cot x))
- 2026-6531-Q27 · 3m · Evaluate : int_0^pi (sin^2026 x)/(sin^2026 x + cos^2026 x) dx
- 2026-6532-Q31 · 3m · Evaluate : int_(-pi/2)^(pi/2) (cos^2 x)/(2^x + 1) dx
- 2026-6533-Q28 · 3m · Evaluate : int_0^(pi/2) (sin^2 x)/(1 + sin 2x) dx
- 2026C-6572-Q32 · 5m · Evaluate : int_0^(pi/2) (sin^2 x)/(1 + sin x cos x) dx
- 2026C-6573-Q32 · 5m · Evaluate : I = int_(-pi)^pi (2x (1 + sin x))/(1 + cos^2 x) dx
- 2025-6512-Q30B · 3m · (b) Evaluate : int_0^(pi/2) (5 sin x + 3 cos x)/(sin x + cos x) dx
- 2025-6522-Q22 · 2m · Evaluate : int_0^pi (sin 2px)/(sin x) dx, p in N.

