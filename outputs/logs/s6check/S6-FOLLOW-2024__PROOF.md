# S6-FOLLOW-2024 · proof (s6_extra_proof_2024.py)

The group-follow unit wrote member rows with their leader's code and shuffle rows with their origin's code by script.

| row | code written by FOLLOW | code in the vault now | checked by | result |
|---|---|---|---|---|
| 2024-6511-Q28B | MA-07-028 | MA-07-028 | member check KEEP | PASS |
| 2024-6511-Q29 | MA-09-011 | MA-09-010 | member check WRONG MA-09-010 | PASS |
| 2024-6511-Q32A | MA-04-031 | MA-04-030 | member check KEEP | PASS |
| 2024-6512-Q27 | MA-09-004 | MA-09-004 | member check KEEP | PASS |
| 2024-6521-Q08 | MA-10-042 | MA-10-042 | member check KEEP | PASS |
| 2024-6521-Q15 | MA-10-011 | MA-10-011 | member check KEEP | PASS |
| 2024-6521-Q28B | MA-09-004 | MA-09-005 | member check WRONG MA-09-005 | PASS |
| 2024C-65S2-Q29 | MA-09-011 | MA-09-006 | member check WRONG MA-09-006 | PASS |
| 2024-6512-Q26B | MA-07-028 | MA-07-028 | shuffle of 2024-6511-Q28B (now MA-07-028) | PASS |
| 2024-6512-Q35A | MA-04-031 | MA-04-030 | shuffle of 2024-6511-Q32A (now MA-04-030) | PASS |
| 2024-6513-Q30B | MA-07-028 | MA-07-028 | shuffle of 2024-6511-Q28B (now MA-07-028) | PASS |
| 2024-6513-Q33A | MA-04-031 | MA-04-030 | shuffle of 2024-6511-Q32A (now MA-04-030) | PASS |
| 2024-6522-Q02 | MA-10-042 | MA-10-042 | shuffle of 2024-6521-Q08 (now MA-10-042) | PASS |
| 2024-6522-Q09 | MA-10-011 | MA-10-011 | shuffle of 2024-6521-Q15 (now MA-10-011) | PASS |
| 2024-6522-Q26B | MA-09-004 | MA-09-005 | shuffle of 2024-6521-Q28B (now MA-09-005) | PASS |
| 2024-6523-Q03 | MA-10-011 | MA-10-011 | shuffle of 2024-6521-Q15 (now MA-10-011) | PASS |
| 2024-6523-Q14 | MA-10-042 | MA-10-042 | shuffle of 2024-6521-Q08 (now MA-10-042) | PASS |
| 2024-6523-Q30B | MA-09-004 | MA-09-005 | shuffle of 2024-6521-Q28B (now MA-09-005) | PASS |

- PASS | FOLLOW rows: 18 (8 repeats checked by S6-MEMBERS-2024, 10 shuffles checked against their origin)
- PASS | every FOLLOW row's vault code is the checked code (member check) or its origin's code (shuffle)

RESULT: PASS
