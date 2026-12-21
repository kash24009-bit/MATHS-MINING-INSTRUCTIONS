#!/usr/bin/env python3
"""mat_final_check.py - the final proof of her plan of 2026-12-12 (step G1); extended to 2024 by her plan of 2026-12-14 (step E), and to 2023 by her plan of 2026-12-21 (MAT-2023-PROMPT.md step E). Reads only; prints PASS or FAIL per line.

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
RUN_SHA_AT_ANALYSE = "139b51962463cf561d52bce5565fb87b40c1f047ed52f21aafeabe6a76686d91"  # sha256 of INSTRUCTOR-RUN.json right after the 4-year analyse (21 Dec, B06, commit 298e733); the 3-year one (14 Dec, df9732d) was a16ebc3e...

# the B04 units (2025 and 2026 rows); their part files are not in this session's work/done, so they are named here
UNITS_B04 = ["S6-B0-PILOT", "S6-FOLLOW-2025", "S6-CH01-r0951", "S6-CH02-r0958", "S6-CH03-r1002", "S6-CH04-r1008", "S6-CH05-r1013",
             "S6-CH06-r1020", "S6-CH07-r1026", "S6-CH08-r1035", "S6-CH09-r1040", "S6-GFIX-09", "S6-CH10-r1047", "S6-CH11-r1057",
             "S6-CH12-r1103", "S6-CH13-r0420", "S6-MEMBERS-01-10", "S6-MEMBERS-11-13", "S6-REVIEW-1", "S6-REVIEW-2", "S6-REVIEW-3"]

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
    NY = len({r["year"] for r in board})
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
        want = f"asked in {ny} of {NY} years" if ny else f"not yet on a board paper (0 of {NY} years"
        if want not in ln or f" · {t['difficulty']} · " not in ln or not re.fullmatch(rf"CH{t['chapter']}(-\d+)?\.md", fn):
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
    want = {"Core": rep_n("Keep - Core"), "Likely": rep_n("Keep - Likely"), "Possible": rep_n("Keep - Possible"),
            "returned": rep_n("Return"), "every year": rep_n("Every year"), "most years": rep_n("Most years"),
            "one year": rep_n("Once"), "sample paper only": rep_n("Sample paper only"),
            "Easy": rep_n("Easy"), "Medium": rep_n("Medium"), "Hard": rep_n("Hard")}
    got = {"Core": re.search(r"Kept: Core (\d+)", ov), "Likely": re.search(r"Likely (\d+)", ov),
           "Possible": re.search(r"Possible (\d+)", ov), "returned": re.search(r"Returned for now: (\d+)", ov),
           "every year": re.search(r"Asked in every board year: (\d+)", ov), "most years": re.search(r"In most years: (\d+)", ov),
           "one year": re.search(r"In one year: (\d+)", ov), "sample paper only": re.search(r"Only on the 2027 sample paper: (\d+)", ov),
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
    chs = {re.match(r"CH(\d\d)", os.path.basename(f)).group(1) for f in glob.glob(os.path.join(T, "CH*.md"))}
    line(not caps and chs == set(by_ch), f"size caps met: {nch} chapter files for {len(chs)} chapters, each under 25 KB (largest {max(os.path.getsize(f) for f in glob.glob(os.path.join(T, 'CH*.md')))} bytes), overview under 10 KB ({os.path.getsize(os.path.join(T, 'MATHS-2027-OVERVIEW.md'))} bytes){'; over: ' + ', '.join(caps) if caps else ''}")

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
                   | set(UNITS_B04) | {"S6-MEMBERS-2024", "S6-REVIEW-2024-1", "S6-MEMBERS-2023", "S6-REVIEW-2023-1"})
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

    # 8 · 2024: papers, schemes, year check, Instructor check, teacher recount
    prog_lines = [l for l in prog.splitlines() if l.startswith("- [") and " Y2024 " in l]
    p24 = sorted({r["paper_id"] for r in inst if r["year"] == "2024" and r["exam"] in ("MAIN", "COMPT")})
    pass24 = [p for p in p24 if any(re.search(re.escape(p) + r" done \([^)]*check-paper PASS 38/38, 80/80", l) for l in prog_lines)]
    line(bool(p24) and len(pass24) == len(p24), f"2024: every paper saved with check-paper PASS 38/38, 80/80 ({len(pass24)} of {len(p24)} papers)")
    sch = [l for l in prog_lines if " S5 scheme " in l]
    sch_open = [re.search(r"S5 scheme (\S+)", l).group(1) for l in sch if l.startswith("- [ ]")]
    codes24 = {r["paper_code"] for r in inst if r["year"] == "2024"}
    no_paper = [c for c in sch_open if c not in codes24]
    line(len(no_paper) == len(sch_open), f"2024: {len(sch) - len(sch_open)} of {len(sch)} schemes saved; open {len(sch_open)}, each with no question paper in the vault ({', '.join(sch_open) or 'none'})")
    yc_rpt = os.path.join(R, "reports", "MAT-YEARCHECK-2024.md")
    yc_tick = any(l.startswith("- [x] Y2024 YC") for l in prog_lines)
    yc_txt = open(yc_rpt, encoding="utf-8").read() if os.path.exists(yc_rpt) else ""
    yc_n = re.search(r"values compared: (\d+); mismatches: (\d+)", yc_txt)
    yc_r = re.search(r"real errors found and fixed: (\d+)", yc_txt)
    line(yc_tick and bool(yc_n) and bool(yc_r), f"2024 year check saved and ticked (values compared {yc_n.group(1) if yc_n else '?'}, mismatches {yc_n.group(2) if yc_n else '?'}, real errors fixed {yc_r.group(1) if yc_r else '?'})")
    s6t = all(any(l.startswith("- [x] Y2024 " + k) for l in prog_lines) for k in ("S6", "S7"))
    line(s6t, "2024 S6 sorting and S7 derive ticked in PROGRESS")
    mi = subprocess.run([sys.executable, "/mnt/project/mining_instructor.py", "check"], capture_output=True, text=True, cwd=os.path.join(R, "..")).stdout
    mi_pass = len(re.findall(r"^PASS \d+", mi, re.M)); mi_all = len(re.findall(r"^(?:PASS|FAIL) \d+", mi, re.M))
    line("CHECK PASS" in mi and mi_pass == mi_all, f"mining_instructor.py check: {mi_pass} of {mi_all} lines pass")
    tc = subprocess.run([sys.executable, os.path.join(R, "tools", "check_teacher.py")], capture_output=True, text=True).stdout
    line("TEACHER PROOF PASS" in tc, f"check_teacher.py recount: {len(re.findall(r'^PASS ', tc, re.M))} of {len(re.findall(r'^(?:PASS|FAIL) ', tc, re.M))} lines pass")

    # 9 · 2023 (her plan of 2026-12-21): papers, schemes, year check with the scans, patterns, close
    p23l = [l for l in prog.splitlines() if l.startswith("- [") and " Y2023 " in l]
    p23 = sorted({r["paper_id"] for r in inst if r["year"] == "2023" and r["exam"] in ("MAIN", "COMPT")})
    pass23 = [p for p in p23 if any(re.search(re.escape(p) + r" done \([^)]*check-paper PASS 38/38, 80/80", l) for l in p23l)]
    line(len(p23) == 20 and len(pass23) == len(p23), f"2023: every paper saved with check-paper PASS 38/38, 80/80 ({len(pass23)} of {len(p23)} papers)")
    sch23 = [l for l in p23l if " S5 scheme " in l]
    line(len(sch23) == 20 and all(l.startswith("- [x]") for l in sch23), f"2023: {sum(l.startswith('- [x]') for l in sch23)} of {len(sch23)} schemes saved")
    y3 = open(os.path.join(R, "reports", "MAT-YEARCHECK-2023.md"), encoding="utf-8").read()
    n3 = re.search(r"values compared: (\d+); mismatches: (\d+)", y3)
    f3 = re.search(r"real errors found and fixed: (\d+)", y3)
    tick3 = any(l.startswith("- [x] Y2023 YC") for l in p23l)
    line(tick3 and bool(n3) and bool(f3), f"2023 year check saved and ticked (values compared {n3.group(1) if n3 else '?'}, mismatches {n3.group(2) if n3 else '?'}, real errors fixed {f3.group(1) if f3 else '?'}; FIX-14 for the queued -21x rows)")
    per = {m.group(1): (m.group(3), int(m.group(4))) for m in re.finditer(r"^\| (2023\S*) \| (\S+) \| (scan \(images only\)|born-digital) \| \d+ \| (\d+) \|", y3, re.M)}
    scans = {p: n for p, (k, n) in per.items() if k.startswith("scan")}
    born = {p: n for p, (k, n) in per.items() if k == "born-digital"}
    line(len(per) == 20 and len(scans) == 5 and min(scans.values()) > max(born.values()),
         f"2023 year check: rows checked per paper stated for {len(per)} papers; each of the {len(scans)} scans re-read more ({min(scans.values()) if scans else '?'} rows) than any born-digital paper (at most {max(born.values()) if born else '?'})")
    vi = [p for p in ("2023-65B", "2023C-65BC") if per.get(p, ("", 0))[1] > 0]
    comp = [p for p in per if p.startswith("2023C-65C") and per[p][1] > 0]
    line(len(vi) == 2 and len(comp) == 3, f"2023 year check sample includes both VI papers ({len(vi)}) and the compartment series ({len(comp)} papers)")
    ticks3 = {k: any(l.startswith("- [x] Y2023 " + k) for l in p23l) for k in ("S6", "S7", "S8")}
    line(all(ticks3.values()), "2023 S6 sorting, S7 derive and S8 year-close ticked in PROGRESS (" + ", ".join(k for k, v in ticks3.items() if v) + ")")
    yclose = subprocess.run([sys.executable, "/home/claude/pyqkit.py", "year-close", V, "2023", "--xlsx-dir", os.path.join(R, "reports")], capture_output=True, text=True, cwd="/tmp").stdout
    line("YEAR-CLOSE 2023: PASS" in yclose, f"pyqkit year-close 2023: {len(re.findall(r'\| PASS \|', yclose))} of {len(re.findall(r'\| (?:PASS|FAIL) \|', yclose))} lines pass")
    u23 = sorted({os.path.basename(d)[:-len("-OTHER")] for d in glob.glob(os.path.join(V, "work", "done", "S6-*2023*-OTHER"))} | {"S6-MEMBERS-2023", "S6-REVIEW-2023-1"})
    ch23 = ["S6-CH01-r1148", "S6-CH02-r1152", "S6-CH03-r1154", "S6-CH04-r1157", "S6-CH05-r1201", "S6-CH06-r1208", "S6-CH07-r1213",
            "S6-CH08-r1216", "S6-CH09-r1221", "S6-CH10-r1224", "S6-CH11-r1229", "S6-CH12-r1236", "S6-CH13-r1239"]  # the B06 chapter units (GATE-LOG-B06)
    ch23 = [u for u in ch23 if os.path.exists(os.path.join(S6, f"{u}__BLIND.csv")) and os.path.exists(os.path.join(S6, f"{u}__PROOF.md"))]
    agree = [re.search(r"blind agreement: (\d+) of (\d+)", open(os.path.join(S6, f"{u}__PROOF.md"), encoding="utf-8").read()) for u in ch23]
    k = sum(int(a.group(1)) for a in agree if a); m_ = sum(int(a.group(2)) for a in agree if a)
    dis = [(u, r["instance_id"]) for u in ch23 for r in csv.DictReader(open(os.path.join(S6, f"{u}__DISAGREE.csv"), encoding="utf-8"))]
    adj = {(u, r["instance_id"]): r for u in ch23 if os.path.exists(os.path.join(S6, f"{u}__ADJUDICATE.csv"))
           for r in csv.DictReader(open(os.path.join(S6, f"{u}__ADJUDICATE.csv"), encoding="utf-8"))}
    ruled = [d for d in dis if d in adj and adj[d].get("crop") and os.path.exists(adj[d]["crop"].strip())]
    line(len(ruled) == len(dis), f"2023 S6: every blind disagreement ruled with an existing page-image crop ({len(ruled)} of {len(dis)})")
    line(len(ch23) == 13 and all(agree), f"2023 S6: 13 chapter units, each blind re-sorted ({len(ch23)} found; blind {k} of {m_} agree; every disagreement ruled on the page image in the unit's ADJUDICATE file)")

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
