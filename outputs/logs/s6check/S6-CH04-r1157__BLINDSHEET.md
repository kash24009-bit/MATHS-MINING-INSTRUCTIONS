# S6-CH04-r1157 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 40; sample 8 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

Decide each row's code by MAT-10's pattern test (§3.1 to §3.4): pick the one code below whose scoring skeleton a student who has mastered it would use to score full marks on this row with no new idea. If no code passes, write NEW and describe the pattern.
The decisions already made are hidden on purpose; do not open j/CLASSIFY.csv, work/, work/done/ or any S6 file.

## Codebook (chapters 04; VERIFIED codes; DRAFT seeds listed for reference only, never to be chosen)
- MA-04-001 [VERIFIED] NUM · FAM-04-01 Evaluating determinants · Find the unknown values that make a determinant of order three zero · Asks you to set the determinant of a singular matrix equal to zero, expand it to an equation in the unknown and solve it in the stated interval. · skeleton: matrix singular, so its determinant set equal to zero (1); determinant expanded to an equation in the unknown (1); equation reduced to one trigonometric function (1); factorised (1); values of the unknown in the stated interval (1)
- MA-04-002 [VERIFIED] NUM · FAM-04-02 Area of a triangle · Find the area of a triangle using determinants · Asks you to write the area of a triangle as half the determinant of its vertices and evaluate it. · skeleton: area written as half the determinant of the vertices (1); value of the area (1/2)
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
- MA-04-026 [VERIFIED] MCQ · FAM-04-04 Adjoint and inverse · Invert a given two by two matrix or its given inverse (MCQ) · Asks you to choose, from four options, the inverse of a given two by two matrix, or the matrix whose inverse is given, by inverting the given matrix. · skeleton: correct option from the key (1); no working is marked
- MA-04-027 [VERIFIED] NUM · FAM-04-04 Adjoint and inverse · Find an unknown matrix from a matrix equation with products · Asks you to find an unknown matrix that makes a difference of matrix products a null matrix, by equating entries or by using an inverse. · skeleton: unknown matrix written with letters (1/2); the known product worked out (1); the product with the unknown matrix worked out (1); entries equated (1/2); equations solved (1 1/2); matrix stated (1/2)
- MA-04-028 [VERIFIED] PRF · FAM-04-04 Adjoint and inverse · Prove the inverse of a scalar multiple and use it · Asks you to prove that the inverse of a scalar multiple of a matrix is the reciprocal times its inverse, then use it to find such an inverse. · skeleton: product of the scalar multiple and the scaled inverse shown to be the identity, so the result (1); result applied and the determinant shown non-zero (1); adjoint (2); inverse (1/2); inverse of the scalar multiple (1/2)
- MA-04-029 [VERIFIED] APP · FAM-04-05 Systems of equations · Write the equations of a situation as a matrix equation · Asks you to name the unknowns of a situation, form its linear equations and write them as a matrix equation AX = B. · skeleton: unknowns defined and the equations written as the matrix equation AX = B (1)
- MA-04-030 [VERIFIED] NUM · FAM-04-05 Systems of equations · Find the inverse of the coefficient matrix and solve a given system · Asks you to find the inverse of a coefficient matrix through its determinant and adjoint, write the given equations as AX = B and solve them. · skeleton: determinant shown non-zero, so the inverse exists (1/2 to 1); adjoint (1 1/2 to 2); inverse (1/2); system written as AX = B with X = A^-1 B (1/2 to 1); values of the unknowns (1 to 1 1/2); for two unknowns at 3 marks: matrix form (1/2 to 1), inverse and X = A^-1 B multiplied out (1 to 1 1/2), point stated (1/2 to 1)
- MA-04-031 [VERIFIED] NUM · FAM-04-05 Systems of equations · Solve a system whose coefficients form the transpose of a matrix · Asks you to find the inverse of a given matrix, see that the system has its transpose as coefficient matrix, and solve with the transpose of the inverse. · skeleton: determinant shown non-zero (1/2 to 1); adjoint and inverse (2 to 2 1/2); system written with the transpose of the matrix as coefficient matrix (1/2); X = (A^-1)^T B (1/2); values of the unknowns (1 to 1 1/2)
- MA-04-032 [VERIFIED] NUM · FAM-04-05 Systems of equations · Solve a system using a product equal to a multiple of I · Asks you to multiply two given matrices to a multiple of the identity, read off an inverse from it and use it to solve a system of equations. · skeleton: product of the two matrices worked out as a multiple of the identity (2); inverse read from the product (1/2 to 1); system written as a matrix equation with X equal to the inverse times the constants (1/2 to 1); values of the unknowns (1 1/2 to 2)
- MA-04-033 [VERIFIED] MCQ · FAM-04-05 Systems of equations · Identify the correct condition for consistency of a system (MCQ) · Asks you to choose, from four statements on the determinant and adjoint conditions, the one that correctly says when a system is consistent or inconsistent. · skeleton: correct option from the key (1); no working is marked
- MA-04-034 [VERIFIED] AR · FAM-04-01 Evaluating determinants · Judge a claim on the range of a trigonometric determinant (A-R) · Asks you to judge a claim that a determinant with cosine entries lies in a stated interval, a reason giving the range of cosine, and whether it explains it. · skeleton: correct option from the key (1); no working is marked
- MA-04-035 [VERIFIED] MCQ · FAM-04-03 Minors and cofactors · Use elements of one row times cofactors of another row (MCQ) · Asks you to choose, from four options, the value of a sum of the elements of one row multiplied by the cofactors of another row. · skeleton: correct option from the key (1); no working is marked
- MA-04-036 [VERIFIED] MCQ · FAM-04-04 Adjoint and inverse · Use a two by two matrix equal to its adjoint (MCQ) · Asks you to choose, from four options, an expression in the entries of a two by two matrix whose adjoint equals the matrix itself. · skeleton: correct option from the key (1); no working is marked
- MA-04-037 [VERIFIED] MCQ · FAM-04-04 Adjoint and inverse · Find the inverse of a diagonal matrix (MCQ) · Asks you to choose, from four options, the inverse of a given diagonal matrix of order three. · skeleton: correct option from the key (1); no working is marked
- MA-04-038 [VERIFIED] MCQ · FAM-04-04 Adjoint and inverse · Find an unknown entry of a given inverse matrix (MCQ) · Asks you to choose, from four options, an unknown entry of a matrix stated to be the inverse of a given matrix, using that their product is the identity. · skeleton: correct option from the key (1); no working is marked
- MA-04-039 [VERIFIED] NUM · FAM-04-04 Adjoint and inverse · Find the inverse of a product from one given inverse · Asks you to find the inverse of one matrix through its adjoint, multiply it by the other given inverse in reverse order, and find the determinant of the result. · skeleton: reversal law for the inverse of a product and the determinant shown non-zero (1); cofactors and adjoint (2); inverse (1/2); inverse of the product as the product of the inverses in reverse order (1); its determinant (1/2)
- MA-04-040 [VERIFIED] NUM · FAM-04-04 Adjoint and inverse · Find an unknown matrix from a product equation and its inverse · Asks you to find an unknown matrix from its product with a given matrix, using the inverse of the given matrix, and then find the inverse of the unknown matrix. · skeleton: unknown matrix written as the given product times the inverse of the given matrix (1/2); that inverse substituted (1); unknown matrix (1/2); its inverse (1)
- MA-04-041 [VERIFIED] PRF · FAM-04-04 Adjoint and inverse · Prove a trigonometric matrix identity with a transpose and an inverse · Asks you to find the determinant, adjoint and inverse of a matrix with trigonometric entries, multiply its transpose by the inverse and simplify to the stated matrix. · skeleton: determinant (1/2); adjoint (1 1/2); inverse (1); transpose (1/2); product simplified with trigonometric identities to the stated matrix (1 1/2)
- MA-04-042 [VERIFIED] PRF · FAM-04-01 Evaluating determinants · Show a trigonometric determinant is independent of the angle · Asks you to expand a determinant with trigonometric entries, simplify it with sine squared plus cosine squared equal to one, and show it is free of the angle. · skeleton: determinant expanded along a row (1 1/2); value simplified with trigonometric identities and shown free of the angle (1 1/2)
- MA-04-043 [VERIFIED] NUM · FAM-04-04 Adjoint and inverse · Find the determinant of the coefficient matrix of a situation · Asks you to find the determinant of the coefficient matrix formed from the linear equations of a situation, by expanding it along a row. · skeleton: determinant of the coefficient matrix expanded to its value (1 to 2)
- MA-04-044 [VERIFIED] NUM · FAM-04-04 Adjoint and inverse · Find the adjoint of the coefficient matrix of a situation · Asks you to find the adjoint of the coefficient matrix formed from the linear equations of a situation. · skeleton: adjoint of the coefficient matrix (2)
- MA-04-045 [VERIFIED] MCQ · FAM-04-02 Area of a triangle · Relate the area determinant to the area of a triangle (MCQ) · Asks you to choose, from four options, the relation between the determinant of the vertices of a triangle and its area, which is half its modulus. · skeleton: correct option from the key (1); no working is marked
- MA-04-046 [VERIFIED] MCQ · FAM-04-03 Minors and cofactors · Find the minor of a given element of a determinant (MCQ) · Asks you to choose, from four options, the minor of a named element of a given determinant. · skeleton: correct option from the key (1); no working is marked
- MA-04-047 [VERIFIED] NUM · FAM-04-05 Systems of equations · Solve a transposed system from a product equal to the identity · Asks you to multiply two given matrices to the identity, read off an inverse, see the system's coefficients form its transpose, and solve with the inverse transposed. · skeleton: product of the two matrices worked out (1); inverse read from the product (1); system written as a matrix equation with the transpose as coefficient matrix (1/2); X equal to the transposed inverse times the constants (1); substitution (1/2); values of the unknowns (1)

## Rows

### 2023-6511-Q02
- chapter 04 · topic T-04-04 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: If |A| = 2, where A is a 2 x 2 matrix, then |4A^-1| equals :
- givens: |A| = 2; A a 2 x 2 matrix
- unknown: |4A^-1|
- options: A) 4 | B) 2 | C) 8 | D) 1/32
- printed scoring lines (marks): (c) [1]

### 2023-6513-Q11
- chapter 04 · topic T-04-01 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: If [[x, 2], [3, x - 1]] is a singular matrix, then the product of all possible values of x is :
- givens: [[x, 2], [3, x - 1]] singular
- unknown: product of all possible values of x
- options: A) 6 | B) -6 | C) 0 | D) -7
- printed scoring lines (marks): (b) [1]

### 2023-6521-Q03
- chapter 04 · topic T-04-01 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: If [[1, 2, 1], [2, 3, 1], [3, a, 1]] is non-singular matrix and a in A, then the set A is
- givens: [[1, 2, 1], [2, 3, 1], [3, a, 1]] non-singular; a in A
- unknown: set A
- options: A) R | B) {0} | C) {4} | D) R - {4}
- printed scoring lines (marks): (D) [1]

### 2023-6531-Q02
- chapter 04 · topic T-04-04 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: If A . (adj A) = [[3, 0, 0], [0, 3, 0], [0, 0, 3]], then the value of |A| + |adj A| is equal to :
- givens: A . (adj A) = [[3, 0, 0], [0, 3, 0], [0, 0, 3]]
- unknown: |A| + |adj A|
- options: A) 12 | B) 9 | C) 3 | D) 27
- printed scoring lines (marks): (a) [1]

### 2023-6543-Q02
- chapter 04 · topic T-04-02 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: If the area of a triangle with vertices (2, -6), (5, 4) and (k, 4) is 35 sq units, then k is
- givens: triangle with vertices (2, -6), (5, 4) and (k, 4); area 35 sq units
- unknown: k
- options: A) 12 | B) -2 | C) -12, -2 | D) 12, -2
- printed scoring lines (marks): (d) [1]

### 2023-6551-Q05
- chapter 04 · topic T-04-01 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: If det[[alpha, 3, 4], [1, 2, 1], [1, 4, 1]] = 0, then the value of alpha is
- givens: det[[alpha, 3, 4], [1, 2, 1], [1, 4, 1]] = 0
- unknown: alpha
- options: A) 1 | B) 2 | C) 3 | D) 4
- printed scoring lines (marks): (d) [1]

### 2023-6551-Q37-I
- chapter 04 · topic T-04-05 · q_type APP · marks_part - · q_marks 4 · 2023 MAIN · rel origin
- stem: (I) Convert the given above situation into a matrix equation of the form AX = B.
- givens: Gautam: 5 pens, 3 bags, 1 instrument box, Rs 160; Vikram: 2 pens, 1 bag, 3 instrument boxes, Rs 190; Ankur: 1 pen, 2 bags, 4 instrument boxes, Rs 250
- unknown: matrix equation AX = B
- case passage: Gautam buys 5 pens, 3 bags and 1 instrument box for Rs 160, Vikram 2 pens, 1 bag and 3 instrument boxes for Rs 190, and Ankur 1 pen, 2 bags and 4 instrument boxes for Rs 250, all from the same shop. The sub-parts ask for the matrix equation AX = B, |A|, and either A^-1 or P = A^2 - 5A.
- printed scoring lines (marks): (I) Matrix equation is AX = B, where A = [[5, 3, 1], [2, 1, 3], [1, 2, 4]], X = [[x], [y], [z]], B = [[160], [190], [250]], where x is the number of pens bought, y the number of bags and z the number of instrument boxes. [1]

### 2023C-65BC-Q36-ii
- chapter 04 · topic T-04-05 · q_type APP · marks_part 1 · q_marks 4 · 2023 COMPT · rel origin
- stem: (ii) Express the information in terms of matrix equation AX = B.
- givens: x, y as in (i); Rs 200 for 8 English and 4 Hindi pages; Rs 275 for 5 English and 10 Hindi pages, as in the passage
- unknown: AX = B
- case passage: A professional typist charges Rs 200 for typing 8 English and 4 Hindi pages and Rs 275 for 5 English and 10 Hindi pages. The sub-parts ask for the pair of linear equations in x and y, the matrix equation AX = B, and either |A| or adj A.
- printed scoring lines (marks): (ii) [[8, 4], [5, 10]] [[x], [y]] = [[200], [275]] [1]
