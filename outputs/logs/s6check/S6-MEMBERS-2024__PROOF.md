# S6-MEMBERS-2024 · PROOF · repeat-group member check

- members checked: 29
- mismatches: 3
- fixed through ERRATA: 3

| member | group | code before | verdict | code right | reason |
|---|---|---|---|---|---|
| 2024-6523-Q33B | G0001 | MA-01-001 | KEEP |  | reflexive, symmetric, transitive from a/c = b/d, then conclusion: same skeleton and marks (1.5, 1.5, 2) |
| 2024-6511-Q32A | G0002 | MA-04-030 | KEEP |  | system's coefficient matrix is A itself: |A|, adjoint, inverse, X = A^-1 B; no transpose step, so MA-04-030 not MA-04-031 |
| 2024-6551-Q26B | G0003 | MA-05-033 | KEEP |  | x = sin A, y = sin B, sum to product, cot((A-B)/2) = a, differentiate inverse sine relation: same chain |
| 2025C-65S1-Q27B | G0004 | MA-07-029 | KEEP |  | x -> pi - x, two forms added, simpler integral by cos x = t, value: same chain |
| 2024-6511-Q28B | G0005 | MA-07-028 | KEEP |  | interval split at zeros of the moduli, signs removed, each part integrated, value |
| 2024-6511-Q29 | G0006 | MA-09-011 | WRONG | MA-09-010 | homogeneous equation: dy/dx = y/x + cos^2(y/2x), y = vx, separate, integrate, constant from y(1) = pi/2; no linear form or I.F., so homogeneous particular solution |
| 2024C-65S2-Q29 | G0006 | MA-09-011 | WRONG | MA-09-006 | variables separated directly (cos y dy = e^x(log x + 1/x) dx), integrated, constant from y(1) = pi/2; no linear form or I.F., so separable particular solution |
| 2025C-65S1-Q29B | G0007 | MA-09-010 | KEEP |  | homogeneous: y = vx, separate sin v dv = -dx/x, integrate, constant from y(1) = 0 |
| 2026-6513-Q30A | G0008 | MA-09-004 | KEEP |  | homogeneous general solution: function of y/x, y = vx, separate, integrate, back to y/x |
| 2026-6521-Q29B | G0008 | MA-09-005 | KEEP |  | linear in x (dx/dy + Px = Q), I.F. = log y, solution x times I.F., general solution |
| 2026-6531-Q29A | G0008 | MA-09-004 | KEEP |  | homogeneous general solution: y = vx, separate, integrate, back to y/x |
| 2026-6532-Q27A | G0008 | MA-09-004 | KEEP |  | homogeneous general solution: y = vx, separate, integrate by splitting, back to y/x |
| 2025C-65S1-Q29A | G0008 | MA-09-005 | KEEP |  | linear dy/dx - y/x = 2x, I.F. = 1/x, solution y times I.F., general solution |
| 2025C-65S2-Q28A | G0008 | MA-09-004 | KEEP |  | homogeneous general solution: y = vx, separate, inverse tangent, back to y/x |
| 2024-6512-Q27 | G0008 | MA-09-004 | KEEP |  | homogeneous general solution: y = vx, separate, integrate, back to y/x |
| 2024-6521-Q28B | G0008 | MA-09-004 | WRONG | MA-09-005 | printed lines are linear in x: dx/dy - x/y = 2y, I.F. = 1/y, x times I.F. = int 2 dy; no y = vx substitution, so linear general solution |
| 2025-6541-Q16 | G0009 | MA-09-009 | KEEP |  | MCQ order and degree (degree not defined case) read from highest derivative and its power |
| 2025-6563-Q12 | G0009 | MA-09-009 | KEEP |  | MCQ order and degree read from highest derivative and its power |
| 2026-6533-Q30A | G0010 | MA-09-004 | KEEP |  | homogeneous general solution: y = vx, separate, integrate, back to y/x |
| 2025C-65S2-Q28B | G0011 | MA-09-011 | KEEP |  | linear particular: I.F. = sin^-3 x, integrate, constant from y(pi/2) = 2, particular solution |
| 2026-6551-Q13 | G0012 | MA-09-009 | KEEP |  | MCQ order and degree |
| 2026-6552-Q13 | G0012 | MA-09-009 | KEEP |  | MCQ order and degree |
| 2025-6573-Q34 | G0013 | MA-09-011 | KEEP |  | linear particular in x (dx/dy + x cot y = cos y), I.F., integrate, constant from y(0) = 0; 5 marks are the same lines split finer, and the dx/dy form is the same skill (as MA-09-005 holds it) |
| 2026-6513-Q30B | G0014 | MA-09-006 | KEEP |  | separable particular: separate, integrate by e^x = t, constant from y(1) = 0 |
| 2026-6531-Q29B | G0014 | MA-09-006 | KEEP |  | separable particular: separate, integrate by 2 - e^y = t, constant from y(0) = 0 |
| 2026C-65B7-Q30B | G0014 | MA-09-006 | KEEP |  | separable particular: separate, integrate to logs, constant from y(1) = 0 |
| 2025-65B-Q28A | G0014 | MA-09-006 | KEEP |  | separable particular: factorise (1 + x^2)(1 + y^2), separate, integrate, constant from y(0) = 1 |
| 2024-6521-Q15 | G0015 | MA-10-011 | KEEP |  | MCQ vector perpendicular to two given vectors (unit one chosen from the options) |
| 2024-6521-Q08 | G0016 | MA-10-042 | KEEP |  | MCQ dot product bounded by product of magnitudes |

## Checks
- PASS | every member checked (29 of 29)
- PASS | every WRONG member now carries its right code in CLASSIFY (0 not: )
- PASS | every member's code is VERIFIED (0 not)

Result: PASS
