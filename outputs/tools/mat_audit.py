#!/usr/bin/env python3
"""mat_audit.py - the audit of the pattern sorting across every sorted year (her MAT-2022-PROMPT, step C2). Read only on the vault.

  python3 mat_audit.py repeats                 questions asked more than once word for word (labels, spaces and case ignored),
                                               each with its set of codes -> outputs/logs/s6audit/REPEATS.csv; exit 1 if any group
                                               carries different sets. Counted again without 2022 (22 before 2022, none differed).
                                               A second, looser count (letters and digits only) is printed beside it.
  python3 mat_audit.py sheet --chapter 07      the auditor's sheet: outputs/logs/s6audit/CH07__AUDIT.md (repeats of the chapter,
                                               what earlier readers raised, codes used once and look-alikes from mat_s6.py review,
                                               then every code with every question on it) and CH07__TODO.csv (the items to rule)
  python3 mat_audit.py check --chapter 07      every item of CH07__TODO.csv and every pair of codes has a ruling with a reason
  python3 mat_audit.py join --chapter 07       puts the rulings on pairs of codes (CODEPAIRS-CH07.csv) into CH07__RULINGS.csv
Rulings: outputs/logs/s6audit/CH<nn>__RULINGS.csv (kind, codes, rows, ruling, reason).
kind: identical | close-wording | used-once | look-alike | raised | member. ruling: keep | merge | move | different | split.
"""
import argparse, csv, os, re, subprocess, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mat_pairs as P  # noqa: E402

K, V, OUT = P.K, P.V, P.OUT
RC = ["kind", "codes", "rows", "ruling", "reason"]


def rd(p):
    if not os.path.exists(p):
        return []
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def wr(p, cols, rows):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def lab(s):
    return re.sub(r"^\s*(?:\(?[a-z0-9]{1,5}\)\s*)+", "", (s or "").lower())


def strict(s):
    return re.sub(r"\s+", "", lab(s))


def loose(s):
    return re.sub(r"[^a-z0-9]+", " ", lab(s)).strip()


def tables():
    I = [r for r in K.table(V, "l1/INSTANCES.csv")]
    C = {r["instance_id"]: r for r in K.table(V, "j/CLASSIFY.csv")}
    R = {r["code"]: r for r in K.table(V, "j/REGISTRY.csv")}
    return I, C, R


def repeats(norm, I, C):
    q = defaultdict(list)
    for r in I:
        if r["rel"] == "origin" and r.get("vi_alt") != "y":
            q[(r["paper_id"], r["q_no"], r["side"], "" if re.fullmatch(r"d\d", r["part"] or "") else r["part"])].append(r)
    g = defaultdict(list)
    for k, v in q.items():
        g[tuple(sorted({norm(x["stem"]) for x in v}))].append(
            {"rows": [x["instance_id"] for x in v], "chapter": v[0]["chapter"], "stem": v[0]["stem"],
             "codes": tuple(sorted({C.get(x["instance_id"], {}).get("code", "?") for x in v}))})
    return [v for v in g.values() if len(v) > 1]


def is22(x):
    return "2022" in x["rows"][0].split("-Q")[0]


def cmd_repeats(a):
    I, C, R = tables()
    g = repeats(strict, I, C)
    bad = [v for v in g if len({x["codes"] for x in v}) > 1]
    rows = [{"group": n, "chapter": v[0]["chapter"], "times": len(v), "rows": " ".join("+".join(x["rows"]) for x in v),
             "code_sets": " | ".join("+".join(x["codes"]) for x in v), "same": "yes" if len({x["codes"] for x in v}) == 1 else "NO",
             "stem": " ".join(v[0]["stem"].split())[:200]} for n, v in enumerate(sorted(g, key=lambda v: (v[0]["chapter"], v[0]["rows"])), 1)]
    wr(os.path.join(OUT, "REPEATS.csv"), ["group", "chapter", "times", "rows", "code_sets", "same", "stem"], rows)
    before = sum(1 for v in g if len([x for x in v if not is22(x)]) > 1)
    L = repeats(loose, I, C)
    lb = [v for v in L if len({x["codes"] for x in v}) > 1]
    print(f"repeats: {len(g)} questions asked more than once word for word ({before} without 2022), {len(bad)} with different sets of codes"
          f" · letters-and-digits count {len(L)}, {len(lb)} with different sets")
    for v in bad + lb:
        print("  DIFFER", [(x["rows"], x["codes"]) for x in v])
    return 1 if bad or lb else 0


def short(s, n):
    s = " ".join((s or "").split())
    return s if len(s) <= n else s[: n - 1] + "~"


def cmd_sheet(a):
    cc = a.chapter.zfill(2)
    I, C, R = tables()
    subprocess.run([sys.executable, "/mnt/project/mat_s6.py", "review"], capture_output=True, text=True, check=True)
    rev, on = [], False
    for ln in open(os.path.join(V, "work", "S6-REVIEW.md"), encoding="utf-8"):
        if ln.startswith("## Chapter"):
            on = ln.startswith(f"## Chapter {cc}")
        elif on and ln.startswith("- "):
            rev.append(ln[2:].strip())
    steps = defaultdict(list)
    for s in K.table(V, "l1/STEP-AWARDS.csv"):
        steps[s["instance_id"]].append(s)
    shuf = defaultdict(int)
    for r in I:
        if r["rel"] == "shuffle":
            shuf[r["rel_to"]] += 1
    todo, L = [], [f"# CH{cc} · audit sheet · mat_audit.py", "", "## 1 Questions asked more than once in this chapter (letters and digits compared)"]
    for v in repeats(loose, I, C):
        if v[0]["chapter"] == cc:
            rows, cs = " ".join("+".join(x["rows"]) for x in v), " | ".join("+".join(x["codes"]) for x in v)
            L.append(f"- {rows}: {cs} · {short(v[0]['stem'], 160)}")
            todo.append({"kind": "identical", "codes": " ".join(sorted({c for x in v for c in x["codes"]})), "rows": rows})
    L += ["", "## 2 Raised by earlier readers (rule each one)"]
    for r in rd(os.path.join(OUT, "RAISED.csv")):
        if r["chapter"] == cc:
            L.append(f"- {r['codes']} · {r['rows']} · {r['what']}")
            todo.append({"kind": "raised", "codes": r["codes"], "rows": r["rows"]})
    L += ["", "## 3 Codes used once, and look-alike names (mat_s6.py review)"]
    for x in rev:
        L.append("- " + x)
        cs = re.findall(r"MA-\d\d-\d{3}", x)
        todo.append({"kind": "used-once" if x.startswith("once") else "look-alike", "codes": " ".join(cs),
                     "rows": " ".join(i for i, c in C.items() if x.startswith("once") and c["code"] == cs[0] and "-Q" in i and not any(r["instance_id"] == i and r["rel"] == "shuffle" for r in I if r["instance_id"] == i))})
    L += ["", "## 4 Every code with every question on it (newest first; marks; [n more sets] = shuffles)"]
    by = defaultdict(list)
    for r in I:
        if r["rel"] == "origin" and r.get("vi_alt") != "y" and r["chapter"] == cc and r["instance_id"] in C:
            by[C[r["instance_id"]]["code"]].append(r)
    for code in sorted(by):
        g = R[code]
        L += ["", f"### {code} · {g['q_type']} · {g['name']} · {g['topic_id']} · {len(by[code])} question(s)", f"skeleton: {short(g['skeleton'], 420)}"]
        for r in sorted(by[code], key=lambda r: (-(K.year_int(r) or 0), r["instance_id"])):
            i = r["instance_id"]
            opt = f" · OPTIONS {short(r['options'], 130)}" if r["q_type"] in ("MCQ", "AR") else ""
            ln = "" if r["q_type"] in ("MCQ", "AR") else " · LINES " + (" / ".join(f"{short(s['step_text'], 60)} [{s['marks']}]" for s in steps.get(i, [])[:7]) or "none")
            L.append(f"- {i} · {r['marks_part'] or r['q_marks_printed']}m · conf {C[i]['confidence']}{f' [{shuf[i]} more]' if shuf[i] else ''} · {short(r['stem'], 300)}{opt}{ln}")
    p = os.path.join(OUT, f"CH{cc}__AUDIT.md")
    open(p, "w", encoding="utf-8").write("\n".join(L) + "\n")
    wr(os.path.join(OUT, f"CH{cc}__TODO.csv"), ["kind", "codes", "rows"], todo)
    print(f"sheet CH{cc}: {sum(map(len, by.values()))} questions on {len(by)} codes · {len(todo)} items to rule · {os.path.getsize(p) // 1024} KB")
    return 0


def cmd_check(a):
    cc = a.chapter.zfill(2)
    todo, rul = rd(os.path.join(OUT, f"CH{cc}__TODO.csv")), rd(os.path.join(OUT, f"CH{cc}__RULINGS.csv"))
    have = {(r["kind"], " ".join(sorted(r["codes"].split())), " ".join(sorted(r["rows"].split())) if r["kind"] in ("raised", "identical") else "") for r in rul if r["ruling"].strip() and r["reason"].strip()}
    miss = [t for t in todo if (t["kind"], " ".join(sorted(t["codes"].split())), " ".join(sorted(t["rows"].split())) if t["kind"] in ("raised", "identical") else "") not in have]
    cp = [r for r in rd(os.path.join(OUT, f"CODEPAIRS-CH{cc}.csv")) if int(r["row_pairs"] or 0) and (r["ruling"].strip() in ("", "move?", "merge?") or not r["reason"].strip())]
    for m in miss[:20]:
        print("  NO RULING", m)
    for m in cp[:20]:
        print("  NO RULING close-wording", m["code_a"], m["code_b"], m["ruling"])
    ok = not miss and not cp and rul
    print(f"{'AUDIT PASS' if ok else 'AUDIT FAIL'} CH{cc} | items {len(todo)}, unruled {len(miss)} | pairs of codes unruled {len(cp)} | rulings on file {len(rul)}")
    return 0 if ok else 1


def cmd_join(a):
    cc = a.chapter.zfill(2)
    p = os.path.join(OUT, f"CH{cc}__RULINGS.csv")
    rul = [r for r in rd(p) if r["kind"] != "close-wording"]
    for r in rd(os.path.join(OUT, f"CODEPAIRS-CH{cc}.csv")):
        rul.append({"kind": "close-wording", "codes": f"{r['code_a']} {r['code_b']}", "rows": f"{r['row_pairs']} row pairs (PAIRS-CH{cc}.csv)", "ruling": r["ruling"], "reason": r["reason"]})
    wr(p, RC, rul)
    print(f"CH{cc}__RULINGS.csv: {len(rul)} rulings")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["repeats", "sheet", "check", "join"])
    ap.add_argument("--chapter")
    a = ap.parse_args()
    if a.cmd != "repeats" and not a.chapter:
        sys.exit("--chapter needed")
    sys.exit({"repeats": cmd_repeats, "sheet": cmd_sheet, "check": cmd_check, "join": cmd_join}[a.cmd](a))


if __name__ == "__main__":
    main()
