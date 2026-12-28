#!/usr/bin/env python3
"""check_teacher.py - independent recount of the Maths teacher edition (outputs/instructor/MAT/teacher/).
Recounts, through the kit's own reader (ERRATA applied), every pattern's years and papers, checks every proof row is
coded to its pattern, the size caps, and the fingerprints in TEACHER-RUN.json. Prints PASS or FAIL per line and
writes outputs/logs/teacher/TEACHER-PROOF.md.
Edition 2026-12-28: Term 2 papers are board papers; years and papers count only where the chapter was covered, recounted
here from the vault and compared with the Instructor's own eligible years; no pattern of a deleted topic may stand in
the learning order."""
import collections, csv, glob, hashlib, json, os, re, sys
sys.path.insert(0, "/home/claude")
import pyqkit as K  # noqa: E402
V = "/home/claude/vault"
T = "/home/user/maths-mining-instructions/outputs/instructor/MAT/teacher"
LOG = "/home/user/maths-mining-instructions/outputs/logs/teacher/TEACHER-PROOF.md"
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
run = json.load(open(os.path.join(T, "TEACHER-RUN.json")))
res = []
bad = [f for f, v in run["files"].items() if sha(os.path.join(T, f)) != v["sha256"]]
bad += [k for k, v in run["inputs"].items()
        if sha(os.path.join(V, k) if not k.startswith("instructor/") else os.path.join(T, "..", k[11:])) != v]
res.append(("fingerprints in TEACHER-RUN.json match the files and inputs on disk", not bad, f"mismatches {len(bad)}"))
res.append(("INSTRUCTOR-RUN.json unchanged by the teacher build",
            run["instructor_run_sha256_before"] == run["instructor_run_sha256_after"] == sha(os.path.join(T, "..", "INSTRUCTOR-RUN.json")), ""))
over = [f for f in os.listdir(T) if f.endswith(".md") and os.path.getsize(os.path.join(T, f)) >= (10240 if f.startswith("MATHS") else 25600)]
res.append(("size caps met (chapter file under 25600 bytes, overview under 10240)", not over, f"over cap {len(over)}"))
inst = {r["instance_id"]: r for r in K.table(V, "l1/INSTANCES.csv")}
canon, _ = K.canon_map(V)
cls = {r["instance_id"]: canon(r["code"]) for r in K.table(V, "j/CLASSIFY.csv") if r["code"]}
board = {r["paper_id"] for r in inst.values() if r["exam"] in ("MAIN", "COMPT", "T1", "T2") and r.get("vi_alt", "") != "y"}
board_years = sorted({inst_r["year"] for inst_r in inst.values() if inst_r["paper_id"] in board})
cov, ypap = collections.defaultdict(set), collections.defaultdict(set)
for r in inst.values():
    if r["paper_id"] in board and r.get("vi_alt", "") != "y":
        cov[r["chapter"]].add(r["year"]); ypap[r["year"]].add(r["paper_id"])
npap = {ch: len(set().union(*(ypap[y] for y in ys))) for ch, ys in cov.items()}
topic = {s_["topic_id"]: s_["status"] for s_ in K.table(V, "j/SYLLABUS.csv")}
reg = {g["code"]: g for g in K.table(V, "j/REGISTRY.csv")}
yrs, pap = collections.defaultdict(set), collections.defaultdict(set)
for i, c in cls.items():
    r = inst.get(i)
    if r and r["paper_id"] in board and r.get("vi_alt", "") != "y":
        yrs[c].add(r["year"]); pap[c].add(r["paper_id"])
tiers = {t["code"]: t for t in csv.DictReader(open(os.path.join(T, "..", "INSTRUCTOR-TIERS.csv")))}
tm = [c for c, t in tiers.items() if t["years"].split() != sorted(yrs[c])]
res.append(("the Instructor's years per pattern match the recount", not tm, f"mismatches {len(tm)}"))
em = [c for c, t in tiers.items() if int(t["eligible_years"] or 0) != len(cov[t["chapter"]])]
res.append(("the Instructor's eligible years per pattern are the years whose papers covered its chapter", not em, f"mismatches {len(em)}"))
lines, out_l = [], []
for f in sorted(glob.glob(os.path.join(T, "CH??.md")) + glob.glob(os.path.join(T, "CH??-?.md"))):
    lines += re.findall(r"^\d+\. .*$", open(f).read(), re.M)
    out_l += re.findall(r"^- .* \(MA-\d\d-\d+\)$", open(f).read(), re.M)
gone = lambda c: topic.get(reg[c]["topic_id"], "IN") in ("DELETED", "VERIFY-DEL")
code_ = lambda l: re.search(r"\((MA-\d\d-\d+)\)$", l).group(1)
inside = [code_(l) for l in lines if gone(code_(l))]
res.append(("no DELETED or VERIFY-DEL pattern in the learning order", not inside and all(gone(code_(l)) for l in out_l),
            f"in the order {len(inside)}, standing apart {len(out_l)}"))
err = 0
for l in out_l:
    c = code_(l)
    m = re.search(r"asked in (\d+) of (\d+) years \(([\d ]+|none)\), in (\d+) of (\d+) papers", l)
    ch = reg[c]["chapter"]
    err += not (m and int(m.group(1)) == len(yrs[c]) and int(m.group(2)) == len(cov[ch]) and int(m.group(4)) == len(pap[c]) and int(m.group(5)) == npap[ch])
for l in lines:
    c = code_(l)
    ch = reg[c]["chapter"]
    m = re.search(r"asked in (\d+) of (\d+) years \(([\d ]+)\), in (\d+) of (\d+) papers", l)
    if m:
        ok = (int(m.group(1)) == len(yrs[c]) and int(m.group(2)) == len(cov[ch]) and m.group(3).split() == sorted(yrs[c])
              and int(m.group(4)) == len(pap[c]) and int(m.group(5)) == npap[ch])
    else:
        ok = not yrs[c] and f"0 of {len(cov[ch])} years, 0 of {npap[ch]} papers" in l
    err += not ok
res.append(("every pattern line says 'asked in N of Y years and in M of P papers' as recounted, Y and P only where the chapter was covered ("
            + "; ".join(f"{y} years, {p} papers: chapters {' '.join(c for c in sorted(cov) if (len(cov[c]), npap[c]) == (y, p))}" for y, p in sorted({(len(cov[c]), npap[c]) for c in cov})) + ")",
            err == 0 and len(lines) + len(out_l) == len(tiers), f"pattern lines {len(lines)} + {len(out_l)} apart, patterns {len(tiers)}, errors {err}"))
pe = sum(1 for c, v in run["patterns"].items() for i in v["proof"] if cls.get(i) != c)
fmt = sum(1 for l in lines if "PROOF:" in l and not re.search(r"PROOF: (none on a board paper yet|20\d\d( compartment)? · [\w/()]+ · Q\d+)", l))
res.append(("every proof row is coded to its pattern, written as '2024 · 65/1/1 · Q23'", pe == 0 and fmt == 0,
            f"wrongly coded {pe}, badly written {fmt}"))
out = ["# Teacher edition proof · Mathematics · " + ", ".join(board_years), "",
       "_Written by outputs/tools/check_teacher.py; every number computed there._", ""]
for name, ok, note in res:
    out.append(f"- {'PASS' if ok else 'FAIL'} · {name}" + (f" ({note})" if note else ""))
    print(("PASS " if ok else "FAIL ") + name + (f" ({note})" if note else ""))
allok = all(ok for _, ok, _ in res)
out += ["", f"Result: {'PASS' if allok else 'FAIL'}", ""]
open(LOG, "w").write("\n".join(out))
print("TEACHER PROOF", "PASS" if allok else "FAIL")
sys.exit(0 if allok else 1)
