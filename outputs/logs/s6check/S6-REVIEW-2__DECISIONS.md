# S6-REVIEW-2 · chapters 06 to 10 · granularity review decisions

Test: MAT-10 §3.1 (a student who has mastered the older code scores full marks on the newer code's rows with no new idea), §3.2 to §3.4. Sources: `mat_s6.py lines` (printed scoring lines), j/REGISTRY.csv skeletons. Text only; no image opened.

Result: 1 merge (MA-10-015 into MA-10-009, 1 row re-pointed, ERRATA ER-B04-026); no split; no re-coded row; no new code; every other code and queued row KEEP.

## Chapter 06
- MA-06-001 / MA-06-015 (look-alike): KEEP both. 015 is a direct derivative of a given formula, with no given rate, no chain rule through time and no instant ("(i) y = 4x - (1/2)x^2 => dy/dx = (4 - x) cm/day", 2025-6541-Q33-i); 001 chains the given rate to the unknown one at an instant ("dA/dt = (sqrt(3) a/2) x da/dt ... (dA/dt)_(a = 15 cm)", 2025-6511-Q26). Different chain (§3.3).
- MA-06-004 (used once, 2025-6542-Q25): KEEP. First derivative test, the only written code that classifies by the sign change: "since f'(x) does not change the sign as crosses x = 3/2 ... f has no local maxima or local minima". MA-06-005 is the second derivative test; MA-06-010 stops at the stationary point.
- MA-06-022 (used once, A-R, 2026-65B-Q19): KEEP. The only A-R code of the chapter ("f(x) = e^-x is a decreasing function").
- MA-06-027 (used once, 2026C-6571-Q28): KEEP. Two equations from the point on the curve and dy/dx = 0: "Since (3,1) lies on the given curve ... 3a - b = -2 ...(i)"; "Since (3,1) is a critical point, dy/dx = 0 => b = 5a ...(ii)". No other code does this.
- MA-06-028 (used once origin, 2025C-65S1-Q26): KEEP. Optimises the slope itself: "For maximum/minimum slope, put dm/dx = 0 => x = 1"; "As d^2m/dx^2 = -6 < 0 therefore m is maximum". A new idea against MA-06-007 and MA-06-026.
- MA-06-029 (used once origin, MCQ, 2025-6551-Q10): KEEP. Concept "slope greatest" (critical point of dy/dx), not MA-06-031's critical point of f.

## Chapter 07
- MA-07-004 / MA-07-022 / MA-07-023 (look-alikes): KEEP all three. Each partial-fraction form is a new idea: 004 distinct linear factors, every part a logarithm ("-(1/6) log|x - 1| - (1/3) log|x + 2| + (1/2) log|x - 3| + C", 2025-6513-Q27A); 022 a term for each power of the repeated factor, the squared term integrated as a power; 023 Bx + C over the quadratic with an inverse tangent.
- MA-07-004 (used once): KEEP (above).
- MA-07-011 (used once, PRF, 2025-6522-Q31): KEEP. Proves a general identity for abstract f and g with the given relations ("= int_0^a f(x)[a - g(x)] dx"; "Adding, we get I = (a/2) int_0^a f(x) dx"); MA-07-029 evaluates a given integral. Derivation against use (§3.3).
- MA-07-013 (used once, A-R, SQP2627-041-Q19): KEEP. The only A-R code of the chapter.
- MA-07-014 (used once origin, 2026-6521-Q28): KEEP. "F(x) = int 1/(e^x + 1) dx"; "F(0) = -log 2 + C ... C = 0". Its MCQ partner MA-07-015 is another q_type group.
- MA-07-030 (used once, 2025-6523-Q31): KEEP. Unknown limits from two equations: "(b^4 - a^4)/4 = 0 ... a = -b"; "b^3 - a^3 = 2". MA-07-019 is MCQ; MA-07-009 is DRAFT.

## Chapter 08
- MA-08-001 / MA-08-007 (look-alike): KEEP both. 007 needs the modulus opened at its corner and the area split into a sum of integrals (skeleton "modulus opened on each side of its corner"); a new idea against 001.
- MA-08-009 (used once, 2025-65B-Q34): KEEP. The unknown line found by setting two areas equal: "2 x (2/3)[x^(3/2)]_0^a = (2/3)[x^(3/2)]_0^4"; "a = 4^(2/3)".
- MA-08-010 (used once origin, 2026-6521-Q37B-iii): KEEP. Case sub-part coded by its demand (§3.3): intercepts read first, for a mark of their own ("Clearly P(7, 0) and Q(0, 6)", 1 mark), then the line and its integral.
- MA-08-012 (used once, MCQ, 2025C-65BS-Q12): KEEP. Area of a circle or ellipse, the MCQ side of MA-08-002, kept apart from MA-08-011 as 002 is kept apart from 001.
- MA-08-016 (used once, GRF, 2026-6511-Q38-i): KEEP. The only VERIFIED graph code of the chapter (MA-08-003 is DRAFT).

## Chapter 09
- MA-09-001 (used once origin, 2025-6571-Q37-i): KEEP. "(i) Order = 1, Degree = 1" (1/2 + 1/2); its MCQ partner MA-09-009 is another q_type group.
- MA-09-003 (used once, 2026-65B-Q28B): KEEP. General solution only ("therefore tan^-1 (e^y) = e^x + c"); MA-09-006 adds the constant from a condition for a mark of its own (§3.2.4), the same split the vault keeps for 004/010 and 005/011.
- MA-09-003 / MA-09-004 (look-alike): KEEP both. 004 needs y = vx with dy/dx = v + x dv/dx, a new idea.
- MA-09-006 / MA-09-010, MA-09-006 / MA-09-011, MA-09-010 / MA-09-011 (look-alikes): KEEP all three. Different methods: separation; y = vx substitution ("y = vx substituted with dy/dx = v + x dv/dx"); integrating factor ("I.F. = e^(int P dx) found").
- MA-09-008 (used once, A-R, SQP2627-041-Q20): KEEP. Family-of-curves concept; no other A-R code tests it.
- MA-09-013 (used once origin, A-R, 2026-6531-Q19): KEEP. Separable general and particular solution; a different concept from 008 and 015.
- MA-09-015 (used once, A-R, 2025-65B-Q20): KEEP. Homogeneity test; a different concept.
- MA-09-018 (used once, MCQ, 2026-6541-Q13): KEEP. "Which of the following is not a Linear Differential Equation ?": recognising the linear form, not MA-09-017's integrating factor or MA-09-016's homogeneity.

## Chapter 10
- MA-10-003 (used once origin, 2025-6511-Q25A): KEEP. "cos theta = (vec(a).vec(b))/(|vec(a)||vec(b)|)" from components; MA-10-033 gets the angle by squaring a magnitude relation.
- MA-10-006 (used once, PRF, 2026-6541-Q24): KEEP. "|vec(AB)| = |vec(BC)| & sum of two sides is greater than the third so, given points form an isosceles triangle." No other code.
- MA-10-009 / MA-10-015 (used once each, MCQ): MERGE MA-10-015 into MA-10-009 (1 row re-pointed: 2026C-65B7-Q09; ERRATA ER-B04-026). Both test the direction cosines of a vector, each cosine = component over magnitude: SQP2627-041-Q14 "Angle made by the vector i^ + j^ + sqrt(2) k^ with positive direction of z-axis"; 2026C-65B7-Q09 "the direction cosines of vec(AB) are". Forming AB = B - A first is no new idea.
- MA-10-010 / MA-10-029 (look-alike): KEEP both. Different unknown (§3.3): 010 solves the two diagonal equations for the sides ("Solving (i) and (ii), vec(a) = (1/2)(vec(u) - vec(v))", SQP2627-041-Q23B); 029 writes the diagonals directly as the sum and difference of the sides and finds their lengths ("vec(a) + vec(b) = 4i^ - 2j^ + 4k^, vec(a) - vec(b) = 2i^ - 2j^", 2026-6511-Q24).
- MA-10-010 (used once): KEEP (above).
- MA-10-012 (used once, SQP2627-041-Q24): KEEP. "|vec(a) x vec(b)|^2 + |vec(a).vec(b)|^2 = |vec(a)|^2 |vec(b)|^2"; MA-10-056 finds the angle and the cross-product magnitude from a dot product, a different unknown; MA-10-055 is its A-R partner.
- MA-10-013 / MA-10-047 (look-alike): KEEP both. 047 scales direction ratios to the magnitude, with no l^2 + m^2 + n^2 = 1, and adds a projection for its own mark ("Projection of vec(a) on i^ = vec(a).i^ = 4", 2026-6512-Q21).
- MA-10-014 / MA-10-024 (look-alike, MCQ): KEEP both. Different concepts: a vector from its direction angles and magnitude (2026-6521-Q14) against an end point from a vector and its initial point (2025-6551-Q17).
- MA-10-014 (used once origin): KEEP; the MCQ partner of MA-10-013 ("Vector of magnitude 3 making equal angles with x and y axes and perpendicular to z axis").
- MA-10-016 (used once origin, A-R, 2026-6531-Q20): KEEP. Collinearity of a vector and its multiple ("vec(a) and (-2 vec(a)) ... are collinear"); MA-10-019 is about three points.
- MA-10-017 / MA-10-021 (look-alike): KEEP both. 017 forms two vectors from three points and sets their components proportional ("vec(AB) = -50i^ + 10j^ and vec(BC) = (a - 5)i^ - 60j^", 2026-6551-Q30A); 021 sets coefficients proportional in a non-collinear basis, with no points ("(x - 2)/(3 + 2x) = 1/(-2)", 2025-6521-Q24). The vault keeps the same split in its MCQs (MA-10-018 three points, MA-10-020 two vectors parallel).
- MA-10-018 (used once origin, MCQ, 2026-6511-Q14): KEEP; the MCQ of MA-10-017.
- MA-10-019 (used once origin, A-R, 2026C-6571-Q20): KEEP; the A-R of three-point collinearity.
- MA-10-021 (used once): KEEP (above).
- MA-10-022 (used once origin, 2025-6511-Q29B): KEEP. Different unknown from MA-10-002: "Let the wicket keeper divides the line segment in ratio k : 1"; "k = 2/3; Hence, the required ratio is 2 : 3".
- MA-10-023 (used once, MCQ, 2025-6541-Q06): KEEP. The only section-formula MCQ.
- MA-10-024 (used once origin, MCQ): KEEP (above).
- MA-10-026 / MA-10-027 (used once origin each): KEEP both. 027 marks a proof ("Considering A as the origin ... p.v. of the mid point D is (vec(AB) + vec(AC))/2", 1 mark) and adds the length ("|vec(AD)| = (1/2) sqrt(3^2 + 5^2)"); 026 only adds and halves ("vec(AD) = (vec(AB) + vec(AC))/2 = 2i^ + 2j^ + 0k^"). Derivation and use (§3.3), an added sub-result (§3.2.4).
- MA-10-028 (used once origin, MCQ, 2025-6541-Q11): KEEP; the MCQ of the median length.
- MA-10-030 (used once, 2025-6522-Q24): KEEP. "1 = 2lambda - 3mu, 1 = -3lambda + 4mu, 2 = -lambda + mu"; no other code.
- MA-10-031 (used once origin, DGM, 2025-6571-Q36-i): KEEP. The only diagram code ("The Complete figure of their entire movement plan").
- MA-10-032 (used once origin, 2025-6571-Q36-ii): KEEP. Case sub-part coded by its own demand: "vec(AC) = vec(OC) - vec(OA) = 4vec(a) - 2vec(b)".
- MA-10-038 (used once, A-R, 2025-65B-Q19): KEEP. The A-R of the zero-dot-product test (MA-10-037 is its MCQ).
- MA-10-039 (used once origin, 2026-6551-Q24A): KEEP. "(vec(a) + lambda vec(b)).vec(c) = 0"; MA-10-040 needs a unit vector of a sum.
- MA-10-040 (used once origin, 2025-6571-Q31A): KEEP. "d^ = ((2 + lambda)i^ - 6j^ + 2k^)/sqrt((2 + lambda)^2 + 40)" with its own mark.
- MA-10-043 (used once, MCQ, 2025-6522-Q01): KEEP. Obtuse angle (dot product negative): a different concept from MA-10-037 (zero) and MA-10-042 (bound).
- MA-10-044 (used once origin, PRF, 2026-6551-Q30B): KEEP. Needs the square of the sum: "= 9 - |vec(a) + vec(b) + vec(c)|^2 <= 9". MA-10-046 does not.
- MA-10-045 (used once, PRF, 2026-65B-Q30): KEEP. "cos alpha = cos beta = cos gamma; Thus, (vec(a) + vec(b) + vec(c)) is equally inclined".
- MA-10-046 (used once origin, PRF, 2025-6551-Q30B): KEEP. "= 2(2sin^2 (theta/2)) = 4 sin^2 (theta/2)", a half-angle step that MA-10-044 lacks.
- MA-10-047 (used once): KEEP (above).
- MA-10-029 / MA-10-049 (look-alike): KEEP both. 049 needs the cross product of the diagonals: "Area of parallelogram = (1/2)|vec(a) x vec(b)|" (2025-6511-Q23), a different law.
- MA-10-049 (used once origin): KEEP. Not MA-10-004 (sides or vertices): the half of the diagonals' cross product is a new formula. Not MA-10-051, which marks the derivation ("= (1/4)|2(vec(a) x vec(b))| = (1/2)|vec(a) x vec(b)|").
- MA-10-050 (used once, MCQ, 2026-65B-Q13): KEEP; the MCQ of MA-10-049.
- MA-10-051 (used once origin, PRF, 2025-6541-Q35A): KEEP. Derivation and use (§3.3).
- MA-10-052 (used once origin, 2026C-6571-Q35B): KEEP. The parallelogram proof carries marks of its own ("As, AB and CD are parallel and equal so ABCD represents a parallelogram", 1), on top of MA-10-004's area (§3.2.4).
- MA-10-053 (used once, 2025C-65BS-Q24B): KEEP. The scalar comes from a dot condition, not a length: "As vec(c).vec(d) = 39 => ... 13 lambda = 39 => lambda = 3". MA-10-005 scales to a given length.
- MA-10-057 (used once origin, PRF, 2026C-6571-Q35A): KEEP. Two cross-product relations give perpendicularity and magnitudes; no other code.
- MA-10-058 (used once origin, PRF, 2025-6551-Q24B): KEEP. Equal dot and cross products give equal vectors; no other code.
- MA-10-059 (used once origin, PRF, 2025C-65S1-Q30): KEEP. A unit vector as a multiple of a cross product; no other code.

## Queued rows
- 2026-6521-Q23B (PRF) on MA-06-013: KEEP. The same chain as its APP siblings 2026-6551/6552/6553-Q26: "V = (2/3) pi r^3 => dV/dt = 2 pi r^2 dr/dt = C (say)"; "dS/dt = 6 pi r dr/dt = 6 pi r * C/(2 pi r^2) = 3C/r" against 2026-6553-Q26 "dV/dt = 3x^2 dx/dt = k (constant)"; "dS/dt = 12x dx/dt = 12x . k/(3x^2)". PRF and APP are both written answers (§3.4).
- 2025-6551-Q36B-iii (PRF) on MA-06-026: KEEP. "Put dV/dx = 0 => x = sqrt(S/6)"; "(d^2V/dx^2)_(x = sqrt(S/6)) = -3sqrt(S/6) < 0 => Volume is maximum". The skeleton of MA-06-026 ("Find or show where ... greatest or least") covers "show".
- 2025-6561-Q37A-iii (PRF) on MA-06-026: KEEP. "A'' = ... is < 0 at x = h/sqrt(2)"; "Hence A is maximum at critical point". The second-derivative step of MA-06-026's skeleton.
- 2025-6542-Q34B on MA-07-002 at L: KEEP MA-07-002 at L, no re-code. Its only printed line is "Due to printing error, the given function is not integrable. So full marks may be given for every attempt." (5 marks). No scoring line exists to test a skeleton against. The intended integrand (with x^4, Q-038) is printed nowhere in the paper or the scheme, so coding the row by it would rest on recall (CI§2.1). The printed stem has the structure of a substitution integral, the chapter's general substitution code. L confidence records that no printed line supports the pattern.
- 2025-6571-Q37-ii (NUM) on MA-09-007: KEEP. "Separating the variable and integrating, int dr = (2k/3) int dt => r = (2/3)kt + C"; "Putting t = 0, r = 5, we get C = 5": the same lines as 2025-6541-Q38-i (APP) "int dT/(T - 25) = -k int dt"; "When t = 0, T = 85 => log 60 = C". NUM and APP are one written group (§3.4).
- 2025-6571-Q37A-iii and 2025-6571-Q37B-iii (NUM) on MA-09-012: KEEP. "Putting r = 3, t = 1, 3 = (2/3)k(1) + 5 => k = -3"; "For r = 0, t = 5/2 hours": a constant from a condition, then the time, as in 2025-6541-Q38-ii (APP) "When T = 40 ... t_1 = log 4/0.03".

## Tool record
- `mat_s6.py alias --unit S6-REVIEW-2 --from MA-10-015 --to MA-10-009`: 1 ERRATA row (ER-B04-026); REGISTRY MA-10-015 is ALIAS.
- No new code, so no DECISIONS.csv and no `expand --any`. Because of that, work/S6-REVIEW-2__TODO.csv was written with a header only (no rows re-decided); `check` needs it.
- `mat_s6.py check --unit S6-REVIEW-2`: CHECK PASS (0 CLASSIFY rows). `mat_gate.py check S6-REVIEW-2 --stage OTHER`: CHECK PASS, CLASSIFY 0, ERRATA 1, validate 16/16 (V14 was already failing before).
