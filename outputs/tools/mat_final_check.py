#!/usr/bin/env python3
"""mat_final_check.py - the final proof of her plan of 2026-12-12 (step G1); extended to 2024 by her plan of 2026-12-14 (step E), to 2023 by her plan of 2026-12-21 (MAT-2023-PROMPT.md step E), and to 2022 with the five-year audit and the twist map by her plan of 2026-12-28 (MAT-2022-PROMPT.md step F). Reads only; prints PASS or FAIL per line.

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
RUN_SHA_AT_ANALYSE = "8fe45b970feafa16fd7ad417feb824223a5e0a0af8bbfedf362b40be561e849a"  # sha256 of INSTRUCTOR-RUN.json right after the 5-year analyse, the years closed (28 Dec, B07, commit c2cbb78); the 4-year one (21 Dec, B06, 298e733) was 139b5196..., the 3-year one (14 Dec, df9732d) a16ebc3e...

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
    board = [r for r in inst if r["exam"] in ("MAIN", "COMPT", "T1", "T2") and r.get("vi_alt", "") != "y"]
    cov = {}
    for r in board:
        cov.setdefault(r["chapter"], set()).add(r["year"])  # years count only where the chapter was covered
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
    apart = Counter()
    for f in sorted(glob.glob(os.path.join(T, "CH??.md")) + glob.glob(os.path.join(T, "CH??-?.md"))):
        apart.update(re.findall(r"^- .* papers \((MA-\d\d-\d{3})\)$", open(f, encoding="utf-8").read(), re.M))
    dele = {c for c, t in tiers.items() if t["reason"] == "topic deleted or under deletion check"}
    line(set(seen) | set(apart) == set(tiers) and not set(seen) & set(apart) and all(v == 1 for v in list(seen.values()) + list(apart.values())),
         f"each pattern listed exactly once ({len(seen)} in the learning order and {len(apart)} apart in the teacher files, {len(tiers)} in INSTRUCTOR-TIERS.csv, repeated {sum(1 for v in list(seen.values()) + list(apart.values()) if v > 1)})")
    syl = {t["topic_id"]: t["status"] for t in K.table(V, "j/SYLLABUS.csv")}
    out_t = {c for c in tiers if syl.get(reg[c]["topic_id"]) in ("DELETED", "VERIFY-DEL")}
    line(set(apart) == dele == out_t, f"the patterns on DELETED or VERIFY-DEL topics stand outside the learning order, and only they ({len(out_t)} such patterns, {len(set(seen) & out_t)} in the order)")
    mism = []
    for c, (fn, n, ln) in pat_lines.items():
        t = tiers.get(c)
        if not t:
            continue
        ny = int(t["n_years"] or 0)
        NY = len(cov[t["chapter"]])
        want = f"asked in {ny} of {NY} years" if ny else f"not yet on a board paper (0 of {NY} years"
        if want not in ln or f" · {t['difficulty']} · " not in ln or not re.fullmatch(rf"CH{t['chapter']}(-\d+)?\.md", fn):
            mism.append(c)
        if (t["keep_return"] == "Return") != ("returned for now" in ln):
            mism.append(c + " tier")
    line(not mism, f"years asked, difficulty, chapter and tier of every pattern match INSTRUCTOR-TIERS.csv ({len(mism)} differ{': ' + ', '.join(mism[:5]) if mism else ''})")
    order_bad = []
    by_ch = {}
    for c, t in tiers.items():
        if c in dele:
            continue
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
    keepn = [t for c, t in tiers.items() if c not in dele]
    n_of = lambda ts, k, v: sum(t[k] == v for t in ts)
    labels = {"Core": ("keep_return", "Keep - Core"), "Likely": ("keep_return", "Keep - Likely"), "Possible": ("keep_return", "Keep - Possible"),
              "returned": ("keep_return", "Return"), "every year": ("frequency", "Every year"), "most years": ("frequency", "Most years"),
              "some years": ("frequency", "Some years"), "one year": ("frequency", "Once"), "sample paper only": ("frequency", "Sample paper only"),
              "Easy": ("difficulty", "Easy"), "Medium": ("difficulty", "Medium"), "Hard": ("difficulty", "Hard")}
    pats = {"Core": r"Kept: Core (\d+)", "Likely": r"Likely (\d+)", "Possible": r"Possible (\d+)", "returned": r"Returned for now: (\d+)",
            "every year": r"Asked in every board year that covered the chapter: (\d+)", "most years": r"In most years: (\d+)",
            "some years": r"In some years: (\d+)", "one year": r"In one year: (\d+)", "sample paper only": r"Only on the 2027 sample paper: (\d+)",
            "Easy": r"Easy (\d+)", "Medium": r"Medium (\d+)", "Hard": r"Hard (\d+)"}
    got = {k: re.search(v, ov) for k, v in pats.items()}
    diff = [k for k, (col, val) in labels.items() if not got[k] or int(got[k].group(1)) != n_of(keepn, col, val)
            or (rep_n(val) or 0) != n_of(tiers.values(), col, val)]
    line(not diff, f"the overview's sort counts are INSTRUCTOR-REPORT.md's less the {len(dele)} patterns of deleted topics ({len(labels) - len(diff)} of {len(labels)} equal{': differ ' + ', '.join(diff) if diff else ''})")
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
                   | set(UNITS_B04) | {os.path.basename(p)[:-len("__PROOF.md")] for p in glob.glob(os.path.join(S6, "S6-*__PROOF.md"))}
                   | {"S6-MEMBERS-2024", "S6-REVIEW-2024-1", "S6-MEMBERS-2023", "S6-REVIEW-2023-1"})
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
    saved23 = lambda c: c.strip().replace("/home/claude/render/", os.path.join(R, "logs", "crops-2023") + "/")  # the crop's saved copy: the B06 machine is gone
    ruled = [d for d in dis if d in adj and adj[d].get("crop") and os.path.isfile(saved23(adj[d]["crop"]))]
    line(len(ruled) == len(dis), f"2023 S6: every blind disagreement ruled with an existing page-image crop ({len(ruled)} of {len(dis)})")
    line(len(ch23) == 13 and all(agree), f"2023 S6: 13 chapter units, each blind re-sorted ({len(ch23)} found; blind {k} of {m_} agree; every disagreement ruled on the page image in the unit's ADJUDICATE file)")

    # 10 · 2022 (her plan of 2026-12-28): papers, schemes, year check, sorting, audit, twist map, closes
    tool = lambda *a: subprocess.run([sys.executable, os.path.join(R, "tools", a[0]), *a[1:]], capture_output=True, text=True, cwd=os.path.join(R, ".."))
    r22 = [r for r in inst if r["year"] == "2022"]
    p22l = [l for l in prog.splitlines() if l.startswith("- [") and " Y2022 " in l]
    p22 = sorted({r["paper_id"] for r in r22})
    pass22 = [p for p in p22 if any(re.search(re.escape(p) + r" done \([^)]*check-paper PASS 14/14, 40/40", l) for l in p22l)]
    line(len(p22) == 20 and len(pass22) == 20, f"2022: every paper saved with check-paper PASS 14/14, 40/40 ({len(pass22)} of {len(p22)} papers, {len(r22)} rows)")
    sch22 = [l for l in p22l if " S5 scheme " in l]
    awards = K.table(V, "l1/STEP-AWARDS.csv")
    prov = Counter(a["provenance"].split(":")[0] for a in awards if a["paper_id"] == "T2-2022C-65B6")
    a22 = Counter(a["provenance"].split(":")[0] for a in awards if a["paper_id"] in p22 and a["paper_id"] != "T2-2022C-65B6")
    line(len(sch22) == 19 and all(l.startswith("- [x]") for l in sch22) and set(a22) == {"PRINTED"},
         f"2022: {sum(l.startswith('- [x]') for l in sch22)} of {len(sch22)} schemes saved ({a22['PRINTED']} printed scoring lines)")
    line(prov["PRINTED"] == 0 and set(prov) <= {"TRANSFERRED", "INFERRED"} and sum(prov.values()) > 0,
         f"2022: no PRINTED line on 65/B/6, which has no scheme ({prov['PRINTED']} printed; {prov['TRANSFERRED']} TRANSFERRED, {prov['INFERRED']} INFERRED)")
    y2 = open(os.path.join(R, "reports", "MAT-YEARCHECK-2022.md"), encoding="utf-8").read()
    n2 = re.search(r"values compared: (\d+); mismatches: (\d+)", y2); f2 = re.search(r"real errors found and fixed: (\d+)", y2)
    line(any(l.startswith("- [x] Y2022 YC") for l in p22l) and bool(n2) and bool(f2),
         f"2022 year check saved and ticked (values compared {n2.group(1) if n2 else '?'}, mismatches {n2.group(2) if n2 else '?'}, real errors fixed {f2.group(1) if f2 else '?'})")
    ver = [r for r in r22 if reg.get(code_of.get(r["instance_id"], ""), {}).get("status") == "VERIFIED"]
    line(len(ver) == len(r22) > 0, f"2022: every row coded to a VERIFIED code ({len(ver)} of {len(r22)})")
    grp = lambda q: q if q in ("MCQ", "AR") else "written"
    every = [r for r in inst if r["instance_id"] in code_of]
    offg = [r["instance_id"] for r in every if grp(r["q_type"]) != grp(reg[code_of[r["instance_id"]]]["q_type"])]
    off22 = [i for i in offg if i.startswith("T2-2022")]
    line(not offg, f"format group of every row matches its code (2022: {len(r22) - len(off22)} of {len(r22)}; all years: {len(every) - len(offg)} of {len(every)}{'; not: ' + ', '.join(offg[:5]) if offg else ''})")
    plane = {c for c, g in reg.items() if g["topic_id"] == "T-11-D1" and g["status"] == "VERIFIED"}
    on_code = [r for r in inst if code_of.get(r["instance_id"]) in plane]
    on_topic = [r for r in inst if r["topic_id"] == "T-11-D1"]
    lines2 = [r for r in on_topic if code_of.get(r["instance_id"]) not in plane]
    rul11 = list(csv.DictReader(open(os.path.join(R, "logs", "s6audit", "CH11__RULINGS.csv"), encoding="utf-8")))
    ruled11 = " ".join(r["rows"] for r in rul11 if r["reason"].strip())
    unruled11 = [r["instance_id"] for r in lines2 if (r["rel_to"] or r["instance_id"]) not in ruled11 and r["instance_id"] not in ruled11]
    line(bool(on_code) and all(r["topic_id"] == "T-11-D1" for r in on_code) and not plane & set(seen) and not unruled11,
         f"every plane question on T-11-D1 and out of the learning order ({len(on_code)} rows on {len(plane)} plane patterns, {len(plane & set(seen))} of them in the order; "
         f"{len(lines2)} more rows on T-11-D1 ask only whether two lines are coplanar, no plane named: under MA-11-005 by the audit's written ruling, Q-185, {len(unruled11)} without a ruling)")
    rp = tool("mat_audit.py", "repeats").stdout.strip().splitlines()[-1:]
    rm = re.match(r"repeats: (\d+) questions asked more than once word for word \((\d+) without 2022\), (\d+) with different", rp[0]) if rp else None
    line(bool(rm) and int(rm.group(1)) > 0 and rm.group(3) == "0", f"every repeated question carries one set of codes ({rm.group(1) if rm else '?'} repeated word for word, {rm.group(2) if rm else '?'} without 2022, {rm.group(3) if rm else '?'} with different sets)")
    up = tool("mat_pairs.py", "--unruled").stdout.strip().splitlines()
    um = re.search(r"pairs (\d+).*unruled (\d+)", up[-1]) if up else None
    line(bool(um) and um.group(2) == "0", f"no unruled pair of close wording with different codes ({um.group(1) if um else '?'} pairs, {um.group(2) if um else '?'} unruled)")
    chs13 = [f"{i:02d}" for i in range(1, 14)]
    files_ = [c for c in chs13 if os.path.exists(os.path.join(R, "logs", "s6audit", f"CH{c}__RULINGS.csv"))]
    au = {c: tool("mat_audit.py", "check", "--chapter", c) for c in chs13}
    aok = [c for c, x in au.items() if x.returncode == 0 and "PASS" in x.stdout]
    nr = sum(sum(1 for r in csv.DictReader(open(os.path.join(R, "logs", "s6audit", f"CH{c}__RULINGS.csv"), encoding="utf-8")) if r["reason"].strip()) for c in files_)
    line(len(files_) == 13 and len(aok) == 13, f"every audit chapter has its rulings file, and every item in it a ruling with a reason ({len(files_)} of 13 files, {len(aok)} of 13 checks pass, {nr} rulings)")
    tw = list(csv.DictReader(open(os.path.join(R, "reports", "MAT-TWISTS.csv"), encoding="utf-8")))
    inst_ids = {r["instance_id"] for r in inst}
    pairs_ = [(t["code"], i) for t in tw for i in t["instance_ids"].split()]
    badt = [f"{i} ({c})" for c, i in pairs_ if i not in inst_ids or code_of.get(i) != c]
    dup = [k_ for k_, v_ in Counter(i for _, i in pairs_).items() if v_ > 1]
    line(bool(tw) and not badt and not dup, f"every twist row's instance_ids exist and carry its code ({len(tw)} shapes of {len({t['code'] for t in tw})} patterns, {len(pairs_)} rows named; wrong {len(badt)}, named twice {len(dup)})")
    tptx = [open(os.path.join(R, "logs", "s6twists", f"CH{c}__PROOF.md"), encoding="utf-8").read() for c in chs13]
    tpok = [bool(re.search(r"^- PASS \|", x, re.M)) and not re.search(r"^- FAIL \|", x, re.M) for x in tptx]
    tagree = [re.search(r"blind sample (\d+) · agreed at once (\d+).*disagreements (\d+)", x) for x in tptx]
    big = [f for f in glob.glob(os.path.join(T, "CH??-TWISTS.md")) if os.path.getsize(f) > 25600]
    line(all(tpok) and all(tagree) and len(glob.glob(os.path.join(T, "CH??-TWISTS.md"))) == 13 and not big,
         f"twist map: {sum(tpok)} of 13 blind proofs PASS ({sum(int(x.group(2)) for x in tagree if x)} of {sum(int(x.group(1)) for x in tagree if x)} agreed at once, {sum(int(x.group(3)) for x in tagree if x)} ruled), 13 chapter pages, {len(big)} over 25 KB")
    d2 = tool("test_d2_2022.py")
    line(d2.returncode == 0, "D2 test: " + (d2.stdout.strip().splitlines() or ["no output"])[-1].split(" | ", 1)[-1])
    bl = [re.search(r"blind agreement: (\d+) of (\d+)", open(os.path.join(S6, f"S6-CH{c}-2022__PROOF.md"), encoding="utf-8").read()) for c in ("07", "08", "09", "10", "11", "13")]
    line(all(bl), f"2022 S6: 6 chapter units, each blind re-sorted ({sum(int(b.group(1)) for b in bl if b)} of {sum(int(b.group(2)) for b in bl if b)} agree)")
    closed = {}
    for y in ("2022", "2023", "2025", "2026", "2024"):
        o = subprocess.run([sys.executable, "/home/claude/pyqkit.py", "year-close", V, y, "--xlsx-dir", os.path.join(R, "reports")], capture_output=True, text=True, cwd="/tmp").stdout
        closed[y] = (len(re.findall(r"\| PASS \|", o)), f"YEAR-CLOSE {y}: PASS" in o, re.findall(r"\| FAIL \| (.*?) \|", o), any(l.startswith(f"- [x] Y{y} S8") for l in prog.splitlines()))
    line(all(closed[y][1] and closed[y][3] for y in ("2022", "2023", "2025", "2026")),
         "closed: " + ", ".join(f"{y} ({closed[y][0]} of 10)" for y in ("2022", "2023", "2025", "2026")))
    line(not closed["2024"][1] and closed["2024"][2] == ["MARKING SCHEME 65(B) 2024 Comptt.pdf is NEW"],
         f"2024 stays open for one reason: {'; '.join(closed['2024'][2])} (its question paper is not supplied, Q-140)")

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
