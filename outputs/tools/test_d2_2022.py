#!/usr/bin/env python3
"""test_d2_2022.py - her MAT-2022-PROMPT, step D2. Before 2022, 87 patterns outside deleted topics were asked in all four years
(2023 to 2026), 42 of them in chapters 01 to 06 and 12, which the 2022 Term 2 papers did not cover. Each of the 42 must still
read "4 of 4" in the teacher edition, or be named with the audit ruling that changed it. Read only.
Baseline: INSTRUCTOR-TIERS.csv as it stood on main before 2022 (commit 9327c11)."""
import csv, glob, io, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, "/home/claude")
import pyqkit as K  # noqa: E402
T = list(csv.DictReader(io.StringIO(subprocess.run(["git", "-C", ROOT, "show", "9327c11:outputs/instructor/MAT/INSTRUCTOR-TIERS.csv"], capture_output=True, text=True, check=True).stdout)))
NOT22 = ("01", "02", "03", "04", "05", "06", "12")
a = [t for t in T if t["n_years"] == "4" and "deleted" not in t["reason"]]
b = [t for t in a if t["chapter"] in NOT22]
txt = "\n".join(open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(ROOT, "outputs/instructor/MAT/teacher/CH??.md")) + glob.glob(os.path.join(ROOT, "outputs/instructor/MAT/teacher/CH??-?.md")))
line = {m.group(3): (m.group(1), m.group(2)) for m in re.finditer(r"asked in (\d+) of (\d+) years [^\n]*\((MA-\d\d-\d{3})\)$", txt, re.M)}
reg = {r["code"]: r for r in K.table("/home/claude/vault", "j/REGISTRY.csv")}
second = list(csv.DictReader(open(os.path.join(ROOT, "outputs/logs/s6audit/SECOND-RULINGS.csv"), encoding="utf-8")))
prop = {(r["chapter"], r["n"]): r for r in csv.DictReader(open(os.path.join(ROOT, "outputs/logs/s6audit/PROPOSALS-PATTERNS.csv"), encoding="utf-8"))}
print(f"before 2022: {len(a)} patterns asked in all four years outside deleted topics, {len(b)} in chapters {' '.join(NOT22)}")
ok, named, bad = 0, 0, 0
for t in b:
    c = t["code"]
    if line.get(c) == ("4", "4"):
        ok += 1
        continue
    r = [x for x in second if x["verdict"] == "accept" and (prop[(x["chapter"], x["n"])]["from_code"] == c or prop[(x["chapter"], x["n"])]["to_code"] == c)]
    if r:
        named += 1
        print(f"  CHANGED {c} now {line.get(c)} status {reg[c]['status']} {reg[c].get('alias_of', '')}: audit ruling " + "; ".join(f"CH{x['chapter']} n{x['n']} ({x['reason'][:140]})" for x in r))
    else:
        bad += 1
        print(f"  FAIL {c} reads {line.get(c)} and no audit ruling names it")
res = len(a) == 87 and len(b) == 42 and not bad
print(f"{'PASS' if res else 'FAIL'} D2 | {ok} of {len(b)} still read 4 of 4, {named} named with their audit ruling, {bad} unexplained")
sys.exit(0 if res else 1)
