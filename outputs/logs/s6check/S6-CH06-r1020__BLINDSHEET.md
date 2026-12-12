# S6-CH06-r1020 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 148; sample 15 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

Decide each row's code by MAT-10's pattern test (§3.1 to §3.4): pick the one code below whose scoring skeleton a student who has mastered it would use to score full marks on this row with no new idea. If no code passes, write NEW and describe the pattern.
The decisions already made are hidden on purpose; do not open j/CLASSIFY.csv, work/, work/done/ or any S6 file.

## Codebook (chapters 06; VERIFIED codes; DRAFT seeds listed for reference only, never to be chosen)
- MA-06-001 [VERIFIED] APP · FAM-06-01 Rate of change · Find the rate of change of a quantity · Asks you to relate the rates of change of connected quantities through a formula and the chain rule, such as the area of a circle and a height. · skeleton: variables named, the given rates and the rate to be found written (1/2); relation between the quantities differentiated with respect to time, the chain rule linking the given rates to the unknown rate (1 1/2); unknown rate found at the given instant, with unit, stated in context (1)
- MA-06-002 [VERIFIED] NUM · FAM-06-02 Increasing and decreasing · Find intervals where a function is increasing or decreasing · Asks you to find where the derivative is positive or negative and write the intervals. · skeleton: derivative of the function (1 of 2; 2 of 5); critical points from the derivative equated to zero (1/2 of 2; 1 of 5); sign of the derivative in each sub-interval and the intervals of increase and of decrease stated (1/2 of 2; 1 each of 5)
- MA-06-003 [VERIFIED] PRF · FAM-06-02 Increasing and decreasing · Show a function is increasing or decreasing on an interval · Asks you to show the sign of the derivative on a given interval and conclude. · skeleton: derivative of the function (1 of 2; 1 1/2 of 3); sign of the derivative on the given interval shown with its reason (1/2 of 2; 1 of 3); conclusion that the function is increasing there (1/2)
- MA-06-004 [VERIFIED] NUM · FAM-06-03 Local extrema · Find local maxima and minima using the first derivative test · Asks you to find critical points and use the change of sign of the derivative to classify them. · skeleton: derivative found and factorised (1); critical point from the derivative equated to zero (1/2); sign of the derivative on either side of each critical point, and the point classified as a local maximum, a local minimum or neither (1/2)
- MA-06-005 [VERIFIED] APP · FAM-06-03 Local extrema · Find local extrema using the second derivative test · Asks you to use the sign of the second derivative at a stationary point to decide a maximum or minimum, then find that value. · skeleton: second derivative found and its sign at the stationary point, so a maximum there by the second derivative test (1/2); maximum value by substituting the stationary point into the function, stated in context (1/2)
- MA-06-006 [VERIFIED] NUM · FAM-06-04 Absolute extrema · Find absolute maximum and minimum values on a closed interval · Asks you to compare the function's values at critical points and at the ends of a closed interval. · skeleton: derivative of the function (1); critical points in the interval from the derivative equated to zero (1/2 to 1); values of the function at the critical points and the end points (1/2 to 2); greatest and least of them stated as the absolute maximum and minimum, or combined as asked (1/2 to 1)
- MA-06-007 [VERIFIED] APP · FAM-06-05 Optimisation problems · Solve a maxima or minima word problem · Asks you to form a function for a quantity like area, volume or cost and find its greatest or least value. · skeleton: variables named and the constraint used to write the quantity in one variable (1 to 2 1/2); derivative equated to zero and the critical value found (1 1/2 to 2 1/2); sign of the second derivative there, so a maximum or minimum (1/2 to 1); dimensions or values stated (1/2)
- MA-06-008 [VERIFIED] PRF · FAM-06-05 Optimisation problems · Show a shape gives the maximum or minimum area or volume · Asks you to prove that a given condition gives the greatest or least area or volume of a shape. · skeleton: constraint and the quantity written in one variable (1 1/2 of 3; 2 of 5); derivative equated to zero and the critical value found (1); sign of the second derivative there (1/2 of 3; 1 of 5); conclusion that the stated shape or dimension gives the greatest or least value (1/2 of 3; 1 of 5)
- MA-06-009 [VERIFIED] MCQ · FAM-06-02 Increasing and decreasing · Find where a function is increasing or decreasing (MCQ) · Asks you to choose, from four options, the interval in which a function with a parameter is decreasing, from the sign of its derivative. · skeleton: correct option from the key (1); no working is marked
- MA-06-010 [VERIFIED] APP · FAM-06-03 Local extrema · Find the stationary point of a given function · Asks you to set the first derivative of a given function equal to zero and solve for the value of the variable at the stationary point. · skeleton: first derivative of the given function equated to zero and solved for the value of the variable at the stationary point, stated in context (1)
- MA-06-011 [VERIFIED] APP · FAM-06-05 Optimisation problems · Evaluate a model at a given input and compare with its maximum · Asks you to substitute a given input into the model function, then compare the value with the maximum found earlier: the shortfall, or whether returns diminish. · skeleton: value of the model at the given input by substitution (1); value compared with the maximum: the shortfall found by subtraction, or the value judged below the optimum, so the returns are diminishing (1)
- MA-06-012 [VERIFIED] APP · FAM-06-01 Rate of change · Find a rate from a relation between two changing quantities · Asks you to differentiate a relation tying two changing quantities, such as a ladder's ends or a cylinder's radius and height, and find one rate from the other. · skeleton: given rates and the rate to be found written (1/2); relation between the quantities written and differentiated with respect to time, through both changing variables (1 to 1 1/2); values at the instant substituted and the rate found, with unit and sense (1/2 to 1)
- MA-06-013 [VERIFIED] APP · FAM-06-01 Rate of change · Show how a rate varies when another rate is constant · Asks you to show how a rate depends on the radius or edge when another rate is constant or proportional to the surface area, using a constant of proportionality. · skeleton: given rate written with a constant of proportionality (1/2 to 1); volume or area differentiated with respect to time and equated to it (1); required rate found in terms of the radius or edge and the conclusion stated (1/2 to 1)
- MA-06-014 [VERIFIED] APP · FAM-06-01 Rate of change · Find how fast the slope of a curve changes · Asks you to write the slope of a curve as its derivative, differentiate it with respect to time through the given rate of x, and evaluate it. · skeleton: slope written as the derivative of the curve (1/2 to 1); slope differentiated with respect to time using the given rate of x (1/2); rate evaluated at the given x, with its sense (1/2 to 1)
- MA-06-015 [VERIFIED] APP · FAM-06-01 Rate of change · Find the rate of change of a quantity given as a function · Asks you to write a quantity directly in terms of the given variable and differentiate it to get its rate of change. · skeleton: quantity written in terms of the variable from the given formula (1/2 to 1); derivative with respect to that variable, with unit where given (1 to 2)
- MA-06-016 [VERIFIED] MCQ · FAM-06-01 Rate of change · Find a rate of change from a formula (MCQ) · Asks you to choose, from four options, a rate of change found by differentiating a volume or area formula and using the given rate. · skeleton: correct option from the key (1); no working is marked
- MA-06-017 [VERIFIED] MCQ · FAM-06-01 Rate of change · Find a value where two rates are in a given ratio (MCQ) · Asks you to choose, from four options, the radius, surface area or value of x at which one rate equals a given multiple of another. · skeleton: correct option from the key (1); no working is marked
- MA-06-018 [VERIFIED] MCQ · FAM-06-01 Rate of change · Find a particle's velocity or time to rest (MCQ) · Asks you to choose, from four options, when a particle comes to rest or its velocity when its acceleration is zero, from its distance function. · skeleton: correct option from the key (1); no working is marked
- MA-06-019 [VERIFIED] NUM · FAM-06-02 Increasing and decreasing · Find parameter values that make a function increasing or decreasing · Asks you to find the values of a constant for which a function is increasing or decreasing on R or an interval, from the sign of its derivative. · skeleton: derivative of the function (1/2 to 1); bounds of the derivative on the given domain, or the condition that it is never negative or never positive, rewritten (1/2 to 1); values of the constant from the condition (1/2 to 1)
- MA-06-020 [VERIFIED] MCQ · FAM-06-02 Increasing and decreasing · Find parameter values that make a function monotonic (MCQ) · Asks you to choose, from four options, the values or the least value of a constant for which a function is increasing or decreasing, from the sign of its derivative. · skeleton: correct option from the key (1); no working is marked
- MA-06-021 [VERIFIED] MCQ · FAM-06-02 Increasing and decreasing · Decide whether a function is increasing or decreasing everywhere (MCQ) · Asks you to choose, from four options, the nature of a function on R, increasing, decreasing or with an extreme value, from the sign of its derivative. · skeleton: correct option from the key (1); no working is marked
- MA-06-022 [VERIFIED] AR · FAM-06-02 Increasing and decreasing · Judge a claim that a function is decreasing (A-R) · Asks you to judge a claim that a function is decreasing on R, a reason about a negative derivative, and whether the reason explains the claim. · skeleton: correct option from the key (1); no working is marked
- MA-06-023 [VERIFIED] APP · FAM-06-05 Optimisation problems · Write the relation between the variables a case describes · Asks you to write, from a case's description or figure, the equation linking its variables, such as a fixed perimeter, a fencing length or a cone's radius and height. · skeleton: relation between the variables from the given perimeter, length, angle or rule (1)
- MA-06-024 [VERIFIED] APP · FAM-06-05 Optimisation problems · Express a quantity as a function of one variable · Asks you to use a case's condition to write its area, revenue, length or perimeter as a function of a single variable. · skeleton: formula for the quantity written (1/2 to 1); the condition used to remove the other variable and the function of one variable stated (1/2 to 1)
- MA-06-025 [VERIFIED] APP · FAM-06-05 Optimisation problems · Differentiate the function formed in a case · Asks you to differentiate the area, volume or earnings function of a case with respect to its variable, after removing any other variable through the given condition. · skeleton: condition used to write the quantity in one variable, where not done earlier (1 1/2); derivative with respect to that variable (1/2 to 1)
- MA-06-026 [VERIFIED] APP · FAM-06-05 Optimisation problems · Find or show where a case's function is greatest or least · Asks you to find, or show, where a function already formed is greatest or least, by its first and second derivatives, and give the extreme value or relation. · skeleton: derivative of the function (1/2); derivative equated to zero and the critical value found (1/2 to 1); second derivative sign there, or the change of sign of the first derivative, so a maximum or minimum (1/2 to 1); value of the variable, extreme value or relation stated (1/2 to 1)
- MA-06-027 [VERIFIED] NUM · FAM-06-03 Local extrema · Find constants from a given critical point of a curve · Asks you to find the constants of a function from a given critical point: the point lies on the curve and the derivative is zero there. · skeleton: point substituted in the curve to give one equation (1); derivative of the function (1); derivative equated to zero at the point to give a second equation (1/2); constants found by solving the two (1/2)
- MA-06-028 [VERIFIED] NUM · FAM-06-06 Greatest slope of a curve · Find the maximum slope of a curve · Asks you to treat the slope of a curve as a function, find where its derivative is zero, test it by the second derivative and give the greatest slope. · skeleton: slope written as the derivative of the curve (1); derivative of the slope (1/2); equated to zero for its critical point (1/2); second derivative of the slope negative there (1/2); maximum slope evaluated (1/2)
- MA-06-029 [VERIFIED] MCQ · FAM-06-06 Greatest slope of a curve · Find where the slope of a curve is greatest (MCQ) · Asks you to choose, from four options, the point of a cubic curve at which its slope is greatest. · skeleton: correct option from the key (1); no working is marked
- MA-06-030 [VERIFIED] MCQ · FAM-06-04 Absolute extrema · Find the absolute maximum or minimum on a closed interval (MCQ) · Asks you to choose, from four options, the greatest or least value of a function on a closed interval, comparing its critical points and end points. · skeleton: correct option from the key (1); no working is marked
- MA-06-031 [VERIFIED] MCQ · FAM-06-03 Local extrema · Find a critical point or local extreme value (MCQ) · Asks you to choose, from four options, the critical point or the least value of a function such as x to the power x. · skeleton: correct option from the key (1); no working is marked
- MA-06-032 [VERIFIED] MCQ · FAM-06-03 Local extrema · Choose the true statement about a function's maximum or minimum (MCQ) · Asks you to choose, from four options, the true or the incorrect statement about the local or absolute extreme values of a given function. · skeleton: correct option from the key (1); no working is marked

## Rows

### 2025-6511-Q26
- chapter 06 · topic T-06-01 · q_type APP · marks_part - · q_marks 3 · 2025 MAIN · rel origin
- stem: The side of an equilateral triangle is increasing at the rate of 3 cm/s. At what rate its area increasing (sic) when the side of the triangle is 15 cm ?
- givens: equilateral triangle; side increasing at 3 cm/s; side 15 cm
- unknown: rate of increase of the area
- printed scoring lines (marks): Let 'a' be the side of the triangle, so da/dt = 3 cm/s [0.5] | Now area of an equilateral triangle, A = (sqrt(3)/4) a^2 => dA/dt = (sqrt(3) a/2) x da/dt [1.5] | therefore (dA/dt)_(a = 15 cm) = (sqrt(3) x 15/2) x 3 = (45 sqrt(3))/2 cm^2/s [1]

### 2025-6541-Q22B
- chapter 06 · topic T-06-02 · q_type PRF · marks_part - · q_marks 2 · 2025 MAIN · rel origin
- stem: (b) If f(x) = x + 1/x, x >= 1, show that f is an increasing function.
- givens: f(x) = x + 1/x, x >= 1
- unknown: f increasing
- printed scoring lines (marks): f(x) = x + 1/x => f'(x) = 1 - 1/x^2 = (x^2 - 1)/x^2 [1] | Now (x^2 - 1)/x^2 >= 0 for all x >= 1 [0.5] | => f'(x) >= 0 => f is an increasing function. [0.5]

### 2025-6542-Q25
- chapter 06 · topic T-06-03 · q_type NUM · marks_part - · q_marks 2 · 2025 MAIN · rel origin
- stem: Find the local maxima and local minima of the function f(x) = (8/3)x^3 - 12x^2 + 18x + 5.
- givens: f(x) = (8/3)x^3 - 12x^2 + 18x + 5
- unknown: local maxima and local minima of f
- printed scoring lines (marks): f(x) = (8/3)x^3 - 12x^2 + 18x + 5 => f'(x) = 8x^2 - 24x + 18 [0.5] | = 2(4x^2 - 12x + 9) = 2(2x - 3)^2 [0.5] | For critical points, Put f(x) = 0 (sic; f'(x) = 0 is meant, as the next step shows) => 2(2x - 3)^2 = 0 => x = 3/2 [0.5] | since f'(x) does not change the sign as crosses x = 3/2 from left to right, f has no local maxima or local minima. [0.5]

### 2025-6551-Q36B-iii
- chapter 06 · topic T-06-03 · q_type PRF · marks_part 2 · q_marks 4 · 2025 MAIN · rel origin
- stem: (iii) (b) If surface area (S) is constant, the volume (V) = (1/4)(Sx - 2x^3), x being the edge of base. Show that volume (V) is maximum for x = sqrt(S/6).
- givens: closed wooden cuboidal box with a square base; fixed volume; surface area to be minimum, as in the passage; surface area S constant; V = (1/4)(Sx - 2x^3); x edge of base
- unknown: V maximum at x = sqrt(S/6)
- case passage: A carpenter makes a closed wooden cuboidal box with a square base and fixed volume, and wants its surface area to be minimum because he is short of paint. The sub-parts ask for the surface area S in terms of the base edge x and the volume V, for dS/dx, and either for the relation between x and the height y that makes S minimum or to show that, for constant S, the volume V = (1/4)(Sx - 2x^3) is maximum at x = sqrt(S/6).
- printed scoring lines (marks): (iii) (b) V = (1/4)(Sx - 2x^3) => dV/dx = (1/4)(S - 6x^2) [1] | Put dV/dx = 0 => x = sqrt(S/6) [0.5] | (d^2V/dx^2)_(x = sqrt(S/6)) = -3sqrt(S/6) < 0 => Volume is maximum for x = sqrt(S/6). [0.5]

### 2025-6561-Q37-ii
- chapter 06 · topic T-06-03 · q_type APP · marks_part 1 · q_marks 4 · 2025 MAIN · rel origin
- stem: (ii) Find the derivative of the area (A) with respect to the height on the wall (x), and find its critical point.
- givens: ladder of fixed length h placed along the wall, free to move along the height of the wall, as in the passage; picture F-2025-6561-07; area A of the right triangle in terms of h and x, from (i)
- unknown: dA/dx; critical point
- case passage: A ladder of fixed length h is placed along a wall, free to move along its height, forming a right triangle with the wall and the ground. The sub-parts ask for the foot distance y and the area A in terms of h and the height x, for dA/dx and its critical point, and either to show that A is maximum there or, for a 5 m ladder whose foot nears the wall at 2 m/s, the rate at which x increases when the foot is 3 m from the wall.
- figure (illustration, printed): Same picture as F-2025-6561-06 (shared case figure of Q37; no labels or values). · values: none
- printed scoring lines (marks): ii) dA/dx = (1/2) sqrt(h^2 - x^2) + (1/2) x (-x/sqrt(h^2 - x^2)) [0.5] | dA/dx = 0 gives x = h/sqrt(2) [0.5]

### 2025-65B-Q36A-iii
- chapter 06 · topic T-06-03 · q_type APP · marks_part - · q_marks 4 · 2025 MAIN · rel origin
- stem: (iii) (a) Find the values of x and y for the maximum area of the window.
- givens: window: a rectangle whose top length is surmounted by a semicircle; perimeter 10 m; rectangle length 2x, breadth 2y, as in (i)
- unknown: x and y for the maximum area of the window
- case passage: An architect designs a ground-floor window for a company building in the shape of a rectangle whose top length is surmounted by a semicircular opening, with a perimeter of 10 m. The sub-parts ask for a relation between x and y when 2x and 2y are the length and breadth of the rectangle, the total area in terms of x, and either the x and y for the maximum area or the area in terms of x only when x and y are the length and breadth.
- printed scoring lines (marks): (iii) (a) dA/dx = 10 - 4x - pi x = 0 => 10 = (pi + 4)x [0.5] | => x = 10/(pi + 4) [0.5] | d^2y/dx^2 = -4 - pi < 0 (sic; d^2A/dx^2 is meant: d^2A/dx^2 = -4 - pi < 0) [0.5] | => y = (1/4)[10 - 2(10/(pi + 4)) - pi(10/(pi + 4))] => y = (1/4)[10pi + 40 - 20 - 10pi]/(pi + 4); y = (1/4)[20/(pi + 4)] = 5/(pi + 4) [0.5]

### 2025C-65S1-Q09
- chapter 06 · topic T-06-01 · q_type MCQ · marks_part - · q_marks 1 · 2025 COMPT · rel origin
- stem: If the rate of change of volume of a sphere is twice the rate of change of its radius, then the surface area of the sphere is :
- givens: sphere: dV/dt = 2 dr/dt (rate of change of volume twice that of the radius)
- unknown: surface area of the sphere
- options: A) 1 sq unit | B) 2 sq units | C) 3 sq units | D) 4 sq units
- printed scoring lines (marks): (B) [1]

### 2025C-65S1-Q33B-i
- chapter 06 · topic T-06-02 · q_type NUM · marks_part - · q_marks 5 · 2025 COMPT · rel origin
- stem: (b) Find the intervals in which the function given by f(x) = (3/10)x^4 - (4/5)x^3 - 3x^2 + (36/5)x + 11 is : (i) strictly increasing.
- givens: f(x) = (3/10)x^4 - (4/5)x^3 - 3x^2 + (36/5)x + 11
- unknown: intervals where f is strictly increasing
- printed scoring lines (marks): f(x) = (3/10)x^4 - (4/5)x^3 - 3x^2 + (36/5)x + 11 => f'(x) = (6/5)x^3 - (12/5)x^2 - 6x + 36/5 = (6/5)(x^3 - 2x^2 - 5x + 6) [2] | = (6/5)(x - 1)(x + 2)(x - 3) [sign chart printed beside: number line with -2, 1, 3 marked and signs -, +, -, + on the intervals] [1] | For strictly inc/dec, put f'(x) = 0 => x = 1, -2, 3 [1] | (i) f is strictly increasing when x in (-2, 1) U (3, inf) (printed with no mark of its own: the one 1 below stands beside the (ii) line, SA-2025C-65S1-Q33B-ii-01) [0]

### 2025C-65S1-Q36B-iii
- chapter 06 · topic T-06-03 · q_type APP · marks_part 2 · q_marks 4 · 2025 COMPT · rel origin
- stem: (iii) (b) If it is given that the area of the window is 50 m^2, find an expression for its perimeter in terms of x.
- givens: window: rectangle of length x and breadth y metres surmounted by an equilateral triangle on its length, as in the passage; area of the window 50 m^2
- unknown: perimeter in terms of x
- case passage: A window is a rectangle of length x and breadth y metres surmounted by an equilateral triangle on its length; no figure is printed. The sub-parts ask for the relation between x and y for a perimeter of 12 m, the area as a function of x only, and either the dimensions of the rectangle for maximum light or the perimeter in terms of x for an area of 50 m^2.
- printed scoring lines (marks): (iii)(b) xy + (sqrt(3)/4) x^2 = 50 [0.5] | => y = 50/x - (sqrt(3)/4) x [1] | Now, P = 3x + 2y = 3x + 2(50/x - (sqrt(3)/4) x) m [0.5]

### 2026-6521-Q33B
- chapter 06 · topic T-06-03 · q_type APP · marks_part - · q_marks 5 · 2026 MAIN · rel origin
- stem: A rectangle of perimeter 36 cm is revolved around one of its sides to sweep out a cylinder of maximum volume. [figure] Find the dimensions of the rectangle.
- givens: rectangle of perimeter 36 cm revolved around one of its sides sweeps out a cylinder of maximum volume; figure F-2026-6521-05
- unknown: dimensions of the rectangle
- figure (diagram, printed): Two unlabelled line drawings side by side. Left: a rectangle. Right: a cylinder with a vertical axis through the centres of its top and bottom faces, extended above the top face, where a circular arrow drawn round the axis shows the rotation (arrowhead at its right end, pointing up); a horizontal diameter is drawn across the base. No labels, dimensions or values printed. · values: none
- printed scoring lines (marks): Let the lengths of the sides of the rectangle be x and (18 - x). Let it be revolved around the side of length (18 - x), so that x becomes the radius of the cylinder. [1] | Volume of cylinder, V = pi x^2 (18 - x) = pi(18x^2 - x^3) [1] | dV/dx = pi(36x - 3x^2) [0.5] | For critical points, put dV/dx = 0 => x = 12 cm (because x != 0) [1] | Now d^2V/dx^2 = pi(36 - 6x); (d^2V/dx^2)_(x = 12 cm) = -36 pi < 0 [1] | So, volume is maximum when x = 12 cm. Hence the dimensions of rectangle are 12 cm and 6 cm. [0.5]

### 2026-6523-Q32A
- chapter 06 · topic T-06-02 · q_type NUM · marks_part - · q_marks 5 · 2026 MAIN · rel origin
- stem: Find the sub-interval of (0, pi/2) in which f(x) = log (sin x + cos x) is increasing and decreasing.
- givens: f(x) = log(sin x + cos x); x in (0, pi/2)
- unknown: sub-intervals of (0, pi/2) where f increases and where it decreases
- printed scoring lines (marks): f(x) = log(sin x + cos x), x in (0, pi/2) => f'(x) = (cos x - sin x)/(sin x + cos x) [2] | For critical points of f(x), put f'(x) = 0 => (cos x - sin x)/(sin x + cos x) = 0 => cos x = sin x => tan x = 1 => x = pi/4 in (0, pi/2) [1] | (sign chart on 0, pi/4, pi/2: + on the left of pi/4, - on the right) f'(x) > 0 when x in (0, pi/4) => f(x) is increasing in (0, pi/4). [1] | f'(x) < 0 when x in (pi/4, pi/2) => f(x) is decreasing in (pi/4, pi/2). [1]

### 2026-6551-Q38-i
- chapter 06 · topic T-06-03 · q_type APP · marks_part 2 · q_marks 4 · 2026 MAIN · rel origin
- stem: If for a tumbler, V is its volume, h the height and r the radius of the circular base, then : (i) Differentiate its volume with respect to radius of the base, where the surface area is constant.
- givens: cylindrical tumbler open at the top with fixed surface area; V volume, h height, r radius of the circular base; figure F-2026-6551-03 prints labels Tumbler, h, r, O
- unknown: dV/dr with the surface area constant
- case passage: A company makes cylindrical tumblers open at the top with a fixed surface area, drawn with height h and base radius r. The sub-parts ask for the derivative of the volume with respect to the radius at constant surface area and the relation between height and radius for maximum volume.
- figure (diagram, printed): Upright cylinder in outline labelled Tumbler at its left. Top rim an ellipse with a horizontal diameter; a vertical line from the middle of that diameter down to the base centre O (dot). Base an ellipse with a horizontal diameter, its right half labelled r. At the right a vertical double-headed arrow from rim level to base level labelled h. No number printed. · values: labels Tumbler, h, r, O
- printed scoring lines (marks): (i) Surface area S = 2 pi r h + pi r^2 [0.5] | V = pi r^2 h = (pi r^2 (S - pi r^2))/(2 pi r) = (Sr - pi r^3)/2 [1] | dV/dr = (S - 3 pi r^2)/2 [0.5]

### 2026-65B-Q05
- chapter 06 · topic T-06-02 · q_type MCQ · marks_part - · q_marks 1 · 2026 MAIN · rel origin
- stem: The interval in which y = x^3 . e^(-3x) is an increasing function is :
- givens: y = x^3 . e^(-3x)
- unknown: interval in which y is increasing
- options: A) (-1, 2) | B) (-inf, 2) | C) (1, inf) | D) (0, 1)
- printed scoring lines (marks): (D) [1]

### 2026-65B-Q22A
- chapter 06 · topic T-06-01 · q_type APP · marks_part - · q_marks 2 · 2026 MAIN · rel origin
- stem: (a) The volume of a spherical balloon is increasing at the rate of 20 cm^3/s. Find the rate of change of its surface area when its radius is 4 cm.
- givens: spherical balloon; dV/dt = 20 cm^3/s; radius r = 4 cm
- unknown: rate of change of the surface area dS/dt
- printed scoring lines (marks): Let V, S & r be the volume, surface area & radius of the spherical balloon respectively, so V = (4/3) pi r^3 => dV/dt = 4 pi r^2 dr/dt = 20 [1] | => dr/dt = 5/(pi r^2) [0.5] | Now, S = 4 pi r^2 => dS/dt = 8 pi r dr/dt = 40/r = 10 cm^2 / sec [0.5]

### 2026C-6572-Q28
- chapter 06 · topic T-06-03 · q_type NUM · marks_part - · q_marks 3 · 2026 COMPT · rel origin
- stem: Find the sum of maximum and minimum values of f(x) = sin x (1 + cos x) in the interval [0, pi].
- givens: f(x) = sin x (1 + cos x); interval [0, pi]
- unknown: sum of the maximum and minimum values of f on [0, pi]
- printed scoring lines (marks): f'(x) = sin x(-sin x) + (1 + cos x) cos x = cos^2 x - sin^2 x + cos x [1] | So, f'(x) = 2 cos^2 x + cos x - 1 = (cos x + 1)(2 cos x - 1) = 0 [0.5] | Thus, critical points are x = pi, pi/3 in [0, pi] [0.5] | Now, f(0) = 0, f(pi/3) = 3 sqrt(3)/4 and f(pi) = 0. Therefore, Sum of Maximum and minimum value of f(pi/3) = 3 sqrt(3)/4 (wording as printed; maximum f(pi/3) = 3 sqrt(3)/4 plus minimum f(0) = f(pi) = 0 gives the sum 3 sqrt(3)/4, so the value is right) [1]
