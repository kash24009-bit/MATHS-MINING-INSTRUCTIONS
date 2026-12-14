#!/usr/bin/env python3
"""mat_final_check.py - the final proof of her plan of 2026-12-12 (step G1). Reads only; prints PASS or FAIL per line.

Inputs: the vault (through the kit, so ERRATA apply), outputs/instructor/MAT (the E files), outputs/instructor/MAT/teacher
(the F files), outputs/logs/s6check and outputs/logs/doublecheck/B04. Exit 0 only when every line passes.
"""
import csv, glob, hashlib, json, os, re, subprocess, sys
from collections import Counter
sys.path.insert(0, "/home/claude")
import pyqkit as K  # noqa: E402

V = "/home/claude/vault"
R = "/home/user/maths-mining-instructions/outputs"
E = os.path.join(R, "instructor", "MAT")
T = os.path.join(E, "teacher")
S6 = os.path.join(R, "logs", "s6check")
RUN_SHA_AT_ANALYSE = "c35ea43e3af0786fb23fdbbd0513246576a4cc39a80c53abf853ffbf9ed833e0"  # sha256 of INSTRUCTOR-RUN.json right after analyse (14 Dec)

results = []


def line(ok, text):
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'} | {text}")


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def ref(r):
    y = r["year"] + (" compartment" if r["exam"] == "COMPT" else "")
    q = "Q" + r["q_no"]
    part = "" if re.fullmatch(r"d\d+", r["part"] or "") else r["part"]
    if part:
        q += " (" + part + ")"
    if r["side"]:
        q += "(" + r["side"].lower() + ")" if part else " (" + r["side"].lower() + ")"
    return f"{y} · {r['paper_code']} · {q}"


def main():
    inst = K.table(V, "l1/INSTANCES.csv")
    canon, reg = K.canon_map(V)
    code_of = {r["instance_id"]: canon(r["code"]) for r in K.table(V, "j/CLASSIFY.csv") if r["code"]}
    board = [r for r in inst if r["exam"] in ("MAIN", "COMPT") and r.get("vi_alt", "") != "y"]
    refs = {}
    for r in board:
        refs.setdefault(ref(r), set()).add(code_of.get(r["instance_id"], ""))
    tiers = {t["code"]: t for t in csv.DictReader(open(os.path.join(E, "INSTRUCTOR-TIERS.csv"), encoding="utf-8"))}

    # 1 · every question reference exists in INSTANCES, on a row of that pattern
    pat_lines, bad_ref, bad_code, nref = {}, [], [], 0
    seen = Counter()
    for f in sorted(glob.glob(os.path.join(T, "CH*.md"))):
        for ln in open(f, encoding="utf-8"):
            m = re.match(r"^(\d+)\. .* · PROOF: (.*) \((MA-\d\d-\d{3})\)$", ln.rstrip("\n"))
            if not m:
                continue
            code = m.group(3)
            seen[code] += 1
            pat_lines[code] = (os.path.basename(f), int(m.group(1)), ln)
            if m.group(2).startswith("none on a board paper"):
                continue
            for rf in m.group(2).split("; "):
                nref += 1
                if rf not in refs:
                    bad_ref.append(rf)
                elif code not in refs[rf]:
                    bad_code.append(f"{rf} ({code})")
    line(not bad_ref, f"every question reference in the teacher files exists in INSTANCES ({nref} references; missing {len(bad_ref)}{': ' + ', '.join(bad_ref[:5]) if bad_ref else ''})")
    line(not bad_code, f"every reference is a row sorted under its pattern ({len(bad_code)} not{': ' + ', '.join(bad_code[:5]) if bad_code else ''})")
    cases = K.table(V, "l1/CASES.csv")
    pc = {r["paper_id"]: r for r in inst}
    case_refs = set()
    for c in cases:
        p = pc[c["paper_id"]]
        case_refs.add(("sample paper" if p["exam"] == "SQP" else p["paper_code"]) + (" C" if p["exam"] == "COMPT" else "") + " Q" + c["q_no"])
    ov = open(os.path.join(T, "MATHS-2027-OVERVIEW.md"), encoding="utf-8").read()
    listed = []
    for ln in ov.splitlines():
        if ln.startswith("- **") and "):" in ln:
            for seg in re.findall(r"\(\d+\): ([^·]+)", ln):
                listed += [x.strip() for x in seg.split(",")]
    miss_case = [x for x in listed if x not in case_refs]
    line(not miss_case and len(listed) == len(cases),
         f"every case reference in the overview exists in CASES ({len(listed)} listed, {len(cases)} in CASES, missing {len(miss_case)})")

    # 2 · counts match the E files
    line(set(seen) == set(tiers) and all(v == 1 for v in seen.values()),
         f"each pattern listed exactly once ({len(seen)} in the teacher files, {len(tiers)} in INSTRUCTOR-TIERS.csv, repeated {sum(1 for v in seen.values() if v > 1)})")
    mism = []
    for c, (fn, n, ln) in pat_lines.items():
        t = tiers.get(c)
        if not t:
            continue
        ny = int(t["n_years"] or 0)
        want = f"asked in {ny} of 2 years" if ny else "not yet on a board paper (0 of 2 years"
        if want not in ln or f" · {t['difficulty']} · " not in ln or fn != f"CH{t['chapter']}.md":
            mism.append(c)
        if (t["keep_return"] == "Return") != ("returned for now" in ln):
            mism.append(c + " tier")
    line(not mism, f"years asked, difficulty, chapter and tier of every pattern match INSTRUCTOR-TIERS.csv ({len(mism)} differ{': ' + ', '.join(mism[:5]) if mism else ''})")
    order_bad = []
    by_ch = {}
    for c, t in tiers.items():
        by_ch.setdefault(t["chapter"], []).append((int(t["rank"]), c))
    for ch, lst in by_ch.items():
        for i, (_, c) in enumerate(sorted(lst), 1):
            if pat_lines.get(c, ("", 0))[1] != i:
                order_bad.append(c)
    line(not order_bad, f"patterns numbered 1, 2, 3 in the tool's learning order within each chapter ({len(order_bad)} out of order)")
    rep = open(os.path.join(E, "INSTRUCTOR-REPORT.md"), encoding="utf-8").read()
    def rep_n(label):
        m = re.search(r"^\| " + re.escape(label) + r" \| (\d+) \|$", rep, re.M)
        return int(m.group(1)) if m else None
    want = {"kept": rep_n("Keep - Possible"), "returned": rep_n("Return"), "Asked in both board years": rep_n("Every year"),
            "Asked in one year": rep_n("Once"), "Only on the 2027 sample paper": rep_n("Sample paper only"),
            "Easy": rep_n("Easy"), "Medium": rep_n("Medium"), "Hard": rep_n("Hard")}
    got = {"kept": re.search(r"; (\d+) kept", ov), "returned": re.search(r"(\d+) returned for now", ov),
           "Asked in both board years": re.search(r"Asked in both board years: (\d+)", ov),
           "Asked in one year": re.search(r"Asked in one year: (\d+)", ov),
           "Only on the 2027 sample paper": re.search(r"Only on the 2027 sample paper: (\d+)", ov),
           "Easy": re.search(r"Easy (\d+)", ov), "Medium": re.search(r"Medium (\d+)", ov), "Hard": re.search(r"Hard (\d+)", ov)}
    diff = [k for k in want if want[k] is None or not got[k] or int(got[k].group(1)) != want[k]]
    line(not diff, f"the overview's sort counts equal INSTRUCTOR-REPORT.md's tables ({len(want) - len(diff)} of {len(want)} equal{': differ ' + ', '.join(diff) if diff else ''})")
    chrows = re.findall(r"^\| (\d\d) [^|]+\| (\d+) \|", ov, re.M)
    chbad = [ch for ch, n in chrows if int(n) != len(by_ch.get(ch, []))]
    line(len(chrows) == len(by_ch) and not chbad, f"the overview's patterns per chapter equal INSTRUCTOR-TIERS.csv ({len(chrows)} chapters, {len(chbad)} differ)")

    # 3 · size caps
    caps = []
    for f in sorted(glob.glob(os.path.join(T, "*.md"))):
        b = os.path.getsize(f)
        cap = 10240 if os.path.basename(f).startswith("MATHS") else 25600
        if b >= cap:
            caps.append(f"{os.path.basename(f)} {b}")
    nch = len(glob.glob(os.path.join(T, "CH*.md")))
    line(not caps and nch == len(by_ch), f"size caps met: {nch} chapter files under 25 KB (largest {max(os.path.getsize(f) for f in glob.glob(os.path.join(T, 'CH*.md')))} bytes), overview under 10 KB ({os.path.getsize(os.path.join(T, 'MATHS-2027-OVERVIEW.md'))} bytes){'; over: ' + ', '.join(caps) if caps else ''}")

    # 4 · RUN.json fingerprints unchanged
    run_p = os.path.join(E, "INSTRUCTOR-RUN.json")
    run = json.load(open(run_p))
    outs_bad = [k for k, v in run["outputs"].items() if sha(os.path.join(E, k)) != v]
    ins_bad = [k for k, v in run["inputs"].items() if sha(os.path.join(V, k)) != v]
    tr = json.load(open(os.path.join(T, "TEACHER-RUN.json")))
    line(sha(run_p) == RUN_SHA_AT_ANALYSE and tr["instructor_run_sha256_before"] == tr["instructor_run_sha256_after"] == RUN_SHA_AT_ANALYSE,
         "INSTRUCTOR-RUN.json is byte for byte the file analyse wrote, before and after the teacher edition")
    line(not outs_bad and not ins_bad, f"INSTRUCTOR-RUN.json fingerprints hold: {len(run['outputs'])} outputs and {len(run['inputs'])} vault inputs unchanged ({len(outs_bad) + len(ins_bad)} changed)")

    # 5 · every S6 unit has its __PROOF.md, and it passes
    units = sorted({os.path.basename(d)[:-len("-OTHER")] for d in glob.glob(os.path.join(V, "work", "done", "S6-*-OTHER"))}
                   | {"S6-B0-PILOT", "S6-MEMBERS-01-10", "S6-MEMBERS-11-13", "S6-REVIEW-1"})
    noproof, failproof = [], []
    for u in units:
        p = os.path.join(S6, f"{u}__PROOF.md")
        if not os.path.exists(p):
            noproof.append(u)
            continue
        txt = open(p, encoding="utf-8").read()
        if not re.search(r"^(?:- )?result: PASS\s*$", txt, re.M | re.I) or re.search(r"^(?:- )?(?:result: )?FAIL", txt, re.M | re.I):
            failproof.append(u)
    line(not noproof, f"every S6 unit has its __PROOF.md ({len(units)} units, {len(noproof)} without{': ' + ', '.join(noproof) if noproof else ''})")
    line(not failproof, f"every S6 proof reads PASS ({len(failproof)} not{': ' + ', '.join(failproof) if failproof else ''})")

    # 6 · the 65/6/3 mini check is saved
    yc = sorted(glob.glob(os.path.join(R, "logs", "doublecheck", "B04", "YC-2025-2025-6563__*")))
    rpt = os.path.join(R, "reports", "MAT-YEARCHECK-2025-2025-6563.md")
    prog = open(os.path.join(V, "PROGRESS.md"), encoding="utf-8").read()
    ticked = bool(re.search(r"^- \[x\] Y2025 S5 scheme 65/6/3", prog, re.M))
    line(len(yc) >= 3 and os.path.exists(rpt) and ticked,
         f"the 65/6/3 mini check is saved ({len(yc)} files in logs/doublecheck/B04, report {'present' if os.path.exists(rpt) else 'MISSING'}, PROGRESS line {'ticked' if ticked else 'OPEN'})")

    # 7 · the vault validates and the S6 coverage is complete
    v = subprocess.run([sys.executable, "/home/claude/pyqkit.py", "validate", V], capture_output=True, text=True).stdout
    m = re.search(r"\*\*(\d+)/(\d+) checks pass", v)
    line(bool(m) and m.group(1) == m.group(2), f"pyqkit validate: {m.group(0).strip('*') if m else 'no summary line'}")
    cov = subprocess.run([sys.executable, "/mnt/project/mat_s6.py", "coverage"], capture_output=True, text=True, cwd="/home/claude").stdout
    togo = [int(x) for x in re.findall(r"(\d+) to go", cov)]
    line(bool(togo) and not any(togo), f"S6 coverage: {len(togo)} years, rows still to sort {sum(togo)}")

    print(f"FINAL: {'PASS' if all(results) else 'FAIL'} ({sum(results)} of {len(results)} lines pass)")
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
