# S6-REVIEW-1 · chapters 01 to 05 · granularity review decisions · 2026-12-14

Test: MAT-10 §3.1 to §3.4 (same chapter, same q_type group, same chain, same marked lines, nothing extra carrying a mark). Text only; no image opened. Source of every quoted line: `mat_s6.py lines <id>` and j/REGISTRY.csv skeletons.
Result: no merge, no split, no re-code. No part file written; no ERRATA.

## Chapter 01
- KEEP MA-01-006 (used once): the graph carries its own mark, §3.3: SQP2627-041-Q32B "1 for correct graph: graph of y = x^2 + 5"; no other written code in ch01 marks a graph.
- KEEP MA-01-010 (used once, MCQ): count of reflexive relations needs its own count rule; the only other counting codes are written (MA-01-005, MA-01-012). 2025C-65BS-Q01 "the number of reflexive relations defined on A".
- KEEP MA-01-012 (used once) and KEEP pair MA-01-005 / MA-01-012: a different counting rule. MA-01-005 "The number of relations = 2^(4 x 3) = 2^12" (2025-6521-Q36-i) against MA-01-012 "There cannot exist any one-one function from S to J as n(S) > n(J)" (2025-6521-Q36A-iii).
- KEEP MA-01-020 (used once, A-R): domain of a sum is a different concept from the other A-R codes (MA-01-011, MA-01-019). 2025-6561-Q20 "Reason (R): Dom(f + g) = Dom(f) n Dom(g)".
- Queued 2025-6511-Q37B-iii (CON row on NUM code MA-01-008): KEEP. Both are written answers (§3.4); the line is the code's skeleton exactly: "Required pairs to be added to make the relation R_2 as an equivalence relation are: (1, 1), (2, 2), (3, 3), (2, 1), (3, 1) and (2, 3)" (2 marks, the whole part).
- Queued 2025C-65S1-Q37-i (on MA-01-014): KEEP. Written answer; the line is the code's "range as the set of second elements or images": "R_f = {1, 4, 9, 16, ...} i.e. set of perfect squares of natural numbers".

## Chapter 02
- KEEP MA-02-010 (used once): needs the identity sec^2 = 1 + tan^2, not a principal value. 2025C-65BS-Q21 "= 1 + tan^2(tan^-1 3) + 1 + cot^2(cot^-1 2)".
- KEEP MA-02-011 (used once, MCQ): needs a half-angle identity, beyond MA-02-006's principal values. 2025-65B-Q02 "4 cos [(1/2) cos^-1 (1/8)]".
- KEEP MA-02-012 (used once): solving the equation and checking the branch carries its own mark beyond MA-02-009. 2025-6513-Q24 "tan^-1 x = sqrt(3) not in (-pi/2, pi/2); therefore x = tan(sqrt(3)) which has no solution" (1).
- KEEP MA-02-014 (used once, DEF): a non-principal branch is a different demand from MA-02-003's domain or range. 2026-6521-Q34-d2 "Range of cos^-1 x other than its principal branch is [-pi, 0] or [pi, 2pi]".
- KEEP MA-02-015 (used once, A-R): the only A-R code of the chapter. 2025-6571-Q20 "Reason (R): sec^-1 x is defined for x in R - (-1, 1)".
- Queued 2025C-65S1-Q21B (PRF row on NUM code MA-02-009): KEEP. Same lines as the skeleton (substitution 1/2, rewrite 1, reduce 1/2): "Put x = tan^2 theta" (1/2); "(1/2) cos^-1 (cos 2theta)" (1); "= (1/2)(2theta) = theta" (1/2). No PRF code exists in ch02; the proof adds no marked idea.
- Queued 2026-6553-Q21 (on MA-02-002): KEEP. Same chain as its sibling 2026-6551-Q21 on MA-02-002 (inner value outside the branch found first): "tan cos^-1 (-1) or tan cos^-1 tan(pi - pi/4)" (1); "= tan pi" (1/2); "= 0" (1/2).

## Chapter 03
- KEEP MA-03-003 (used once): the only written decomposition code. 2026C-6571-Q30A "A = (1/2)(A + A') + (1/2)(A - A')" (1 1/2).
- KEEP MA-03-009 (used once): the invertibility test carries its own marks beyond MA-03-019's products. SQP2627-041-Q26 "|A| = 4 != 0, so A is a non-singular matrix, hence its inverse exists" (1/2); "|B| = 0, so B is a singular matrix" (1/2).
- KEEP MA-03-012 (used once, A-R): the only A-R on types (MA-03-033 tests commutativity). 2025-6521-Q19 "If a diagonal matrix has all non-zero elements equal, it is known as a scalar matrix".
- KEEP MA-03-020 (used once): the product set to zero and solved is a different unknown from MA-03-019's product. 2025-6563-Q26 "x^2 + 16x + 28 = 0" (1); "x = -14, x = -2" (1).
- KEEP MA-03-021 (used once, MCQ): one element of a product; MA-03-008 solves for an unknown entry instead. 2026C-6571-Q09 "C = [C_ij] = AB, then C_12 is".
- KEEP MA-03-023 (used once, MCQ): matrix addition, not MA-03-017's equating of entries. 2026-6551-Q04 "If A + B + C = O, then matrix C is".
- KEEP MA-03-025 (used once, MCQ): the power is symbolic and must be equated to I, a different unknown from MA-03-026. 2026-6551-Q01 "A = [[-p, q], [r, p]] is such that A^2 = I, then".
- KEEP MA-03-029 (used once) and KEEP pair MA-03-010 / MA-03-029: a different defining condition (a_ij = -a_ji, diagonal zero). 2025C-65BS-Q04 "For a skew-symmetric matrix A = [[0, 7, -4], [r, p, 5], [q, -5, 0]]" against SQP2627-041-Q04 "is a symmetric matrix".
- KEEP MA-03-032 (used once): the only written transpose code. 2026C-65B7-Q21B "A' - B' = [[2, 4], [3, 6], [1, 5]] - [[1, -1], [1, 3], [2, 2]]".
- KEEP MA-03-033 (used once, A-R): commutativity; the only other A-R is on types. 2026-6541-Q19 "it is not necessary that AB = BA".
- KEEP MA-03-036 and MA-03-037 (used once each), and pairs MA-03-035 / MA-03-036, MA-03-035 / MA-03-037, MA-03-036 / MA-03-037: three different inverse rules. 2026-6531-Q02 "If A^2 = 4A + 3I and A^-1 = xA + yI" (from a polynomial relation); 2026-6521-Q05 "(3A)^-1 =" (scalar multiple); 2025-6511-Q01 "A = [[-1, 0, 0], [0, 1, 0], [0, 0, 1]], then A^-1 is" (diagonal).

## Chapter 04
- KEEP MA-04-001 (used once): the trigonometric reduction and the interval carry their own marks beyond MA-04-017. Skeleton "equation reduced to one trigonometric function (1); factorised (1); values of the unknown in the stated interval (1)".
- KEEP MA-04-005 (used once): use of a given inverse only; MA-04-030 also marks the determinant, the adjoint and the inverse, so §3.2 item 3 fails (derivation against use, §3.3). SQP2627-041-Q38-ii "X = A^-1 B = (1/25) [[-5, 5, 0], ...]" (1); "the price of Apples, Oranges and Pomegranate are respectively Rs 150 per kg, ..." (1).
- KEEP MA-04-006 (used once): the unknown k is excluded from |A| != 0, a different unknown from MA-04-022. 2025-6542-Q21 "=> -25 + 7k != 0 => k != 25/7" (1).
- KEEP MA-04-007 (used once, PRF): verifying the reversal law needs two inverses and a product, beyond MA-04-004. Skeleton "product of the inverses in reverse order worked out and shown equal (1)".
- KEEP pair MA-04-009 / MA-04-029: MA-04-009 marks an extra line, the determinant and adjoint (§3.2 item 4). SQP2627-041-Q38-i "Here |A| = 25 != 0, so the system is consistent and has unique solution; adjoint of the matrix A = adj A = ..." (1); MA-04-029 marks only "A X = B" (2026-6541-Q37-i, 1).
- KEEP pair MA-04-010 / MA-04-015 and pair MA-04-010 / MA-04-024: three different determinant rules (|adj A| = |A|^(n-1); |kA| = k^n |A| and |AB| = |A||B|; |A^-1| = 1/|A|). 2025-6571-Q06 "|A| = 5, then |adj A| is"; 2026C-6571-Q08 "|A| = 4 and |B| = 7, then |2AB| is"; 2025-6512-Q06 "det(9 A^-1)".
- KEEP MA-04-012 (used once, MCQ): the only MCQ on an odd-order skew symmetric determinant (MA-04-011 is A-R). 2025-6522-Q04 "skew-symmetric matrix of order 3. If det(P) = alpha, then (2025)^alpha".
- KEEP MA-04-016 (used once): the only written code of the scalar-multiple rule (MA-04-015 is MCQ). 2025-6541-Q21 "|-6AB| = (-6)^3 |A||B|" (1).
- KEEP MA-04-017 (used once): a relation deduced, not a value, a different unknown from MA-04-001. Skeleton "determinant set equal to zero to give a relation (1); relation divided through to the required result (1)".
- KEEP MA-04-019 (used once, MCQ): collinearity (area zero) against MA-04-018's given area with two signs. 2026-6541-Q04 "If points (2, 3), (0, 4) and (p, 2) are collinear".
- KEEP MA-04-020 (used once): the only written code on a line by determinants. 2026-65B-Q21B "det[[x, y, 1], [-1, -1, 1], [1, 3, 1]] = 0" (1).
- KEEP MA-04-021 (used once, MCQ): the only cofactor code in use. 2025C-65S1-Q05 "The cofactor of the element a_32".
- KEEP MA-04-026 (used once, MCQ): a matrix from its inverse, (A^-1)^-1 = A; no other MCQ asks it. 2025-65B-Q07 "If A^-1 = [[7, 2], [8, 2]], then matrix A is".
- KEEP MA-04-027 (used once): equating entries after two products; no other ch04 written code. Skeleton "the known product worked out (1); the product with the unknown matrix worked out (1); entries equated (1/2); equations solved (1 1/2)".
- KEEP MA-04-028 (used once, PRF): proof of (kA)^-1 = (1/k)A^-1 and its use; MA-04-004 has no proof line. Skeleton "product of the scalar multiple and the scaled inverse shown to be the identity, so the result (1)".
- KEEP MA-04-033 (used once, MCQ): the only MCQ on consistency. 2025-6513-Q11 "Then the system of equations is".
- Queued 2026-6541-Q37-ii (CON) and 2025-6561-Q36-ii (NUM), both on MA-04-022: KEEP. Both are written answers (§3.4) with the same single line: "|A| = -8 != 0, so A^-1 exists" (1) and "|A| = 50 != 0, hence A^-1 exists" (1).

## Chapter 05
- KEEP pair MA-05-001 / MA-05-004: continuity against differentiability, a different law. MA-05-001 "left-hand and right-hand limits found"; MA-05-004 "left-hand derivative from its limit (1/2 to 1); right-hand derivative".
- KEEP MA-05-002 (used once): two meeting-point equations solved for two constants; MA-05-001 and MA-05-018 mark other lines. 2026C-6571-Q22A "For getting 3a + b = 2" (1/2); "For getting 5a + b = 5" (1/2).
- KEEP MA-05-008 (used once): the derivative of a^x with the product rule; MA-05-005 is the chain rule. 2025-6571-Q23A "= (5^x/x^5) log 5 - 5^(x+1)/x^6" (1).
- KEEP MA-05-012 (used once, MCQ): differentiability also needs the derivatives matched, beyond MA-05-020's continuity. SQP2627-041-Q08 "is differentiable at x = 1".
- KEEP MA-05-013 (used once, MCQ): no other code asks an inequality between f and f'. SQP2627-041-Q10 "derivative of the function y = x^4 is greater than the value of the function".
- KEEP MA-05-015 (used once, PRF): dy/dx set to zero and solved for y is a different unknown from MA-05-007. SQP2627-041-Q22 "dy/dx = sqrt(1 - y^2)/(1 - sqrt(1 - y^2)); so, dy/dx = 0 => y = +/-1" (1).
- KEEP pair MA-05-017 / MA-05-022 and MA-05-022 (used once, A-R): differentiability against continuity. 2025C-65S1-Q20 "[x] ... is not differentiable at x = 2".
- KEEP MA-05-024 (used once, MCQ): set relation of continuous and differentiable functions; no other code. 2025-6521-Q14 "A denotes the set of continuous functions and B denotes set of differentiable functions".
- KEEP MA-05-025 (used once, MCQ): no other code compares f' at opposite points. 2025-6571-Q09 "If f(x) = -2x^8, then the correct statement is".
- KEEP MA-05-032 (used once, PRF): squaring, factorising and discarding a factor are marked steps that MA-05-007 lacks. 2025-6521-Q29B "(x - y)(x + y + xy) = 0" (1); "x != y => x + y + xy = 0 => y = -x/(1 + x)" (1/2).
- KEEP MA-05-033 (used once, PRF): the trigonometric substitution and sum-to-product steps are new. 2025-6511-Q32A "Let x = sin A, y = sin B" (1); "2cos((A + B)/2) cos((A - B)/2) = ..." (1).
- KEEP MA-05-034 (used once, MCQ): a logarithm with a variable base needs the change of base, beyond MA-05-027. 2025-6543-Q04 "y = log_(2x) (sqrt(2x))".
- KEEP MA-05-036 (used once, MCQ) and pair MA-05-014 / MA-05-036: MA-05-036 is the ratio of two chain-rule derivatives with no substitution (the MCQ of MA-05-035's skill, same family FAM-05-08); MA-05-014 simplifies by a substitution. 2026C-6573-Q14 "Differential of log sin x with respect to sqrt(cos x)" against SQP2627-041-Q07 "The derivative of cos^-1(2x^2 - 1) with respect to cos^-1(x)".
- KEEP pair MA-05-014 / MA-05-029: with respect to another function against a direct derivative. 2026-6531-Q08 "If sin^-1 x = y, then dy/dx is".
- KEEP pair MA-05-028 / MA-05-035: MA-05-028 marks the substitution and identity simplification. 2025-6512-Q32A "Put x = cos theta" (1/2); "tan^-1 (tan theta) = theta" (1 1/2); MA-05-035 marks only each derivative and the ratio: 2025-6561-Q22A "Derivative of sqrt(v) w.r.t. v = 1/(2 sqrt(v))" (1).
- KEEP pair MA-05-031 / MA-05-038: a first implicit derivative against a second-derivative expression. 2026-6521-Q07 "If e^-x + e^-y = 2, then dy/dx is" against 2025-6541-Q04 "(1 - x^2) d^2y/dx^2 is equal to".
- KEEP pair MA-05-038 / MA-05-039: the parametric second derivative needs d/dt(dy/dx) times dt/dx. 2025C-65S1-Q07 "If x = t^3 and y = t^2, then d^2y/dx^2 at t = 1".
- KEEP MA-05-041 (used once, PRF): differentiating an implicit first derivative again with the chain rule is beyond MA-05-011's explicit case. 2026C-6571-Q22B "d^2y/dx^2 = (-24y)/(6y^2 + 1)^2 x dy/dx" (1/2).

Counts (grep of S6-REVIEW-1__LIST.md): 49 used-once codes and 15 look-alike pairs, plus the 6 queued rows of the brief; every code and row kept.
