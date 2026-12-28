# CH03 · audit sheet · mat_audit.py

## 1 Questions asked more than once in this chapter (letters and digits compared)

## 2 Raised by earlier readers (rule each one)

## 3 Codes used once, and look-alike names (mat_s6.py review)
- once: MA-03-009 NUM · Find whichever products of two matrices are defined and test invertibility · SQP2627-041-Q26
- once: MA-03-020 NUM · Find an unknown from a product of matrices equal to zero · 2025-6563-Q26
- once: MA-03-032 NUM · Find a difference of matrices given through their transposes · 2026C-65B7-Q21B
- once: MA-03-033 AR · Judge a claim that matrix products need not commute (A-R) · 2026-6541-Q19
- once: MA-03-037 MCQ · Find the inverse of a diagonal matrix (MCQ) · 2025-6511-Q01
- once: MA-03-038 NUM · Find unknown entries of a matrix and its inverse from their product · 2024-6511-Q32B
- once: MA-03-039 PRF · Show a power of a matrix equals its inverse · 2024C-65S1-Q26B
- once: MA-03-040 MCQ · Count the possible orders of a matrix (MCQ) · 2024-6511-Q02
- once: MA-03-044 AR · Judge a claim about the symmetry of a matrix expression (A-R) · 2024-6521-Q19
- once: MA-03-047 MCQ · Find the symmetric or skew symmetric part of a matrix (MCQ) · 2023-6521-Q02
- look-alike: MA-03-008 'Find an unknown entry from a matrix product equation (MCQ)' · MA-03-025 'Find an unknown or a relation from a matrix power equation (MCQ)' (8 and 4 uses)
- look-alike: MA-03-008 'Find an unknown entry from a matrix product equation (MCQ)' · MA-03-043 'Find an unknown matrix from a product equation (MCQ)' (8 and 2 uses)
- look-alike: MA-03-010 'Find unknown entries of a symmetric matrix (MCQ)' · MA-03-029 'Find unknown entries of a skew symmetric matrix (MCQ)' (5 and 4 uses)
- look-alike: MA-03-016 'Count the possible matrices of an order with given entries (MCQ)' · MA-03-041 'Count special matrices of an order with given entries (MCQ)' (2 and 2 uses)
- look-alike: MA-03-025 'Find an unknown or a relation from a matrix power equation (MCQ)' · MA-03-043 'Find an unknown matrix from a product equation (MCQ)' (4 and 2 uses)
- look-alike: MA-03-029 'Find unknown entries of a skew symmetric matrix (MCQ)' · MA-03-047 'Find the symmetric or skew symmetric part of a matrix (MCQ)' (4 and 1 uses)
- look-alike: MA-03-035 'Find the inverse from a polynomial relation of a matrix (MCQ)' · MA-03-036 'Find the inverse of a scalar multiple of a matrix (MCQ)' (4 and 2 uses)
- look-alike: MA-03-035 'Find the inverse from a polynomial relation of a matrix (MCQ)' · MA-03-037 'Find the inverse of a diagonal matrix (MCQ)' (4 and 1 uses)
- look-alike: MA-03-036 'Find the inverse of a scalar multiple of a matrix (MCQ)' · MA-03-037 'Find the inverse of a diagonal matrix (MCQ)' (2 and 1 uses)

## 4 Every code with every question on it (newest first; marks; [n more sets] = shuffles)

### MA-03-002 · NUM · Find unknowns from a matrix equation by equating corresponding entries · T-03-02 · 3 question(s)
skeleton: corresponding entries of the two equal matrices equated (1); the equations solved and the value that fits every entry stated (1/2 + 1/2); or, for two unknowns, the equation of each formed and solved, both roots kept (1 each)
- 2026C-6571-Q21 · 2m · conf H · Solve the matrix equation for x and y. [[x^2], [y^2]] - 3 [[x], [3y]] = [[-2], [-20]] · LINES x^2 - 3x = -2 => x^2 - 3x + 2 = 0 => x = 1, 2 [1] / y^2 - 9y = -20 => y^2 - 9y + 20 = 0 => y = 4, 5 [1]
- 2026C-6572-Q21 · 2m · conf H · Solve the given matrix equation for x, given x > 0 : x [[2x, 2], [3, x]] + 2 [[8, 5x], [4, 0]] = 2 [[x^2 + 8, 24], [10, 8]] · LINES The given equation can be written as, [[2x^2 + 16, 12x], [3~ [1] / On comparing, we get 12x = 48 => x = 4 [0.5] / Since, x = 4 satisfies 3x + 8 = 20 and x^2 = 16. Thus, x = 4 [0.5]
- 2026C-6573-Q21 · 2m · conf H · Find the value of x if A = B, where A = [[6, 3x], [8, -6]] and B = [[6, x^2 + 2], [8, x^2 - 5x]]. · LINES As A = B so 3x = x^2 + 2 and -6 = x^2 - 5x [1] / Thus, 3x - 2 = 5x - 6 [0.5] / gives x = 2 [0.5]

### MA-03-003 · NUM · Express a matrix as a sum of symmetric and skew symmetric matrices · T-03-03 · 2 question(s)
skeleton: transpose written (1/2); sum and difference of the matrix and its transpose found (1); the matrix written as half the sum plus half the difference, both matrices shown (1 1/2)
- 2026C-6571-Q30A · 3m · conf H [2 more] · (a) Express the matrix A = [[2, 4], [5, 6]] as the sum of a symmetric matrix and a skew symmetric matrix. · LINES (a) As, A = [[2, 4], [5, 6]] => A' = [[2, 5], [4, 6]] [0.5] / So, A + A' = [[4, 9], [9, 12]] and A - A' = [[0, -1], [1, 0~ [1] / Thus, A = (1/2)(A + A') + (1/2)(A - A') = [[2, 9/2], [9/2, ~ [1.5]
- 2023C-65BC-Q22 · 2m · conf H · Express the matrix A = [[3, -4], [1, -1]] as the sum of a symmetric matrix and a skew-symmetric matrix. · LINES Symmetric = (1/2)(A + A') = [[3, -3/2], [-3/2, -1]] [1] / Skew-Symmetric = (1/2)(A - A') = [[0, -5/2], [5/2, 0]] [0.5] / and A = [[3, -3/2], [-3/2, -1]] + [[0, -5/2], [5/2, 0]] [0.5]

### MA-03-004 · NUM · Evaluate a polynomial in a square matrix or show it is zero · T-03-02 · 7 question(s)
skeleton: square of the matrix worked out (1 to 1 1/2; 1/2 for any three correct elements where printed); multiples of the matrix and of I written and combined (1 in a three-mark question); resulting matrix, or the zero matrix shown equal to the right side (1/2 to 1)
- 2026-6541-Q27 · 3m · conf H · If A = [[3, 2, 0], [1, 4, 0], [0, 0, 5]], then compute A^2 - 7A + 10 I. · LINES A^2 = [[3, 2, 0], [1, 4, 0], [0, 0, 5]] [[3, 2, 0], [1, 4, ~ [1.5] / A^2 - 7A + 10I = [[11, 14, 0], [7, 18, 0], [0, 0, 25]] - [[~ [1] / A^2 - 7A + 10I = [[0, 0, 0], [0, 0, 0], [0, 0, 0]] [0.5]
- 2026-6541-Q37B-iii · 2m · conf H [2 more] · (iii) (b) Find A^2 + 7 I. · LINES (iii) (b) A^2 = [[1, 1, -1], [2, 3, 1], [-3, 1, 7]] [[1, 1,~ [1.5] / Thus, A^2 + 7I = [[13, 3, -7], [5, 19, 8], [-22, 7, 60]] [0.5]
- 2026-6542-Q27 · 3m · conf H · If A = [[1, 2, 2], [2, 1, 2], [2, 2, 1]], then compute A^2 - 4A - 5 I. · LINES A^2 = [[1, 2, 2], [2, 1, 2], [2, 2, 1]] [[1, 2, 2], [2, 1, ~ [1.5] / A^2 - 4A - 5I = [[9, 8, 8], [8, 9, 8], [8, 8, 9]] - [[4, 8,~ [1] / A^2 - 4A - 5I = [[0, 0, 0], [0, 0, 0], [0, 0, 0]] [0.5]
- 2026-6543-Q27 · 3m · conf H · If A = [[2, 0, 1], [2, 1, 3], [1, -1, 0]], then compute A^2 - 5A + 4 I. · LINES A^2 = [[2, 0, 1], [2, 1, 3], [1, -1, 0]] [[2, 0, 1], [2, 1,~ [1.5] / A^2 - 5A + 4I = [[5, -1, 2], [9, -2, 5], [0, -1, -2]] - [[1~ [1] / A^2 - 5A + 4I = [[-1, -1, -3], [-1, -3, -10], [-5, 4, 2]] [0.5]
- 2025-6561-Q36B-iii · 2m · conf H [2 more] · (iii) (b) Find A^2 - 8I, where I is an identity matrix. · LINES (iii)(b) A^2 = [[4, 3, 2], [2, 4, 6], [6, 2, 3]] [[4, 3, 2]~ [1.5] / A^2 - 8I = [[26, 28, 32], [52, 26, 46], [46, 32, 25]] [0.5]
- 2025-6571-Q22 · 2m · conf H · If A = [[2, 3], [-1, 2]], then show that A^2 - 4A + 7I = 0. · LINES A^2 = [[2, 3], [-1, 2]] [[2, 3], [-1, 2]] = [[1, 12], [-4, ~ [1] / L.H.S. = A^2 - 4A + 7I = [[1, 12], [-4, 1]] - [[8, 12], [-4~ [1]
- 2023-6551-Q37B-III · 4m · conf H [2 more] · (III) Determine P = A^2 - 5A. · LINES OR (III) P = A^2 - 5A = [[32, 20, 18], [15, 13, 17], [13, 1~ [1] / OR (III) P = A^2 - 5A = [[32, 20, 18], [15, 13, 17], [13, 1~ [0.5] / = [[7, 5, 13], [5, 8, 2], [8, 3, 3]] [0.5]

### MA-03-006 · NUM · Find an unknown matrix from a product equation · T-03-02 · 2 question(s)
skeleton: unknown matrix written with its order fixed by the product rule (1/2); product worked out and corresponding entries equated (1 to 2); entries found and the matrix stated, or a remaining equation shown to fail so that no such matrix exists (1/2)
- 2025-6561-Q26 · 3m · conf H · Let A = [[1], [4], [-2]] and C = [[3, 4, 2], [12, 16, 8], [-6, -8, -4]] be two matrices. Then, find the matrix B if AB = C. · LINES (a) Let B = [x y z] (stray "(a)" printed; the question has ~ [0.5] / AB = C => [[x, y, z], [4x, 4y, 4z], [-2x, -2y, -2z]] = [[3,~ [2] / gives x = 3, y = 4 and z = 2; B = [3 4 2] [0.5]
- 2025-6572-Q22 · 2m · conf H · If [[3, -1], [0, 1], [2, -3]] A = [[2], [-5], [-17]], then find matrix A. · LINES Let A = [[x], [y]] => [[3, -1], [0, 1], [2, -3]] [[x], [y]]~ [0.5] / => 3x - y = 2, y = -5 and [0.5] / => x = -1 [0.5] / Put the values in 2x - 3y = -17, L.H.S. = 2(-1) - 3(-5) != ~ [0.5]

### MA-03-007 · APP · Use matrix multiplication to find totals in a real-life situation · T-03-02 · 6 question(s)
skeleton: rate matrix written and multiplied with the data matrix in a conformable order (1 to 2); totals read from the product and stated (1/2 to 1); a further total or a profit found where asked (1/2); or, where no matrix is asked for, the numbers times the rates added (1) and the total stated (1)
- 2026C-65B7-Q36A-iii · 2m · conf H · (iii) (a) If dealers P and Q each earned a profit of Rs 30,000 on one motorcycle A and Rs 20,000 on one motorcycle B in the year 2022, then find the total profit earned by each, using the matrix multiplication. · LINES (iii) (a) Profit matrix = P_1 = [[30000], [20000]]. So, pro~ [1] / Profit earned by dealer P in 2022 = Rs 62,00,000. Profit ea~ [1]
- 2026C-65B7-Q36B-iii · 2m · conf H · (iii) (b) If dealers P and Q each earned a profit of Rs 40,000 on one motorcycle A and Rs 30,000 on one motorcycle B in the year 2023, then using the matrix multiplication find the total profit of each in the year 2023. · LINES (iii) (b) Profit matrix = P_2 = [[40000], [30000]]. So, pro~ [1] / Profit earned by dealer P in 2023 = Rs 1,65,00,000. Profit ~ [1]
- 2025-6571-Q27B · 3m · conf M [2 more] · (b) A shopkeeper sells 50 Chemistry, 60 Physics and 35 Maths books on day I and sells 40 Chemistry, 45 Physics and 50 Maths books on day II. If the selling price for each such subject book is Rs 150 (Chemistry), Rs 175 (Physics) and Rs 180 (Maths), then find his total sale in two days, using matrix~ · LINES (a) (sic; the OR answer is labelled (a) for (b)) Let A = [[~ [1] / Total sales day wise = [[50, 60, 35], [40, 45, 50]] [[150],~ [1] / Total sales in two days = Rs 24,300 + Rs 22,875 = Rs 47,175 [0.5] / Profit = Rs 47,175 - Rs 35,000 = Rs 12,175. [0.5]
- 2025C-65BS-Q36A-iii · 2m · conf H · (iii) (a) Find the cost (in Rs) incurred by the NGO for village X. · LINES (iii)(a) AB = (15 10 25)[[100, 150], [150, 200], [110, 150]~ [1] / (iii)(a) AB = (15 10 25)[[100, 150], [150, 200], [110, 150]~ [0.5] / Cost incurred by the NGO for village X = Rs 5750 [0.5]
- 2025C-65BS-Q36B-iii · 2m · conf H · (iii) (b) Find the cost (in Rs) incurred by the NGO for village Y. · LINES (iii)(b) AB = (15 10 25)[[100, 150], [150, 200], [110, 150]~ [1] / (iii)(b) AB = (15 10 25)[[100, 150], [150, 200], [110, 150]~ [0.5] / Cost incurred by the NGO for village Y = Rs 8000 [0.5]
- 2024-6531-Q38B-iii · 2m · conf M [2 more] · (iii) (b) Had the amount of scholarship given to each girl child and meritorious student been interchanged, what would be the monthly expenditure incurred by the school ? · LINES (iii) (b) Required expenditure = Rs [30(3000) + 20(4000)] [1] / = Rs 1,70,000 [1]

### MA-03-008 · MCQ · Find an unknown entry from a matrix product equation (MCQ) · T-03-02 · 8 question(s)
skeleton: correct option from the key (1); no working is marked
- SQP2627-041-Q06 · 1m · conf H · If [1 x] [[1, 0], [0, 2]] [[4], [-1]] = O, then value of x is · OPTIONS A) -2 | B) -1 | C) 1 | D) 2
- 2025C-65S2-Q02 · 1m · conf H · If [[2x, 3]] [[x], [-8]] = 0, then the value of x is : · OPTIONS A) zero | B) 3 | C) 2 sqrt(3) | D) +/- 2 sqrt(3)
- 2025C-65S3-Q03 · 1m · conf H · If [[3x, 5]] . [[x], [-15]] = 0, then the value of x is : · OPTIONS A) zero | B) 5 | C) 2 sqrt(5) | D) +/- 5
- 2024-6541-Q05 · 1m · conf H · Given that [1 x] [[4, 0], [-2, 0]] = 0, the value of x is : · OPTIONS A) -4 | B) -2 | C) 2 | D) 4
- 2024-6543-Q05 · 1m · conf H · Let A = [[1, -1, 2], [0, 2, -3], [3, -2, 4]] and B = (1/3) (sic) [[-2, 0, 1], [9, 2, -3], [6, 1, lambda]]. If AB = I, then the value of lambda is : · OPTIONS A) -9/4 | B) -2 | C) -3/2 | D) 0
- 2024-6551-Q05 · 1m · conf H · If [x 2 0] [[5], [-1], [x]] = [3 1] [[-2], [x]], then value of x is : · OPTIONS A) -1 | B) 0 | C) 1 | D) 2
- 2023-6542-Q01 · 1m · conf H · If [[1, 1, 1], [0, 1, 1], [0, 0, 1]] [[x], [y], [z]] = [[6], [3], [2]], then the value of (2x + y - z) is : · OPTIONS A) 1 | B) 2 | C) 3 | D) 5
- 2023C-65C2-Q11 · 1m · conf H · If [[3, 2], [1, x]] [[x], [1]] = [[14], [8]], then x is : · OPTIONS A) 16/3 | B) -3 | C) -4 | D) 4

### MA-03-009 · NUM · Find whichever products of two matrices are defined and test invertibility · T-03-02 · 1 question(s)
skeleton: product A = PQ worked out (1); product B = QP worked out (1); |A| non-zero, so A is non-singular and its inverse exists, A^-1 = (1/|A|) adj A (1/2); |B| = 0, so B is singular and its inverse does not exist (1/2)
- SQP2627-041-Q26 · 3m · conf M · For two matrices, P = [[2, 0, 0], [0, 1, 2]] and Q = [[1, 0], [0, 2], [1, 0]], find PQ and QP, whichever is defined. Also, find the inverse of the product matrix, if it exists. · LINES (printed label 26(A)) Let A = PQ and B = QP. Then A = PQ = ~ [1] / B = QP = [[1, 0], [0, 2], [1, 0]] [[2, 0, 0], [0, 1, 2]] = ~ [1] / Here |A| = 4 != 0, so A is a non-singular matrix, hence its~ [0.5] / Here |B| = 0, so B is a singular matrix, hence its inverse ~ [0.5]

### MA-03-010 · MCQ · Find unknown entries of a symmetric matrix (MCQ) · T-03-03 · 5 question(s)
skeleton: correct option from the key (1); no working is marked
- SQP2627-041-Q04 · 1m · conf H · If A = [[2, 1, -2], [3a, 0, 4], [b, 2c, 1]] is a symmetric matrix, then value of sqrt(6a + 2b + 3c) is: · OPTIONS A) -2 | B) 2 | C) +/-2 | D) 4
- 2026-6521-Q03 · 1m · conf H [2 more] · If A = [[1, a, b], [-1, 2, c], [0, 5, 3]] is a symmetric matrix, then the value of 3a + b + c is · OPTIONS A) 2 | B) 6 | C) 4 | D) 0
- 2025-6521-Q04 · 1m · conf H · If A = [[1, 12, 4y], [6x, 5, 2x], [8x, 4, 6]] is a symmetric matrix, then (2x + y) is · OPTIONS A) -8 | B) 0 | C) 6 | D) 8
- 2023-6531-Q01 · 1m · conf H · If A = [[1, 4, x], [z, 2, y], [-3, -1, 3]] is a symmetric matrix, then the value of x + y + z is : · OPTIONS A) 10 | B) 6 | C) 8 | D) 0
- 2023-6553-Q02 · 1m · conf H · If A = [[5, x], [y, 0]] and A = A^T, where A^T is the transpose of the matrix A, then · OPTIONS A) x = 0, y = 5 | B) x = y | C) x + y = 5 | D) x = 5, y = 0

### MA-03-011 · APP · Write a matrix from data given in a situation · T-03-01 · 4 question(s)
skeleton: matrix with the data placed in the stated rows and columns (1)
- 2026C-65B7-Q36-i · 1m · conf H · (i) Write the matrix representing the sales of the two dealers in 2022 : [[-, -], [-, -]] (rows P, Q; columns A, B) · LINES (i) Matrix representing sales of two dealers in 2022 = S_1 ~ [1]
- 2026C-65B7-Q36-ii · 1m · conf H · (ii) Write the matrix representing the sales of the two dealers in 2023 : [[-, -], [-, -]] (rows P, Q; columns A, B) · LINES (ii) Matrix representing sales of two dealers in 2023 = S_2~ [1]
- 2025C-65BS-Q36-i · 1m · conf H · (i) Write A, the matrix for cost per visit/communication. · LINES (i) A = (15 10 25) [1]
- 2025C-65BS-Q36-ii · 1m · conf H · (ii) Write B, the matrix representing number of contacts in two villages, X and Y. · LINES (ii) B = [[100, 150], [150, 200], [110, 150]] [1]

### MA-03-012 · AR · Judge a claim about a type of matrix and its definition (A-R) · T-03-01 · 3 question(s)
skeleton: correct option from the key (1); no working is marked
- 2025-6521-Q19 · 1m · conf H [2 more] · Assertion (A): A = diag [3 5 2] is a scalar matrix of order 3 x 3. Reason (R): If a diagonal matrix has all non-zero elements equal, it is known as a scalar matrix. · OPTIONS 
- 2024-6531-Q19 · 1m · conf M [2 more] · Assertion (A): Every scalar matrix is a diagonal matrix. Reason (R): In a diagonal matrix, all the diagonal elements are 0. · OPTIONS 
- 2023-65B-Q19 · 1m · conf H · Assertion (A): Matrix A = [[0, -3, 5], [3, 0, -2], [-5, 2, 0]] is a skew-symmetric matrix. Reason (R): If A' = -A, then A is a skew-symmetric matrix. · OPTIONS 

### MA-03-013 · MCQ · Identify an order that a row or column matrix cannot have (MCQ) · T-03-01 · 2 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6511-Q02 · 1m · conf H · Which of the following cannot be the order of a row-matrix ? · OPTIONS A) 2 x 1 | B) 1 x 2 | C) 1 x 1 | D) 1 x n
- 2026-6512-Q13 · 1m · conf H · Which of the following cannot be an order of a column-matrix ? · OPTIONS A) 1 x 2 | B) 2 x 1 | C) 1 x 1 | D) m x 1, where m in N

### MA-03-014 · MCQ · Recall the defining condition or property of a type of matrix (MCQ) · T-03-01 · 4 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6513-Q06 · 1m · conf M · If A = [a_ij]_(3 x 3) is a scalar matrix then which of the following must be true ? · OPTIONS A) A must be a symmetric matrix. | B) A must be a skew-symmetric matrix. | C) A must be an identity matrix. | D) A must be a null~
- 2026-6553-Q02 · 1m · conf H · A matrix B = [b_ij]_(m x m) is said to be a diagonal matrix, if : · OPTIONS A) b_ij = 0, when i = j | B) b_ij = 1, when i = j | C) b_ij = 1, when i != j | D) b_ij = 0, when i != j
- 2024-6521-Q01 · 1m · conf M [2 more] · If the sum of all the elements of a 3 x 3 scalar matrix is 9, then the product of all its elements is : · OPTIONS A) 0 | B) 9 | C) 27 | D) 729
- 2024-6531-Q01 · 1m · conf H [2 more] · If A = [a_ij] is an identity matrix, then which of the following is true ? · OPTIONS A) a_ij = 0 if i = j; 1 if i != j | B) a_ij = 1, for all i, j | C) a_ij = 0, for all i, j | D) a_ij = 0 if i != j; 1 if i = j

### MA-03-015 · MCQ · Identify the type of a given matrix from its entries (MCQ) · T-03-01 · 7 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026C-65B7-Q03 · 1m · conf H · The matrix B = [[0, 0, 7], [0, 7, 0], [-7, 0, 0]] is a : · OPTIONS A) skew symmetric matrix | B) square matrix | C) identity matrix | D) diagonal matrix
- 2025-6541-Q10 · 1m · conf H [2 more] · The matrix [[0, 1, -2], [-1, 0, -7], [2, 7, 0]] is a : · OPTIONS A) diagonal matrix | B) symmetric matrix | C) skew symmetric matrix | D) scalar matrix
- 2025-6561-Q02 · 1m · conf H · If A = [[-1, 0, 0], [0, 3, 0], [0, 0, 5]], then A is a/an : · OPTIONS A) scalar matrix | B) identity matrix | C) symmetric matrix | D) skew-symmetric matrix
- 2025-6562-Q02 · 1m · conf H · If A = [[0, -3, 8], [3, 0, 5], [-8, -5, 0]], then A is a : · OPTIONS A) null matrix | B) symmetric matrix | C) skew-symmetric matrix | D) diagonal matrix
- 2025-6563-Q02 · 1m · conf H · If A = [[0, 0, -5], [0, 3, 0], [4.3, 0, 0]], then A is a : · OPTIONS A) skew-symmetric matrix | B) scalar matrix | C) diagonal matrix | D) square matrix
- 2025-6571-Q04 · 1m · conf H [2 more] · The matrix A = [[sqrt(3), 0, 0], [0, sqrt(2), 0], [0, 0, sqrt(5)]] is a/an : · OPTIONS A) scalar matrix | B) identity matrix | C) null matrix | D) symmetric matrix
- 2025C-65S3-Q02 · 1m · conf H · The matrix [[1, 0, 0], [0, 3, 0], [0, 0, 4]] is : · OPTIONS A) an identity matrix | B) a scalar matrix | C) a symmetric matrix | D) a skew-symmetric matrix

### MA-03-016 · MCQ · Count the possible matrices of an order with given entries (MCQ) · T-03-01 · 2 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-65B-Q02 · 1m · conf H · The number of all possible matrices of order 2 x 3 with each entry 1 or 2 is : · OPTIONS A) 16 | B) 81 | C) 64 | D) 32
- 2025-6571-Q03 · 1m · conf H [2 more] · What is the total number of possible matrices of order 3 x 3 with each entry as sqrt(2) or sqrt(3) ? · OPTIONS A) 9 | B) 512 | C) 615 | D) 64

### MA-03-017 · MCQ · Find unknowns by equating corresponding entries of matrices (MCQ) · T-03-01 · 10 question(s)
skeleton: correct option from the key (1); no working is marked
- 2025-6511-Q13 · 1m · conf M · If A = [[7, 0, x], [0, 7, 0], [0, 0, y]] is a scalar matrix, then y^x is equal to · OPTIONS A) 0 | B) 1 | C) 7 | D) +/-7
- 2025-6513-Q06 · 1m · conf H · If [[x + y, 3y], [3x, x + 3]] = [[9, 4x + y], [x + 6, y]], then (x - y) = ? · OPTIONS A) -7 | B) -3 | C) 3 | D) 7
- 2025-6571-Q07 · 1m · conf H [2 more] · If [[2x - 1, 3x], [0, y^2 - 1]] = [[x + 3, 12], [0, 35]], then the value of (x - y) is : · OPTIONS A) 2 or 10 | B) -2 or 10 | C) 2 or -10 | D) -2 or -10
- 2025-65B-Q03 · 1m · conf H · If A = [[x, 0, m], [y, z, 0], [0, 0, 6]] = 6I, where I is a unit matrix, then x + y + z + m is equal to · OPTIONS A) 18 | B) 12 | C) 6 | D) 2
- 2024-6511-Q05 · 1m · conf H [2 more] · If [[x + y, 2], [5, xy]] = [[6, 2], [5, 8]], then the value of (24/x + 24/y) is : · OPTIONS A) 7 | B) 6 | C) 8 | D) 18
- 2024-6541-Q01 · 1m · conf H [2 more] · If [[a, c, 0], [b, d, 0], [0, 0, 5]] is a scalar matrix, then the value of a + 2b + 3c + 4d is : · OPTIONS A) 0 | B) 5 | C) 10 | D) 25
- 2024-65B-Q01 · 1m · conf H · If A = [[cos x, -sin x], [sin x, cos x]], then the value of x, for which A is an identity matrix, is · OPTIONS A) pi/2 | B) pi | C) 0 | D) 3pi/2
- 2023-6541-Q01 · 1m · conf H [2 more] · If x [[1], [2]] + y [[2], [5]] = [[4], [9]], then : · OPTIONS A) x = 1, y = 2 | B) x = 2, y = 1 | C) x = 1, y = -1 | D) x = 3, y = 2
- 2023-65B-Q03 · 1m · conf H · If 2 [[1, 3], [0, x]] + [[y, 0], [1, 2]] = [[5, 6], [1, 8]], then 2x - y is equal to : · OPTIONS A) 3 | B) 13 | C) -3 | D) 0
- 2023C-65C3-Q14 · 1m · conf H · In the matrix equation [[x + y + z], [x + z], [y + 2z]] = [[3], [2], [-1]], the value of z is : · OPTIONS A) 1 | B) 2 | C) -1 | D) -2

### MA-03-018 · MCQ · Build a matrix or its transpose from an element rule (MCQ) · T-03-03 · 6 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6541-Q02 · 1m · conf H · If A = [a_ij] is a 2 x 2 matrix whose elements are given by a_ij = |i - 3j|/2, then A' is : · OPTIONS A) [[1, 5/2], [1/2, 2]] | B) [[1, 1/2], [5/2, 2]] | C) [[2, 5/2], [1/2, 1]] | D) [[2, 1/2], [5/2, 1]]
- 2026-6542-Q02 · 1m · conf H · Let A = [a_ij] be a 2 x 2 matrix whose elements are given by a_ij = (2i - j)^2/3. Then A' is : · OPTIONS A) [[1/3, 3], [0, 4/3]] | B) [[1/3, 0], [3, 4/3]] | C) [[4/3, 3], [0, 1/3]] | D) [[4/3, 0], [3, 1/3]]
- 2026-6543-Q02 · 1m · conf H · Let A = [a_ij] be a 2 x 2 matrix whose elements are given by a_ij = (i + 2j)^2/3. Then A' is given by : · OPTIONS A) [[12, 25/3], [16/3, 3]] | B) [[12, 16/3], [25/3, 3]] | C) [[3, 25/3], [16/3, 12]] | D) [[3, 16/3], [25/3, 12]]
- 2025-6512-Q13 · 1m · conf M · Let A = [a_ij] be a square matrix of order 3 such that a_ij = j^ - 2i^ (sic). Then which of the following is true ? · OPTIONS A) a_12 > 0 | B) all a_ij < 0 | C) a_13 + a_31 = -6 | D) a_23 > a_32
- 2024-6521-Q12 · 1m · conf H [1 more] · If A = [a_ij] be a 3 x 3 matrix, where a_ij = i - 3j, then which of the following is false ? · OPTIONS A) a_11 < 0 | B) a_12 + a_21 = -6 | C) a_13 > a_31 | D) a_31 = 0
- 2023-65B-Q02 · 1m · conf H · In a 3 x 3 matrix A = [a_ij] whose elements are given by a_ij = (1/2) |-3i + j|, the element a_31 is : · OPTIONS A) -4 | B) 5 | C) 4 | D) 8

### MA-03-019 · NUM · Find the product of two or three given matrices · T-03-02 · 2 question(s)
skeleton: each product worked row by column, a product of three taken two at a time (1 each); product matrix stated (1); a two-mark product: 1/2 for every two correct entries
- 2026C-65B7-Q21A · 2m · conf H · (a) Find the product [[2, 1], [3, 2], [-1, 1]] [[1, 0, 1], [-1, 2, 1]]. · LINES (a) [[2, 1], [3, 2], [-1, 1]] [[1, 0, 1], [-1, 2, 1]] = [[1~ [2]
- 2025-6562-Q26 · 3m · conf H · If A = [[1, -1, 0]], B = [[2, 0, 1], [-1, 3, 4], [0, 5, 1]] and C = [[2], [3], [4]], are three matrices, then find ABC. · LINES Required product = [2 + 1 + 0 0 - 3 + 0 1 - 4 + 0] [[2], [3~ [1] / = [3 -3 -3] [[2], [3], [4]] [1] / = [-15] [1]

### MA-03-020 · NUM · Find an unknown from a product of matrices equal to zero · T-03-02 · 1 question(s)
skeleton: inner product worked to a column matrix (1); product with the row matrix set equal to zero as an equation in the unknown (1); values of the unknown (1)
- 2025-6563-Q26 · 3m · conf H · Find the value of x, if [[1, x, 1]] [[1, 3, 2], [2, 5, 1], [15, 3, 2]] [[1], [2], [x]] = O. · LINES [[1, x, 1]] [[1, 3, 2], [2, 5, 1], [15, 3, 2]] [[1], [2], [~ [1] / x^2 + 16x + 28 = 0 [1] / => (x + 14)(x + 2) = 0 => x = -14, x = -2 [1]

### MA-03-021 · MCQ · Find a product of two matrices or one of its elements (MCQ) · T-03-02 · 4 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026C-6571-Q09 · 1m · conf H [2 more] · If A = [[1, -2, 3], [3, 2, -1]], B = [[2, 3], [-1, 2], [4, -5]] and C = [C_ij] = AB, then C_12 is : · OPTIONS A) 22 | B) -16 | C) 4 | D) 0
- 2023-6532-Q15 · 1m · conf M · If A = [[1, 0], [0, 0]] and B = [[1, 1], [0, 0]], then B'A' is equal to : · OPTIONS A) [[1, 1], [0, 0]] | B) [[1, 0], [1, 0]] | C) [[1, 1], [1, 1]] | D) [[0, 0], [0, 0]]
- 2023-6541-Q02 · 1m · conf H [1 more] · The product [[a, b], [-b, a]] [[a, -b], [b, a]] is equal to : · OPTIONS A) [[a^2 + b^2, 0], [0, a^2 + b^2]] | B) [[(a + b)^2, 0], [(a + b)^2, 0]] | C) [[a^2 + b^2, 0], [a^2 + b^2, 0]] | D) [[a, 0], [0,~
- 2023-6541-Q04 · 1m · conf M [2 more] · If a matrix A = [[1, 2, 3]], then the matrix AA' (where A' is the transpose of A) is : · OPTIONS A) 14 | B) [[1, 0, 0], [0, 2, 0], [0, 0, 3]] | C) [[1, 2, 3], [2, 3, 1], [3, 1, 2]] | D) [[14]]

### MA-03-022 · MCQ · Find an order or which products are defined from conformability (MCQ) · T-03-02 · 15 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6531-Q04 · 1m · conf H · If [[4], [1], [3]] A = [[-4, 8, 4], [-1, 2, 1], [-3, 6, 3]], then order of A must be · OPTIONS A) 3 x 1 | B) 1 x 3 | C) 1 x 1 | D) 3 x 3
- 2026-6532-Q15 · 1m · conf H · If a matrix B is such that B[[1, 2, 3]] = [[1, 2, 3], [0, 1, 1], [2, 0, 1]], then the order of matrix B is · OPTIONS A) 1 x 3 | B) 3 x 1 | C) 3 x 3 | D) 1 x 1
- 2026-6533-Q08 · 1m · conf H · If a matrix X is such that [[2, 1]] X = [[3, 4, 5]], then the order of matrix X is · OPTIONS A) 3 x 1 | B) 2 x 3 | C) 1 x 2 | D) 1 x 3
- 2026C-65B7-Q02 · 1m · conf H · If A = [[5, 4, 1]] [[1, 2, 3], [3, 0, 1], [1, 4, 5]] [[2], [0], [1]], then the order of A is : · OPTIONS A) 1 x 3 | B) 1 x 2 | C) 3 x 1 | D) 1 x 1
- 2025-6511-Q09 · 1m · conf H [1 more] · Let A = [[1, -2, -1], [0, 4, -1], [-3, 2, 1]], B = [[-2], [-5], [-7]], C = [[9, 8, 7]], which of the following is defined ? · OPTIONS A) Only AB | B) Only AC | C) Only BA | D) All AB, AC and BA
- 2025-6512-Q09 · 1m · conf M · Let A be a matrix of order m x n and B is a matrix such that A^T B and BA^T are defined. Then, the order of B is : · OPTIONS A) m x m | B) n x n | C) m x n | D) n x m
- 2025-6551-Q03 · 1m · conf H · If A = [[1, 2, 3], [-4, 3, 7]] and B = [[4, 3], [-1, 2], [0, 5]], then the correct statement is : · OPTIONS A) Only AB is defined. | B) Only BA is defined. | C) AB and BA, both are defined. | D) AB and BA, both are not defined.
- 2025-6561-Q01 · 1m · conf M [2 more] · Let both AB' and B'A be defined for matrices A and B. If order of A is n x m, then the order of B is : · OPTIONS A) n x n | B) n x m | C) m x m | D) m x n
- 2025-65B-Q04 · 1m · conf H · If B = [[23, 41, 57]] [[31, 42], [53, 64], [75, 86]], then the order of B is : · OPTIONS A) 3 x 2 | B) 2 x 2 | C) 1 x 3 | D) 1 x 2
- 2024-6513-Q06 · 1m · conf M · If matrices A and B are of order 1 x 3 and 3 x 1 respectively, then the order of A'B' is : · OPTIONS A) 1 x 1 | B) 3 x 1 | C) 1 x 3 | D) 3 x 3
- 2024-6552-Q05 · 1m · conf H · The product of matrix P and Q is equal to a diagonal matrix. If the order of matrix Q is 3 x 2, then order of matrix P is : · OPTIONS A) 2 x 2 | B) 3 x 3 | C) 2 x 3 | D) 3 x 2
- 2024C-65S1-Q03 · 1m · conf H [2 more] · If X, Y and XY are matrices of order 2 x 3, m x n and 2 x 5 respectively, then number of elements in matrix Y is : · OPTIONS A) 6 | B) 10 | C) 15 | D) 35
- 2023-6522-Q15 · 1m · conf H · If A is a 2 x 3 matrix such that AB and AB' both are defined, then order of the matrix B is · OPTIONS A) 2 x 2 | B) 2 x 1 | C) 3 x 2 | D) 3 x 3
- 2023-6543-Q01 · 1m · conf H · If A is a 3 x 4 matrix and B is a matrix such that A'B and AB' are both defined, then the order of the matrix B is : · OPTIONS A) 3 x 4 | B) 3 x 3 | C) 4 x 4 | D) 4 x 3
- 2023C-65BC-Q05 · 1m · conf H · If A is a 2 x 3 matrix and B is another matrix such that both A'B and BA' are defined, then order of B is : · OPTIONS A) 3 x 2 | B) 2 x 3 | C) 3 x 3 | D) 2 x 2

### MA-03-023 · MCQ · Find a matrix from a sum of matrices equal to zero (MCQ) · T-03-02 · 2 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6551-Q04 · 1m · conf H [2 more] · Let A = [[0, -3, 4], [1, 0, 2]] and B = [[-3, 0, 1], [2, 4, 0]]. If A + B + C = O, then matrix C is : · OPTIONS A) [[-3, -3, 5], [3, 4, 2]] | B) [[3, 3, 5], [-3, -4, -2]] | C) [[3, 3, -5], [-3, -4, -2]] | D) [[-3, -3, -5], [3, 4, 2]]
- 2023-6511-Q04 · 1m · conf H [2 more] · If A = [[3, 4], [5, 2]] and 2A + B is a null matrix, then B is equal to : · OPTIONS A) [[6, 8], [10, 4]] | B) [[-6, -8], [-10, -4]] | C) [[5, 8], [10, 3]] | D) [[-5, -8], [-10, -3]]

### MA-03-024 · NUM · Find the scalars for which a matrix satisfies a polynomial equation · T-03-02 · 3 question(s)
skeleton: square of the matrix worked out (1/2 to 1); substituted in the equation and both sides written as matrices with entries equated (1/2 to 1 1/2); value of each scalar, checked against the other entries where printed (1/2)
- 2026-65B-Q21A · 2m · conf H · (a) For the matrix A = [[3, 1], [2, 1]], find the numbers a and b so that A^2 + aA + bI = O. · LINES A^2 = [[3, 1], [2, 1]] [[3, 1], [2, 1]] = [[11, 4], [8, 3]] [0.5] / Now, A^2 + aA + bI = [[11, 4], [8, 3]] + [[3a, a], [2a, a]]~ [0.5] / => [[11 + 3a + b, 4 + a], [8 + 2a, 3 + a + b]] = [[0, 0], [~ [0.5] / Thus, a = -4, b = 1 [0.5]
- 2025-6543-Q21 · 2m · conf H · If A = [[2, -2], [-2, 2]] and A^2 = kA, then find the value of k. · LINES A = [[2, -2], [-2, 2]] => A^2 = [[8, -8], [-8, 8]] [1] / A^2 = kA => [[8, -8], [-8, 8]] = [[2k, -2k], [-2k, 2k]] [0.5] / => k = 4 [0.5]
- 2025-6573-Q22 · 2m · conf H · If A = [[1, 0], [-1, 5]], then find the value of K if A^2 = 6A + KI_2, where I_2 is an identity matrix. · LINES A^2 = 6A + KI_2 => [[1, 0], [-6, 25]] = [[6 + K, 0], [-6, 3~ [1.5] / => 6 + K = 1 => K = -5, also satisfies 30 + K = 25. [0.5]

### MA-03-025 · MCQ · Find an unknown or a relation from a matrix power equation (MCQ) · T-03-02 · 4 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6551-Q01 · 1m · conf H · If matrix A = [[-p, q], [r, p]] is such that A^2 = I, then : · OPTIONS A) 1 + p^2 + qr = 0 | B) 1 - p^2 - qr = 0 | C) 1 - p^2 + qr = 0 | D) 1 + p^2 - qr = 0
- 2024-6521-Q17 · 1m · conf M [1 more] · If F(x) = [[cos x, -sin x, 0], [sin x, cos x, 0], [0, 0, 1]] and [F(x)]^2 = F(kx), then the value of k is : · OPTIONS A) 1 | B) 2 | C) 0 | D) -2
- 2024-6553-Q05 · 1m · conf H · If A = [[x, 0], [1, 1]] and B = [[4, 0], [-1, 1]], then value of x for which A^2 = B is : · OPTIONS A) -2 | B) 2 | C) 2 or -2 | D) 4
- 2023-6551-Q04 · 1m · conf H [1 more] · If A = [[1, 0], [2, 1]], B = [[x, 0], [1, 1]] and A = B^2, then x equals · OPTIONS A) +/-1 | B) -1 | C) 1 | D) 2

### MA-03-026 · MCQ · Compute a power or polynomial of a given matrix (MCQ) · T-03-02 · 6 question(s)
skeleton: correct option from the key (1); no working is marked
- 2025-6551-Q01 · 1m · conf H [2 more] · If A = [[5, 0, 0], [0, 5, 0], [0, 0, 5]], then A^3 is : · OPTIONS A) 3 [[5, 0, 0], [0, 5, 0], [0, 0, 5]] | B) [[125, 0, 0], [0, 125, 0], [0, 0, 125]] | C) [[15, 0, 0], [0, 15, 0], [0, 0, 15]] | D~
- 2025C-65S1-Q01 · 1m · conf H · If the matrix A = [a_ij]_(2x2) is such that a_ij = {1, if i != j; 0, if i = j}, then A + A^2 is equal to : · OPTIONS A) [[1, 0], [0, 1]] | B) [[0, 1], [1, 0]] | C) [[1, 1], [1, 1]] | D) [[0, 0], [0, 0]]
- 2024-6541-Q03 · 1m · conf M [2 more] · If A = [[2, 1], [-4, -2]], then the value of I - A + A^2 - A^3 + ... is : · OPTIONS A) [[-1, -1], [4, 3]] | B) [[3, 1], [-4, -1]] | C) [[0, 0], [0, 0]] | D) [[1, 0], [0, 1]]
- 2024-6551-Q06 · 1m · conf H [2 more] · Find the matrix A^2, where A = [a_ij] is a 2 x 2 matrix whose elements are given by a_ij = maximum (i, j) - minimum (i, j) : · OPTIONS A) [[0, 0], [0, 0]] | B) [[0, 1], [1, 0]] | C) [[1, 0], [0, 1]] | D) [[1, 1], [1, 1]]
- 2023-6521-Q01 · 1m · conf H · If A = [[0, 1], [0, 0]], then A^2023 is equal to · OPTIONS A) [[0, 1], [0, 0]] | B) [[0, 2023], [0, 0]] | C) [[0, 0], [0, 0]] | D) [[2023, 0], [0, 2023]]
- 2023-6552-Q04 · 1m · conf M · If A = [a_ij] is a square matrix of order 2 such that a_ij = {1, when i != j; 0, when i = j}, then A^2 is · OPTIONS A) [[1, 0], [1, 0]] | B) [[1, 1], [0, 0]] | C) [[1, 1], [1, 0]] | D) [[1, 0], [0, 1]]

### MA-03-027 · MCQ · Simplify a matrix expression using a given product relation (MCQ) · T-03-02 · 4 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6531-Q05 · 1m · conf H [2 more] · If a square matrix A is such that A^2 = A and (I - A)^3 = xA + I, then value of x must be · OPTIONS A) 7 | B) 5 | C) -7 | D) -1
- 2026-6551-Q02 · 1m · conf H · If A is a square matrix such that A^2 = A, then (A - I)^3 - A is equal to : · OPTIONS A) I | B) -I | C) A | D) A^2
- 2025-6541-Q02 · 1m · conf H [2 more] · If A and B are square matrices of same order such that AB = A and BA = B, then A^2 + B^2 is equal to : · OPTIONS A) A + B | B) BA | C) 2 (A + B) | D) 2BA
- 2023-6541-Q03 · 1m · conf H [1 more] · If A is a square matrix and A^2 = A, then (I + A)^2 - 3A is equal to : · OPTIONS A) I | B) A | C) 2A | D) 3I

### MA-03-028 · MCQ · Decide whether a matrix expression is symmetric or skew symmetric (MCQ) · T-03-03 · 14 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6511-Q06 · 1m · conf H · If A and B are skew symmetric matrices of same order, then which of the following matrices is also skew symmetric ? · OPTIONS A) AB | B) AB + BA | C) (A + B)^2 | D) A - B
- 2026-6512-Q17 · 1m · conf H · If A and B are symmetric matrices of same order, then which of the following matrices is a skew-symmetric matrix ? · OPTIONS A) A^2 + B^2 | B) A^2 - B^2 | C) AB + BA | D) AB - BA
- 2026-6513-Q10 · 1m · conf H · If A and B are symmetric matrics (sic) of same order, then (AB - BA) is a · OPTIONS A) Zero matrix | B) Identity matrix | C) Symmetric matrix | D) Skew symmetric matrix
- 2026-6531-Q03 · 1m · conf H [2 more] · If A and B are skew-symmetric matrices of same order, then AB' + BA' is a/an · OPTIONS A) symmetric matrix | B) skew-symmetric matrix | C) null matrix | D) identity matrix
- 2026-6552-Q02 · 1m · conf H · If A is a symmetric matrix, then for any matrix B of order same as A, BAB' is a/an : · OPTIONS A) Skew symmetric matrix | B) Identity matrix | C) Symmetric matrix | D) Null matrix
- 2026-6553-Q01 · 1m · conf H · For any square matrix A with real entries, if A + A' is a symmetric matrix then : · OPTIONS A) (A - A') cannot be a skew symmetric matrix | B) (A - A') is a skew symmetric matrix | C) A is always a symmetric matrix | D) A~
- 2026C-6571-Q02 · 1m · conf H [2 more] · If A is a square matrix, then which of the following is not true ? · OPTIONS A) A + A' is a symmetric matrix | B) AA' and A'A are symmetric matrices | C) A + A' is a skew symmetric matrix | D) A - A' is a s~
- 2025-6521-Q08 · 1m · conf M [2 more] · Which of the following can be both a symmetric and skew-symmetric matrix ? · OPTIONS A) Unit Matrix | B) Diagonal Matrix | C) Null Matrix | D) Row Matrix
- 2025-6523-Q04 · 1m · conf H · If A and B are square matrices of same order, then (AB^T - BA^T) is a · OPTIONS A) symmetric matrix | B) skew-symmetric matrix | C) null matrix | D) unit matrix
- 2025-6552-Q08 · 1m · conf M · If a matrix A is both symmetric and skew-symmetric, then A is a : · OPTIONS A) diagonal matrix | B) zero matrix | C) non-singular matrix | D) scalar matrix
- 2025-6561-Q04 · 1m · conf H [2 more] · Sum of two skew-symmetric matrices of same order is always a/an : · OPTIONS A) skew-symmetric matrix | B) symmetric matrix | C) null matrix | D) identity matrix
- 2024-6531-Q12 · 1m · conf H [1 more] · If A and B are two skew symmetric matrices, then (AB + BA) is : · OPTIONS A) a skew symmetric matrix | B) a symmetric matrix | C) a null matrix | D) an identity matrix
- 2024-6532-Q07 · 1m · conf H · For any square matrix A, (A - A') is always · OPTIONS A) an identity matrix | B) a null matrix | C) a skew symmetric matrix | D) a symmetric matrix
- 2023-6531-Q03 · 1m · conf M [2 more] · A and B are skew-symmetric matrices of same order. AB is symmetric, if : · OPTIONS A) AB = O | B) AB = -BA | C) AB = BA | D) BA = O

### MA-03-029 · MCQ · Find unknown entries of a skew symmetric matrix (MCQ) · T-03-03 · 4 question(s)
skeleton: correct option from the key (1); no working is marked
- 2025C-65BS-Q04 · 1m · conf H · For a skew-symmetric matrix A = [[0, 7, -4], [r, p, 5], [q, -5, 0]], the value of p + q - r is : · OPTIONS A) 11 | B) -3 | C) -11 | D) 3
- 2024-6551-Q02 · 1m · conf H · If A = [[a, c, -1], [b, 0, 5], [1, -5, 0]] is a skew-symmetric matrix, then the value of 2a - (b + c) is : · OPTIONS A) 0 | B) 1 | C) -10 | D) 10
- 2024-65B-Q02 · 1m · conf H · If the matrix A = [[0, 5, -7], [a, 0, 3], [b, -3, 0]] is a skew-symmetric matrix, then the values of 'a' and 'b' are : · OPTIONS A) a = 5, b = 3 | B) a = 5, b = -7 | C) a = -5, b = -7 | D) a = -5, b = 7
- 2023C-65BC-Q02 · 1m · conf H · If the matrix [[0, 3, 5], [k + 1, 0, 4], [-5, k, 0]] is a skew symmetric matrix, then the value of k is : · OPTIONS A) 4 | B) 2 | C) -2 | D) -4

### MA-03-030 · MCQ · Identify the true or false properties of the transpose (MCQ) · T-03-03 · 2 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6511-Q03 · 1m · conf H [2 more] · Which of the following properties is/are true for two matrices of suitable orders ? (i) (A + B)' = A' + B' (ii) (A - B)' = B' - A' (iii) (AB)' = A'B' (iv) (kAB)' = kB'A' (k is a scalar) · OPTIONS A) (i) only | B) (i), (ii) and (iii) | C) (i) and (ii) | D) (i) and (iv)
- 2025-6553-Q08 · 1m · conf H · Let A and B be two matrices of suitable orders. Then, which of the following is not correct ? · OPTIONS A) (A')' = A | B) (kA)' = kA', k is a scalar | C) (A' + B')' = A + B | D) (AB)' = A'B'

### MA-03-031 · MCQ · Find an angle from a matrix plus its transpose (MCQ) · T-03-03 · 9 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6521-Q04 · 1m · conf H · If A = [[cos x, -sin x], [sin x, cos x]] and A + A' = I, then the value of x in [0, pi/2] is · OPTIONS A) 0 | B) pi/4 | C) pi/3 | D) pi/2
- 2026-6522-Q15 · 1m · conf H · If A = [[(1/2) cos x, -sin x], [sin x, (1/2) cos x]] and A + A' = I, then value of x in [-pi/2, pi/2] is · OPTIONS A) pi/2 | B) pi/3 | C) 0 | D) -pi/2
- 2026-6523-Q08 · 1m · conf H · If A = [[tan x, cot x], [-cot x, tan x]] and A + A' = 2I, then value of x in [0, pi/2] is · OPTIONS A) 0 | B) pi/3 | C) pi/4 | D) pi/2
- 2026-6552-Q01 · 1m · conf H · If A = [[sin theta, cos theta], [-cos theta, sin theta]] and A + A' = I, then theta is equal to : · OPTIONS A) 0 | B) pi/6 | C) pi/3 | D) pi
- 2026-65B-Q03 · 1m · conf H · If A = [[cos 2alpha, -sin 2alpha], [sin 2alpha, cos 2alpha]], then A + A' = I, if alpha is equal to : · OPTIONS A) pi/3 | B) pi/6 | C) pi/2 | D) 3*pi/2
- 2026C-6571-Q01 · 1m · conf H [2 more] · If A = [[cos theta, sin theta], [-sin theta, cos theta]] satisfies A' + A = I, then the value of theta is : · OPTIONS A) pi/6 | B) pi/3 | C) 2*pi/3 | D) 5*pi/6
- 2024-6523-Q05 · 1m · conf H · If for the matrix A = [[tan x, 1], [-1, tan x]], A + A' = 2 sqrt(3) I, then the value of x in [0, pi/2] is : · OPTIONS A) 0 | B) pi/4 | C) pi/3 | D) pi/6
- 2023-6531-Q04 · 1m · conf H [2 more] · For what value of x in [0, pi/2], is A + A' = sqrt(3) I, where A = [[cos x, sin x], [-sin x, cos x]] ? · OPTIONS A) pi/3 | B) pi/6 | C) 0 | D) pi/2
- 2023C-65BC-Q04 · 1m · conf H · If A = [[cos alpha, -sin alpha], [sin alpha, cos alpha]] and A + A' = I, then the value of alpha is : · OPTIONS A) pi/6 | B) pi/3 | C) pi/2 | D) pi/4

### MA-03-032 · NUM · Find a difference of matrices given through their transposes · T-03-03 · 1 question(s)
skeleton: transpose of the given matrix written and set in the subtraction (1); difference matrix (1)
- 2026C-65B7-Q21B · 2m · conf H · (b) If A' = [[2, 4], [3, 6], [1, 5]] and B = [[1, 1, 2], [-1, 3, 2]], then find A' - B'. · LINES (b) A' - B' = [[2, 4], [3, 6], [1, 5]] - [[1, -1], [1, 3], ~ [1] / = [[1, 5], [2, 3], [-1, 3]] [1]

### MA-03-033 · AR · Judge a claim that matrix products need not commute (A-R) · T-03-04 · 1 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6541-Q19 · 1m · conf H [2 more] · Assertion (A): If A and B are two square matrices such that AB and BA are defined, then it is not necessary that AB = BA. Reason (R): Product of two diagonal matrices of same order is commutative. · OPTIONS 

### MA-03-034 · MCQ · Expand or simplify a matrix expression without assuming commutativity (MCQ) · T-03-04 · 7 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6521-Q02 · 1m · conf H [2 more] · If A and B are square matrices of same order, then which of the following statements is/are always true ? (i) (A + B) (A - B) = A^2 - B^2 (ii) AB = BA (iii) (A + B)^2 = A^2 + AB + BA + B^2 (iv) AB = 0 => A = 0 or B = 0 · OPTIONS A) Only (i) and (iii) | B) Only (ii) and (iii) | C) Only (iii) | D) Only (iii) and (iv)
- 2025-6521-Q10 · 1m · conf H [2 more] · Four friends Abhay, Bina, Chhaya and Devesh were asked to simplify 4 AB + 3(AB + BA) - 4 BA, where A and B are both matrices of order 2 x 2. It is known that A != B != I and A^-1 != B. Their answers are given as : Abhay : 6 AB Bina : 7 AB - BA Chhaya : 8 AB Devesh : 7 BA - AB Who answered it correc~ · OPTIONS A) Abhay | B) Bina | C) Chhaya | D) Devesh
- 2025-6521-Q17 · 1m · conf H [2 more] · If A and B are square matrices of order m such that A^2 - B^2 = (A - B) (A + B), then which of the following is always correct ? · OPTIONS A) A = B | B) AB = BA | C) A = 0 or B = 0 | D) A = I or B = I
- 2025-6552-Q03 · 1m · conf H · If A and B are two square matrices of the same order, then (A + B)(A - B) is equal to : · OPTIONS A) A^2 - AB + BA - B^2 | B) A^2 + AB - BA - B^2 | C) A^2 - AB - BA - B^2 | D) A^2 - B^2 + AB + BA
- 2025-65B-Q05 · 1m · conf H · If A and B are square matrices of the same order, then (A - B)^2 = ? · OPTIONS A) A^2 - 2AB + B^2 | B) A^2 - AB - BA + B^2 | C) A^2 - 2BA + B^2 | D) A^2 - AB + BA + B^2
- 2024-6511-Q18 · 1m · conf H [1 more] · If A and B are two non-zero square matrices of same order such that (A + B)^2 = A^2 + B^2, then : · OPTIONS A) AB = O | B) AB = -BA | C) BA = O | D) AB = BA
- 2023-6533-Q10 · 1m · conf H · A and B are square matrices of same order. If (A + B)^2 = A^2 + B^2, then : · OPTIONS A) AB = BA | B) AB = -BA | C) AB = O | D) BA = O

### MA-03-035 · MCQ · Find the inverse from a polynomial relation of a matrix (MCQ) · T-03-05 · 4 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6531-Q02 · 1m · conf H [2 more] · If A^2 = 4A + 3I and A^-1 = xA + yI, then the value of (x + y) is · OPTIONS A) -1 | B) 1 | C) 5/3 | D) 7
- 2025C-65S1-Q04 · 1m · conf H [1 more] · For a non-singular matrix X, if X^2 = I, then X^-1 is equal to : · OPTIONS A) X | B) X^2 | C) I | D) O
- 2023-6511-Q01 · 1m · conf H [2 more] · If for a square matrix A, A^2 - 3A + I = O and A^-1 = xA + yI, then the value of x + y is : · OPTIONS A) -2 | B) 2 | C) 3 | D) -3
- 2023-6551-Q03 · 1m · conf H [1 more] · If for a square matrix A, A^2 - A + I = O, then A^-1 equals · OPTIONS A) A | B) A + I | C) I - A | D) A - I

### MA-03-036 · MCQ · Find the inverse of a scalar multiple of a matrix (MCQ) · T-03-05 · 2 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6521-Q05 · 1m · conf H [2 more] · For a square matrix A, (3A)^-1 = · OPTIONS A) 3A^-1 | B) 9A^-1 | C) (1/3)A^-1 | D) (1/9)A^-1
- 2024C-65S1-Q02 · 1m · conf H [2 more] · For two matrices A and B, given that A^-1 = (1/4) B, then inverse of (4A) is : · OPTIONS A) 4B | B) B | C) (1/4) B | D) (1/16) B

### MA-03-037 · MCQ · Find the inverse of a diagonal matrix (MCQ) · T-03-05 · 1 question(s)
skeleton: correct option from the key (1); no working is marked
- 2025-6511-Q01 · 1m · conf H [2 more] · If A = [[-1, 0, 0], [0, 1, 0], [0, 0, 1]], then A^-1 is · OPTIONS A) [[-1, 0, 0], [0, -1, 0], [0, 0, -1]] | B) [[1, 0, 0], [0, -1, 0], [0, 0, -1]] | C) [[-1, 0, 0], [0, -1, 0], [0, 0, 1]] | D) [[~

### MA-03-038 · NUM · Find unknown entries of a matrix and its inverse from their product · T-03-05 · 1 question(s)
skeleton: relation that the matrix times its inverse is the identity (1); product of the two matrices worked out and set equal to I (1 1/2); corresponding entries equated and solved for the unknowns (1 each pair, 2 in all); required expression evaluated (1/2)
- 2024-6511-Q32B · 5m · conf H [2 more] · (b) If A = [[-1, a, 2], [1, 2, x], [3, 1, 1]] and A^-1 = [[1, -1, 1], [-8, 7, -5], [b, y, 3]], find the value of (a + x) - (b + y). · LINES AA^-1 = I [1] / [[-1, a, 2], [1, 2, x], [3, 1, 1]][[1, -1, 1], [-8, 7, -5],~ [1.5] / -5 + b = 0 => b = 5, 5 - 5a = 0 => a = 1 [1] / 4 + y = 0 => y = -4, 3x - 9 = 0 => x = 3 [1] / therefore (a + x) - (b + y) = (1 + 3) - (5 - 4) = 3 [0.5]

### MA-03-039 · PRF · Show a power of a matrix equals its inverse · T-03-05 · 1 question(s)
skeleton: the claim reduced to a power of the matrix equal to I (1 1/2); that power found as the product of the given square with itself and shown equal to I (1 1/2)
- 2024C-65S1-Q26B · 3m · conf H [2 more] · (b) Given a square matrix A of order 3 such that A^2 = [[3, -4, 4], [0, -1, 0], [-2, 2, -3]], show that A^3 = A^-1. · LINES (b) A^3 = A^-1 <=> A^4 = I [1.5] / A^4 = A^2 A^2 = [[3, -4, 4], [0, -1, 0], [-2, 2, -3]] [[3, ~ [1.5]

### MA-03-040 · MCQ · Count the possible orders of a matrix (MCQ) · T-03-01 · 1 question(s)
skeleton: correct option from the key (1); no working is marked
- 2024-6511-Q02 · 1m · conf H [2 more] · If a matrix has 36 elements, the number of possible orders it can have, is : · OPTIONS A) 13 | B) 3 | C) 5 | D) 9

### MA-03-041 · MCQ · Count special matrices of an order with given entries (MCQ) · T-03-01 · 2 question(s)
skeleton: correct option from the key (1); no working is marked
- 2024-6522-Q06 · 1m · conf M · The number of all scalar matrices of order 3, with each entry -1, 0 or 1, is : · OPTIONS A) 1 | B) 3 | C) 2 | D) 3^9
- 2023-6523-Q10 · 1m · conf M · Number of symmetric matrices of order 3 x 3 with each entry 1 or - 1 is · OPTIONS A) 512 | B) 64 | C) 8 | D) 4

### MA-03-042 · MCQ · Find a scalar for which a matrix satisfies a polynomial equation (MCQ) · T-03-02 · 4 question(s)
skeleton: correct option from the key (1); no working is marked
- 2024-6542-Q05 · 1m · conf H · If A = [[1, 3], [3, 4]] and A^2 - kA - 5I = O, then the value of k is : · OPTIONS A) 3 | B) 5 | C) 7 | D) 9
- 2024-6543-Q04 · 1m · conf H · If A = [[3, 1], [-1, 2]] and A^2 + 7I = kA, then the value of k is : · OPTIONS A) 1 | B) 2 | C) 5 | D) 7
- 2023-6511-Q14 · 1m · conf M [2 more] · If A = [[0, 1], [-1, 0]] and (3I + 4A) (3I - 4A) = x^2 I, then the value(s) x is/are : · OPTIONS A) +/- sqrt(7) | B) 0 | C) +/- 5 | D) 25
- 2023C-65C1-Q10 · 1m · conf H [2 more] · If matrix A = [[1, -1], [-1, 1]] and A^2 = kA, then the value of k is : · OPTIONS A) 1 | B) -2 | C) 2 | D) -1

### MA-03-043 · MCQ · Find an unknown matrix from a product equation (MCQ) · T-03-02 · 2 question(s)
skeleton: correct option from the key (1); no working is marked
- 2024-65B-Q04 · 1m · conf H · If [[8, 14], [9, 7]] = [[1, 2], [3, 1]] X, then matrix X is : · OPTIONS A) [[3, 7], [2, 0]] | B) [[2, 0], [7, 3]] | C) [[2, 0], [3, 7]] | D) [[2, 0], [-3, 7]]
- 2023C-65C1-Q15 · 1m · conf H [2 more] · It is given that X [[3, 2], [1, -1]] = [[4, 1], [2, 3]]. Then matrix X is : · OPTIONS A) [[1, 0], [0, 1]] | B) [[0, -1], [1, 1]] | C) [[1, 1], [1, -1]] | D) [[1, -1], [1, -1]]

### MA-03-044 · AR · Judge a claim about the symmetry of a matrix expression (A-R) · T-03-03 · 1 question(s)
skeleton: correct option from the key (1); no working is marked
- 2024-6521-Q19 · 1m · conf H [2 more] · Assertion (A): For any symmetric matrix A, B'AB is a skew-symmetric matrix. Reason (R): A square matrix P is skew-symmetric if P' = -P. · OPTIONS 

### MA-03-045 · PRF · Show a cubic polynomial in a square matrix is the zero matrix · T-03-02 · 2 question(s)
skeleton: square of the matrix found (1 to 1 1/2); cube of the matrix found (1 to 1 1/2); the powers and the multiples of the matrix and of I substituted (1/2 to 1); the zero matrix obtained (1/2 to 1)
- 2023-6531-Q34A · 5m · conf H [2 more] · (a) If A = [[1, 0, 2], [0, 2, 1], [2, 0, 3]], then show that A^3 - 6A^2 + 7A + 2 I = O. · LINES (a) getting, A^2 = [[5, 0, 8], [2, 4, 5], [8, 0, 13]] [1.5] / getting, A^3 = [[21, 0, 34], [12, 8, 23], [34, 0, 55]] [1.5] / therefore A^3 - 6A^2 + 7A + 2I = [[21, 0, 34], [12, 8, 23],~ [1] / = [[0, 0, 0], [0, 0, 0], [0, 0, 0]] = O [1]
- 2023-6551-Q26 · 3m · conf H · If A = [[1, 2, 3], [3, -2, 1], [4, 2, 1]], then show that A^3 - 23A - 40I = O. · LINES Getting A^2 = [[19, 4, 8], [1, 12, 8], [14, 6, 15]] [1] / Getting A^3 = [[63, 46, 69], [69, -6, 23], [92, 46, 63]] [1] / A^3 - 23A - 40I = [[63, 46, 69], [69, -6, 23], [92, 46, 63]~ [0.5] / = [[0, 0, 0], [0, 0, 0], [0, 0, 0]] = O [0.5]

### MA-03-046 · PRF · Prove a product of angle matrices gives the difference angle matrix · T-03-02 · 2 question(s)
skeleton: the matrix with the negative angle written and the product set up (1); the product multiplied out entry by entry (2); entries simplified with the compound angle formulas (1 1/2); shown equal to the right side (1/2)
- 2023-6521-Q32B · 5m · conf H [1 more] · (b) If f(alpha) = [[cos alpha, -sin alpha, 0], [sin alpha, cos alpha, 0], [0, 0, 1]], prove that f(alpha).f(-beta) = f(alpha - beta) · LINES Or: (b) LHS = f(alpha) f(-beta) = [[cos alpha, -sin alpha, ~ [1] / = [[cos alpha cos beta + sin alpha sin beta, cos alpha sin ~ [2] / = [[cos(alpha - beta), -sin(alpha - beta), 0], [sin(alpha -~ [1.5] / = f(alpha - beta) = RHS [0.5]
- 2023-6522-Q35B · 5m · conf H · (b) If f(alpha) = [[cos alpha, -sin alpha, 0], [sin alpha, cos alpha, 0], [0, 0, 1]], then prove that f(alpha).f(-beta) = f(alpha - beta) · LINES Or: (b) LHS = f(alpha) f(-beta) = [[cos alpha, -sin alpha, ~ [1] / = [[cos alpha cos beta + sin alpha sin beta, cos alpha sin ~ [2] / = [[cos(alpha - beta), -sin(alpha - beta), 0], [sin(alpha -~ [1.5] / = f(alpha - beta) = RHS [0.5]

### MA-03-047 · MCQ · Find the symmetric or skew symmetric part of a matrix (MCQ) · T-03-03 · 1 question(s)
skeleton: correct option from the key (1); no working is marked
- 2023-6521-Q02 · 1m · conf H [2 more] · If [[2, 0], [5, 4]] = P + Q, where P is a symmetric and Q is a skew symmetric matrix, then Q is equal to · OPTIONS A) [[2, 5/2], [5/2, 4]] | B) [[0, -5/2], [5/2, 0]] | C) [[0, 5/2], [-5/2, 0]] | D) [[2, -5/2], [5/2, 4]]
