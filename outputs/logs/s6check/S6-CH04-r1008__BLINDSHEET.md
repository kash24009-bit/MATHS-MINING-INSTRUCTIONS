# S6-CH04-r1008 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 75; sample 8 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

Decide each row's code by MAT-10's pattern test (§3.1 to §3.4): pick the one code below whose scoring skeleton a student who has mastered it would use to score full marks on this row with no new idea. If no code passes, write NEW and describe the pattern.
The decisions already made are hidden on purpose; do not open j/CLASSIFY.csv, work/, work/done/ or any S6 file.

## Codebook (chapters 04; VERIFIED codes; DRAFT seeds listed for reference only, never to be chosen)
- MA-04-001 [VERIFIED] NUM · FAM-04-01 Evaluating determinants · Find the unknown values that make a determinant of order three zero · Asks you to set the determinant of a singular matrix equal to zero, expand it to an equation in the unknown and solve it in the stated interval. · skeleton: matrix singular, so its determinant set equal to zero (1); determinant expanded to an equation in the unknown (1); equation reduced to one trigonometric function (1); factorised (1); values of the unknown in the stated interval (1)
- MA-04-002 [DRAFT] NUM · FAM-04-02 Area of a triangle · Find the area of a triangle using determinants · Asks you to find the area of a triangle from its vertices, or an unknown vertex from the area. · skeleton: determinant set up; value; area with half and modulus
- MA-04-003 [DRAFT] NUM · FAM-04-03 Minors and cofactors · Find minors and cofactors of a determinant · Asks you to find the minor and cofactor of given elements and use them to expand. · skeleton: minor; sign; cofactor
- MA-04-004 [VERIFIED] NUM · FAM-04-04 Adjoint and inverse · Find the adjoint and inverse of a square matrix · Asks you to find the adjoint and use it with the determinant to find the inverse of a matrix, and where asked write the formula for the unknowns. · skeleton: inverse written as the adjoint divided by the determinant (1 1/2 to 2; 1 for any four correct entries where printed); where asked, the formula X = A^-1 B (1/2)
- MA-04-005 [VERIFIED] APP · FAM-04-05 Systems of equations · Solve a system of linear equations using the inverse of a matrix · Asks you to solve linear equations by multiplying the inverse of the coefficient matrix, found from its adjoint and determinant, by the constant matrix, then state each unknown. · skeleton: solution X = A^-1 B written as (1/|A|) adj A times B and multiplied out to the value of each unknown (1); each unknown stated as the quantity asked, with its unit, in context (1)
- MA-04-006 [VERIFIED] CON · FAM-04-05 Systems of equations · Use the determinant to decide when a system has a unique solution · Asks you to find the values of an unknown coefficient for which a pair of linear equations has a unique solution, from the determinant of the coefficient matrix. · skeleton: condition that the determinant of the coefficient matrix is non-zero for a unique solution (1); value of the unknown excluded (1)
- MA-04-007 [VERIFIED] PRF · FAM-04-04 Adjoint and inverse · Verify a result about the adjoint or inverse of a matrix · Asks you to check an identity such as the inverse of a product equal to the product of the inverses in reverse order for given matrices. · skeleton: product of the matrices and its inverse (2); inverse of each matrix (2); product of the inverses in reverse order worked out and shown equal (1)
- MA-04-008 [VERIFIED] APP · FAM-04-05 Systems of equations · Form and solve linear equations from a word problem · Asks you to turn a situation into linear equations, write them as a matrix equation and solve them using the inverse of the coefficient matrix. · skeleton: unknowns defined and the equations formed from the situation (1 to 1 1/2); equations written as AX = B (1/2 to 1); determinant shown non-zero, so the inverse exists (1/2 to 1); adjoint and inverse (1 1/2 to 2); X = A^-1 B multiplied out and each quantity stated in context (1)
- MA-04-009 [VERIFIED] APP · FAM-04-05 Systems of equations · Write a situation as a matrix equation and find the adjoint · Asks you to write the linear equations of a situation as a matrix equation and find the determinant and adjoint of the coefficient matrix. · skeleton: unknowns defined and the equations written as AX = B with A, X and B shown (1); |A| found non-zero, so the system is consistent with a unique solution, and adj A written out (1)
- MA-04-010 [VERIFIED] MCQ · FAM-04-04 Adjoint and inverse · Find the determinant of the adjoint of a matrix product (MCQ) · Asks you to find the determinant of the adjoint of a product of square matrices, using the product rule for determinants and the determinant of an adjoint. · skeleton: correct option from the key (1); no working is marked
- MA-04-011 [VERIFIED] AR · FAM-04-07 Determinant of a skew symmetric matrix · Judge a claim that a skew symmetric determinant is zero (A-R) · Asks you to judge a claim that a skew symmetric matrix of order three has zero determinant, a reason about a matrix and its transpose, and whether it explains it. · skeleton: correct option from the key (1); no working is marked
- MA-04-012 [VERIFIED] MCQ · FAM-04-07 Determinant of a skew symmetric matrix · Use the zero determinant of an odd order skew symmetric matrix (MCQ) · Asks you to choose, from four options, the value of an expression that uses the determinant of a skew symmetric matrix of order three. · skeleton: correct option from the key (1); no working is marked
- MA-04-013 [VERIFIED] MCQ · FAM-04-01 Evaluating determinants · Find an unknown that gives a determinant a stated value (MCQ) · Asks you to choose, from four options, the unknown, or the sum or product of its values, that makes a determinant zero, singular or equal to another. · skeleton: correct option from the key (1); no working is marked
- MA-04-014 [VERIFIED] MCQ · FAM-04-01 Evaluating determinants · Evaluate a given determinant or compare two determinants (MCQ) · Asks you to choose, from four options, the value of a given determinant or of a diagonal matrix, or the relation between two given determinants. · skeleton: correct option from the key (1); no working is marked
- MA-04-015 [VERIFIED] MCQ · FAM-04-06 Determinants of products and scalar multiples · Find the determinant of a scalar multiple or product of matrices (MCQ) · Asks you to choose, from four options, a determinant found with the rules for a product, a power and a scalar multiple of square matrices. · skeleton: correct option from the key (1); no working is marked
- MA-04-016 [VERIFIED] NUM · FAM-04-06 Determinants of products and scalar multiples · Find the determinant of a scalar multiple of a product of matrices · Asks you to find the determinant of a scalar multiple of a product of two square matrices from their determinants, raising the scalar to the order. · skeleton: rule for the determinant of a scalar multiple of a product, with the scalar raised to the order (1); value (1)
- MA-04-017 [VERIFIED] NUM · FAM-04-01 Evaluating determinants · Expand a symbolic determinant and deduce a relation from it · Asks you to expand a determinant with letters in its entries, simplify its value, then set it equal to zero and deduce the stated relation. · skeleton: determinant expanded along a row (2); value simplified in terms of the letters (1); determinant set equal to zero to give a relation (1); relation divided through to the required result (1)
- MA-04-018 [VERIFIED] MCQ · FAM-04-02 Area of a triangle · Find an unknown vertex from the area of a triangle (MCQ) · Asks you to choose, from four options, the value or values of an unknown coordinate of a vertex, from the area of a triangle with a determinant. · skeleton: correct option from the key (1); no working is marked
- MA-04-019 [VERIFIED] MCQ · FAM-04-02 Area of a triangle · Find an unknown that makes three points collinear (MCQ) · Asks you to choose, from four options, the unknown coordinate that makes three points collinear, by setting the area determinant equal to zero. · skeleton: correct option from the key (1); no working is marked
- MA-04-020 [VERIFIED] NUM · FAM-04-02 Area of a triangle · Find the equation of a line through two points using determinants · Asks you to take a general point on the line, set the determinant of the three points equal to zero and simplify it to the equation of the line. · skeleton: general point taken on the line and the determinant of the three points set equal to zero (1); equation of the line (1)
- MA-04-021 [VERIFIED] MCQ · FAM-04-03 Minors and cofactors · Find the cofactor of a given element of a determinant (MCQ) · Asks you to choose, from four options, the cofactor of a named element of a given determinant. · skeleton: correct option from the key (1); no working is marked
- MA-04-022 [VERIFIED] NUM · FAM-04-04 Adjoint and inverse · Find the determinant and decide whether the inverse exists · Asks you to find the determinant of the coefficient matrix in a situation and decide, from whether it is zero, if the inverse exists. · skeleton: determinant found and shown non-zero, so the inverse exists (1)
- MA-04-023 [VERIFIED] MCQ · FAM-04-04 Adjoint and inverse · Use A times adj A equals the determinant times I (MCQ) · Asks you to choose, from four options, a determinant or matrix found by reading the determinant from a given product of a matrix and its adjoint. · skeleton: correct option from the key (1); no working is marked
- MA-04-024 [VERIFIED] MCQ · FAM-04-04 Adjoint and inverse · Find a determinant involving the inverse of a matrix (MCQ) · Asks you to choose, from four options, a determinant found with the determinant of an inverse as the reciprocal, with the product and scalar rules. · skeleton: correct option from the key (1); no working is marked
- MA-04-025 [VERIFIED] MCQ · FAM-04-04 Adjoint and inverse · Identify a false statement about the adjoint or inverse (MCQ) · Asks you to choose, from four statements about the adjoint, the inverse and the determinant of invertible matrices, the one that is not true. · skeleton: correct option from the key (1); no working is marked
- MA-04-026 [VERIFIED] MCQ · FAM-04-04 Adjoint and inverse · Find a matrix from its given inverse (MCQ) · Asks you to choose, from four options, the matrix whose inverse is a given two by two matrix, by inverting the given matrix. · skeleton: correct option from the key (1); no working is marked
- MA-04-027 [VERIFIED] NUM · FAM-04-04 Adjoint and inverse · Find an unknown matrix from a matrix equation with products · Asks you to find an unknown matrix that makes a difference of matrix products a null matrix, by equating entries or by using an inverse. · skeleton: unknown matrix written with letters (1/2); the known product worked out (1); the product with the unknown matrix worked out (1); entries equated (1/2); equations solved (1 1/2); matrix stated (1/2)
- MA-04-028 [VERIFIED] PRF · FAM-04-04 Adjoint and inverse · Prove the inverse of a scalar multiple and use it · Asks you to prove that the inverse of a scalar multiple of a matrix is the reciprocal times its inverse, then use it to find such an inverse. · skeleton: product of the scalar multiple and the scaled inverse shown to be the identity, so the result (1); result applied and the determinant shown non-zero (1); adjoint (2); inverse (1/2); inverse of the scalar multiple (1/2)
- MA-04-029 [VERIFIED] APP · FAM-04-05 Systems of equations · Write the equations of a situation as a matrix equation · Asks you to name the unknowns of a situation, form its linear equations and write them as a matrix equation AX = B. · skeleton: unknowns defined and the equations written as the matrix equation AX = B (1)
- MA-04-030 [VERIFIED] NUM · FAM-04-05 Systems of equations · Find the inverse of the coefficient matrix and solve a given system · Asks you to find the inverse of a coefficient matrix through its determinant and adjoint, write the given equations as AX = B and solve them. · skeleton: determinant shown non-zero, so the inverse exists (1/2 to 1); adjoint (1 1/2 to 2); inverse (1/2); system written as AX = B with X = A^-1 B (1/2 to 1); values of the unknowns (1 to 1 1/2); for two unknowns at 3 marks: matrix form (1/2 to 1), inverse and X = A^-1 B multiplied out (1 to 1 1/2), point stated (1/2 to 1)
- MA-04-031 [VERIFIED] NUM · FAM-04-05 Systems of equations · Solve a system whose coefficients form the transpose of a matrix · Asks you to find the inverse of a given matrix, see that the system has its transpose as coefficient matrix, and solve with the transpose of the inverse. · skeleton: determinant shown non-zero (1/2 to 1); adjoint and inverse (2 to 2 1/2); system written with the transpose of the matrix as coefficient matrix (1/2); X = (A^-1)^T B (1/2); values of the unknowns (1 to 1 1/2)
- MA-04-032 [VERIFIED] NUM · FAM-04-05 Systems of equations · Solve a system using a product equal to a multiple of I · Asks you to multiply two given matrices to a multiple of the identity, read off an inverse from it and use it to solve a system of equations. · skeleton: product of the two matrices worked out as a multiple of the identity (2); inverse read from the product (1/2 to 1); system written as a matrix equation with X equal to the inverse times the constants (1/2 to 1); values of the unknowns (1 1/2 to 2)
- MA-04-033 [VERIFIED] MCQ · FAM-04-05 Systems of equations · Identify the correct condition for consistency of a system (MCQ) · Asks you to choose, from four statements on the determinant and adjoint conditions, the one that correctly says when a system is consistent or inconsistent. · skeleton: correct option from the key (1); no working is marked

## Rows

### 2025-6511-Q15
- chapter 04 · topic T-04-04 · q_type MCQ · marks_part - · q_marks 1 · 2025 MAIN · rel origin
- stem: If A and B are invertible matrices, then which of the following is not correct ?
- givens: A, B invertible matrices
- unknown: the incorrect statement
- options: A) (A + B)^-1 = B^-1 + A^-1 | B) (AB)^-1 = B^-1 A^-1 | C) adj (A) = |A| A^-1 | D) |A|^-1 = |A^-1|
- printed scoring lines (marks): (A) [1]

### 2025-6541-Q32
- chapter 04 · topic T-04-04 · q_type PRF · marks_part - · q_marks 5 · 2025 MAIN · rel origin
- stem: If A is a 3 x 3 invertible matrix, show that for any scalar k != 0, (kA)^-1 = (1/k) A^-1. Hence calculate (3A)^-1, where A = [[2, -1, 1], [-1, 2, -1], [1, -1, 2]].
- givens: A 3 x 3 invertible matrix; scalar k != 0; A = [[2, -1, 1], [-1, 2, -1], [1, -1, 2]]
- unknown: (kA)^-1 = (1/k) A^-1; (3A)^-1
- printed scoring lines (marks): Consider (kA)((1/k) A^-1) = k.(1/k)(A.A^-1) = I => kA and (1/k) A^-1 are inverse of each other. Therefore (kA)^-1 = (1/k) A^-1 (1 printed beside a brace over these three lines) [1] | Therefore (3A)^-1 = (1/3) A^-1. Here, |A| = 4 != 0. Therefore A^-1 exists. [1] | adjA = [[3, 1, -1], [1, 3, 1], [-1, 1, 3]] [2] | Therefore A^-1 = (1/|A|).adjA = (1/4)[[3, 1, -1], [1, 3, 1], [-1, 1, 3]] [0.5] | Therefore (3A)^-1 = (1/12)[[3, 1, -1], [1, 3, 1], [-1, 1, 3]] [0.5]

### 2025-6542-Q21
- chapter 04 · topic T-04-05 · q_type NUM · marks_part - · q_marks 2 · 2025 MAIN · rel origin
- stem: Using matrices and determinants, find the value(s) of k for which the pair of equations 5x - ky = 2; 7x - 5y = 3 has a unique solution.
- givens: 5x - ky = 2; 7x - 5y = 3
- unknown: value(s) of k for which the pair has a unique solution
- printed scoring lines (marks): For unique solution, det[[5, -k], [7, -5]] != 0 [1] | => -25 + 7k != 0 => k != 25/7 or R - {25/7} [1]

### 2025-6553-Q33
- chapter 04 · topic T-04-05 · q_type APP · marks_part - · q_marks 5 · 2025 MAIN · rel origin
- stem: Three students run on a racing track such that their speeds add up to 6 km/h. However, double the speed of the third runner added to the speed of the first results in 7 km/h. If thrice the speed of the first runner is added to the original speeds of the other two, the result is 12 km/h. Using matrix method, find the original speed of each runner.
- givens: x + y + z = 6 km/h; x + 2z = 7 km/h; 3x + y + z = 12 km/h (x, y, z the speeds of the first, second and third runner)
- unknown: speed of each runner
- printed scoring lines (marks): Let original speed of three runners be x, y and z respectively. Then x + y + z = 6; x + 2z = 7; 3x + y + z = 12 [1.5] | Let A = [[1, 1, 1], [1, 0, 2], [3, 1, 1]], X = [[x], [y], [z]], B = [[6], [7], [12]]. |A| = 4 != 0 => A^-1 exists [0.5] | AX = B => X = A^-1 B [0.5] | adj(A) = [[-2, 0, 2], [5, -2, -1], [1, 2, -1]]; A^-1 = (1/4)[[-2, 0, 2], [5, -2, -1], [1, 2, -1]] [1.5] | Therefore [[x], [y], [z]] = (1/4)[[-2, 0, 2], [5, -2, -1], [1, 2, -1]][[6], [7], [12]] = [[3], [1], [2]]. Hence the original speed of three runners are 3km/h, 1km/h and 2 km/h respectively. [1]

### 2025C-65BS-Q19
- chapter 04 · topic T-04-01 · q_type AR · marks_part - · q_marks 1 · 2025 COMPT · rel origin
- stem: Assertion (A): If A is a skew-symmetric matrix of order 3, then |A| = 0. Reason (R): If A is a square matrix of order 3, then |A| = |A'|.
- givens: Assertion: A skew-symmetric of order 3 implies |A| = 0; Reason: A square of order 3 implies |A| = |A'|
- unknown: truth of A and R and whether R explains A
- printed scoring lines (marks): (A) [1]

### 2025C-65S1-Q05
- chapter 04 · topic T-04-03 · q_type MCQ · marks_part - · q_marks 1 · 2025 COMPT · rel origin
- stem: The cofactor of the element a_32 in the determinant Delta = det[[1, 2, 3], [2, 3, 1], [3, 1, 2]] is :
- givens: Delta = det[[1, 2, 3], [2, 3, 1], [3, 1, 2]]; element a_32
- unknown: cofactor A_32
- options: A) +/- 5 | B) -5 | C) 5 | D) 0
- printed scoring lines (marks): (C) [1]

### 2025C-65S1-Q32
- chapter 04 · topic T-04-05 · q_type NUM · marks_part - · q_marks 5 · 2025 COMPT · rel origin
- stem: If A = [[3, 2, 1], [4, -1, 2], [7, 3, -3]], find A^-1. Using A^-1, solve the given system of equations 3x + 4y + 7z = 14; 2x - y + 3z = 4; x + 2y - 3z = 0.
- givens: A = [[3, 2, 1], [4, -1, 2], [7, 3, -3]]; 3x + 4y + 7z = 14; 2x - y + 3z = 4; x + 2y - 3z = 0
- unknown: A^-1 and x, y, z
- printed scoring lines (marks): |A| = 3(-3) - 2(-26) + 1(19) = 62 != 0 => A^-1 exists. [0.5] | cofactor Matrix = [[-3, 26, 19], [9, -16, 5], [5, -2, -11]]; adj A = [[-3, 9, 5], [26, -16, -2], [19, 5, -11]] [2] | A^-1 = (1/62)[[-3, 9, 5], [26, -16, -2], [19, 5, -11]] [0.5] | Given system of equations can be written as A'.X = B where X = [[x], [y], [z]], B = [[14], [4], [0]]. Now, A'.X = B => X = (A')^-1 . B [0.5] | => X = (A^-1)' . B = (1/62)[[-3, 26, 19], [9, -16, 5], [5, -2, -11]][[14], [4], [0]] [0.5] | = (1/62)[[62], [62], [62]] = [[1], [1], [1]] => x = 1, y = 1, z = 1 [1]

### 2026-6551-Q07
- chapter 04 · topic T-04-02 · q_type MCQ · marks_part - · q_marks 1 · 2026 MAIN · rel origin
- stem: If the area of Delta ABC with vertices A(3, 1), B(-2, 1) and C(0, k) is 5 sq. units, then values of k are :
- givens: triangle ABC with A(3, 1), B(-2, 1), C(0, k); area 5 sq. units
- unknown: values of k
- options: A) 3, 1 | B) -1, 3 | C) -1, 2 | D) 0, 2
- printed scoring lines (marks): (B) [1]
