# S6-CH11-r1229 · S6 proof · check_s6.py

- seed: 20261212 (Python random.Random(20261212).sample over the sorted leader ids)
- leader rows decided in the unit: 63
- blind sample: 8
- blind agreement: 7 of 8 = 87.5%
- disagreements: 1; fixes through ERRATA: 1
- result: PASS

## Checks

- PASS | mat_s6.py check --unit S6-CH11-r1229: exit 0; ["CHECK PASS S6-CH11-r1229: 117 CLASSIFY rows · codes used by this unit's origin rows: 27; used once: 11"]
- PASS | mat_gate.py check S6-CH11-r1229 --stage OTHER: exit 0; ['CHECK PASS | S6-CH11-r1229 | CLASSIFY 117 | no check-paper at this stage | validate 16/16 checks pass']
- PASS | coverage: 63 rows on the sheet, 63 decided, 0 undecided, 0 not on the sheet, 0 duplicated (plus 0 optional VI row(s) decided: none)
- PASS | no PENDING decision (0 found)
- PASS | every decided code exists in REGISTRY (0 missing)
- PASS | no DRAFT, ALIAS or SPLIT code decided (0 found)
- PASS | pre-commit checks (1) and (2) passed (PRECHECK.txt)
- PASS | vault: every sheet row has a CLASSIFY row (63 of 63)
- PASS | vault: every code of the unit's rows is VERIFIED in REGISTRY (0 not)
- PASS | sample size 8 of 63 leader rows (10 %, at least 8)
- PASS | blind codes for every sampled row (8 of 8)
- PASS | every disagreement has a ruling (1 of 1)
- PASS | every ruling's final code is the vault's code now (0 not)

## Sample

| instance_id | vault code | blind code | agree |
|---|---|---|---|
| 2023-6513-Q02 | MA-11-015 | NEW | no |
| 2023-6521-Q33A | MA-11-033 | MA-11-033 | yes |
| 2023-6531-Q22 | MA-11-003 | MA-11-003 | yes |
| 2023-6531-Q35A-d1 | MA-11-028 | MA-11-028 | yes |
| 2023-6531-Q35A-d2 | MA-11-005 | MA-11-005 | yes |
| 2023-65B-Q14 | MA-11-038 | MA-11-038 | yes |
| 2023C-65C1-Q06 | MA-11-017 | MA-11-017 | yes |
| 2023C-65C1-Q25B | MA-11-039 | MA-11-039 | yes |

## Disagreements and rulings

- **2023-6513-Q02**: vault MA-11-015, blind NEW → ruling **FIX**, final MA-11-042. Paper and scheme p3 confirm stem, options <1,1,0>/<1,1,1>/<0,0,0>/<0,0,1> and key (d), 1 mark. The row only recalls that a line parallel to the z-axis has the axis's direction 0, 0, 1: no unknown and no squares-add-to-one step, so MA-11-015 fails 3.2(2); no line equation is given, so MA-11-013 fails; MA-11-017 asks for a line's equation and MA-11-016 for a perpendicular to an axis, different unknowns (3.3). No VERIFIED code passes 3.1: new code in FAM-11-01. Scheme lines cited: Ans (d) < 0, 0, 1 > (1); no working printed
