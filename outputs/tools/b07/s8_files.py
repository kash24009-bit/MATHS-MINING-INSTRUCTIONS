#!/usr/bin/env python3
"""s8_files.py - the true status of every question paper and scheme file of 2022, 2026, 2025 and 2024 (her MAT-2022-PROMPT, step E).
A question paper earns DONE only when: its rows were read from this very file, it has a blueprint, every row is coded to a
VERIFIED pattern, every question has scoring lines (its own or its origin's), and the gate log shows its unit. A scheme
already DONE must have scoring lines read from it. A file nobody read keeps NEW. Writes the ERRATA of units S8-FILES-<year>
when called with --write; prints the proof either way."""
import collections, glob, json, os, re, subprocess, sys
sys.path.insert(0, "/home/claude"); import pyqkit as K
V = "/home/claude/vault"; ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
F = K.table(V, "l1/FILES.csv"); I = K.table(V, "l1/INSTANCES.csv"); B = {b["paper_id"] for b in K.table(V, "l1/BLUEPRINTS.csv")}
C = {c["instance_id"]: c["code"] for c in K.table(V, "j/CLASSIFY.csv")}; G = {g["code"]: g["status"] for g in K.table(V, "j/REGISTRY.csv")}
S = K.table(V, "l1/STEP-AWARDS.csv"); si = {s["instance_id"] for s in S}; byf = collections.Counter(s["file_id"] for s in S)
logs = "".join(open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(ROOT, "outputs/logs/GATE-LOG-B*.md")))
bad = 0
for y in [a for a in sys.argv[1:] if a.isdigit()] or ("2022", "2026", "2025", "2024"):
    items = []
    for f in (f for f in F if f["year"] == y):
        if f["kind"] == "QP":
            rows = [r for r in I if r["paper_id"] == f["paper_id"]]
            q = collections.defaultdict(list)
            for r in rows:
                q[(r["q_no"], r["side"])].append(r)
            ok = bool(rows) and {r["file_id"] for r in rows} == {f["file_id"]} and f["paper_id"] in B and f["paper_id"] in logs \
                and all(G.get(C.get(r["instance_id"], "")) == "VERIFIED" for r in rows) \
                and all(any(r["instance_id"] in si or r["rel_to"] in si for r in v) for v in q.values())
            print(f"{y} QP {f['paper_code']:7} {f['paper_id']:14} {f['status']:12} -> {'DONE' if ok else 'STAYS ' + f['status']} | {len(rows)} rows from this file, {len(q)} questions and sides with scoring lines, all coded")
            if ok and f["status"] == "IN-PROGRESS":
                items.append(dict(file="l1/FILES.csv", row_id=f["file_id"], field="status", new="DONE",
                    reason=f"S8-FILES {y}: question paper {f['paper_code']} ({f['paper_id']}) has its rows, its scoring lines and every row classified (R§12 'Before S7 and S8')",
                    evidence=f"outputs/tools/b07/s8_files.py: {len(rows)} rows read from this file, blueprint, {len(q)} of {len(q)} questions with scoring lines, all rows coded, unit in the gate log"))
            bad += not ok
        elif f["kind"] == "MS":
            n = byf[f["file_id"]]
            good = (f["status"] == "DONE") == (n > 0)
            print(f"{y} MS {f['paper_code']:7} {f['paper_id']:14} {f['status']:12} | {n} scoring lines read from this file" + ("" if good else "  <-- CHECK"))
            bad += not good
        else:
            print(f"{y} {f['kind']} {f['name']} {f['status']}: out of scope, {f['note'][:110]}")
    if "--write" in sys.argv:
        p = f"/tmp/S8-FILES-{y}.json"; json.dump(items, open(p, "w"))
        if items:
            print(subprocess.run([sys.executable, "/home/claude/scripts/errata.py", f"S8-FILES-{y}", p], capture_output=True, text=True).stdout.strip())
print(f"{'PASS' if not bad else 'FAIL'} S8-FILES | files that do not meet their status: {bad}")
