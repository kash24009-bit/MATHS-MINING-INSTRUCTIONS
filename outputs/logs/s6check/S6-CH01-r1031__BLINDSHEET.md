# S6-CH01-r1031 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 29; sample 8 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

Decide each row's code by MAT-10's pattern test (§3.1 to §3.4): pick the one code below whose scoring skeleton a student who has mastered it would use to score full marks on this row with no new idea. If no code passes, write NEW and describe the pattern.
The decisions already made are hidden on purpose; do not open j/CLASSIFY.csv, work/, work/done/ or any S6 file.

## Codebook (chapters 01; VERIFIED codes; DRAFT seeds listed for reference only, never to be chosen)
- MA-01-001 [VERIFIED] CON · FAM-01-01 Equivalence relations · Check whether a relation is an equivalence relation · Asks you to check reflexive, symmetric and transitive for a given relation and say whether it is an equivalence relation. · skeleton: reflexive: every element related to itself, with reason from the defining condition (1 1/2); symmetric: from the given relation derive the reversed relation (1 1/2); transitive: combine the two given relations to get the third (1 1/2); conclusion that R is reflexive, symmetric and transitive, hence an equivalence relation (1/2)
- MA-01-002 [VERIFIED] CON · FAM-01-01 Equivalence relations · Decide which of reflexive, symmetric and transitive a relation is · Asks you to test each property for a given relation, giving a reason where it holds and a counterexample where it fails. · skeleton: reflexive: every element related to itself, from the defining condition, or one element that is not (1); symmetric: the reversed pair shown to be in R, or a pair whose reverse is not (1); transitive: two given relations combined to give the third, or a counterexample triple (1)
- MA-01-003 [VERIFIED] NUM · FAM-01-01 Equivalence relations · Find the equivalence class of an element · Asks you to list every element related to a given element under an equivalence relation. · skeleton: the set of all elements related to the given one, written from the relation's rule (2)
- MA-01-004 [VERIFIED] PRF · FAM-01-02 Types of functions · Show a function is one-one, onto or both · Asks you to prove whether a given function is one-one and whether it is onto, and conclude if it is a bijection. · skeleton: one-one: f(x1) = f(x2) set up and reduced to x1 = x2, or two elements with the same image (1 1/2 of 3; 2 1/2 of 5); onto: y = f(x) solved for x and x shown to lie in the domain, so the range equals the codomain, or a codomain value with no pre-image (1 1/2 of 3; 2 1/2 of 5); conclusion one-one and onto, hence a bijection, or not (1/2 where printed)
- MA-01-005 [VERIFIED] NUM · FAM-01-03 Counting relations and functions · Count the relations from one finite set to another · Asks you to count how many relations can be formed from one small finite set to another, using the number of subsets of their product. · skeleton: number of relations as 2 raised to the product of the two set sizes, evaluated (1)
- MA-01-006 [VERIFIED] CON · FAM-01-02 Types of functions · Graph a relation, test if it is a function, injective and surjective · Asks you to draw the graph of a relation, check whether it is a function, then examine whether it is injective and whether it is surjective. · skeleton: correct graph of the relation (1); function: every element of the domain has a unique image in the codomain, read from the graph (1); injective tested: two elements with the same image, so many-one, not injective (1 1/2); surjective tested: range compared with the codomain, not surjective (1 1/2)
- MA-01-007 [VERIFIED] CON · FAM-01-01 Equivalence relations · Identify which listed relations have a stated mix of properties · Asks you to pick, from several relations listed on a small set, the one or ones that have a stated mix of reflexive, symmetric and transitive. · skeleton: each relation that has exactly the stated properties named (1 for each relation named); no working is marked
- MA-01-008 [VERIFIED] NUM · FAM-01-01 Equivalence relations · Add the fewest ordered pairs to give a relation stated properties · Asks you to write the smallest set of ordered pairs to add to a relation on a small set so that it becomes reflexive, an equivalence relation, or as stated. · skeleton: the ordered pairs to be added listed in full, every pair needed and no other (1 to 2, the whole part)
- MA-01-009 [VERIFIED] MCQ · FAM-01-01 Equivalence relations · Identify the properties of a given relation (MCQ) · Asks you to choose, from four options, which of reflexive, symmetric and transitive a given relation is. · skeleton: correct option from the key (1); no working is marked
- MA-01-010 [VERIFIED] MCQ · FAM-01-03 Counting relations and functions · Count the reflexive relations on a finite set (MCQ) · Asks you to choose, from four options, how many reflexive relations can be defined on a small finite set. · skeleton: correct option from the key (1); no working is marked
- MA-01-011 [VERIFIED] AR · FAM-01-01 Equivalence relations · Judge a claim that a relation is an equivalence relation (A-R) · Asks you to judge whether a given relation is an equivalence relation, whether the stated reason about equivalence relations is true, and whether the reason explains the assertion. · skeleton: correct option from the key (1); no working is marked
- MA-01-012 [VERIFIED] NUM · FAM-01-03 Counting relations and functions · Count the one-one functions from one finite set to another · Asks you to count the one-one functions from one small finite set to another, comparing the sizes of the two sets. · skeleton: number of one-one functions stated with the reason from the sizes of the two sets (2)
- MA-01-013 [VERIFIED] NUM · FAM-01-04 Elements, domain and range of a relation · List the elements of a relation given by a rule · Asks you to write every ordered pair of a relation defined by a rule between small sets. · skeleton: every ordered pair satisfying the rule listed as the set R (1)
- MA-01-014 [VERIFIED] NUM · FAM-01-04 Elements, domain and range of a relation · Find the domain and range of a relation or function · Asks you to find the domain and the range of a relation given by a rule, or the range of a function on a stated domain. · skeleton: relation listed as ordered pairs where the rule is an equation (1 where printed); domain as the set of first elements (1/2); range as the set of second elements or images (1/2)
- MA-01-015 [VERIFIED] NUM · FAM-01-02 Types of functions · Find the pre-image of a value under a function · Asks you to find the element of the domain whose image is a given value, rejecting any root outside the domain. · skeleton: equation f(x) = given value solved, the root outside the domain rejected, the pre-image stated (1)
- MA-01-016 [VERIFIED] CON · FAM-01-02 Types of functions · Check whether a function given by a formula is one-one, or onto · Asks you to test one property only, one-one or onto, of a function given by a formula, by working or by a counterexample. · skeleton: one-one: f(x1) = f(x2) set up (1) and reduced to x1 = x2, or two elements with the same image (1); onto: y = f(x) solved for x (1) and the range compared with the codomain, or a codomain value with no pre-image (1); a one-mark part gives only the deciding line
- MA-01-017 [VERIFIED] CON · FAM-01-02 Types of functions · Decide whether a function on finite sets is one-one, onto or bijective · Asks you to decide whether a function from a finite set, given as pairs or by a situation, is one-one, onto or bijective, with the reason. · skeleton: verdict stated (1/2 to 1); reason: two elements with the same image, the range compared with the codomain, or the sizes of the two sets compared (1/2 to 1)
- MA-01-018 [VERIFIED] CON · FAM-01-02 Types of functions · Decide whether a relation is a function, with reason · Asks you to decide whether a relation between two sets is a function, naming an element with no image or with two images. · skeleton: verdict with reason: an element of the domain with no image, or with two images (1)
- MA-01-019 [VERIFIED] AR · FAM-01-02 Types of functions · Judge a claim that a function is one-one, onto or bijective (A-R) · Asks you to judge whether a claim that a function is one-one, onto or bijective is true, whether the reason is true, and whether it explains the claim. · skeleton: correct option from the key (1); no working is marked
- MA-01-020 [VERIFIED] AR · FAM-01-05 Algebra of functions · Judge the domain of a sum of two functions (A-R) · Asks you to judge a claim about the domain of the sum of two functions, the reason that it is the intersection of their domains, and whether it explains. · skeleton: correct option from the key (1); no working is marked
- MA-01-021 [VERIFIED] MCQ · FAM-01-02 Types of functions · Decide whether a function is one-one, onto or both (MCQ) · Asks you to choose, from four options, whether a given function is one-one, onto, both or neither, or which listed function is a bijection. · skeleton: correct option from the key (1); no working is marked
- MA-01-022 [VERIFIED] PRF · FAM-01-01 Equivalence relations · Prove a relation is an equivalence relation and find an equivalence class · Asks you to prove that a given relation is reflexive, symmetric and transitive, then write the equivalence class of a given element. · skeleton: reflexive: every element related to itself, with reason from the defining condition (1); symmetric: from the given pair derive the reversed pair (1, or 1 1/2); transitive: combine the two given pairs to get the third (2); equivalence class of the given element listed (1, or 1/2 with the conclusion)
- MA-01-023 [VERIFIED] PRF · FAM-01-02 Types of functions · Show a function is neither one-one nor onto and find a pre-image · Asks you to show that a given function is neither one-one nor onto, then find every element of the domain whose image is a given value. · skeleton: one-one: f(x1) = f(x2) reduced to two cases, so two elements share an image (2); onto: y = f(x) solved for x, the range found smaller than the codomain (2); equation f(x) = given value solved for all its roots (1)
- MA-01-024 [VERIFIED] MCQ · FAM-01-01 Equivalence relations · Answer a question on the equivalence classes of a relation (MCQ) · Asks you to choose, from four options, the number of equivalence classes of a relation, or the statement about equivalence classes that is not true. · skeleton: correct option from the key (1); no working is marked
- MA-01-025 [VERIFIED] AR · FAM-01-01 Equivalence relations · Judge a claim that a relation has or lacks one property (A-R) · Asks you to judge a claim that a relation has or lacks one property, such as reflexivity, whether the reason is true, and whether it explains the claim. · skeleton: correct option from the key (1); no working is marked
- MA-01-026 [VERIFIED] MCQ · FAM-01-02 Types of functions · Find the codomain that makes a function onto (MCQ) · Asks you to choose, from four options, the codomain for which a given function becomes onto, that is, its range. · skeleton: correct option from the key (1); no working is marked

## Rows

### 2024-6512-Q13
- chapter 01 · topic T-01-01 · q_type MCQ · marks_part - · q_marks 1 · 2024 MAIN · rel origin
- stem: A relation R defined on set A = {x : x in Z and 0 <= x <= 10} as R = {(x, y) : x = y} is given to be an equivalence relation. The number of equivalence classes is :
- givens: A = {x : x in Z and 0 <= x <= 10}; R = {(x, y) : x = y}, an equivalence relation
- unknown: number of equivalence classes
- options: A) 1 | B) 2 | C) 10 | D) 11
- printed scoring lines (marks): (D) [1]

### 2024-6521-Q02
- chapter 01 · topic T-01-02 · q_type MCQ · marks_part - · q_marks 1 · 2024 MAIN · rel origin
- stem: Let f : R_+ -> [-5, inf) be defined as f(x) = 9x^2 + 6x - 5, where R_+ is the set of all non-negative real numbers. Then, f is :
- givens: f : R_+ -> [-5, inf), R_+ the set of all non-negative real numbers; f(x) = 9x^2 + 6x - 5
- unknown: whether f is one-one, onto, bijective
- options: A) one-one | B) onto | C) bijective | D) neither one-one nor onto
- printed scoring lines (marks): (C) [1]

### 2024-6522-Q14
- chapter 01 · topic T-01-01 · q_type MCQ · marks_part - · q_marks 1 · 2024 MAIN · rel origin
- stem: Which of the following statements is not true about equivalence classes A_i (i = 1, 2, .... n) formed by an equivalence relation R defined on a set A ?
- givens: equivalence classes A_i (i = 1, 2, .... n) formed by an equivalence relation R defined on a set A
- unknown: the statement that is not true
- options: A) u_(i=1)^n A_i = A | B) A_i n A_j != phi, i != j | C) x in A_i and x in A_j => A_i = A_j | D) All elements of A_i are related to each other, for all i
- printed scoring lines (marks): (B) [1]

### 2024-6523-Q33A
- chapter 01 · topic T-01-02 · q_type PRF · marks_part - · q_marks 5 · 2024 MAIN · rel origin
- stem: (a) Show that a function f : R -> R defined as f(x) = x^2 + x + 1 is neither one-one nor onto. Also, find all the values of x for which f(x) = 3.
- givens: f : R -> R, f(x) = x^2 + x + 1; f(x) = 3
- unknown: proof that f is neither one-one nor onto; all x with f(x) = 3
- printed scoring lines (marks): Let f(x_1) = f(x_2) for some x_1, x_2 in R; Then x_1^2 + x_1 + 1 = x_2^2 + x_2 + 1 => (x_1 - x_2)(1 + x_1 + x_2) = 0 => x_1 - x_2 = 0 or x_1 + x_2 = -1 => x_1 = x_2 or x_1 + x_2 = -1 so if x_1 + x_2 = -1, x_1 != x_2; Hence f is not one -one [2] | Let y = f(x) where x in R; Then y = x^2 + x + 1 => x^2 + x + 1 - y = 0 => x = (-1 +- sqrt(4y - 3))/2; For x to be real, 4y - 3 >= 0 => y >= 3/4; Hence, range = [3/4, inf) != codomain; Hence, f is not onto. [2] | f(x) = 3 => x^2 + x + 1 = 3 => x^2 + x - 2 = 0 => x = (-1 +- sqrt(9))/2 = -2, 1 [1]

### 2024-6533-Q33
- chapter 01 · topic T-01-02 · q_type NUM · marks_part - · q_marks 5 · 2024 MAIN · rel origin
- stem: Let A = R - {3} and B = R - {a}. Find the value of 'a' such that the function f : A -> B defined by f(x) = (x - 2)/(x - 3) is onto. Also, check whether the given function is one-one or not.
- givens: A = R - {3}; B = R - {a}; f : A -> B, f(x) = (x - 2)/(x - 3)
- unknown: value of 'a' for f onto; whether f is one-one
- printed scoring lines (marks): For onto, let f(x) = y; (x - 2)/(x - 3) = y => x - 2 = xy - 3y (the first clause is printed with no mark of its own) [0.5] | => x(1 - y) = 2 - 3y => x = (2 - 3y)/(1 - y) [1] | For y = 1, x in A therefore Range = R - {1} therefore a = 1 (sic; for y != 1, x = (2 - 3y)/(1 - y) is in A, so Range = R - {1} and a = 1) [1] | For one-one: Let f(x_1) = f(x_2) where x_1, x_2 in A => (x_1 - 2)/(x_1 - 3) = (x_2 - 2)/(x_2 - 3) (the first two lines are printed with no mark of their own) [1] | => x_1 x_2 - 3x_1 - 2x_2 + 6 = x_2 x_1 - 2x_1 - 3x_2 + 6 [1] | => x_1 = x_2; therefore f is one - one. (the last line is printed with no mark of its own) [0.5]

### 2024-6551-Q36A-i
- chapter 01 · topic T-01-01 · q_type CON · marks_part - · q_marks 4 · 2024 MAIN · rel origin
- stem: (i) Find whether the relation R is symmetric or not.
- givens: L the set of all rail lines on the railway track; R = {(l_1, l_2) : l_1 is parallel to l_2} on L
- unknown: whether R is symmetric
- case passage: Students visiting a railway museum see an exhibit of many rail lines near a station (a photograph of a railway yard is printed); L is the set of all rail lines on the track and R = {(l_1, l_2) : l_1 is parallel to l_2}. The sub-parts of (a) ask whether R is symmetric, whether it is transitive, and for the set of lines related to y = 3x + 2; the alternative (b) asks whether S = {(l_1, l_2) : l_1 is perpendicular to l_2} is symmetric and transitive.
- figure (photo, printed): Boxed high-contrast black-and-white photograph of a railway yard: several parallel rail tracks run from the foreground towards a station with a long shed roof and a locomotive under an arched gantry on the right, wooded hills behind. Decorative; no text or numbers printed. · values: 
- printed scoring lines (marks): (a) (i) Let (l_1, l_2) in R => l_1 || l_2 => l_2 || l_1 => (l_2, l_1) in R, therefore R is a symmetric relation [1]

### 2024-6551-Q36A-iii
- chapter 01 · topic T-01-01 · q_type APP · marks_part - · q_marks 4 · 2024 MAIN · rel origin
- stem: (iii) If one of the rail lines on the railway track is represented by the equation y = 3x + 2, then find the set of rail lines in R related to it.
- givens: L the set of all rail lines on the railway track; R = {(l_1, l_2) : l_1 is parallel to l_2} on L; one rail line y = 3x + 2
- unknown: set of rail lines related to y = 3x + 2
- case passage: Students visiting a railway museum see an exhibit of many rail lines near a station (a photograph of a railway yard is printed); L is the set of all rail lines on the track and R = {(l_1, l_2) : l_1 is parallel to l_2}. The sub-parts of (a) ask whether R is symmetric, whether it is transitive, and for the set of lines related to y = 3x + 2; the alternative (b) asks whether S = {(l_1, l_2) : l_1 is perpendicular to l_2} is symmetric and transitive.
- figure (photo, printed): Same photograph as F-2024-6551-01 (shared case figure of Q36 (a): railway yard with parallel tracks). · values: 
- printed scoring lines (marks): (iii) The set is {l : l is a line of type y = 3x + c, c in R} [2]

### 2024C-65S2-Q32
- chapter 01 · topic T-01-01 · q_type CON · marks_part - · q_marks 5 · 2024 COMPT · rel origin
- stem: Check whether the relation S in the set R of real numbers, defined as S = {(a, b) : a <= b^2} is reflexive, symmetric or transitive. Also, determine all x in R such that (x, x) in S.
- givens: S on R; S = {(a, b) : a <= b^2}
- unknown: reflexive, symmetric, transitive; all x in R with (x, x) in S
- printed scoring lines (marks): Reflexive: Let 1/2 not<= (1/2)^2, therefore S is not reflexive. [1] | Symmetric: 1 <= 2^2 => (1, 2) in S but 2 not<= 1^2 => (2, 1) not in S. therefore S is not symmetric. [1.5] | Transitive: 10 <= 6^2 => (10, 6) in S & 6 <= 3^2 => (6, 3) in S but 10 not<= 3^2 => (10, 3) not in S; therefore S is not Transitive. [1.5] | Let (x, x) in S <=> x <= x^2 <=> x in R - (0, 1) [1]
