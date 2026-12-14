# S6-CH13-r0420 · blind S6 sheet · check_s6.py · seed 20261212
Leader rows in the unit: 129; sample 13 (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random(20261212).sample over the sorted ids.

Decide each row's code by MAT-10's pattern test (§3.1 to §3.4): pick the one code below whose scoring skeleton a student who has mastered it would use to score full marks on this row with no new idea. If no code passes, write NEW and describe the pattern.
The decisions already made are hidden on purpose; do not open j/CLASSIFY.csv, work/, work/done/ or any S6 file.

## Codebook (chapters 13; VERIFIED codes; DRAFT seeds listed for reference only, never to be chosen)
- MA-13-001 [VERIFIED] APP · FAM-13-01 Conditional probability · Find a conditional probability by counting the outcomes of an experiment · Asks you to list the outcomes of an experiment, count those of the given event and of both events, and divide to find the conditional probability. · skeleton: sample space or the outcomes of the experiment listed (1); probabilities of both events together and of the given event, from the counted outcomes (1); conditional probability as the probability of both over that of the given event, evaluated (1); in 2026 65/5/1 Q31(a) each conditional probability as a ratio of counted outcomes (1 or 1/2)
- MA-13-002 [VERIFIED] APP · FAM-13-02 Multiplication theorem · Find the probability of successive draws without replacement · Asks you to multiply the probabilities of successive draws made without replacement, each counted from what is left, or to use the ratio of combinations. · skeleton: favourable and total items counted (1/2, where printed); product of the successive probabilities without replacement, or the ratio of combinations (1); value (1/2)
- MA-13-003 [VERIFIED] APP · FAM-13-03 Independent events · Check whether two events are independent from the sample space · Asks you to list the outcomes of each event, find the probabilities of each event and of both, and compare the product with the probability of both. · skeleton: sample space and the outcomes of each event listed or counted (1/2 to 1 1/2); probabilities of each event and of their intersection (1/2 to 1); product of the two probabilities compared with that of the intersection, with the conclusion independent or not, for each pair (1/2 to 1)
- MA-13-004 [VERIFIED] APP · FAM-13-04 Total probability · Use the theorem of total probability · Asks you to define the causes as a partition, write the probability of the event under each cause, and add the products to find the probability of the event. · skeleton: events defined: each cause and the event of interest, the causes forming a partition of the sample space, with the probability of each cause (1); conditional probability of the event under each cause written (1); theorem of total probability: sum over the causes of the probability of the cause times the conditional probability of the event, evaluated to its value (1 1/2)
- MA-13-005 [VERIFIED] APP · FAM-13-05 Bayes' theorem · Use Bayes' theorem to find the probability of a cause · Asks you to find the probability that an observed event came from a particular cause, using Bayes' theorem with the probabilities of the causes and of the event under each. · skeleton: Bayes' theorem: probability of the chosen cause times the conditional probability of the event under it, over the total probability of the event, evaluated to the fraction (1 1/2); in SQP2627-041-Q35 the events, their probabilities and the total probability are marked in the shared set-up and part (i)
- MA-13-006 [VERIFIED] APP · FAM-13-06 Probability distributions · Find the probability distribution of a random variable and its mean · Asks you to list the values a random variable takes, find the probability of each, write the distribution and find its mean. · skeleton: values the random variable takes (1/2); probability of each value, written as the distribution table (1 to 1 1/2); mean as the sum of each value times its probability, evaluated (1/2 to 1)
- MA-13-007 [DRAFT] APP · FAM-13-07 Case-based probability · Answer a probability case study from a real situation · Asks you to read a described situation and answer linked questions on conditional or total probability. · skeleton: events defined; each part solved
- MA-13-008 [VERIFIED] MCQ · FAM-13-01 Conditional probability · Find a conditional probability from equally likely outcomes (MCQ) · Asks you to choose, from four options, the probability of an event given that another has happened, by counting outcomes of the given event and those common to both. · skeleton: correct option from the key (1); no working is marked
- MA-13-009 [VERIFIED] MCQ · FAM-13-03 Independent events · Find the probability that independent events all happen (MCQ) · Asks you to choose, from four options, the probability that several independent events all happen, by multiplying their probabilities. · skeleton: correct option from the key (1); no working is marked
- MA-13-010 [VERIFIED] MCQ · FAM-13-03 Independent events · Find an unknown probability when exactly one independent event occurs (MCQ) · Asks you to choose, from four options, an unknown probability, given the probability that exactly one of two independent events occurs, using the complements and the product rule. · skeleton: correct option from the key (1); no working is marked
- MA-13-011 [VERIFIED] APP · FAM-13-01 Conditional probability · Find a conditional probability from given probabilities by its definition · Asks you to divide the probability that both events happen by the probability of the given event, using probabilities given or found earlier. · skeleton: conditional probability as the probability of both events over that of the given event (1/2, where printed); evaluated (1/2 to 1)
- MA-13-012 [VERIFIED] NUM · FAM-13-01 Conditional probability · Find the conditional probability of the complements of two events · Asks you to find the probability of the union by the addition rule and divide one minus it by one minus the probability of the given event. · skeleton: probability of the union by the addition rule (1); conditional probability of the complements as the probability of neither over one minus the probability of the given event (1/2); value (1/2)
- MA-13-013 [VERIFIED] APP · FAM-13-01 Conditional probability · Find the complement of a given conditional probability in a case · Asks you to read a conditional probability from the case data and subtract it from one to find the conditional probability of the opposite outcome. · skeleton: conditional probability of the opposite outcome as one minus the conditional probability read from the case, evaluated (1)
- MA-13-014 [VERIFIED] APP · FAM-13-04 Total probability · Find the probability of one group from the case data · Asks you to find the probability that a person chosen at random belongs to one group, from the counts or percentages given in the case. · skeleton: probability of the group from the counts or percentages of the case, evaluated (1)
- MA-13-015 [VERIFIED] APP · FAM-13-09 Addition rule of probability · Use the addition rule for a union, only one or neither event · Asks you to use the addition rule to find the probability that at least one event, only one event or neither event happens. · skeleton: events and their probabilities, with that of both, from the data (1/2 to 1 1/2); probability of the union by the addition rule, of only one as its probability minus that of both, or of neither as one minus the union, evaluated (1/2)
- MA-13-016 [VERIFIED] PRF · FAM-13-09 Addition rule of probability · Prove a relation among the probabilities of two events · Asks you to express the probabilities of the union, the intersection and exactly one event through each other and the addition rule, and prove the stated relation. · skeleton: probability of the union written as given (1/2); exactly one as the union minus the intersection, so the intersection in terms of the givens (1); sum of the complements as two minus the sum of the probabilities (1); addition rule substituted to reach the result (1/2)
- MA-13-017 [VERIFIED] APP · FAM-13-02 Multiplication theorem · Find the probability that two events both happen from a conditional probability · Asks you to multiply the probability of one event by the conditional probability of the other given it, by the multiplication theorem. · skeleton: events defined with their given probabilities (1/2 + 1/2, where printed); probability of both as the probability of the given event times the conditional probability, evaluated (1)
- MA-13-018 [VERIFIED] APP · FAM-13-03 Independent events · Combine independent events for exactly, at least or at most cases · Asks you to multiply the probabilities or complements of independent events and add the cases, or subtract the complementary case from one. · skeleton: probability of success and of failure of each independent event (1/2 to 1, where printed); required probability as the sum of the products over the cases, or as one minus the product for the complementary case (1 to 2 1/2); value (1/2 to 1)
- MA-13-019 [VERIFIED] NUM · FAM-13-03 Independent events · Find an unknown probability when exactly one independent event occurs · Asks you to write the union by the addition rule and as exactly one plus both, with the product rule, and solve the equation for the unknown probability. · skeleton: probability of the union by the addition rule with the product rule for independent events (1); union as the probability of exactly one plus that of both (1); equation in the unknown solved, both roots (1)
- MA-13-020 [VERIFIED] CON · FAM-13-03 Independent events · Check whether two events are independent or mutually exclusive · Asks you to compare the product of the probabilities of two events with the probability of both, and check whether the events have common outcomes. · skeleton: outcomes of the event listed and the probabilities of both events (1); probability of the intersection (1/2); product compared with the intersection, with the conclusion not independent (1); intersection not empty, so not mutually exclusive (1/2)
- MA-13-021 [VERIFIED] MCQ · FAM-13-01 Conditional probability · Find a conditional probability involving a complement (MCQ) · Asks you to choose, from four options, a conditional probability in which an event or the given event is a complement, using one minus the union. · skeleton: correct option from the key (1); no working is marked
- MA-13-022 [VERIFIED] MCQ · FAM-13-01 Conditional probability · Combine the conditional probability formula with the addition rule (MCQ) · Asks you to choose, from four options, a probability found by linking the conditional probability formula with the addition rule for the union. · skeleton: correct option from the key (1); no working is marked
- MA-13-023 [VERIFIED] MCQ · FAM-13-01 Conditional probability · Deduce a relation between events from equal conditional probabilities (MCQ) · Asks you to choose, from four options, what follows about two events when their two conditional probabilities are equal. · skeleton: correct option from the key (1); no working is marked
- MA-13-024 [VERIFIED] MCQ · FAM-13-09 Addition rule of probability · Use the addition rule with the complements of two events (MCQ) · Asks you to choose, from four options, a sum of probabilities of complements, using the addition rule with the given union and intersection. · skeleton: correct option from the key (1); no working is marked
- MA-13-025 [VERIFIED] AR · FAM-13-01 Conditional probability · Judge a conditional probability claim and its formula (A-R) · Asks you to judge a conditional probability found by counting outcomes and a stated formula for it, and whether the reason explains the assertion. · skeleton: correct option from the key (1); no working is marked
- MA-13-026 [VERIFIED] MCQ · FAM-13-03 Independent events · Find the probability of none or at least one independent event (MCQ) · Asks you to choose, from four options, the probability that none or at least one of independent events happens, from the product of the complements. · skeleton: correct option from the key (1); no working is marked
- MA-13-027 [VERIFIED] MCQ · FAM-13-03 Independent events · Find an unknown probability of independent events from their union (MCQ) · Asks you to choose, from four options, an unknown probability of two independent events, from the addition rule for their given union and the product rule. · skeleton: correct option from the key (1); no working is marked
- MA-13-028 [VERIFIED] MCQ · FAM-13-03 Independent events · Apply the properties of independent events (MCQ) · Asks you to choose, from four options, a result about independent events, such as complements staying independent and a conditional probability equal to the unconditional. · skeleton: correct option from the key (1); no working is marked
- MA-13-029 [VERIFIED] MCQ · FAM-13-03 Independent events · Find the probability of a number of heads in repeated tosses (MCQ) · Asks you to choose, from four options, the probability of at least a stated number of heads in repeated tosses of a coin. · skeleton: correct option from the key (1); no working is marked
- MA-13-030 [VERIFIED] AR · FAM-13-03 Independent events · Judge claims about independent events (A-R) · Asks you to judge claims on independent events, as the product rule and a conditional probability equal to the unconditional, and whether the reason explains the assertion. · skeleton: correct option from the key (1); no working is marked
- MA-13-031 [VERIFIED] APP · FAM-13-06 Probability distributions · Find the probability distribution of a count in repeated trials · Asks you to define the count as a random variable, find the probability of each value from repeated independent trials, and write the distribution. · skeleton: random variable defined with its values (1/2); probability of success and of failure in one trial (1/2 to 1); probability of each value from the products over the trials with the number of arrangements, written as the distribution table (1 to 2)
- MA-13-032 [VERIFIED] APP · FAM-13-08 Mean of a random variable · Find the mean of a random variable from its probability distribution · Asks you to add each value of the random variable times its probability, from a given or found distribution, to find its mean. · skeleton: mean as the sum of each value times its probability (1/2 to 1); evaluated (1/2 to 1)
- MA-13-033 [VERIFIED] APP · FAM-13-06 Probability distributions · Find an unknown probability in a distribution from their total of one · Asks you to add the probabilities of a distribution, set the sum equal to one, and solve for the unknown. · skeleton: probabilities of the distribution added and set equal to one (1/2); unknown solved (1/2)
- MA-13-034 [VERIFIED] APP · FAM-13-08 Mean of a random variable · Find an unknown value of a random variable from its given mean · Asks you to write the mean as the sum of each value times its probability, set it equal to the given mean, and solve for the unknown. · skeleton: mean written as the sum of each value times its probability and set equal to the given mean (1); unknown solved (1); in 2025 compartment 65/S/1 Q31(b) also a probability of the stated values added (1/2 + 1/2)
- MA-13-035 [VERIFIED] APP · FAM-13-06 Probability distributions · Find a probability from a given probability distribution · Asks you to add the probabilities of the values asked, or subtract those of the excluded values from one, in a given distribution. · skeleton: required probability as one minus the probability of the excluded value, or the sum of the probabilities of the values asked (1/2); evaluated (1/2)
- MA-13-036 [VERIFIED] APP · FAM-13-06 Probability distributions · List the possible values of a random variable from a case · Asks you to read a described situation and list every value, such as each prize amount, that the random variable can take. · skeleton: each value the random variable can take listed (1)
- MA-13-037 [VERIFIED] APP · FAM-13-06 Probability distributions · Find the probability of a prize outcome from ticket counts · Asks you to divide the number of tickets with the stated outcome by the number of tickets sold, or subtract the probability of a prize from one. · skeleton: number of favourable tickets over the number of tickets sold, or one minus the probability of winning a prize, evaluated (2)
- MA-13-038 [VERIFIED] MCQ · FAM-13-06 Probability distributions · Find an unknown probability in a probability distribution (MCQ) · Asks you to choose, from four options, the unknown probability in a distribution table, from the sum of its probabilities being one. · skeleton: correct option from the key (1); no working is marked
- MA-13-039 [VERIFIED] MCQ · FAM-13-08 Mean of a random variable · Find the mean of a probability distribution (MCQ) · Asks you to choose, from four options, the mean of a given distribution, as the sum of each value times its probability. · skeleton: correct option from the key (1); no working is marked

## Rows

### 2025-6511-Q30B
- chapter 13 · topic T-13-04 · q_type APP · marks_part - · q_marks 3 · 2025 MAIN · rel origin
- stem: (b) For the vacancy advertised in the newspaper, 3000 candidates submitted their applications. From the data it was revealed that two third of the total applicants were females and other were males. The selection for the job was done through a written test. The performance of the applicants indicates that the probability of a male getting a distinction in written test is 0.4 and that a female getting a distinction is 0.35. Find the probability that the candidate chosen at random will have a distinction in the written test.
- givens: 3000 applicants; two third females, the rest males; P(distinction | male) = 0.4; P(distinction | female) = 0.35
- unknown: probability that a candidate chosen at random has a distinction
- printed scoring lines (marks): Let E_1 : The applicant is a male; E_2 : The applicant is a female [0.5] | A : The candidate chosen will have distinction in the written test. P(E_1) = 1/3, P(E_2) = 2/3, P(A|E_1) = 0.4, P(A|E_2) = 0.35 [1] | therefore P(A) = P(E_1) P(A|E_1) + P(E_2) P(A|E_2) = (1/3) x 0.4 + (2/3) x 0.35 [1] | = 11/30 [0.5]

### 2025-6541-Q36A-iii
- chapter 13 · topic T-13-05 · q_type APP · marks_part 2 · q_marks 4 · 2025 MAIN · rel origin
- stem: (iii) (a) What is the probability that a student who answered as Bijoy is having misconception ?
- givens: 40% of the students have the misconception; 80% of those answered Bijoy; 90% of those without it did not answer Bijoy; table as in the passage (Ajay 47.7, Bijoy 47.07, Kartik 43.09, Dinesh 43.9, Devesh 45.2 m)
- unknown: P(misconception | answered Bijoy)
- case passage: A decimal comparison test asked class VI students which of five javelin throwers (Ajay 47.7 m, Bijoy 47.07 m, Kartik 43.09 m, Dinesh 43.9 m, Devesh 45.2 m) threw farthest; 40% of the students have the decimal-comparison misconception (such as 78.56 > 78.9 because 7856 > 789), 80% of them answered Bijoy and 90% of the rest did not. The sub-parts ask for the probability that a student without the misconception answers Bijoy, the probability that a random student answers Bijoy, and either the probability that a student who answered Bijoy has the misconception or that he is amongst those without it.
- printed scoring lines (marks): (iii)(a) P(E_1|A) = P(E_1)P(A|E_1)/P(A) = ((40/100) x (80/100))/(38/100) = 16/19 [2]

### 2025-6542-Q29B-ii
- chapter 13 · topic T-13-06 · q_type APP · marks_part 1 · q_marks 3 · 2025 MAIN · rel origin
- stem: (b) The probability distribution of a random variable X is given as : X: 1, 2, 3, 2 lambda, 3 lambda, 4 lambda; P(X): 11/30, 1/15, 1/10, 3/10, 1/15, 1/10. (ii) Find P(X > 1).
- givens: X: 1, 2, 3, 2 lambda, 3 lambda, 4 lambda; P(X): 11/30, 1/15, 1/10, 3/10, 1/15, 1/10
- unknown: P(X > 1)
- printed scoring lines (marks): (ii) P(X > 1) = 1 - P(X = 1) [0.5] | = 1 - 11/30 = 19/30 [0.5]

### 2025-6551-Q31A-i
- chapter 13 · topic T-13-02 · q_type APP · marks_part - · q_marks 3 · 2025 MAIN · rel origin
- stem: (a) The probability that a student buys a colouring book is 0.7 and that she buys a box of colours is 0.2. The probability that she buys a colouring book, given that she buys a box of colours, is 0.3. Find the probability that the student : (i) Buys both the colouring book and the box of colours.
- givens: colouring book bought with probability 0.7; box of colours with probability 0.2; P(colouring book | box of colours) = 0.3
- unknown: P(colouring book n box of colours)
- printed scoring lines (marks): Let A be the event of buying colouring book and B be the event of buying coloured box. (printed with a brace) [0.5] | P(A) = 0.7, P(B) = 0.2, P(A/B) = 0.3 [0.5] | (i) P(A/B) = P(A n B)/P(B) => 0.3 = P(A n B)/0.2 => P(A n B) = 0.06 or 3/50 [1]

### 2025-6561-Q31-i
- chapter 13 · topic T-13-03 · q_type APP · marks_part - · q_marks 3 · 2025 MAIN · rel origin
- stem: A person is Head of two independent selection committees I and II. If the probability of making a wrong selection in committee I is 0.03 and that in committee II is 0.01, then find the probability that the person makes the correct decision of selection : (i) in both committees
- givens: two independent selection committees I and II; P(wrong selection in I) = 0.03; P(wrong selection in II) = 0.01
- unknown: P(correct decision in both committees)
- printed scoring lines (marks): (i) P(correct decision in both committees) = (1 - 0.03) . (1 - 0.01) = 0.9603 (printed 1 + 1/2 in one cell; this row the 1) [1] | (i) P(correct decision in both committees) = (1 - 0.03) . (1 - 0.01) = 0.9603 (printed 1 + 1/2 in one cell; this row the 1/2) [0.5]

### 2025-65B-Q37-i
- chapter 13 · topic T-13-04 · q_type APP · marks_part 2 · q_marks 4 · 2025 MAIN · rel origin
- stem: (i) Find the probability that a student selected at random is unable to get good marks in the final examination.
- givens: 60 students: 6 in category A, 26 in category B, the rest in category C; P(unable to get good marks | A) = 0.002, P(unable | B) = 0.02, P(unable | C) = 0.20
- unknown: probability that a student selected at random is unable to get good marks
- case passage: A class of 60 students has 6 very hardworking students (category A), 26 regular but not so hard working (B) and the rest careless and irregular (C), who are unable to get good marks in the final examination with probabilities 0.002, 0.02 and 0.20. The sub-parts ask for the probability that a student selected at random is unable to get good marks and, for such a student, the probability that the student is not of category A.
- printed scoring lines (marks): Let G be an event that student is not able to get good marks. We have P(A) = 6/60, P(G|A) = 0.002, P(B) = 26/60, P(G|B) = 0.02, P(C) = 28/60, P(G|C) = 0.20; (i) P(G) = P(A)P(G|A) + P(B)P(G|B) + P(C)P(G|C) = (6/60) x 0.002 + (26/60) x 0.02 + (28/60) x 0.2 [1.5] | = 511/5000 [0.5]

### 2025C-65S1-Q31B
- chapter 13 · topic T-13-06 · q_type APP · marks_part - · q_marks 3 · 2025 COMPT · rel origin
- stem: (b) The probability distribution of a random variable X is given below : X: 1, 2, 4, 2k, 3k, 5k; P(X): 1/2, 1/5, 3/25, 1/10, 1/25, 1/25. Find k, if E(X) = 2.94 and also find P(X <= 4).
- givens: X: 1, 2, 4, 2k, 3k, 5k; P(X): 1/2, 1/5, 3/25, 1/10, 1/25, 1/25; E(X) = 2.94
- unknown: k and P(X <= 4)
- printed scoring lines (marks): E(X) = 2.94 => 1(1/2) + 2(1/5) + 4(3/25) + 2k(1/10) + 3k(1/25) + 5k(1/25) = 2.94 [1] | => k = 1.56/0.52 => k = 3 [1] | Now, P(X <= 4) = P(X = 1) + P(X = 2) + P(X = 4) = 1/2 + 1/5 + 3/25 [0.5] | = 41/50 [0.5]

### 2026-6511-Q19
- chapter 13 · topic T-13-01 · q_type AR · marks_part - · q_marks 1 · 2026 MAIN · rel origin
- stem: Assertion (A): In an experiment of throwing an unbiased die, the probability of getting a prime number given that number appearing on the die being odd is 2/3. Reason (R): For any two events A and B, P(A|B) = P(A U B)/P(B)
- givens: unbiased die thrown; Assertion: P(prime | odd) = 2/3; Reason: P(A|B) = P(A U B)/P(B) for any two events A, B
- unknown: truth of A and R and whether R explains A
- printed scoring lines (marks): (C) [1]

### 2026-6511-Q37A-ii
- chapter 13 · topic T-13-06 · q_type APP · marks_part 2 · q_marks 4 · 2026 MAIN · rel origin
- stem: (a) What is the probability that the person wins atleast (sic) Rs 2,00,000 ?
- givens: one first prize Rs 3,00,000; two second prizes Rs 2,00,000 each; three third prizes Rs 50,000 each; 1,00,000 tickets sold at Rs 100 each (fund Rs 1,00,00,000); Rohan bought one ticket
- unknown: P(wins at least Rs 2,00,000)
- case passage: An online jackpot has one first prize of Rs 3,00,000, two second prizes of Rs 2,00,000 and three third prizes of Rs 50,000, with 1,00,000 tickets sold at Rs 100 each, and Rohan buys one ticket. The sub-parts ask for the possible winning amounts, the probability of winning at least Rs 2,00,000 or of winning nothing, and the probability of winning on exactly one ticket when he also holds a ticket (1 in 1,00,000 chance) in another jackpot.
- figure (illustration, printed): Same picture as F-2026-6511-08 (shared case figure of Q37; decorative, panels printed "Rs 200,000" and "Rs 100,000"). · values: Rs 200,000; Rs 100,000
- printed scoring lines (marks): Required probability = 3/100000 [2]

### 2026-6531-Q37B-iii
- chapter 13 · topic T-13-05 · q_type APP · marks_part 2 · q_marks 4 · 2026 MAIN · rel origin
- stem: (iii) (b) A student selected at random did not qualify the examination. Find the probability that the student was a regular student.
- givens: 40% of students appearing were dropouts, the rest regular students of class XII; 5% of dropouts qualify; 10% of regular students qualify; picture F-2026-6531-10
- unknown: P(regular | did not qualify)
- case passage: A survey of students appearing in an entrance examination found 40% were dropouts (who dropped a year after class XII) and the rest regular class XII students; 5% of the dropouts and 10% of the regular students qualify. The sub-parts ask for the probability that a random student is regular, that a random dropout does not qualify, and either the probability that a qualifier is not a dropout or that a non-qualifier was a regular student.
- figure (illustration, printed): Same picture as F-2026-6531-10 (shared case figure of Q37; decorative cartoon DROP OR NOT?, no values). · values: none
- printed scoring lines (marks): (iii)(b) P(E_2/A') = ((60/100) * (90/100))/((40/100) * (95/100) + (60/100) * (90/100)) [1.5] | = 27/46 [0.5]

### 2026C-6571-Q25A
- chapter 13 · topic T-13-02 · q_type APP · marks_part - · q_marks 2 · 2026 COMPT · rel origin
- stem: (a) A box contains cards numbered 1 to 22. Two cards are drawn simultaneously without replacement and their numbers are noted. What is the probability that both numbers are even ?
- givens: cards numbered 1 to 22; two cards drawn simultaneously without replacement
- unknown: P(both numbers even)
- printed scoring lines (marks): (a) As, box contain 11 even numbers and 11 odd numbers. [0.5] | P (Both even numbers) = (11/22) x (10/21) or 11C2/22C2 [1] | Thus, P (Both even numbers) = 5/21 [0.5]

### 2026C-65B7-Q16
- chapter 13 · topic T-13-03 · q_type MCQ · marks_part - · q_marks 1 · 2026 COMPT · rel origin
- stem: A coin is tossed 3 times. The probability of getting at least one head is :
- givens: a coin tossed 3 times
- unknown: P(at least one head)
- options: A) 1/8 | B) 3/8 | C) 7/8 | D) 1/2
- printed scoring lines (marks): (C) [1]

### 2026C-65B7-Q18
- chapter 13 · topic T-13-01 · q_type MCQ · marks_part - · q_marks 1 · 2026 COMPT · rel origin
- stem: If P(A) = 0.5, P(B) = 0.7 and P(B/A) = 0.6, then P(A U B) is equal to :
- givens: P(A) = 0.5; P(B) = 0.7; P(B/A) = 0.6
- unknown: P(A U B)
- options: A) 0.78 | B) 0.9 | C) 0.48 | D) 0.96
- printed scoring lines (marks): (B) [1]
