# S6-CH03-r1154 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 37; sample 8 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

Decide each row's code by MAT-10's pattern test (§3.1 to §3.4): pick the one code below whose scoring skeleton a student who has mastered it would use to score full marks on this row with no new idea. If no code passes, write NEW and describe the pattern.
The decisions already made are hidden on purpose; do not open j/CLASSIFY.csv, work/, work/done/ or any S6 file.

## Codebook (chapters 03; VERIFIED codes; DRAFT seeds listed for reference only, never to be chosen)
- MA-03-001 [DRAFT] NUM · FAM-03-01 Types and order · Find the order or a general element of a matrix · Asks you to build a matrix from a rule for its elements or find its possible orders. · skeleton: rule applied; matrix or orders
- MA-03-002 [VERIFIED] NUM · FAM-03-02 Matrix operations · Find unknowns from a matrix equation by equating corresponding entries · Asks you to carry out the sums or scalar multiples in a matrix equation, equate corresponding entries and solve for the unknowns. · skeleton: matrix equation reduced to two equal matrices and corresponding entries equated (1); each equation solved (1/2 to 1); the common value checked against the other entries and stated (1/2)
- MA-03-003 [VERIFIED] NUM · FAM-03-03 Symmetric and skew symmetric · Express a matrix as a sum of symmetric and skew symmetric matrices · Asks you to write a square matrix as the sum of a symmetric matrix and a skew symmetric matrix using half the sum and half the difference with its transpose. · skeleton: transpose written (1/2); sum and difference of the matrix and its transpose found (1); the matrix written as half the sum plus half the difference, both matrices shown (1 1/2)
- MA-03-004 [VERIFIED] NUM · FAM-03-04 Matrix equations · Evaluate a polynomial in a square matrix or show it is zero · Asks you to find the square of a given matrix and combine it with multiples of the matrix and of the identity, or show the combination is zero. · skeleton: square of the matrix worked out (1 to 1 1/2; 1/2 for any three correct elements where printed); multiples of the matrix and of I written and combined (1 in a three-mark question); resulting matrix, or the zero matrix shown equal to the right side (1/2 to 1)
- MA-03-005 [DRAFT] CON · FAM-03-05 Properties of multiplication · Show matrix multiplication is not commutative · Asks you to give or check matrices whose products differ in order or give a zero product. · skeleton: products in both orders; conclusion
- MA-03-006 [VERIFIED] NUM · FAM-03-04 Matrix equations · Find an unknown matrix from a product equation · Asks you to fix the order of an unknown matrix from a product equation, write it with unknown entries, multiply, equate entries and solve or show none exists. · skeleton: unknown matrix written with its order fixed by the product rule (1/2); product worked out and corresponding entries equated (1 to 2); entries found and the matrix stated, or a remaining equation shown to fail so that no such matrix exists (1/2)
- MA-03-007 [VERIFIED] APP · FAM-03-07 Matrix applications · Use matrix multiplication to find totals in a real-life situation · Asks you to write data and rates from a situation as matrices, multiply them to find totals for each person or place, and answer the question. · skeleton: rate matrix written and multiplied with the data matrix in a conformable order (1 to 2); totals read from the product and stated (1/2 to 1); a further total or a profit found where asked (1/2)
- MA-03-008 [VERIFIED] MCQ · FAM-03-02 Matrix operations · Find an unknown entry from a matrix product equation (MCQ) · Asks you to choose, from four options, the value of an unknown entry that makes a given product of matrices equal to the stated matrix. · skeleton: correct option from the key (1); no working is marked
- MA-03-009 [VERIFIED] NUM · FAM-03-02 Matrix operations · Find whichever products of two matrices are defined and test invertibility · Asks you to find the products PQ and QP, whichever is defined, and the inverse of each product matrix when it exists, checking whether it is singular. · skeleton: product A = PQ worked out (1); product B = QP worked out (1); |A| non-zero, so A is non-singular and its inverse exists, A^-1 = (1/|A|) adj A (1/2); |B| = 0, so B is singular and its inverse does not exist (1/2)
- MA-03-010 [VERIFIED] MCQ · FAM-03-03 Symmetric and skew symmetric · Find unknown entries of a symmetric matrix (MCQ) · Asks you to choose, from four options, the value of an expression in unknown entries, found by equating the entries of a symmetric matrix with those of its transpose. · skeleton: correct option from the key (1); no working is marked
- MA-03-011 [VERIFIED] APP · FAM-03-07 Matrix applications · Write a matrix from data given in a situation · Asks you to arrange the numbers given in a situation as a matrix with the stated rows and columns. · skeleton: matrix with the data placed in the stated rows and columns (1)
- MA-03-012 [VERIFIED] AR · FAM-03-01 Types and order · Judge a claim about the type of a given matrix (A-R) · Asks you to judge whether a claim that a given matrix is of a stated type is true, whether the stated definition is true, and whether it explains the claim. · skeleton: correct option from the key (1); no working is marked
- MA-03-013 [VERIFIED] MCQ · FAM-03-01 Types and order · Identify an order that a row or column matrix cannot have (MCQ) · Asks you to choose, from four orders, the one that a row matrix or a column matrix cannot have. · skeleton: correct option from the key (1); no working is marked
- MA-03-014 [VERIFIED] MCQ · FAM-03-01 Types and order · Recall the defining condition or property of a type of matrix (MCQ) · Asks you to choose, from four options, the condition on the entries that defines a type of matrix, or a property such a matrix must have. · skeleton: correct option from the key (1); no working is marked
- MA-03-015 [VERIFIED] MCQ · FAM-03-01 Types and order · Identify the type of a given matrix from its entries (MCQ) · Asks you to choose, from four types such as square, diagonal, scalar, symmetric or skew symmetric, the one that a given matrix is, by its entries. · skeleton: correct option from the key (1); no working is marked
- MA-03-016 [VERIFIED] MCQ · FAM-03-01 Types and order · Count the possible matrices of an order with given entries (MCQ) · Asks you to choose, from four options, how many matrices of a given order can be formed when each entry is one of two given values. · skeleton: correct option from the key (1); no working is marked
- MA-03-017 [VERIFIED] MCQ · FAM-03-02 Matrix operations · Find unknowns by equating corresponding entries of matrices (MCQ) · Asks you to choose, from four options, the value of an expression in unknowns found by equating the entries of two equal matrices or of a scalar matrix. · skeleton: correct option from the key (1); no working is marked
- MA-03-018 [VERIFIED] MCQ · FAM-03-01 Types and order · Build a matrix or its transpose from an element rule (MCQ) · Asks you to choose, from four options, a matrix or its transpose, or a true statement about its entries, after building it from a rule for its elements. · skeleton: correct option from the key (1); no working is marked
- MA-03-019 [VERIFIED] NUM · FAM-03-02 Matrix operations · Find the product of two or three given matrices · Asks you to multiply given matrices of conformable orders, row by column, taking a product of three two at a time, and write the product matrix. · skeleton: each product worked row by column, a product of three taken two at a time (1 each); product matrix stated (1); a two-mark product: 1/2 for every two correct entries
- MA-03-020 [VERIFIED] NUM · FAM-03-02 Matrix operations · Find an unknown from a product of matrices equal to zero · Asks you to multiply a row, a square and a column matrix holding an unknown, set the product equal to zero and solve for the unknown. · skeleton: inner product worked to a column matrix (1); product with the row matrix set equal to zero as an equation in the unknown (1); values of the unknown (1)
- MA-03-021 [VERIFIED] MCQ · FAM-03-02 Matrix operations · Find a product of two matrices or one of its elements (MCQ) · Asks you to choose, from four options, the product of two given matrices, or the value of one named element of that product. · skeleton: correct option from the key (1); no working is marked
- MA-03-022 [VERIFIED] MCQ · FAM-03-02 Matrix operations · Find an order or which products are defined from conformability (MCQ) · Asks you to choose, from four options, the order of an unknown or product matrix, or which products are defined, from the rule for multiplying matrices. · skeleton: correct option from the key (1); no working is marked
- MA-03-023 [VERIFIED] MCQ · FAM-03-02 Matrix operations · Find a matrix from a sum of matrices equal to zero (MCQ) · Asks you to choose, from four options, the matrix that makes a sum of given matrices equal to the zero matrix. · skeleton: correct option from the key (1); no working is marked
- MA-03-024 [VERIFIED] NUM · FAM-03-04 Matrix equations · Find the scalars for which a matrix satisfies a polynomial equation · Asks you to square a given matrix, substitute it in an equation with unknown scalars, equate corresponding entries and find the scalars. · skeleton: square of the matrix worked out (1/2 to 1); substituted in the equation and both sides written as matrices with entries equated (1/2 to 1 1/2); value of each scalar, checked against the other entries where printed (1/2)
- MA-03-025 [VERIFIED] MCQ · FAM-03-04 Matrix equations · Find a relation among entries from a matrix power equation (MCQ) · Asks you to choose, from four options, a relation among unknown entries, or an unknown, of a matrix whose square equals the identity or a given matrix. · skeleton: correct option from the key (1); no working is marked
- MA-03-026 [VERIFIED] MCQ · FAM-03-04 Matrix equations · Compute a power or polynomial of a given matrix (MCQ) · Asks you to choose, from four options, a power of a given matrix or a sum of the matrix and its square. · skeleton: correct option from the key (1); no working is marked
- MA-03-027 [VERIFIED] MCQ · FAM-03-05 Properties of multiplication · Simplify a matrix expression using a given product relation (MCQ) · Asks you to choose, from four options, the value of a matrix expression simplified with a given relation such as the square of a matrix equal to itself. · skeleton: correct option from the key (1); no working is marked
- MA-03-028 [VERIFIED] MCQ · FAM-03-03 Symmetric and skew symmetric · Decide whether a matrix expression is symmetric or skew symmetric (MCQ) · Asks you to choose, from four options, whether a sum, difference or product built from symmetric or skew symmetric matrices is symmetric, skew symmetric or zero. · skeleton: correct option from the key (1); no working is marked
- MA-03-029 [VERIFIED] MCQ · FAM-03-03 Symmetric and skew symmetric · Find unknown entries of a skew symmetric matrix (MCQ) · Asks you to choose, from four options, the value of an expression in unknown entries of a skew symmetric matrix, using zero diagonal and opposite entries. · skeleton: correct option from the key (1); no working is marked
- MA-03-030 [VERIFIED] MCQ · FAM-03-08 Transpose of a matrix · Identify the true or false properties of the transpose (MCQ) · Asks you to choose, from four options, which listed properties of the transpose of sums, products and scalar multiples are true or not correct. · skeleton: correct option from the key (1); no working is marked
- MA-03-031 [VERIFIED] MCQ · FAM-03-08 Transpose of a matrix · Find an angle from a matrix plus its transpose (MCQ) · Asks you to choose, from four options, the angle for which a trigonometric matrix added to its transpose equals the identity or a multiple of it. · skeleton: correct option from the key (1); no working is marked
- MA-03-032 [VERIFIED] NUM · FAM-03-08 Transpose of a matrix · Find a difference of matrices given through their transposes · Asks you to transpose a given matrix and subtract it from a given transpose, entry by entry, to find the difference of the transposes. · skeleton: transpose of the given matrix written and set in the subtraction (1); difference matrix (1)
- MA-03-033 [VERIFIED] AR · FAM-03-05 Properties of multiplication · Judge a claim that matrix products need not commute (A-R) · Asks you to judge a claim that two products of square matrices need not be equal, a reason about commuting products, and whether the reason explains it. · skeleton: correct option from the key (1); no working is marked
- MA-03-034 [VERIFIED] MCQ · FAM-03-05 Properties of multiplication · Expand or simplify a matrix expression without assuming commutativity (MCQ) · Asks you to choose, from four options, the expansion or simplification of an expression in two square matrices that keeps the order of every product. · skeleton: correct option from the key (1); no working is marked
- MA-03-035 [VERIFIED] MCQ · FAM-03-06 Invertible matrices · Find the inverse from a polynomial relation of a matrix (MCQ) · Asks you to choose, from four options, the inverse of a matrix, or its coefficients, from a given relation between its powers and the identity. · skeleton: correct option from the key (1); no working is marked
- MA-03-036 [VERIFIED] MCQ · FAM-03-06 Invertible matrices · Find the inverse of a scalar multiple of a matrix (MCQ) · Asks you to choose, from four options, the inverse of a scalar multiple of a square matrix in terms of its inverse. · skeleton: correct option from the key (1); no working is marked
- MA-03-037 [VERIFIED] MCQ · FAM-03-06 Invertible matrices · Find the inverse of a diagonal matrix (MCQ) · Asks you to choose, from four options, the inverse of a given diagonal matrix. · skeleton: correct option from the key (1); no working is marked
- MA-03-038 [VERIFIED] NUM · FAM-03-06 Invertible matrices · Find unknown entries of a matrix and its inverse from their product · Asks you to multiply a matrix by its given inverse, both holding unknown entries, set the product equal to the identity, equate entries and find the unknowns. · skeleton: relation that the matrix times its inverse is the identity (1); product of the two matrices worked out and set equal to I (1 1/2); corresponding entries equated and solved for the unknowns (1 each pair, 2 in all); required expression evaluated (1/2)
- MA-03-039 [VERIFIED] PRF · FAM-03-06 Invertible matrices · Show a power of a matrix equals its inverse · Asks you to show that a stated power of a matrix equals its inverse by reducing it to a higher power equal to the identity, using the given square. · skeleton: the claim reduced to a power of the matrix equal to I (1 1/2); that power found as the product of the given square with itself and shown equal to I (1 1/2)
- MA-03-040 [VERIFIED] MCQ · FAM-03-01 Types and order · Count the possible orders of a matrix (MCQ) · Asks you to choose, from four options, how many orders a matrix with a given number of elements can have, by counting the factor pairs of that number. · skeleton: correct option from the key (1); no working is marked
- MA-03-041 [VERIFIED] MCQ · FAM-03-01 Types and order · Count special matrices of an order with given entries (MCQ) · Asks you to choose, from four options, how many scalar or other special matrices of a given order can be formed when each entry comes from a given set. · skeleton: correct option from the key (1); no working is marked
- MA-03-042 [VERIFIED] MCQ · FAM-03-04 Matrix equations · Find a scalar for which a matrix satisfies a polynomial equation (MCQ) · Asks you to choose, from four options, the value of an unknown scalar for which a given matrix satisfies an equation in its square, itself and the identity. · skeleton: correct option from the key (1); no working is marked
- MA-03-043 [VERIFIED] MCQ · FAM-03-04 Matrix equations · Find an unknown matrix from a product equation (MCQ) · Asks you to choose, from four options, the unknown matrix that makes a given matrix times it equal to a stated matrix. · skeleton: correct option from the key (1); no working is marked
- MA-03-044 [VERIFIED] AR · FAM-03-03 Symmetric and skew symmetric · Judge a claim about the symmetry of a matrix expression (A-R) · Asks you to judge a claim that an expression in a symmetric or skew symmetric matrix has a stated type, a definition given as reason, and whether it explains it. · skeleton: correct option from the key (1); no working is marked
- MA-03-045 [VERIFIED] PRF · FAM-03-04 Matrix equations · Show a cubic polynomial in a square matrix is the zero matrix · Asks you to find the square and cube of a given matrix, combine them with multiples of the matrix and identity, and show the result is zero. · skeleton: square of the matrix found (1 to 1 1/2); cube of the matrix found (1 to 1 1/2); the powers and the multiples of the matrix and of I substituted (1/2 to 1); the zero matrix obtained (1/2 to 1)
- MA-03-046 [VERIFIED] PRF · FAM-03-02 Matrix operations · Prove a product of angle matrices gives the difference angle matrix · Asks you to multiply two matrices whose entries are sines and cosines of angles, simplify the entries with the compound angle formulas and show the product is the stated matrix. · skeleton: the matrix with the negative angle written and the product set up (1); the product multiplied out entry by entry (2); entries simplified with the compound angle formulas (1 1/2); shown equal to the right side (1/2)
- MA-03-047 [VERIFIED] MCQ · FAM-03-03 Symmetric and skew symmetric · Find the symmetric or skew symmetric part of a matrix (MCQ) · Asks you to choose, from four options, the symmetric part or the skew symmetric part of a given square matrix written as their sum. · skeleton: correct option from the key (1); no working is marked

## Rows

### 2023-6522-Q15
- chapter 03 · topic T-03-02 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: If A is a 2 x 3 matrix such that AB and AB' both are defined, then order of the matrix B is
- givens: A a 2 x 3 matrix; AB and AB' both defined
- unknown: order of B
- options: A) 2 x 2 | B) 2 x 1 | C) 3 x 2 | D) 3 x 3
- printed scoring lines (marks): (D) [1]

### 2023-6531-Q04
- chapter 03 · topic T-03-03 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: For what value of x in [0, pi/2], is A + A' = sqrt(3) I, where A = [[cos x, sin x], [-sin x, cos x]] ?
- givens: x in [0, pi/2]; A = [[cos x, sin x], [-sin x, cos x]]; A + A' = sqrt(3) I
- unknown: x
- options: A) pi/3 | B) pi/6 | C) 0 | D) pi/2
- printed scoring lines (marks): (b) [1]

### 2023-6541-Q04
- chapter 03 · topic T-03-03 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: If a matrix A = [[1, 2, 3]], then the matrix AA' (where A' is the transpose of A) is :
- givens: A = [[1, 2, 3]]; A' the transpose of A
- unknown: AA'
- options: A) 14 | B) [[1, 0, 0], [0, 2, 0], [0, 0, 3]] | C) [[1, 2, 3], [2, 3, 1], [3, 1, 2]] | D) [[14]]
- printed scoring lines (marks): (d) [1]

### 2023-6542-Q01
- chapter 03 · topic T-03-02 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: If [[1, 1, 1], [0, 1, 1], [0, 0, 1]] [[x], [y], [z]] = [[6], [3], [2]], then the value of (2x + y - z) is :
- givens: [[1, 1, 1], [0, 1, 1], [0, 0, 1]] [[x], [y], [z]] = [[6], [3], [2]]
- unknown: 2x + y - z
- options: A) 1 | B) 2 | C) 3 | D) 5
- printed scoring lines (marks): (d) [1]

### 2023-6543-Q01
- chapter 03 · topic T-03-03 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: If A is a 3 x 4 matrix and B is a matrix such that A'B and AB' are both defined, then the order of the matrix B is :
- givens: A is a 3 x 4 matrix; A'B and AB' are both defined
- unknown: order of B
- options: A) 3 x 4 | B) 3 x 3 | C) 4 x 4 | D) 4 x 3
- printed scoring lines (marks): (a) [1]

### 2023-6551-Q03
- chapter 03 · topic T-03-05 · q_type MCQ · marks_part - · q_marks 1 · 2023 MAIN · rel origin
- stem: If for a square matrix A, A^2 - A + I = O, then A^-1 equals
- givens: A a square matrix; A^2 - A + I = O
- unknown: A^-1
- options: A) A | B) A + I | C) I - A | D) A - I
- printed scoring lines (marks): (c) [1]

### 2023C-65BC-Q05
- chapter 03 · topic T-03-02 · q_type MCQ · marks_part - · q_marks 1 · 2023 COMPT · rel origin
- stem: If A is a 2 x 3 matrix and B is another matrix such that both A'B and BA' are defined, then order of B is :
- givens: A of order 2 x 3; A'B and BA' both defined
- unknown: order of B
- options: A) 3 x 2 | B) 2 x 3 | C) 3 x 3 | D) 2 x 2
- printed scoring lines (marks): (b) [1]

### 2023C-65C3-Q14
- chapter 03 · topic T-03-01 · q_type MCQ · marks_part - · q_marks 1 · 2023 COMPT · rel origin
- stem: In the matrix equation [[x + y + z], [x + z], [y + 2z]] = [[3], [2], [-1]], the value of z is :
- givens: [[x + y + z], [x + z], [y + 2z]] = [[3], [2], [-1]]
- unknown: z
- options: A) 1 | B) 2 | C) -1 | D) -2
- printed scoring lines (marks): (c) [1]
