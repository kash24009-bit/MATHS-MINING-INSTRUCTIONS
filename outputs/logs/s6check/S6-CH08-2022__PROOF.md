# S6-CH08-2022 · S6 proof · check_s6.py

- seed: 20261229 (Python random.Random(20261229).sample over the sorted leader ids)
- leader rows decided in the unit: 19
- blind sample: 8
- blind agreement: 8 of 8 = 100.0%
- disagreements: 0; fixes through ERRATA: 0
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH08-2022: exit 0; ["CHECK PASS S6-CH08-2022: 31 CLASSIFY rows · codes used by this unit's origin rows: 7; used once: 2"]
- PASS | mat_gate.py check S6-CH08-2022 --stage OTHER: exit 0; ['CHECK PASS | S6-CH08-2022 | CLASSIFY 31 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 19 rows on the sheet, 19 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (19 of 19)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 19 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (0 of 0)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| T2-2022-6513-Q13B | MA-08-008 | MA-08-008 | yes |
| T2-2022-6521-Q13B | MA-08-009 | MA-08-009 | yes |
| T2-2022-6532-Q12 | MA-08-008 | MA-08-008 | yes |
| T2-2022-6541-Q07 | MA-08-004 | MA-08-004 | yes |
| T2-2022-6542-Q07 | MA-08-004 | MA-08-004 | yes |
| T2-2022-6543-Q07 | MA-08-009 | MA-08-009 | yes |
| T2-2022-65B5-Q12A | MA-08-002 | MA-08-002 | yes |
| T2-2022C-6561-Q07A | MA-08-004 | MA-08-004 | yes |

## Disagreements and rulings

None.

## First sample (seed 20261212), kept

S6-CH08-2022__SEED1-SAMPLE.csv, -BLIND.csv, -BLINDSHEET.md: 8 of 8 agreed. Its reader fixed all eight codes in a script, then saw the pairs sheet (which shows codes) before the file was on disk, and said so; the codes were written unchanged. To keep the proof strictly blind, the second sample above (seed 20261229) was read by another fresh reader.
