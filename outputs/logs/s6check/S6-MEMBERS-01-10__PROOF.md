# S6-MEMBERS-01-10 · PROOF · repeat-group member check

- members checked: 19
- mismatches: 0
- fixed through ERRATA: 0

| member | group | code before | verdict | code right | reason |
|---|---|---|---|---|---|
| 2025C-65S1-Q27B | G0001 | MA-07-029 | KEEP | MA-07-029 | The scheme applies the a + b - x property and adds the two forms ("Adding (i) and (ii): 2I = int_0^pi (pi sin x)/(1 + cos^2 x) dx" [0.5]), then evaluates the simpler integral by the substitution cos x = t, which is MA-07-029's skeleton. |
| 2025C-65S1-Q29B | G0002 | MA-09-010 | KEEP | MA-09-010 | Homogeneous equation solved by "Put y/x = v i.e. y = vx => dy/dx = v + x dv/dx" [0.5], separated and integrated, then "y = 0, x = 1 gives C' = 1" [0.5] for the particular solution, which is MA-09-010's skeleton. |
| 2026-6513-Q30A | G0003 | MA-09-004 | KEEP | MA-09-004 | General solution of a homogeneous equation: "Put y = vx => dy/dx = v + x dv/dx" [0.5], separated in v and x and integrated to "x^2 + y^2 = Cx" [0.5] with no given condition, which is MA-09-004's skeleton. |
| 2026-6521-Q29B | G0003 | MA-09-005 | KEEP | MA-09-005 | General solution of a linear equation in x: "dx/dy + (1/(y log y)) * x = 2/(y^2 log y)" [1], "I.F. = ... = log y" [1], then x times I.F. integrated with the constant, which is MA-09-005's skeleton (the dx/dy + Px = Q form is named in it). |
| 2026-6531-Q29A | G0003 | MA-09-004 | KEEP | MA-09-004 | General solution of a homogeneous equation: "Put y = vx and dy/dx = v + x dv/dx" [0.5], then "int (1/v^2) dv = int (1/(2x)) dx" [1] integrated to "-x/y = (1/2) log x + c" [1], which is MA-09-004's skeleton. |
| 2026-6532-Q27A | G0003 | MA-09-004 | KEEP | MA-09-004 | General solution of a homogeneous equation: "Put y = vx and dy/dx = v + x dv/dx" [0.5], separated to "int (v^2 + 1)/v^3 dv = -int dx/x" [1] and integrated with v replaced by y/x [1], which is MA-09-004's skeleton. |
| 2025C-65S1-Q29A | G0003 | MA-09-005 | KEEP | MA-09-005 | General solution of a linear equation: "dy/dx - (1/x) . y = 2x" [1], "I.F. = e^(-int (1/x) dx) = 1/x" [1], then y times I.F. integrated to "y = 2x^2 + Cx" [0.5], which is MA-09-005's skeleton. |
| 2025C-65S2-Q28A | G0003 | MA-09-004 | KEEP | MA-09-004 | General solution of a homogeneous equation: "Put y/x = v i.e. y = vx => dy/dx = v + x dv/dx" [1], reduced to separable form and integrated to "tan^-1 (y/x) = log|x| + C" [1], which is MA-09-004's skeleton. |
| 2025-6541-Q16 | G0004 | MA-09-009 | KEEP | MA-09-009 | An MCQ on the order and degree of a differential equation, scored only by the key "(C)" [1], which is MA-09-009. |
| 2025-6563-Q12 | G0004 | MA-09-009 | KEEP | MA-09-009 | An MCQ on the order and degree of a differential equation, scored only by the key "(A)" [1], which is MA-09-009. |
| 2026-6533-Q30A | G0005 | MA-09-004 | KEEP | MA-09-004 | General solution of a homogeneous equation: "Put y = vx and dy/dx = v + x dv/dx" [1], separated and integrated to "x^2 + y^2 = cx" [0.5] with no given condition, which is MA-09-004's skeleton. |
| 2025C-65S2-Q28B | G0006 | MA-09-011 | KEEP | MA-09-011 | Particular solution of a linear equation: "I.F. = e^(int -3cotx dx) = sin^-3 x" [1], y times I.F. integrated [1], "putting y = 2, x = pi/2 gives C = 4" [0.5] and the particular solution stated [0.5], which is MA-09-011's skeleton. |
| 2026-6551-Q13 | G0007 | MA-09-009 | KEEP | MA-09-009 | An MCQ on the order and degree of a differential equation, scored only by the key "(A)" [1], which is MA-09-009. |
| 2026-6552-Q13 | G0007 | MA-09-009 | KEEP | MA-09-009 | An MCQ on the order and degree of a differential equation, scored only by the key "(C)" [1], which is MA-09-009. |
| 2025-6573-Q34 | G0008 | MA-09-011 | KEEP | MA-09-011 | Particular solution of a linear equation in x: "dx/dy + cot y . x = cos y" [1], "I.F. = ... = sin y" [1.5], x times I.F. integrated, then "For x = 0, y = 0, C = 0" [1] and the particular solution [0.5]; the linear-in-x form needs no new idea (MA-09-005 already holds both forms), so MA-09-011 passes. |
| 2026-6513-Q30B | G0009 | MA-09-006 | KEEP | MA-09-006 | Separable equation: variables separated [1], integrated with the substitution e^x = t to "tan^-1 y + tan^-1(e^x) = C" [1], then "When x = 1, y = 0 => C = tan^-1(e)" and the particular solution [1], which is MA-09-006's skeleton. |
| 2026-6531-Q29B | G0009 | MA-09-006 | KEEP | MA-09-006 | Separable equation: "int e^y/(2 - e^y) dy = int 1/(x + 1) dx" [1], integrated by "Put 2 - e^y = t" [0.5] to the general solution [1], then "Put x = y = 0; c = 1" and the particular solution [0.5], which is MA-09-006's skeleton. |
| 2026C-65B7-Q30B | G0009 | MA-09-006 | KEEP | MA-09-006 | Separable equation: "y/(1 + y^2) dy = x/(1 + x^2) dx" [0.5], both sides integrated with the constant [1] and [0.5], then "as y(1) = 0 ... C^2 = 1/2" and the particular solution [1], which is MA-09-006's skeleton. |
| 2025-65B-Q28A | G0009 | MA-09-006 | KEEP | MA-09-006 | Separable equation after factorising "dy/dx = (1 + x^2)(1 + y^2)" [0.5]: "int dy/(1 + y^2) = int (1 + x^2) dx" integrated [1.5], "y = 1 when x = 0 => C = pi/4" [0.5] and the particular solution [0.5], which is MA-09-006's skeleton. |

## Checks
- PASS | every member checked (19 of 19)
- PASS | every WRONG member now carries its right code in CLASSIFY (0 not: )
- PASS | every member's code is VERIFIED (0 not)

Result: PASS
