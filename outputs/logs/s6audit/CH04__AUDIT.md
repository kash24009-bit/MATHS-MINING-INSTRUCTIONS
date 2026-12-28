# CH04 · audit sheet · mat_audit.py

## 1 Questions asked more than once in this chapter (letters and digits compared)
- 2026-6541-Q37A-iii 2023-6551-Q37A-III: MA-04-004 | MA-04-004 · (iii) (a) Find A^-1.
- 2023-6551-Q37-II 2023C-65BC-Q36A-iii: MA-04-043 | MA-04-043 · (II) Find |A|.

## 2 Raised by earlier readers (rule each one)

## 3 Codes used once, and look-alike names (mat_s6.py review)
- once: MA-04-001 NUM · Find the unknown values that make a determinant of order three zero · 2026-6511-Q33B
- once: MA-04-002 NUM · Find the area of a triangle using determinants · 2023-6552-Q26-d1
- once: MA-04-006 CON · Use the determinant to decide when a system has a unique solution · 2025-6542-Q21
- once: MA-04-007 PRF · Verify a result about the adjoint or inverse of a matrix · 2026-65B-Q32B
- once: MA-04-009 APP · Write a situation as a matrix equation and find the adjoint · SQP2627-041-Q38-i
- once: MA-04-016 NUM · Find the determinant of a scalar multiple of a product of matrices · 2025-6541-Q21
- once: MA-04-017 NUM · Expand a symbolic determinant and deduce a relation from it · 2026-6521-Q32B
- once: MA-04-027 NUM · Find an unknown matrix from a matrix equation with products · 2026-6531-Q34B
- once: MA-04-028 PRF · Prove the inverse of a scalar multiple and use it · 2025-6541-Q32
- once: MA-04-033 MCQ · Identify the correct condition for consistency of a system (MCQ) · 2025-6513-Q11
- once: MA-04-034 AR · Judge a claim on the range of a trigonometric determinant (A-R) · 2024-6511-Q19
- once: MA-04-036 MCQ · Use a two by two matrix equal to its adjoint (MCQ) · 2024-6531-Q03
- once: MA-04-037 MCQ · Find the inverse of a diagonal matrix (MCQ) · 2024-6531-Q18
- once: MA-04-038 MCQ · Find an unknown entry of a given inverse matrix (MCQ) · 2024-6551-Q04
- once: MA-04-040 NUM · Find an unknown matrix from a product equation and its inverse · 2024C-65S1-Q26A
- once: MA-04-041 PRF · Prove a trigonometric matrix identity with a transpose and an inverse · 2024-6521-Q34B
- once: MA-04-042 PRF · Show a trigonometric determinant is independent of the angle · 2023-6553-Q26
- once: MA-04-044 NUM · Find the adjoint of the coefficient matrix of a situation · 2023C-65BC-Q36B-iii
- once: MA-04-046 MCQ · Find the minor of a given element of a determinant (MCQ) · 2023-65B-Q05
- look-alike: MA-04-009 'Write a situation as a matrix equation and find the adjoint' · MA-04-029 'Write the equations of a situation as a matrix equation' (1 and 7 uses)
- look-alike: MA-04-010 'Find the determinant of the adjoint of a matrix product (MCQ)' · MA-04-015 'Find the determinant of a scalar multiple or product of matrices (MCQ)' (7 and 10 uses)
- look-alike: MA-04-010 'Find the determinant of the adjoint of a matrix product (MCQ)' · MA-04-024 'Find a determinant involving the inverse of a matrix (MCQ)' (7 and 5 uses)
- look-alike: MA-04-021 'Find the cofactor of a given element of a determinant (MCQ)' · MA-04-046 'Find the minor of a given element of a determinant (MCQ)' (2 and 1 uses)
- look-alike: MA-04-024 'Find a determinant involving the inverse of a matrix (MCQ)' · MA-04-037 'Find the inverse of a diagonal matrix (MCQ)' (5 and 1 uses)
- look-alike: MA-04-043 'Find the determinant of the coefficient matrix of a situation' · MA-04-044 'Find the adjoint of the coefficient matrix of a situation' (2 and 1 uses)

## 4 Every code with every question on it (newest first; marks; [n more sets] = shuffles)

### MA-04-001 · NUM · Find the unknown values that make a determinant of order three zero · T-04-01 · 1 question(s)
skeleton: matrix singular, so its determinant set equal to zero (1); determinant expanded to an equation in the unknown (1); equation reduced to one trigonometric function (1); factorised (1); values of the unknown in the stated interval (1)
- 2026-6511-Q33B · 5m · conf H [2 more] · If [[3, -1, sin 3x], [-7, 4, cos 2x], [-11, 7, 2]] is a singular matrix, then find all values of x where x in [0, pi/2]. · LINES Given matrix is singular, hence, its determinant = 0, i.e.,~ [1] / => 2cos 2x + sin 3x = 2 [1] / => 4sin^3 x + 4sin^2 x - 3sin x = 0 [1] / => sin x(4sin^2 x + 4sin x - 3) = 0 => sin x(2sin x - 1)(2s~ [1] / Solving to get x = 0, pi/6 [1]

### MA-04-002 · NUM · Find the area of a triangle using determinants · T-04-02 · 1 question(s)
skeleton: area written as half the determinant of the vertices (1); value of the area (1/2)
- 2023-6552-Q26-d1 · 3m · conf H · Using determinants, find the area of triangle PQR with vertices P(3, 1), Q(9, 3) and R(5, 7). Also, find the equation of line PQ using determinants. · LINES Area = (1/2) det[[3, 1, 1], [9, 3, 1], [5, 7, 1]] [1] / = (1/2) {3(-4) - 1(4) + 1(48)} = 16 sq. unit [0.5]

### MA-04-004 · NUM · Find the adjoint and inverse of a square matrix · T-04-04 · 3 question(s)
skeleton: inverse written as the adjoint divided by the determinant (1 1/2 to 2; 1 for any four correct entries where printed); where asked, the formula X = A^-1 B (1/2)
- 2026-6541-Q37A-iii · 2m · conf H [2 more] · (iii) (a) Find A^-1. · LINES (iii) (a) A^-1 = (1/|A|)(adj A) = (1/(-8)) [[20, -8, 4], [-~ [2]
- 2025-6561-Q36A-iii · 2m · conf M [2 more] · (iii) (a) Find A^-1, if possible, and write the formula to find X. · LINES (iii) (a) A^-1 = adjA/|A| = (1/50)[[0, -5, 10], [30, 0, -20~ [1.5] / X = A^-1 B [0.5]
- 2023-6551-Q37A-III · 4m · conf H [2 more] · (III) Find A^-1. · LINES (III) adj (A) = [[-2, -5, 3], [-10, 19, -7], [8, -13, -1]]'~ [1] / => A^-1 = (1/(-22)) [[-2, -10, 8], [-5, 19, -13], [3, -7, -~ [1]

### MA-04-005 · APP · Solve a system of linear equations using the inverse of a matrix · T-04-05 · 3 question(s)
skeleton: solution X = A^-1 B written as (1/|A|) adj A times B and multiplied out to the value of each unknown (1); each unknown stated as the quantity asked, with its unit, in context (1)
- SQP2627-041-Q38-ii · 2m · conf M · (ii) Using inverse of the matrix, calculate the price of each fruit per kg. · LINES Unique solution of the system is given by X = A^-1 B = (1/2~ [1] / So the price of Apples, Oranges and Pomegranate are respect~ [1]
- 2024-6531-Q38A-iii · 2m · conf H [2 more] · (iii) (a) Find the number of scholarships of each kind given by the school, using matrices. · LINES (iii) (a) Let A = [[1, 1], [3, 4]], X = [[x], [y]], B = [[5~ [0.5] / X = [[4, -1], [-3, 1]] [[50], [180]] = [[20], [30]] [1] / => x = 20, y = 30 [0.5]
- 2024C-65S1-Q38-ii · 4m · conf H [2 more] · (ii) Find the dimensions of the plot of land by matrix method. · LINES (ii) The system of linear equations can be written in matri~ [0.5] / => [[x], [y]] = [[1, -1], [1, -2]]^-1 [[50], [0]] = -[[-2, ~ [1] / x = 100m, y = 50m [0.5]

### MA-04-006 · CON · Use the determinant to decide when a system has a unique solution · T-04-05 · 1 question(s)
skeleton: condition that the determinant of the coefficient matrix is non-zero for a unique solution (1); value of the unknown excluded (1)
- 2025-6542-Q21 · 2m · conf H · Using matrices and determinants, find the value(s) of k for which the pair of equations 5x - ky = 2; 7x - 5y = 3 has a unique solution. · LINES For unique solution, det[[5, -k], [7, -5]] != 0 [1] / => -25 + 7k != 0 => k != 25/7 or R - {25/7} [1]

### MA-04-007 · PRF · Verify a result about the adjoint or inverse of a matrix · T-04-04 · 1 question(s)
skeleton: product of the matrices and its inverse (2); inverse of each matrix (2); product of the inverses in reverse order worked out and shown equal (1)
- 2026-65B-Q32B · 5m · conf H · (b) If A = [[3, 2], [7, 5]], B = [[6, 7], [8, 9]], then show that (AB)^-1 = B^-1 A^-1. · LINES AB = [[34, 39], [82, 94]] => (AB)^-1 = (1/-2) [[94, -39], [~ [2] / Now, A^-1 = [[5, -2], [-7, 3]] & B^-1 = (1/-2) [[9, -7], [-~ [2] / Thus, B^-1 A^-1 = (1/-2) [[9, -7], [-8, 6]] [[5, -2], [-7, ~ [1]

### MA-04-008 · APP · Form and solve linear equations from a word problem · T-04-05 · 8 question(s)
skeleton: unknowns defined and the equations formed from the situation (1 to 1 1/2); equations written as AX = B (1/2 to 1); determinant shown non-zero, so the inverse exists (1/2 to 1); adjoint and inverse (1 1/2 to 2); X = A^-1 B multiplied out and each quantity stated in context (1)
- 2026-6531-Q34A · 5m · conf H [2 more] · (a) On the inauguration day of a new showroom, a lucky draw was organized and some vouchers of Rs 1,000 and Rs 500 were given to the lucky draw winners. [figure] A total of 60 vouchers were given on the day. The number of Rs 1,000 vouchers added to 3 times the number of Rs 500 vouchers, gives 100. ~ · LINES Let, number of Rs 1000 vouchers = x and number of Rs 500 vo~ [1] / In matrix form, [[1, 1], [1, 3]] [[x], [y]] = [[60], [100]]~ [1] / |A| = 2; Since |A| != 0 => A is an invertible matrix. [0.5] / adj A = [[3, -1], [-1, 1]] and A^-1 = (1/2) [[3, -1], [-1, ~ [1.5] / By eq. (1), [[x], [y]] = (1/2) [[3, -1], [-1, 1]] [[60], [1~ [1]
- 2026-6551-Q32 · 5m · conf H · A man goes to buy fruits from the market. The shopkeeper informs him that 4 apples, 3 oranges and 2 bananas cost Rs 60; 2 apples, 4 oranges and 6 bananas cost Rs 90; whereas 6 apples, 2 oranges and 3 bananas cost Rs 70. Using matrix method, find the cost of one fruit of each kind. · LINES Let cost of one apple, one orange, one banana be Rs x, Rs y~ [1] / Let A = [[4, 3, 2], [2, 4, 6], [6, 2, 3]], X = [[x], [y], [~ [1] / System becomes AX = B. So, X = A^-1 B; adj A = [[0, -5, 10]~ [1.5] / A^-1 = (1/50) [[0, -5, 10], [30, 0, -20], [-20, 10, 10]] [0.5] / X = (1/50) [[0, -5, 10], [30, 0, -20], [-20, 10, 10]] [[60]~ [1]
- 2026-6552-Q32 · 5m · conf H · Find cost (per kg) of each fertilizer A, B and C that the farmer needs to buy, such that 1 kg each of fertilizer A and C added to 2 kg of B costs him Rs 400. Also, cost of each kg of fertilizer B and C added together is equal to cost of 1 kg of fertilizer A. However, cost of 3 kg of fertilizer B ad~ · LINES Let cost of one Kg of fertilizers A, B and C be Rs x, Rs y ~ [1] / Let A = [[1, 2, 1], [-1, 1, 1], [1, -3, 1]], X = [[x], [y],~ [1] / System becomes AX = B. So, X = A^-1 B; adj A = [[4, -5, 1],~ [1.5] / A^-1 = (1/10) [[4, -5, 1], [2, 0, -2], [2, 5, 3]] [0.5] / X = (1/10) [[4, -5, 1], [2, 0, -2], [2, 5, 3]] [[400], [0],~ [1]
- 2026-6553-Q32 · 5m · conf H · Three students A, B and C go to a book-store to buy art books, story books and puzzle solving books. A buys one of each type of book for a total of Rs 21. B buys 4 art books, 3 story books and 2 puzzle solving books for Rs 60. C buys 6 art books, 2 story books and 3 puzzle solving books and pays Rs~ · LINES Let cost of one art book, one story book, one puzzle solvin~ [1] / Let A = [[1, 1, 1], [4, 3, 2], [6, 2, 3]], X = [[x], [y], [~ [1] / System becomes AX = B. So, X = A^-1 B; adj A = [[5, -1, -1]~ [1.5] / A^-1 = (1/(-5)) [[5, -1, -1], [0, -3, 2], [-10, 4, -1]] [0.5] / X = (1/(-5)) [[5, -1, -1], [0, -3, 2], [-10, 4, -1]] [[21],~ [1]
- 2025-6511-Q35 · 5m · conf H [2 more] · A school wants to allocate students into three clubs : Sports, Music and Drama, under following conditions : - The number of students in Sports club should be equal to the sum of the number of students in Music and Drama club. - The number of students in Music club should be 20 more than half the n~ · LINES Let x, y and z be the no. of students allocated to Sports, ~ [1.5] / Given equations can be written as AX = B where, A = [[1, -1~ [0.5] / |A| = -4 != 0 => A^-1 exists. [0.5] / adj A = [[-2, 0, -2], [-1, 2, -1], [3, -2, -1]] [1] / A^-1 = (1/|A|) x adj A = (1/4) [[2, 0, 2], [1, -2, 1], [-3,~ [0.5] / X = A^-1 B = (1/4) [[2, 0, 2], [1, -2, 1], [-3, 2, 1]] [[0]~ [1]
- 2025-6551-Q33 · 5m · conf H · A furniture workshop produces three types of furniture - chairs, tables and beds each day. On a particular day the total number of furniture pieces produced is 45. It was also found that production of beds exceeds that of chairs by 8, while the total production of beds and chairs together is twice ~ · LINES Let the numbers of chairs, tables and beds produced be x, y~ [1.5] / Let A = [[1, 1, 1], [-1, 0, 1], [1, -2, 1]], X = [[x], [y],~ [0.5] / AX = B => X = A^-1 B [0.5] / adj(A) = [[2, -3, 1], [2, 0, -2], [2, 3, 1]]; A^-1 = (1/6)[~ [1.5] / Therefore [[x], [y], [z]] = (1/6)[[2, -3, 1], [2, 0, -2], [~ [1]
- 2025-6552-Q33 · 5m · conf H · An amount of Rs 10,000 is put into three investments at the rate of 10%, 12% and 15% per annum. The combined annual income of all three investments is Rs 1,310, however the combined annual income of the first and the second investments is Rs 190 short of the income from the third. Use matrix method~ · LINES Let x, y and z (in Rs) be three investment amounts. Then x ~ [1.5] / Let A = [[1, 1, 1], [10, 12, 15], [-10, -12, 15]], X = [[x]~ [0.5] / Therefore A^-1 exists [0.5] / AX = B => X = A^-1 B; adj(A) = [[360, -27, 3], [-300, 25, -~ [1.5] / Therefore [[x], [y], [z]] = (1/60)[[360, -27, 3], [-300, 25~ [1]
- 2025-6553-Q33 · 5m · conf H · Three students run on a racing track such that their speeds add up to 6 km/h. However, double the speed of the third runner added to the speed of the first results in 7 km/h. If thrice the speed of the first runner is added to the original speeds of the other two, the result is 12 km/h. Using matri~ · LINES Let original speed of three runners be x, y and z respectiv~ [1.5] / Let A = [[1, 1, 1], [1, 0, 2], [3, 1, 1]], X = [[x], [y], [~ [0.5] / AX = B => X = A^-1 B [0.5] / adj(A) = [[-2, 0, 2], [5, -2, -1], [1, 2, -1]]; A^-1 = (1/4~ [1.5] / Therefore [[x], [y], [z]] = (1/4)[[-2, 0, 2], [5, -2, -1], ~ [1]

### MA-04-009 · APP · Write a situation as a matrix equation and find the adjoint · T-04-04 · 1 question(s)
skeleton: unknowns defined and the equations written as AX = B with A, X and B shown (1); |A| found non-zero, so the system is consistent with a unique solution, and adj A written out (1)
- SQP2627-041-Q38-i · 2m · conf M · (i) Write the matrix form of the equations involved in this situation and find the adjoint of the coefficient matrix involved. · LINES Taking price of each kg of apples, oranges and pomegranate ~ [1] / Here |A| = 25 != 0, so the system is consistent and has uni~ [1]

### MA-04-010 · MCQ · Find the determinant of the adjoint of a matrix product (MCQ) · T-04-04 · 7 question(s)
skeleton: correct option from the key (1); no working is marked
- SQP2627-041-Q05 · 1m · conf H · If P and Q are matrices of same order such that P = [[2, 1], [0, 1]], |Q| = 3, then find |adj(PQ)| · OPTIONS A) -3 | B) 1 | C) 6 | D) 36
- 2025-6511-Q06 · 1m · conf M · If A is a square matrix of order 2 such that det (A) = 4, then det (4 adj A) is equal to : · OPTIONS A) 16 | B) 64 | C) 256 | D) 512
- 2025-6571-Q06 · 1m · conf H [2 more] · Let A be a square matrix of order 3. If |A| = 5, then |adj A| is : · OPTIONS A) 5 | B) 125 | C) 25 | D) -5
- 2025C-65S3-Q06 · 1m · conf H · If A = [[2, 3], [1, 4]], then the value of |adj A| is : · OPTIONS A) 5 | B) 25 | C) -5 | D) -25
- 2024-6551-Q03 · 1m · conf M [2 more] · If A is a square matrix of order 3 such that the value of |adj.A| = 8, then the value of |A^T| is : · OPTIONS A) sqrt(2) | B) -sqrt(2) | C) 8 | D) 2 sqrt(2)
- 2023-6511-Q03 · 1m · conf H [2 more] · Let A be a 3 x 3 matrix such that |adj A| = 64. Then |A| is equal to : · OPTIONS A) 8 only | B) -8 only | C) 64 | D) 8 or -8
- 2023C-65C1-Q01 · 1m · conf H [2 more] · If A is a square matrix of order 3 and |A| = 6, then the value of |adj A| is : · OPTIONS A) 6 | B) 36 | C) 27 | D) 216

### MA-04-011 · AR · Judge a claim that a skew symmetric determinant is zero (A-R) · T-04-01 · 2 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026C-65B7-Q19 · 1m · conf H · Assertion (A): If A is a skew symmetric matrix of order 3, then |A| = 0. Reason (R): If A is a square matrix of order 2, then |A| = |A'|. · OPTIONS 
- 2025C-65BS-Q19 · 1m · conf H · Assertion (A): If A is a skew-symmetric matrix of order 3, then |A| = 0. Reason (R): If A is a square matrix of order 3, then |A| = |A'|. · OPTIONS 

### MA-04-012 · MCQ · Use the zero determinant of an odd order skew symmetric matrix (MCQ) · T-04-01 · 2 question(s)
skeleton: correct option from the key (1); no working is marked
- 2025-6522-Q04 · 1m · conf H · Let P be a skew-symmetric matrix of order 3. If det(P) = alpha, then (2025)^alpha is · OPTIONS A) 0 | B) 1 | C) 2025 | D) (2025)^3
- 2023-6532-Q02 · 1m · conf H · Let A be a skew-symmetric matrix of order 3. If |A| = x, then (2023)^x is equal to : · OPTIONS A) 2023 | B) 1/2023 | C) (2023)^2 | D) 1

### MA-04-013 · MCQ · Find an unknown that gives a determinant a stated value (MCQ) · T-04-01 · 16 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6511-Q05 · 1m · conf H [2 more] · One of the values of x for which det[[cos x, sin x], [-cos x, sin x]] = 1 is · OPTIONS A) 0 | B) pi/4 | C) pi/3 | D) pi/2
- 2026-6521-Q06 · 1m · conf H [2 more] · If det[[-1, -2, 5], [-2, a, -1], [0, 4, 2a]] = -86, then the sum of all possible values of a is · OPTIONS A) 4 | B) 5 | C) -4 | D) 9
- 2026C-6571-Q03 · 1m · conf H [2 more] · If det[[3x, x + 2], [3(x - 1), x - 2]] = det[[1, 5], [3, 3]], then the value of x is : · OPTIONS A) 2 | B) 1/3 | C) 5 | D) 3
- 2026C-65B7-Q01 · 1m · conf H · If det[[3, x, -4], [5, -6, 0], [-7, 8, 1]] = 0, then the value of x is : · OPTIONS A) 2 | B) -2 | C) -26/5 | D) 26/5
- 2025-6542-Q07 · 1m · conf H · If det[[-1, 2, 4], [1, x, 1], [0, 3, 3x]] = -57, the product of the possible values of x is : · OPTIONS A) -24 | B) -16 | C) 16 | D) 24
- 2025-6551-Q04 · 1m · conf H [2 more] · If det[[2x, 5], [12, x]] = det[[6, -5], [4, 3]], then the value of x is : · OPTIONS A) 3 | B) 7 | C) +/- 7 | D) +/- 3
- 2025-6551-Q08 · 1m · conf H · If [[4 + x, x - 1], [-2, 3]] is a singular matrix, then the value of x is : · OPTIONS A) 0 | B) 1 | C) -2 | D) -4
- 2025-65B-Q06 · 1m · conf H · If det[[5, 3, -1], [-7, x, 2], [9, 6, -2]] = 0, then the value of x is · OPTIONS A) 0 | B) 9 | C) -6 | D) 6
- 2025C-65BS-Q05 · 1m · conf H · If det[[x + 1, x - 1], [x - 3, x + 2]] = det[[5, 5], [3, 7]], then the value of x is : · OPTIONS A) 4 | B) 3 | C) 6 | D) 2
- 2024-6531-Q13 · 1m · conf H [1 more] · If det[[1, 3, 1], [k, 0, 1], [0, 0, 1]] = +/- 6, then the value of k is : · OPTIONS A) 2 | B) -2 | C) +/- 2 | D) -/+ 2
- 2024-6553-Q02 · 1m · conf M · For the matrix A = [[2, -1, 1], [lambda, 2, 0], [1, -2, 3]] to be invertible, the value of lambda is : · OPTIONS A) 0 | B) 10 | C) R - {10} | D) R - {-10}
- 2024-65B-Q03 · 1m · conf H · If det[[x + 2, x - 4], [x - 2, x + 3]] = det[[6, -2], [1, 3]], then the value of x is : · OPTIONS A) 1 | B) 2 | C) -2 | D) -1
- 2023-6513-Q11 · 1m · conf H · If [[x, 2], [3, x - 1]] is a singular matrix, then the product of all possible values of x is : · OPTIONS A) 6 | B) -6 | C) 0 | D) -7
- 2023-6521-Q03 · 1m · conf H [2 more] · If [[1, 2, 1], [2, 3, 1], [3, a, 1]] is non-singular matrix and a in A, then the set A is · OPTIONS A) R | B) {0} | C) {4} | D) R - {4}
- 2023-6551-Q05 · 1m · conf H [1 more] · If det[[alpha, 3, 4], [1, 2, 1], [1, 4, 1]] = 0, then the value of alpha is · OPTIONS A) 1 | B) 2 | C) 3 | D) 4
- 2023C-65C1-Q07 · 1m · conf H [1 more] · For which value of x, are the determinants det[[2x, -3], [5, x]] and det[[10, 1], [-3, 2]] equal ? · OPTIONS A) +/- 3 | B) -3 | C) +/- 2 | D) 2

### MA-04-014 · MCQ · Evaluate a given determinant or compare two determinants (MCQ) · T-04-01 · 10 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6511-Q04 · 1m · conf H [2 more] · If Delta_1 = det[[1, 0, 0], [0, 2, 0], [0, 0, 3]] and Delta_2 = det[[0, 2, 0], [1, 0, 0], [0, 0, 6]], then · OPTIONS A) Delta_1 = 2 Delta_2 | B) Delta_2 = -2 Delta_1 | C) Delta_1 = Delta_2 | D) Delta_2 = -Delta_1
- 2025-6551-Q06 · 1m · conf H [2 more] · If A = [a_ij] is a 3 x 3 diagonal matrix such that a_11 = 1, a_22 = 5 and a_33 = -2, then |A| is : · OPTIONS A) 0 | B) -10 | C) 10 | D) 1
- 2025C-65S1-Q03 · 1m · conf H [1 more] · The value of the determinant det[[cos 75 deg, sin 75 deg], [sin 15 deg, cos 15 deg]] is : · OPTIONS A) 1 | B) zero | C) 1/2 | D) sqrt(3)/2
- 2024-6511-Q12 · 1m · conf H [1 more] · det[[x + 1, x - 1], [x^2 + x + 1, x^2 - x + 1]] is equal to : · OPTIONS A) 2x^3 | B) 2 | C) 0 | D) 2x^3 - 2
- 2024-6521-Q03 · 1m · conf M [2 more] · If det[[-a, b, c], [a, -b, c], [a, b, -c]] = kabc, then the value of k is : · OPTIONS A) 0 | B) 1 | C) 2 | D) 4
- 2024-6533-Q01 · 1m · conf H · The value of det[[8, 2, 7], [12, 3, 5], [16, 4, 3]] is : · OPTIONS A) 0 | B) 2 | C) 7 | D) -2
- 2023-6541-Q05 · 1m · conf H · The value of det[[x + y, y + z, z + x], [z, x, y], [1, 1, 1]] is · OPTIONS A) 0 | B) 1 | C) x + y + z | D) 2(x + y + z)
- 2023-6542-Q05 · 1m · conf H · The value of the determinant det[[2, 7, 1], [1, 1, 1], [10, 8, 1]] is : · OPTIONS A) 47 | B) -79 | C) 49 | D) -51
- 2023-6552-Q05 · 1m · conf H · The value of the determinant det[[6, 0, -1], [2, 1, 4], [1, 1, 3]] is · OPTIONS A) 10 | B) 8 | C) 7 | D) -7
- 2023C-65BC-Q03 · 1m · conf H · If A = [[4, -3], [9, -3]], then |A| is equal to : · OPTIONS A) 15 | B) -42 | C) 0 | D) 25

### MA-04-015 · MCQ · Find the determinant of a scalar multiple or product of matrices (MCQ) · T-04-01 · 10 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026C-6571-Q08 · 1m · conf H [2 more] · If A and B are square matrices of order 3 such that |A| = 4 and |B| = 7, then |2AB| is : · OPTIONS A) 112 | B) 56 | C) 28 | D) 224
- 2025-6541-Q07 · 1m · conf H · If M and N are square matrices of order 3 such that det (M) = m and MN = mI, then det (N) is equal to : · OPTIONS A) -1 | B) 1 | C) -m^2 | D) m^2
- 2025-6553-Q03 · 1m · conf H · If A = kB, where A and B are two square matrices of order n and k is a scalar, then : · OPTIONS A) |A| = k|B| | B) |A| = k^n|B| | C) |A| = k + |B| | D) |A| = |B|^k
- 2025-6571-Q05 · 1m · conf H [2 more] · If A and B are two square matrices each of order 3 with |A| = 3 and |B| = 5, then |2AB| is : · OPTIONS A) 30 | B) 120 | C) 15 | D) 225
- 2025C-65BS-Q02 · 1m · conf M · If A = [[x, 3], [3, x]] and |A^3| = 343, then x is : · OPTIONS A) +/- 7 | B) +/- 4 | C) +/- 3 | D) +/- 5
- 2025C-65BS-Q03 · 1m · conf H · If A and B are square matrices both of order 3, such that |A| = -3 and |B| = 2, then |2AB| is equal to : · OPTIONS A) 48 | B) -48 | C) -24 | D) -12
- 2025C-65S3-Q04 · 1m · conf H · If A = [[1, 2], [4, 2]] and |3A| = k|A|, then the value of k is : · OPTIONS A) 3 | B) 9 | C) 6 | D) 27
- 2024-6552-Q02 · 1m · conf H · If A is a square matrix of order 2 and |A| = -2, then value of |5A'| is : · OPTIONS A) -50 | B) -10 | C) 10 | D) 50
- 2024C-65S2-Q01 · 1m · conf H · If A and B are two square matrices of order 2 and |A| = 2 and |B| = 5, then |-3AB| is : · OPTIONS A) -90 | B) -30 | C) 30 | D) 90
- 2023-6521-Q04 · 1m · conf H [2 more] · If |A| = |kA|, where A is a square matrix of order 2, then sum of all possible values of k is · OPTIONS A) 1 | B) -1 | C) 2 | D) 0

### MA-04-016 · NUM · Find the determinant of a scalar multiple of a product of matrices · T-04-01 · 1 question(s)
skeleton: rule for the determinant of a scalar multiple of a product, with the scalar raised to the order (1); value (1)
- 2025-6541-Q21 · 2m · conf H · Let A and B be two square matrices of order 3 such that det (A) = 3 and det (B) = -4. Find the value of det (-6AB). · LINES |-6AB| = (-6)^3 |A||B| [1] / = -216 x 3 x (-4) = 2592 [1]

### MA-04-017 · NUM · Expand a symbolic determinant and deduce a relation from it · T-04-01 · 1 question(s)
skeleton: determinant expanded along a row (2); value simplified in terms of the letters (1); determinant set equal to zero to give a relation (1); relation divided through to the required result (1)
- 2026-6521-Q32B · 5m · conf H [2 more] · Obtain the value of Delta = det[[1 + x, 1, 1], [1, 1 + y, 1], [1, 1, 1 + z]] in terms of x, y and z. Further, if Delta = 0 and x, y, z are non-zero real numbers, prove that x^-1 + y^-1 + z^-1 = -1. · LINES Delta = det[[1 + x, 1, 1], [1, 1 + y, 1], [1, 1, 1 + z]] = ~ [2] / = (1 + x)(1 + z + y + yz - 1) - z - y = xy + yz + zx + xyz [1] / Delta = 0 => xy + yz + zx + xyz = 0 => yz + zx + xy = -xyz [1] / Dividing both sides by xyz, x^-1 + y^-1 + z^-1 = -1 [1]

### MA-04-018 · MCQ · Find an unknown vertex from the area of a triangle (MCQ) · T-04-02 · 5 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6551-Q07 · 1m · conf H [2 more] · If the area of Delta ABC with vertices A(3, 1), B(-2, 1) and C(0, k) is 5 sq. units, then values of k are : · OPTIONS A) 3, 1 | B) -1, 3 | C) -1, 2 | D) 0, 2
- 2026-65B-Q04 · 1m · conf H · If the area of a triangle is 15 sq. units with vertices (3, -7), (6, 3) and (k, 3), then the value(s) of k is/are : · OPTIONS A) 3 | B) 9 | C) -9, -3 | D) 9, 3
- 2025C-65S2-Q04 · 1m · conf H · The area of a triangle with vertices (3, 0), (0, k) and (-3, 0) is 9 sq units. The value of k is : · OPTIONS A) 9 | B) -9 | C) 3 | D) 6
- 2025C-65S3-Q05 · 1m · conf H · The area of a triangle with vertices (4, -1), (1, k) and (-2, -1) is 9 sq units. The value of k is : · OPTIONS A) 8 | B) -8 | C) 2 | D) 6
- 2023-6543-Q02 · 1m · conf H · If the area of a triangle with vertices (2, -6), (5, 4) and (k, 4) is 35 sq units, then k is · OPTIONS A) 12 | B) -2 | C) -12, -2 | D) 12, -2

### MA-04-019 · MCQ · Find an unknown that makes three points collinear (MCQ) · T-04-02 · 2 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6541-Q04 · 1m · conf H [2 more] · If points (2, 3), (0, 4) and (p, 2) are collinear, then the value of p is : · OPTIONS A) 4/7 | B) -3/7 | C) 4 | D) -4
- 2024-65B-Q12 · 1m · conf H · If the points A(3, -2), B(k, 2) and C(8, 8) are collinear, then the value of k is : · OPTIONS A) 2 | B) -3 | C) 5 | D) -4

### MA-04-020 · NUM · Find the equation of a line through two points using determinants · T-04-02 · 2 question(s)
skeleton: general point taken on the line and the determinant of the three points set equal to zero (1); equation of the line (1)
- 2026-65B-Q21B · 2m · conf H · (b) Find the equation of line joining the points (-1, -1) and (1, 3), using determinants. · LINES Let (x, y) be a point on the given line, so equation of lin~ [1] / Thus, -2x + y - 1 = 0 required equation of line. [1]
- 2023-6552-Q26-d2 · 3m · conf H · Using determinants, find the area of triangle PQR with vertices P(3, 1), Q(9, 3) and R(5, 7). Also, find the equation of line PQ using determinants. · LINES Equation of PQ is det[[x, y, 1], [3, 1, 1], [9, 3, 1]] = 0 [1] / -2x + 6y = 0 or x - 3y = 0 [0.5]

### MA-04-021 · MCQ · Find the cofactor of a given element of a determinant (MCQ) · T-04-03 · 2 question(s)
skeleton: correct option from the key (1); no working is marked
- 2025C-65S1-Q05 · 1m · conf H · The cofactor of the element a_32 in the determinant Delta = det[[1, 2, 3], [2, 3, 1], [3, 1, 2]] is : · OPTIONS A) +/- 5 | B) -5 | C) 5 | D) 0
- 2023C-65C1-Q08 · 1m · conf H [1 more] · The value of the cofactor of the element of second row and third column in the matrix [[4, 3, 2], [2, -1, 0], [1, 2, 3]] is : · OPTIONS A) 5 | B) -5 | C) -11 | D) 11

### MA-04-022 · NUM · Find the determinant and decide whether the inverse exists · T-04-04 · 3 question(s)
skeleton: determinant found and shown non-zero, so the inverse exists (1)
- 2026-6541-Q37-ii · 1m · conf H [2 more] · (ii) Find if A^-1 exists. Justify your answer. · LINES (ii) |A| = -8 != 0, so A^-1 exists. [1]
- 2025-6561-Q36-ii · 1m · conf H [2 more] · (ii) Find |A| and confirm if it is possible to find A^-1. · LINES (ii) |A| = 50 != 0, hence A^-1 exists [1]
- 2024-6531-Q38-ii · 1m · conf M [2 more] · (ii) Check whether the system of matrix equations so obtained is consistent or not. · LINES (ii) det[[1, 1], [3, 4]] = 1 != 0 therefore system is consi~ [1]

### MA-04-023 · MCQ · Use A times adj A equals the determinant times I (MCQ) · T-04-04 · 8 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6531-Q06 · 1m · conf H · If B(adj B) = [[1/3, 0, 0], [0, 1/3, 0], [0, 0, 1/3]], then the value of det (B^-1) = · OPTIONS A) 1/3 | B) 1/9 | C) 3 | D) 9
- 2026-6532-Q17 · 1m · conf H · If A(adj A) = [[2026, 0, 0], [0, 2026, 0], [0, 0, 2026]], then the value of |adj A| is equal to · OPTIONS A) 2026 | B) (2026)^-1 | C) (2026)^-2 | D) (2026)^2
- 2026-6533-Q10 · 1m · conf H · If A(adj A) = [[3, 0, 0], [0, 3, 0], [0, 0, 3]], then the value of |2A| is · OPTIONS A) 6 | B) 54 | C) 12 | D) 24
- 2025C-65BS-Q06 · 1m · conf H · If A is a square matrix of order 3 such that A(adj A) = 7 I, then |adj A| is equal to : · OPTIONS A) 1 | B) 343 | C) 7 | D) 49
- 2025C-65S1-Q06 · 1m · conf M [1 more] · If A is an identity matrix of order n, then A (Adj A) is a/an : · OPTIONS A) identity matrix | B) row matrix | C) zero matrix | D) skew symmetric matrix
- 2024-6541-Q04 · 1m · conf M · If A = [[-2, 0, 0], [1, 2, 3], [5, 1, -1]], then the value of | A (adj. A) | is : · OPTIONS A) 100 I | B) 10 I | C) 10 | D) 1000
- 2024C-65S1-Q01 · 1m · conf M · If A = [[0, 1, -1], [1, 2, 1], [0, 3, -2]], then the value of |A adj (A)| is : · OPTIONS A) -1 | B) 1 | C) 2 | D) 3
- 2023-6531-Q02 · 1m · conf H [2 more] · If A . (adj A) = [[3, 0, 0], [0, 3, 0], [0, 0, 3]], then the value of |A| + |adj A| is equal to : · OPTIONS A) 12 | B) 9 | C) 3 | D) 27

### MA-04-024 · MCQ · Find a determinant involving the inverse of a matrix (MCQ) · T-04-04 · 5 question(s)
skeleton: correct option from the key (1); no working is marked
- 2025-6512-Q06 · 1m · conf H · If A is a square matrix of order 3 such that det(A) = 9, then det(9 A^-1) is equal to · OPTIONS A) 9 | B) 9^2 | C) 9^3 | D) 9^4
- 2025-6543-Q07 · 1m · conf H · If A and B are invertible matrices of order 3 x 3 such that det (A) = 4 and det [(AB)^-1] = 1/20, then det (B) is equal to : · OPTIONS A) 1/20 | B) 1/5 | C) 20 | D) 5
- 2024C-65S3-Q01 · 1m · conf H · If A = [[1, 3, 3], [1, 3, 4], [1, 4, 3]], then the value of det (A^-1) is : · OPTIONS A) -1 | B) 1 | C) 0 | D) 2
- 2023-6511-Q02 · 1m · conf H · If |A| = 2, where A is a 2 x 2 matrix, then |4A^-1| equals : · OPTIONS A) 4 | B) 2 | C) 8 | D) 1/32
- 2023-6512-Q16 · 1m · conf H · If |A^-1/2| = 1/(k |A|), where A is a 3 x 3 matrix, then the value of k is : · OPTIONS A) 1/8 | B) 8 | C) 2 | D) 1/2

### MA-04-025 · MCQ · Identify a false statement about the adjoint or inverse (MCQ) · T-04-04 · 2 question(s)
skeleton: correct option from the key (1); no working is marked
- 2026-6551-Q05 · 1m · conf H [2 more] · If A is a non-singular matrix, then which of the following is not true ? · OPTIONS A) adj A is singular | B) (adj A)^-1 = (adj A^-1) | C) |A| != 0 | D) A^-1 exists
- 2025-6511-Q15 · 1m · conf H [2 more] · If A and B are invertible matrices, then which of the following is not correct ? · OPTIONS A) (A + B)^-1 = B^-1 + A^-1 | B) (AB)^-1 = B^-1 A^-1 | C) adj (A) = |A| A^-1 | D) |A|^-1 = |A^-1|

### MA-04-026 · MCQ · Invert a given two by two matrix or its given inverse (MCQ) · T-04-04 · 3 question(s)
skeleton: correct option from the key (1); no working is marked
- 2025-65B-Q07 · 1m · conf H · If A^-1 = [[7, 2], [8, 2]], then matrix A is · OPTIONS A) [[2, -2], [-8, 7]] | B) [[-7, 8], [2, -2]] | C) [[-1, 1], [4, -7/2]] | D) [[1, -1], [-4, 7/2]]
- 2024-6541-Q02 · 1m · conf H [2 more] · Given that A^-1 = (1/7) [[2, 1], [-3, 2]], matrix A is : · OPTIONS A) 7 [[2, -1], [3, 2]] | B) [[2, -1], [3, 2]] | C) (1/7) [[2, -1], [3, 2]] | D) (1/49) [[2, -1], [3, 2]]
- 2023-65B-Q04 · 1m · conf M · If A = [[1, 2], [3, 5]], then A^-1 is given by : · OPTIONS A) [[5, -2], [-3, 1]] | B) [[-5, 2], [3, -1]] | C) [[-5, 3], [2, -1]] | D) [[5, 3], [1, 2]]

### MA-04-027 · NUM · Find an unknown matrix from a matrix equation with products · T-04-04 · 1 question(s)
skeleton: unknown matrix written with letters (1/2); the known product worked out (1); the product with the unknown matrix worked out (1); entries equated (1/2); equations solved (1 1/2); matrix stated (1/2)
- 2026-6531-Q34B · 5m · conf M [2 more] · (b) Given that P = [[2, -1], [3, 4]], Q = [[5, 2], [7, 4]] and R = [[2, 5], [3, 8]], find a matrix S such that PQ - RS is a null matrix. · LINES Let S = [[a, b], [c, d]] [0.5] / PQ = [[3, 0], [43, 22]] [1] / RS = [[2a + 5c, 2b + 5d], [3a + 8c, 3b + 8d]] [1] / Given that PQ - RS = null matrix => PQ = RS; On comparing c~ [0.5] / By solving, a = -191, b = -110, c = 77, d = 44 [1.5] / Hence, S = [[-191, -110], [77, 44]] [0.5]

### MA-04-028 · PRF · Prove the inverse of a scalar multiple and use it · T-04-04 · 1 question(s)
skeleton: product of the scalar multiple and the scaled inverse shown to be the identity, so the result (1); result applied and the determinant shown non-zero (1); adjoint (2); inverse (1/2); inverse of the scalar multiple (1/2)
- 2025-6541-Q32 · 5m · conf H [2 more] · If A is a 3 x 3 invertible matrix, show that for any scalar k != 0, (kA)^-1 = (1/k) A^-1. Hence calculate (3A)^-1, where A = [[2, -1, 1], [-1, 2, -1], [1, -1, 2]]. · LINES Consider (kA)((1/k) A^-1) = k.(1/k)(A.A^-1) = I => kA and (~ [1] / Therefore (3A)^-1 = (1/3) A^-1. Here, |A| = 4 != 0. Therefo~ [1] / adjA = [[3, 1, -1], [1, 3, 1], [-1, 1, 3]] [2] / Therefore A^-1 = (1/|A|).adjA = (1/4)[[3, 1, -1], [1, 3, 1]~ [0.5] / Therefore (3A)^-1 = (1/12)[[3, 1, -1], [1, 3, 1], [-1, 1, 3~ [0.5]

### MA-04-029 · APP · Write the equations of a situation as a matrix equation · T-04-05 · 7 question(s)
skeleton: unknowns defined and the equations written as the matrix equation AX = B (1)
- 2026-6541-Q37-i · 1m · conf H [2 more] · (i) Write the equations representing the various dimensions and express them as the matrix equation AX = B. · LINES (i) [[1, 1, -1], [2, 3, 1], [-3, 1, 7]] [[l], [b], [h]] = [~ [1]
- 2025-6561-Q36-i · 1m · conf H [2 more] · (i) Form the equations required to solve the problem of finding the price of each item, and express it in the matrix form AX = B. · LINES (i) Let the price of each pen, notepad, eraser be Rs x, Rs ~ [1]
- 2024-6531-Q38-i · 1m · conf H [2 more] · (i) Express the given information algebraically using matrices. · LINES (i) Let No. of girl child scholarships = x; No. of meritori~ [1]
- 2024C-65S1-Q38-i · 4m · conf M [2 more] · (i) Formulate the linear equations in x and y to represent the given information. · LINES (i) (x - 25)(y + 25) = xy + 625 => x - y = 50 [1] / (x - 20)(y + 10) = xy - 200 => x - 2y = 0 [1]
- 2023-6551-Q37-I · 4m · conf H [2 more] · (I) Convert the given above situation into a matrix equation of the form AX = B. · LINES (I) Matrix equation is AX = B, where A = [[5, 3, 1], [2, 1,~ [1]
- 2023C-65BC-Q36-i · 1m · conf M · (i) If he charges Rs x for one page of English and Rs y for one page of Hindi, express the above as a pair of linear equations. · LINES (i) 8x + 4y = 200; 5x + 10y = 275 [1]
- 2023C-65BC-Q36-ii · 1m · conf H · (ii) Express the information in terms of matrix equation AX = B. · LINES (ii) [[8, 4], [5, 10]] [[x], [y]] = [[200], [275]] [1]

### MA-04-030 · NUM · Find the inverse of the coefficient matrix and solve a given system · T-04-05 · 17 question(s)
skeleton: determinant shown non-zero, so the inverse exists (1/2 to 1); adjoint (1 1/2 to 2); inverse (1/2); system written as AX = B with X = A^-1 B (1/2 to 1); values of the unknowns (1 to 1 1/2); for two unknowns at 3 marks: matrix form (1/2 to 1), inverse and X = A^-1 B multiplied out (1 to 1 1/2), point stated (1/2 to 1)
- 2026-65B-Q32A · 5m · conf H · (a) If A = [[1, -1, 1], [2, 1, -3], [1, 1, 1]], find A^-1. Using A^-1 solve the system of equations : x - y + z = 4, 2x + y - 3z = 0, x + y + z = 2 · LINES For given matrix A, |A| = 10 != 0 (A^-1 exists) [1] / so, adj A = [[4, 2, 2], [-5, 0, 5], [1, -2, 3]] [2] / => A^-1 = (1/|A|)(adj A) = (1/10) [[4, 2, 2], [-5, 0, 5], [~ [0.5] / Now, given equations can be written in matrix form as [[1, ~ [0.5] / [[x], [y], [z]] = (1/10) [[4, 2, 2], [-5, 0, 5], [1, -2, 3]~ [1]
- 2026C-6571-Q30B · 3m · conf M [2 more] · (b) Two lines are represented by equations 5x - 7y - 2 = 0 and 7x - 5y - 3 = 0 in the xy-plane. Using matrix method, find their point of intersection. · LINES (b) Given equations can be written in matrix form as [[5, -~ [0.5] / (b) Given equations can be written in matrix form as [[5, -~ [0.5] / Now, A^-1 = (1/24) [[-5, 7], [-7, 5]] [1] / Thus, X = (1/24) [[-5, 7], [-7, 5]] [[2], [3]] = [[11/24], ~ [1]
- 2025-6571-Q27A · 3m · conf M [2 more] · (a) Let 2x + 5y - 1 = 0 and 3x + 2y - 7 = 0 represent the equations of two lines on which the ants are moving on the ground. Using matrix method, find a point common to the paths of the ants. · LINES (a) The system of equations in matrices is: AX = B, where A~ [1] / The solution is given by X = A^-1 B => [[x], [y]] = (-1/11)~ [1.5] / Point common to paths of the ants is (3, -1). [0.5]
- 2025-65B-Q32 · 5m · conf H · If A = [[2, -3, 5], [3, 2, -4], [1, 1, -2]], then find A^-1. Using A^-1, solve the system of equations : 2x - 3y + 5z = 11; 3x + 2y - 4z = -5; x + y - 2z = -3 · LINES adjA = [[0, -1, 2], [2, -9, 23], [1, -5, 13]] [1.5] / |A| = 2 x 0 - 3 x 2 + 5 x 1 = -6 + 5 = -1 != 0 => A^-1 exis~ [1] / A^-1 = (1/|A|)(adjA) = [[0, 1, -2], [-2, 9, -23], [-1, 5, -~ [0.5] / [[2, -3, 5], [3, 2, -4], [1, 1, -2]][[x], [y], [z]] = [[11]~ [0.5] / [[x], [y], [z]] = [[0, 1, -2], [-2, 9, -23], [-1, 5, -13]][~ [1.5]
- 2025C-65S2-Q32 · 5m · conf H · If A = [[2, -3, 5], [3, 2, -4], [1, 1, -2]], find A^-1. Using A^-1, solve the given system of equations : 2x - 3y + 5z = 11; 3x + 2y - 4z = -5; x + y - 2z = -3. · LINES A = [[2, -3, 5], [3, 2, -4], [1, 1, -2]]; |A| = -1 != 0, he~ [1] / adj(A) = [[0, -1, 2], [2, -9, 23], [1, -5, 13]] [2] / A^-1 = adjA/|A| = (1/-1)[[0, -1, 2], [2, -9, 23], [1, -5, 1~ [0.5] / Given system in the form AX = B is [[2, -3, 5], [3, 2, -4],~ [1] / = [[1], [2], [3]]; x = 1, y = 2, z = 3 [0.5]
- 2024-6511-Q32A · 5m · conf H [2 more] · (a) If A = [[1, -2, 0], [2, -1, -1], [0, -2, 1]], find A^-1 and use it to solve the following system of equations : x - 2y = 10, 2x - y - z = 8, -2y + z = 7 · LINES |A| = 1 != 0 hence A^-1 exists. [1] / Adj A = [[-3, 2, 2], [-2, 1, 1], [-4, 2, 3]] [2] / A^-1 = [[-3, 2, 2], [-2, 1, 1], [-4, 2, 3]] [0.5] / AX = B => [[1, -2, 0], [2, -1, -1], [0, -2, 1]][[x], [y], [~ [1.5]
- 2024-6521-Q34A · 5m · conf M [1 more] · (a) Solve the following system of equations, using matrices : 2/x + 3/y + 10/z = 4, 4/x - 6/y + 5/z = 1, 6/x + 9/y - 20/z = 2 where x, y, z != 0 · LINES Given system of linear equations is equivalent to AX = B, w~ [0.5] / |A| = 1200 != 0 [0.5] / Cofactors of the elements of A are A_11 = 75, A_12 = 110, A~ [2] / A^-1 = adjA/|A| = (1/1200)[[75, 150, 75], [110, -100, 30], ~ [0.5] / X = A^-1 B = (1/1200)[[75, 150, 75], [110, -100, 30], [72, ~ [1] / therefore x = 2, y = 3, z = 5 [0.5]
- 2024-6522-Q33B · 5m · conf H · (b) Given A = [[1, 1, 1], [2, 3, 2], [1, 1, 2]], find A^-1. Use it to solve the following system of equations : x + y + z = 1, 2x + 3y + 2z = 2, x + y + 2z = 4 · LINES |A| = 1(4) - 1(2) + 1(-1) = 1 [1] / Cofactors of the elements of A are: A_11 = 4, A_12 = -2, A_~ [2] / Given system of equations can be written as AX = B, where X~ [0.5] / X = A^-1 B = [[4, -1, -1], [-2, 1, 0], [-1, 0, 1]][[1], [2]~ [1] / x = -2, y = 0, z = 3 [0.5]
- 2024-6541-Q34 · 5m · conf H · If A = [[2, 1, -3], [3, 2, 1], [1, 2, -1]], find A^-1 and hence solve the following system of equations : 2x + y - 3z = 13; 3x + 2y + z = 4; x + 2y - z = 8 · LINES For Matrix A = [[2, 1, -3], [3, 2, 1], [1, 2, -1]], |A| = -~ [1] / adj A = [[-4, -5, 7], [4, 1, -11], [4, -3, 1]], [1.5] / Thus, A^-1 = (-1/16) [[-4, -5, 7], [4, 1, -11], [4, -3, 1]] [0.5] / so, Given equation can be written into a matrix equation as~ [0.5] / [[x], [y], [z]] = (-1/16) [[-4, -5, 7], [4, 1, -11], [4, -3~ [1.5]
- 2024-6551-Q32A · 5m · conf H [2 more] · (a) If A = [[1, 2, -3], [2, 0, -3], [1, 2, 0]], then find A^-1 and hence solve the following system of equations : x + 2y - 3z = 1; 2x - 3z = 2; x + 2y = 3 · LINES (a) |A| = 1(6) - 2(3) - 3(4) = -12 != 0, therefore A^-1 exi~ [1] / adjA = [[6, -6, -6], [-3, 3, -3], [4, 0, -4]] [2] / therefore A^-1 = -(1/12) [[6, -6, -6], [-3, 3, -3], [4, 0, ~ [0.5] / The given system of equations can be written as AX = B, X =~ [1.5]
- 2024-65B-Q33 · 5m · conf H · Using matrices, solve the following system of linear equations : 3x + 4y + 2z = 8; 2y - 3z = 3; x - 2y + 6z = -2 · LINES [[3, 4, 2], [0, 2, -3], [1, -2, 6]] [[x], [y], [z]] = [[8],~ [0.5] / |A| = 2 != 0 [1] / adj(A) = [[6, -28, -16], [-3, 16, 9], [-2, 10, 6]]; => A^-1~ [2] / therefore [[x], [y], [z]] = (1/2) [[6, -28, -16], [-3, 16, ~ [1] / => x = -2, y = 3, z = 1 [0.5]
- 2023-6511-Q33B · 5m · conf H [2 more] · (b) Solve the following system of equations by matrix method : x + 2y + 3z = 6, 2x - y + z = 2, 3x + 2y - 2z = 3 · LINES (b) Given system is [[1, 2, 3], [2, -1, 1], [3, 2, -2]][[x]~ [0.5] / A_11 = 0, A_12 = 7, A_13 = 7 [1] / A_21 = 10, A_22 = -11, A_23 = 4; A_31 = 5, A_32 = 5, A_33 =~ [1.5] / therefore A^-1 = (1/35)[[0, 10, 5], [7, -11, 5], [7, 4, -5]] [1] / => X = (1/35)[[0, 10, 5], [7, -11, 5], [7, 4, -5]][[6], [2]~ [1]
- 2023-6541-Q32 · 5m · conf H [2 more] · Find the inverse of the matrix A = [[1, -1, 2], [0, 2, -3], [3, -2, 4]]. Using the inverse, A^-1, solve the system of linear equations x - y + 2z = 1; 2y - 3z = 1; 3x - 2y + 4z = 3. · LINES A = [[1, -1, 2], [0, 2, -3], [3, -2, 4]]; |A| = 1(8 - 6) + ~ [1] / therefore A is invertible. adj A = [[2, 0, -1], [-9, -2, 3]~ [1.5] / => A^-1 = (1/|A|) adj A = [[-2, 0, 1], [9, 2, -3], [6, 1, -~ [0.5] / The given system of equation can be written as AX = B, when~ [1] / => [[x], [y], [z]] = [[-2, 0, 1], [9, 2, -3], [6, 1, -2]] [~ [1]
- 2023-65B-Q33 · 5m · conf H · Using matrices, solve the following system of linear equations : x - y + 2z = 7 ; 3x + 4y - 5z = -5 ; 2x - y + 3z = 12 · LINES Given system of equations can be written as AX = B, where A~ [0.5] / here, |A| = 4 != 0 => A^-1 exists. [1] / therefore adj A = [[7, 1, -3], [-19, -1, 11], [-11, -1, 7]]~ [2.5] / X = A^-1 B = (1/4) [[7, 1, -3], [-19, -1, 11], [-11, -1, 7]~ [1]
- 2023C-65C1-Q32 · 5m · conf H · If matrix A = [[3, 2, 1], [4, 1, 3], [1, 1, 1]], find A^-1 and hence solve the following system of linear equations : 3x + 2y + z = 2000, 4x + y + 3z = 2500, x + y + z = 900. · LINES |A| = 3(-2) - 4(1) + 1(5) = -5 != 0 => A^-1 exists. (expans~ [1] / A_11 = -2, A_12 = -1, A_13 = 3; A_21 = -1, A_22 = 2, A_23 =~ [1.5] / A^-1 = (1/|A|) adj A = -(1/5) [[-2, -1, 5], [-1, 2, -5], [3~ [1] / Given system of equations can be written as AX = B, where B~ [0.5] / = -(1/5) [[-2, -1, 5], [-1, 2, -5], [3, -1, -5]] [[2000], [~ [0.5] / therefore x = 400, y = 300 and z = 200 [0.5]
- 2023C-65C2-Q34 · 5m · conf H · Let A = [[1, 1, 1], [6, 7, 8], [6, 7, -8]], find A^-1 and hence solve the following system of linear equations : x + y + z = 5000, 6x + 7y + 8z = 35800, 6x + 7y - 8z = 7000 · LINES |A| = (-56 - 56) - 6(-8 - 7) + 6(8 - 7) = -16 != 0 => A^-1 ~ [1] / A_11 = -112, A_12 = 96, A_13 = 0; A_21 = 15, A_22 = -14, A_~ [1.5] / A^-1 = (1/|A|) adj A = -(1/16) [[-112, 15, 1], [96, -14, -2~ [1] / Given system of equations can be written as AX = B, where B~ [0.5] / = -(1/16) [[-112, 15, 1], [96, -14, -2], [0, -1, 1]] [[5000~ [0.5] / therefore x = 1000, y = 2200, z = 1800 [0.5]
- 2023C-65C3-Q33 · 5m · conf H · If A = [[1, 1, 1], [1, 0, 2], [3, 1, 1]], find A^-1 and hence solve the following system of linear equations : x + y + z = 6, x + 2z = 7, 3x + y + z = 12 · LINES |A| = 1(-2) - 1(-5) + 1(1) = 4 != 0 => A^-1 exists. [1] / A_11 = -2, A_12 = 5, A_13 = 1; A_21 = 0, A_22 = -2, A_23 = ~ [1.5] / A^-1 = (1/|A|) adj A = (1/4) [[-2, 0, 2], [5, -2, -1], [1, ~ [1] / Given system of equations can be written as AX = B, where B~ [0.5] / = (1/4) [[-2, 0, 2], [5, -2, -1], [1, 2, -1]] [[6], [7], [1~ [0.5] / therefore x = 3, y = 1 and z = 2 [0.5]

### MA-04-031 · NUM · Solve a system whose coefficients form the transpose of a matrix · T-04-05 · 5 question(s)
skeleton: determinant shown non-zero (1/2 to 1); adjoint and inverse (2 to 2 1/2); system written with the transpose of the matrix as coefficient matrix (1/2); X = (A^-1)^T B (1/2); values of the unknowns (1 to 1 1/2)
- 2026-6511-Q33A · 5m · conf H [2 more] · If A = [[0, 2, 1], [-2, -1, -2], [1, -1, 0]], find A^-1 and use it to solve the following system of equations : -2y + z = 7, 2x - y - z = 8, x - 2y = 10 · LINES |A| = -2(2) + 1(3) = -1 != 0 [1] / adj A = [[-2, -1, -3], [-2, -1, -2], [3, 2, 4]] [1.5] / A^-1 = (1/|A|) adj A = [[2, 1, 3], [2, 1, 2], [-3, -2, -4]] [0.5] / Given system of equations is equivalent to A^T X = B, where~ [0.5] / X = (A^T)^-1 B = (A^-1)^T B => [[x], [y], [z]] = [[2, 2, -3~ [1.5]
- 2025-6521-Q35B · 5m · conf H [2 more] · (b) If A = [[1, 2, 0], [-2, -1, -2], [0, -1, 1]], then find A^-1. Hence, solve the system of linear equations : x - 2y = 10; 2x - y - z = 8; -2y + z = 7 · LINES |A| = 1 != 0 => A^-1 exists. [1] / adjA = [[-3, -2, -4], [2, 1, 2], [2, 1, 3]]; A^-1 = (1/|A|)~ [1.5] / The given system of equations is equivalent to the matrix e~ [0.5] / => X = (A^T)^-1 B => X = (A^-1)^T B [0.5] / => X = [[-3, 2, 2], [-2, 1, 1], [-4, 2, 3]][[10], [8], [7]]~ [1.5]
- 2025C-65S1-Q32 · 5m · conf H · If A = [[3, 2, 1], [4, -1, 2], [7, 3, -3]], find A^-1. Using A^-1, solve the given system of equations 3x + 4y + 7z = 14; 2x - y + 3z = 4; x + 2y - 3z = 0. · LINES |A| = 3(-3) - 2(-26) + 1(19) = 62 != 0 => A^-1 exists. [0.5] / cofactor Matrix = [[-3, 26, 19], [9, -16, 5], [5, -2, -11]]~ [2] / A^-1 = (1/62)[[-3, 9, 5], [26, -16, -2], [19, 5, -11]] [0.5] / Given system of equations can be written as A'.X = B where ~ [0.5] / => X = (A^-1)' . B = (1/62)[[-3, 26, 19], [9, -16, 5], [5, ~ [0.5] / = (1/62)[[62], [62], [62]] = [[1], [1], [1]] => x = 1, y = ~ [1]
- 2024-6543-Q34 · 5m · conf H · Find A^-1, if A = [[1, 2, 1], [2, 3, -1], [1, 0, 1]]. Hence, solve the following system of equations : x + 2y + z = 5; 2x + 3y = 1; x - y + z = 8 · LINES For Matrix A = [[1, 2, 1], [2, 3, -1], [1, 0, 1]], Adjoint ~ [0.5] / adj A = [[3, -2, -5], [-3, 0, 3], [-3, 2, -1]], [2] / Thus, A^-1 = (-1/6) [[3, -2, -5], [-3, 0, 3], [-3, 2, -1]] [0.5] / so, Given equation can be written into a matrix equation as~ [0.5] / [[x], [y], [z]] = (-1/6) [[3, -3, -3], [-2, 0, 2], [-5, 3, ~ [1.5]
- 2023-6531-Q34B · 5m · conf H [2 more] · (b) If A = [[3, 2], [5, -7]], then find A^-1 and use it to solve the following system of equations : 3x + 5y = 11, 2x - 7y = -3. · LINES Or: (b) adj A = [[-7, -2], [-5, 3]] [1] / |A| = -31 [1] / A^-1 = (-1/31) [[-7, -2], [-5, 3]] [0.5] / Given system of equations is [[3, 5], [2, -7]] [[x], [y]] =~ [0.5] / => X = (A')^-1 B [0.5] / => X = (A^-1)' B [0.5] / = (-1/31) [[-7, -5], [-2, 3]] [[11], [-3]] = [[2], [1]] the~ [1]

### MA-04-032 · NUM · Solve a system using a product equal to a multiple of I · T-04-05 · 5 question(s)
skeleton: product of the two matrices worked out as a multiple of the identity (2); inverse read from the product (1/2 to 1); system written as a matrix equation with X equal to the inverse times the constants (1/2 to 1); values of the unknowns (1 1/2 to 2)
- 2026-6521-Q32A · 5m · conf H [2 more] · If P = [[1, -1, 0], [2, 3, 4], [0, 1, 2]] and Q = [[2, 2, -4], [-4, 2, -4], [2, -1, 5]], find (QP) and hence solve the following system of equations using matrices : x - y = 3, 2x + 3y + 4z = 17, y + 2z = 7 · LINES QP = [[6, 0, 0], [0, 6, 0], [0, 0, 6]] i.e. QP = 6I [2] / => P^-1 = (1/6) Q [0.5] / Given system of equations is given by PX = R where, X = [[x~ [0.5] / PX = R => X = P^-1 R => X = (1/6) Q.R = (1/6) [[2, 2, -4], ~ [0.5] / => [[x], [y], [z]] = (1/6) [[12], [-6], [24]] = [[2], [-1],~ [1.5]
- 2025-6521-Q35A · 5m · conf H [2 more] · (a) Given A = [[-4, 4, 4], [-7, 1, 3], [5, -3, -1]] and B = [[1, -1, 1], [1, -2, -2], [2, 1, 3]], find AB. Hence, solve the system of linear equations : x - y + z = 4; x - 2y - 2z = 9; 2x + y + 3z = 1 · LINES AB = [[8, 0, 0], [0, 8, 0], [0, 0, 8]] = 8I [2] / The system of equations is equivalent to the matrix equatio~ [0.5] / AB = 8I => B^-1 = (1/8) A [1] / X = (1/8)[[-4, 4, 4], [-7, 1, 3], [5, -3, -1]][[4], [9], [1~ [1.5]
- 2025C-65S3-Q33 · 5m · conf H · If A = [[2, 2, -4], [-4, 2, -4], [2, -1, 5]] and B = [[1, -1, 0], [2, 3, 4], [0, 1, 2]], find BA and use this to solve the system of equations : y + 2z = 8, x - y = -1, 2x + 3y + 4z = 20 · LINES BA = [[6, 0, 0], [0, 6, 0], [0, 0, 6]] = 6I [2] / Given system is [[1, -1, 0], [2, 3, 4], [0, 1, 2]][[x], [y]~ [1] / = (1/6) AC (printed with no mark of its own) = (1/6)[[2, 2,~ [1.5] / x = 1, y = 2, z = 3 [0.5]
- 2024-6542-Q34 · 5m · conf H · Use the product of matrices [[1, 2, -3], [3, 2, -2], [2, -1, 1]] [[0, 1, 2], [-7, 7, -7], [-7, 5, -4]] to solve the following system of equations : x + 2y - 3z = 6; 3x + 2y - 2z = 3; 2x - y + z = 2 · LINES AB = [[1, 2, -3], [3, 2, -2], [2, -1, 1]] [[0, 1, 2], [-7, ~ [2] / Thus, A^-1 = (1/7) B = (1/7) [[0, 1, 2], [-7, 7, -7], [-7, ~ [1] / so, Given equation can be written into a matrix equation as~ [0.5] / [[x], [y], [z]] = (1/7) [[0, 1, 2], [-7, 7, -7], [-7, 5, -4~ [1.5]
- 2024-6551-Q32B · 5m · conf H [2 more] · (b) Find the product of the matrices [[1, 2, -3], [2, 3, 2], [3, -3, -4]] [[-6, 17, 13], [14, 5, -8], [-15, 9, -1]] and hence solve the system of linear equations : x + 2y - 3z = -4; 2x + 3y + 2z = 2; 3x - 3y - 4z = 11 · LINES (b) [[1, 2, -3], [2, 3, 2], [3, -3, -4]] [[-6, 17, 13], [14~ [2.5] / => [[1, 2, -3], [2, 3, 2], [3, -3, -4]]^-1 = (1/67) [[-6, 1~ [1] / Solution of the system of equations is given by: [[x], [y],~ [1.5]

### MA-04-033 · MCQ · Identify the correct condition for consistency of a system (MCQ) · T-04-05 · 1 question(s)
skeleton: correct option from the key (1); no working is marked
- 2025-6513-Q11 · 1m · conf H · A system of linear equations is represented as AX = B, where A is coefficient matrix, X is variable matrix and B is the constant matrix. Then the system of equations is · OPTIONS A) Consistent, if |A| != 0, solution is given by X = BA^-1. | B) Inconsistent if |A| = 0 and (adj A) B = 0 | C) Inconsistent if |~

### MA-04-034 · AR · Judge a claim on the range of a trigonometric determinant (A-R) · T-04-01 · 1 question(s)
skeleton: correct option from the key (1); no working is marked
- 2024-6511-Q19 · 1m · conf H [2 more] · Assertion (A): For matrix A = [[1, cos theta, 1], [-cos theta, 1, cos theta], [-1, -cos theta, 1]], where theta in [0, 2pi], |A| in [2, 4]. Reason (R): cos theta in [-1, 1], for all theta in [0, 2pi]. · OPTIONS 

### MA-04-035 · MCQ · Use elements of one row times cofactors of another row (MCQ) · T-04-03 · 2 question(s)
skeleton: correct option from the key (1); no working is marked
- 2024-6512-Q06 · 1m · conf H · If a_ij and A_ij represent the (ij)^th element and its cofactor of [[2, -3, 5], [6, 0, 4], [1, 5, -7]] respectively, then the value of a_11 A_21 + a_12 A_22 + a_13 A_23 is : · OPTIONS A) 0 | B) -28 | C) 114 | D) -114
- 2024-6542-Q04 · 1m · conf H · If A = [a_ij] = [[2, -1, 5], [1, 3, 2], [5, 0, 4]] and c_ij is the cofactor of element a_ij, then the value of a_21 . c_11 + a_22 . c_12 + a_23 . c_13 is : · OPTIONS A) -57 | B) 0 | C) 9 | D) 57

### MA-04-036 · MCQ · Use a two by two matrix equal to its adjoint (MCQ) · T-04-04 · 1 question(s)
skeleton: correct option from the key (1); no working is marked
- 2024-6531-Q03 · 1m · conf M [2 more] · Let A = [[a, b], [c, d]] be a square matrix such that adj A = A. Then, (a + b + c + d) is equal to : · OPTIONS A) 2a | B) 2b | C) 2c | D) 0

### MA-04-037 · MCQ · Find the inverse of a diagonal matrix (MCQ) · T-04-04 · 1 question(s)
skeleton: correct option from the key (1); no working is marked
- 2024-6531-Q18 · 1m · conf M [2 more] · If A = [[2, 0, 0], [0, 3, 0], [0, 0, 5]], then A^-1 is : · OPTIONS A) [[1/2, 0, 0], [0, 1/3, 0], [0, 0, 1/5]] | B) 30 [[1/2, 0, 0], [0, 1/3, 0], [0, 0, 1/5]] | C) (1/30) [[2, 0, 0], [0, 3, 0], [0,~

### MA-04-038 · MCQ · Find an unknown entry of a given inverse matrix (MCQ) · T-04-04 · 1 question(s)
skeleton: correct option from the key (1); no working is marked
- 2024-6551-Q04 · 1m · conf M [2 more] · If inverse of matrix [[7, -3, -3], [-1, 1, 0], [-1, 0, 1]] is the matrix [[1, 3, 3], [1, lambda, 3], [1, 3, 4]], then value of lambda is : · OPTIONS A) -4 | B) 1 | C) 3 | D) 4

### MA-04-039 · NUM · Find the inverse of a product from one given inverse · T-04-04 · 2 question(s)
skeleton: reversal law for the inverse of a product and the determinant shown non-zero (1); cofactors and adjoint (2); inverse (1/2); inverse of the product as the product of the inverses in reverse order (1); its determinant (1/2)
- 2024-6522-Q33A · 5m · conf M · (a) If A = [[5, 0, 4], [2, 3, 2], [1, 2, 1]] and B^-1 = [[1, 3, 3], [1, 4, 3], [1, 3, 4]], find (AB)^-1. Also, find |(AB)^-1|. · LINES We know that (AB)^-1 = B^-1 A^-1; |A| = 5(-1) + 4(1) = -1 !~ [1] / Cofactors of the elements of A are: A_11 = -1, A_12 = 0, A_~ [2] / A^-1 = adj A/|A| = [[1, -8, 12], [0, -1, 2], [-1, 10, -15]] [0.5] / (AB)^-1 = B^-1 A^-1 = [[1, 3, 3], [1, 4, 3], [1, 3, 4]][[1,~ [1] / |(AB)^-1| = |B^-1 A^-1| = |B^-1||A^-1| = 1 x 1/(-1) = -1 [0.5]
- 2023-6511-Q33A · 5m · conf H [2 more] · (a) If A = [[1, 2, -2], [-1, 3, 0], [0, -2, 1]] and B^-1 = [[3, -1, 1], [-15, 6, -5], [5, -2, 2]], find (AB)^-1. · LINES (a) A = [[1, 2, -2], [-1, 3, 0], [0, -2, 1]], B^-1 = [[3, -~ [0.5] / |A| = 1(3) - 2(-1) - 2(2) = 3 + 2 - 4 = 1 != 0 [1] / adj(A) = [[3, 2, 6], [1, 1, 2], [2, 2, 5]] [2] / A^-1 = (1/1)[[3, 2, 6], [1, 1, 2], [2, 2, 5]] [0.5] / therefore B^-1 A^-1 = [[3, -1, 1], [-15, 6, -5], [5, -2, 2]~ [1]

### MA-04-040 · NUM · Find an unknown matrix from a product equation and its inverse · T-04-04 · 1 question(s)
skeleton: unknown matrix written as the given product times the inverse of the given matrix (1/2); that inverse substituted (1); unknown matrix (1/2); its inverse (1)
- 2024C-65S1-Q26A · 3m · conf M [2 more] · (a) Find a matrix A such that A [[4, 0], [-1, -2]] = [[17, 10], [0, -16]]. Also, find A^-1. · LINES (a) A = [[17, 10], [0, -16]] [[4, 0], [-1, -2]]^-1 [0.5] / = -(1/8) [[17, 10], [0, -16]] [[-2, 0], [1, 4]] [1] / = [[3, -5], [2, 8]] [0.5] / Also, A^-1 = (1/34) [[8, 5], [-2, 3]] [1]

### MA-04-041 · PRF · Prove a trigonometric matrix identity with a transpose and an inverse · T-04-04 · 1 question(s)
skeleton: determinant (1/2); adjoint (1 1/2); inverse (1); transpose (1/2); product simplified with trigonometric identities to the stated matrix (1 1/2)
- 2024-6521-Q34B · 5m · conf H [1 more] · (b) If A = [[1, cot x], [-cot x, 1]], show that A' A^-1 = [[-cos 2x, -sin 2x], [sin 2x, -cos 2x]]. · LINES |A| = 1 + cot^2 x = cosec^2 x [0.5] / adjA = [[1, -cot x], [cot x, 1]] [1.5] / A^-1 = adjA/|A| = (1/cosec^2 x)[[1, -cot x], [cot x, 1]] [1] / A' = [[1, -cot x], [cot x, 1]] [0.5] / A'A^-1 = (1/cosec^2 x)[[1 - cot^2 x, -2cot x], [2cot x, 1 -~ [1.5]

### MA-04-042 · PRF · Show a trigonometric determinant is independent of the angle · T-04-01 · 1 question(s)
skeleton: determinant expanded along a row (1 1/2); value simplified with trigonometric identities and shown free of the angle (1 1/2)
- 2023-6553-Q26 · 3m · conf H · Show that the determinant det[[x, sin theta, cos theta], [-sin theta, -x, 1], [cos theta, 1, x]] is independent of theta. · LINES Delta = det[[x, sin theta, cos theta], [-sin theta, -x, 1],~ [1.5] / = -x^3 - x + x sin^2 theta + sin theta cos theta - cos thet~ [1.5]

### MA-04-043 · NUM · Find the determinant of the coefficient matrix of a situation · T-04-01 · 2 question(s)
skeleton: determinant of the coefficient matrix expanded to its value (1 to 2)
- 2023-6551-Q37-II · 4m · conf M [2 more] · (II) Find |A|. · LINES (II) |A| = 5(4 - 6) - 3(8 - 3) + 1(4 - 1) = -22 [1]
- 2023C-65BC-Q36A-iii · 2m · conf M · (iii) (a) Find |A|. · LINES (iii)(a) |A| = 60 [2]

### MA-04-044 · NUM · Find the adjoint of the coefficient matrix of a situation · T-04-04 · 1 question(s)
skeleton: adjoint of the coefficient matrix (2)
- 2023C-65BC-Q36B-iii · 2m · conf M · (iii) (b) Find (adj A). · LINES (iii)(b) adj A = [[10, -4], [-5, 8]] [2]

### MA-04-045 · MCQ · Relate the area determinant to the area of a triangle (MCQ) · T-04-02 · 2 question(s)
skeleton: correct option from the key (1); no working is marked
- 2023-6521-Q14 · 1m · conf H [2 more] · If (a, b), (c, d) and (e, f) are the vertices of triangle ABC and Delta denotes the area of triangle ABC, then (det[[a, c, e], [b, d, f], [1, 1, 1]])^2 is equal to · OPTIONS A) 2 Delta^2 | B) 4 Delta^2 | C) 2 Delta | D) 4 Delta
- 2023-6531-Q05 · 1m · conf H [1 more] · Let A be the area of a triangle having vertices (x_1, y_1), (x_2, y_2) and (x_3, y_3). Which of the following is correct ? · OPTIONS A) det[[x_1, y_1, 1], [x_2, y_2, 1], [x_3, y_3, 1]] = +-A | B) det[[x_1, y_1, 1], [x_2, y_2, 1], [x_3, y_3, 1]] = +-2A | C) det[[~

### MA-04-046 · MCQ · Find the minor of a given element of a determinant (MCQ) · T-04-03 · 1 question(s)
skeleton: correct option from the key (1); no working is marked
- 2023-65B-Q05 · 1m · conf H · In the determinant det[[2, -3, 5], [6, 0, 4], [1, 5, -7]], M_23 is : (where M_ij denotes the minor of element a_ij) · OPTIONS A) 7 | B) -13 | C) 13 | D) -7

### MA-04-047 · NUM · Solve a transposed system from a product equal to the identity · T-04-05 · 2 question(s)
skeleton: product of the two matrices worked out (1); inverse read from the product (1); system written as a matrix equation with the transpose as coefficient matrix (1/2); X equal to the transposed inverse times the constants (1); substitution (1/2); values of the unknowns (1)
- 2023-6521-Q32A · 5m · conf H [1 more] · (a) If A = [[-3, -2, -4], [2, 1, 2], [2, 1, 3]], B = [[1, 2, 0], [-2, -1, -2], [0, -1, 1]], then find AB and use it to solve the following system of equations : x - 2y = 3, 2x - y - z = 2, -2y + z = 3 · LINES (a) AB = [[1, 0, 0], [0, 1, 0], [0, 0, 1]] [1] / => B^-1 = A [1] / The given system of equations can be written as: B^T . X = ~ [0.5] / X = (B^T)^-1 . C = (B^-1)^T . C = A^T . C [1] / => X = [[-3, 2, 2], [-2, 1, 1], [-4, 2, 3]] [[3], [2], [3]] [0.5] / => [[x], [y], [z]] = [[1], [-1], [1]] therefore x = 1, y = ~ [1]
- 2023-6522-Q35A · 5m · conf H · (a) If A = [[-3, -2, -4], [2, 1, 2], [2, 1, 3]] and B = [[1, 2, 0], [-2, -1, -2], [0, -1, 1]], then find AB and use it to solve the following system of equations : x - 2y = 3, 2x - y - z = 2, -2y + z = 3 · LINES (a) AB = [[1, 0, 0], [0, 1, 0], [0, 0, 1]] [1] / => B^-1 = A [1] / The given system of equations can be written as: B^T . X = ~ [0.5] / X = (B^T)^-1 . C = (B^-1)^T . C = A^T . C [1] / => X = [[-3, 2, 2], [-2, 1, 1], [-4, 2, 3]] [[3], [2], [3]] [0.5] / => [[x], [y], [z]] = [[1], [-1], [1]] therefore x = 1, y = ~ [1]
