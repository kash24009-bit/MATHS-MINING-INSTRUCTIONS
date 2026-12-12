# S6-CH01-r0951 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 78; sample 8 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

Decide each row's code by MAT-10's pattern test (§3.1 to §3.4): pick the one code below whose scoring skeleton a student who has mastered it would use to score full marks on this row with no new idea. If no code passes, write NEW and describe the pattern.
The decisions already made are hidden on purpose; do not open j/CLASSIFY.csv, work/, work/done/ or any S6 file.

## Codebook (chapters 01; VERIFIED codes; DRAFT seeds listed for reference only, never to be chosen)
- MA-01-001 [VERIFIED] CON · FAM-01-01 Equivalence relations · Check whether a relation is an equivalence relation · Asks you to check reflexive, symmetric and transitive for a given relation and say whether it is an equivalence relation. · skeleton: reflexive: every element related to itself, with reason from the defining condition (1 1/2); symmetric: from the given relation derive the reversed relation (1 1/2); transitive: combine the two given relations to get the third (1 1/2); conclusion that R is reflexive, symmetric and transitive, hence an equivalence relation (1/2)
- MA-01-002 [VERIFIED] CON · FAM-01-01 Equivalence relations · Decide which of reflexive, symmetric and transitive a relation is · Asks you to test each property for a given relation, giving a reason where it holds and a counterexample where it fails. · skeleton: reflexive: every element related to itself, from the defining condition, or one element that is not (1); symmetric: the reversed pair shown to be in R, or a pair whose reverse is not (1); transitive: two given relations combined to give the third, or a counterexample triple (1)
- MA-01-003 [DRAFT] NUM · FAM-01-01 Equivalence relations · Find the equivalence class of an element · Asks you to list every element related to a given element under an equivalence relation. · skeleton: rule applied; set of related elements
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

## Rows

### 2025-6511-Q37-i
- chapter 01 · topic T-01-01 · q_type CON · marks_part - · q_marks 4 · 2025 MAIN · rel origin
- stem: (i) Identify the relation which is reflexive, transitive but not symmetric.
- givens: A = {1, 2, 3}; R_1 = {(2, 3), (3, 2)}; R_2 = {(1, 2), (1, 3), (3, 2)}; R_3 = {(1, 2), (2, 1), (1, 1)}; R_4 = {(1, 1), (1, 2), (3, 3), (2, 2)}; R_5 = {(1, 1), (1, 2), (3, 3), (2, 2), (2, 1), (2, 3), (3, 2)}
- unknown: the relation that is reflexive and transitive but not symmetric
- case passage: A class-room teacher writes five relations R_1 to R_5 on the set A = {1, 2, 3} to assess her students on relations. The sub-parts ask which relation is reflexive and transitive but not symmetric, which is reflexive and symmetric but not transitive, and either which are symmetric but neither reflexive nor transitive or what pairs make R_2 an equivalence relation.
- printed scoring lines (marks): (i) R_4 [1]

### 2025-6541-Q03
- chapter 01 · topic T-01-02 · q_type MCQ · marks_part - · q_marks 1 · 2025 MAIN · rel origin
- stem: For real x, let f(x) = x^3 + 5x + 1. Then :
- givens: f(x) = x^3 + 5x + 1, x real
- unknown: whether f is one-one and onto on R
- options: A) f is one-one but not onto on R | B) f is onto on R but not one-one | C) f is one-one and onto on R | D) f is neither one-one nor onto on R
- printed scoring lines (marks): (C) [1]

### 2025-6551-Q37-ii
- chapter 01 · topic T-01-02 · q_type CON · marks_part 1 · q_marks 4 · 2025 MAIN · rel origin
- stem: (ii) Give reasons to support your answer to (i).
- givens: A = set of 30 students of class XII; f : A -> N, f(x) = Roll Number of student x, as in the passage
- unknown: reason for the answer to (i)
- case passage: A is the set of 30 students of class XII in a school and f : A -> N gives each student x his Roll Number. The sub-parts ask whether f is bijective and why, and either to list the seating relation R = {(x, y) : y = 3x} on Roll Numbers and test it for reflexivity, symmetry and transitivity, or to list R = {(x, y) : y = x^3} and decide whether it is a function.
- printed scoring lines (marks): (ii) Range = {1, 2, 3, 4, ..., 30} and codomain = N [0.5] | Since, Range != codomain => f is not onto and hence f is not bijective. [0.5]

### 2025-65B-Q38A-iii
- chapter 01 · topic T-01-02 · q_type CON · marks_part - · q_marks 4 · 2025 MAIN · rel origin
- stem: (iii) (a) Let f : N -> N be defined as f(x) = x^2. Find whether f is one-one function. Also, find if it is an onto function.
- givens: swing traced the parabola y = x^2, as in the passage; f : N -> N, f(x) = x^2
- unknown: whether f is one-one; whether f is onto
- case passage: Rajesh, a Class XII student, sees a huge swing at an exhibition that traces the parabola y = x^2. The sub-parts ask whether f(x) = x^2 is one-one and whether it is onto as a function from R to R, and then either from N to N or from N to {1, 4, 9, 16, ......}.
- printed scoring lines (marks): (iii) (a) f : N -> N, f(x) = x^2. Let, f(x_1) = f(x_2) for some x_1, x_2 in N => x_1^2 = x_2^2 => x_1 = x_2. Hence, f is one-one [1] | For, y = 5 in N (codomain) there does not exist any x (domain) such that f(x) = 5. So f is not onto [1]

### 2025C-65BS-Q01
- chapter 01 · topic T-01-01 · q_type MCQ · marks_part - · q_marks 1 · 2025 COMPT · rel origin
- stem: Let A = {a, b}, then the number of reflexive relations defined on A is :
- givens: A = {a, b}
- unknown: number of reflexive relations on A
- options: A) 16 | B) 8 | C) 4 | D) 2
- printed scoring lines (marks): (C) [1]

### 2025C-65S1-Q19
- chapter 01 · topic T-01-02 · q_type AR · marks_part - · q_marks 1 · 2025 COMPT · rel origin
- stem: Consider the function f : R -> R, defined as f(x) = x^3. Assertion (A): f(x) is a one-one function. Reason (R): f(x) is a one-one function, if co-domain = range.
- givens: f : R -> R, f(x) = x^3; Assertion: f(x) is a one-one function; Reason: f(x) is a one-one function, if co-domain = range
- unknown: truth of A and R and whether R explains A
- printed scoring lines (marks): (C) [1]

### 2026-6551-Q36-ii
- chapter 01 · topic T-01-02 · q_type CON · marks_part 1 · q_marks 4 · 2026 MAIN · rel origin
- stem: (ii) Let R be a relation from A -> B such that R = {(G_1, B_1), (G_2, B_2), (G_3, B_2), (G_4, B_3), (G_1, B_2)}. Is R an injective function ? Justify your answer.
- givens: Set A = {G_1, G_2, G_3, G_4} (girl students) and Set B = {B_1, B_2, B_3} (boy students), 7 of 80 students selected, as in the passage; R = {(G_1, B_1), (G_2, B_2), (G_3, B_2), (G_4, B_3), (G_1, B_2)}
- unknown: whether R is an injective function, with reason
- case passage: A school selects 7 of 80 students by an essay competition for a project on Sustainability, the girls forming Set A = {G_1, G_2, G_3, G_4} and the boys Set B = {B_1, B_2, B_3}. The sub-parts ask for the number of relations from A to B, whether a given relation R from A to B is an injective function, and either whether the same-colony relation on A is an equivalence relation or whether any function from B to A is bijective.
- printed scoring lines (marks): (ii) No R is not injective [0.5] | It is not a function as G_1 has two images B_1 and B_2 [0.5]

### 2026-65B-Q36A-iii
- chapter 01 · topic T-01-01 · q_type CON · marks_part 2 · q_marks 4 · 2026 MAIN · rel origin
- stem: (iii) (a) Check whether R in B is symmetric or transitive.
- givens: A = {Ramesh, Divya} (players); B = {1, 2, 3, 4, 5, 6} (outcomes of the die); R : B -> B, R = {(x, y) : y is divisible by x}
- unknown: whether R is symmetric; whether R is transitive
- case passage: Two friends, Ramesh and Divya, play Ludo, with A = {Ramesh, Divya} the set of players and B = {1, 2, 3, 4, 5, 6} the set of outcomes of the die, and R : B -> B is defined by R = {(x, y) : y is divisible by x}. The sub-parts ask for all elements of R, whether R is reflexive, and either whether R is symmetric or transitive or, for R_1 = {(x, y) : x = 2y, x, y in B}, whether R_1 is reflexive, symmetric or transitive.
- printed scoring lines (marks): (iii)(a) R is not symmetric but is transitive as (1, 2) in R but (2, 1) not in R [2]
