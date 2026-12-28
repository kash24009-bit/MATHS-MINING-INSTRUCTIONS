#!/usr/bin/env python3
"""mat_pairs.py - close wording, different codes (her MAT-2022-PROMPT, steps C1 and C2). Read only on the vault.
Ported 2026-12-28 from the English Core project (outputs/tools/eng_pairs.py, 2026-12-23).

Lists every pair of origin rows of one chapter and one format group (MCQ / assertion-reason / written) whose stems
share 0.45 or more of their words (shared words / all words of the two, words of three letters or more, the same
word list mat_s6.py uses for repeats) but which carry different codes, in any years.

  python3 mat_pairs.py [--chapter 07]            the pairs, printed (all chapters without --chapter)
  python3 mat_pairs.py --chapter 07 --write      the pairs -> outputs/logs/s6audit/PAIRS-CH07.csv, with empty
                                                 ruling and reason columns; rulings already written are kept
                                                 (a pair that now shares one code stays with ruling "same")
  python3 mat_pairs.py --unruled                 pairs with no ruling on file, all chapters (0 lines = none)

Maths additions (2026-12-28): stems here share their words ("Find the particular solution of the differential equation")
and differ in the formula, so a chapter lists up to thousands of row pairs that come down to a few pairs of codes.
Two parts of one printed question are left out (her step C2). A ruling is given per pair of codes, naming the two
methods, and is written on every row pair of those codes; a row pair may carry its own ruling instead.
  python3 mat_pairs.py --chapter 07 --codes [--year 2022]   the pairs of codes with their names, skeletons and up to
                                                 four row pairs each -> CODEPAIRS-CH07.md, and an empty
                                                 CODEPAIRS-CH07.csv (rulings already written are kept);
                                                 --year: only pairs of codes met by a row of that year
  python3 mat_pairs.py --chapter 07 --apply      CODEPAIRS-CH07.csv -> every row pair of PAIRS-CH07.csv

ruling: "same" (the pair was given one code) or "different" (kept apart); reason: one line, naming the two methods (MAT-10 §3).
"""
import argparse, csv, importlib.util, os, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("mat_full", os.path.join(HERE, "mat_full.py"))
F = importlib.util.module_from_spec(_s)
_s.loader.exec_module(F)
K, V = F.K, F.V
_s = importlib.util.spec_from_file_location("mat_s6", "/mnt/project/mat_s6.py")
S6 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(S6)
OUT = os.path.join(os.path.dirname(HERE), "logs", "s6audit")
COLS = ["row_a", "row_b", "overlap", "code_a", "code_b", "ruling", "reason"]
LIMIT = 0.45


def group(q):
    return q if q in ("MCQ", "AR") else "written"


def pairs(chapter=None):
    cls = {r["instance_id"]: r["code"] for r in K.table(V, "j/CLASSIFY.csv")}
    pool = defaultdict(list)
    for r in K.table(V, "l1/INSTANCES.csv"):
        if r["rel"] == "origin" and r.get("vi_alt") != "y" and r["instance_id"] in cls and chapter in (None, r["chapter"]):
            pool[(r["chapter"], group(r["q_type"]))].append((r["instance_id"], S6.toks(r["stem"]), r["stem"], (r["paper_id"], r["q_no"])))
    out = []
    for key, L in sorted(pool.items()):
        L.sort()
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                a, b = L[i], L[j]
                if cls[a[0]] == cls[b[0]] or a[3] == b[3]:      # one code, or two parts of one printed question
                    continue
                u = len(a[1] | b[1])
                o = len(a[1] & b[1]) / u if u else 0
                if o >= LIMIT:
                    out.append({"chapter": key[0], "row_a": a[0], "row_b": b[0], "overlap": f"{o:.2f}",
                                "code_a": cls[a[0]], "code_b": cls[b[0]], "sa": a[2], "sb": b[2]})
    return out


_FILE = {}


def on_file(cc):
    if cc not in _FILE:                            # read once a run: a chapter holds thousands of pairs
        _FILE[cc] = _on_file(cc)
    return _FILE[cc]


def _on_file(cc):
    p = os.path.join(OUT, f"PAIRS-CH{cc}.csv")
    if not os.path.exists(p):
        return {}
    with open(p, newline="", encoding="utf-8") as f:
        return {(r["row_a"], r["row_b"]): r for r in csv.DictReader(f)}


def write(cc, found):
    old = on_file(cc)
    cls = {r["instance_id"]: r["code"] for r in K.table(V, "j/CLASSIFY.csv")}
    rows, keys = [], set()
    for x in found:
        k = (x["row_a"], x["row_b"])
        keys.add(k)
        o = old.get(k, {})
        rows.append({**{c: x.get(c, "") for c in COLS}, "ruling": "" if o.get("ruling") == "same" else o.get("ruling", ""),
                     "reason": "" if o.get("ruling") == "same" else o.get("reason", "")})
    for k, o in old.items():                      # a pair now on one code: kept as history, ruled same
        if k not in keys:
            rows.append({**o, "code_a": cls.get(k[0], ""), "code_b": cls.get(k[1], ""), "ruling": "same",
                         "reason": o["reason"] or "now one code"})
    rows.sort(key=lambda r: (r["row_a"], r["row_b"]))
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, f"PAIRS-CH{cc}.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    return sum(1 for r in rows if not r["ruling"])


CP = ["code_a", "code_b", "row_pairs", "ruling", "reason"]


def codepairs(cc, year=None):
    """Pairs of codes behind the row pairs: CODEPAIRS-CHcc.md for the reader, CODEPAIRS-CHcc.csv for the rulings."""
    g = defaultdict(list)
    for x in pairs(cc):
        k = tuple(sorted((x["code_a"], x["code_b"])))
        g[k].append(x)
    reg = {r["code"]: r for r in K.table(V, "j/REGISTRY.csv")}
    p = os.path.join(OUT, f"CODEPAIRS-CH{cc}.csv")
    old = {}
    if os.path.exists(p):
        with open(p, newline="", encoding="utf-8") as f:
            old = {(r["code_a"], r["code_b"]): r for r in csv.DictReader(f)}
    yr = lambda x: year is None or any(year in x[k].split("-Q")[0] for k in ("row_a", "row_b"))
    rows, md = [], [f"# CODEPAIRS-CH{cc} · pairs of codes whose questions share their wording · mat_pairs.py", ""]
    for k in sorted(set(g) | set(old)):
        o = old.get(k, {})
        rows.append({"code_a": k[0], "code_b": k[1], "row_pairs": len(g.get(k, [])), "ruling": o.get("ruling", ""), "reason": o.get("reason", "")})
        L = [x for x in g.get(k, []) if yr(x)]
        if L and o.get("ruling", "") in ("", "move?", "merge?"):
            md.append(f"## {k[0]} · {k[1]} · {len(g[k])} row pairs" + (f" · RAISED {o['ruling']}: {o['reason']}" if o.get("ruling") else ""))
            for c in k:
                md.append(f"- {c} [{reg[c]['status']}] {reg[c]['name']} · skeleton: {reg[c]['skeleton']}")
            for x in sorted(L, key=lambda x: -float(x["overlap"]))[:4]:
                md.append(f"  - {x['row_a']} ({x['code_a']}): {' '.join(x['sa'].split())}\n    {x['row_b']} ({x['code_b']}): {' '.join(x['sb'].split())}")
            md.append("")
    os.makedirs(OUT, exist_ok=True)
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CP, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    with open(os.path.join(OUT, f"CODEPAIRS-CH{cc}.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print(f"CODEPAIRS-CH{cc}: {len(g)} pairs of codes over {sum(map(len, g.values()))} row pairs · {sum(1 for r in rows if not r['ruling'])} without a ruling"
          f" · {sum(1 for l in md if l.startswith('## '))} on the reader's sheet")


def apply(cc):
    """Write each pair of codes' ruling on every row pair that has no ruling of its own."""
    write(cc, pairs(cc))
    with open(os.path.join(OUT, f"CODEPAIRS-CH{cc}.csv"), newline="", encoding="utf-8") as f:
        cp = {(r["code_a"], r["code_b"]): r for r in csv.DictReader(f)}
    p = os.path.join(OUT, f"PAIRS-CH{cc}.csv")
    with open(p, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    n = 0
    for r in rows:
        c = cp.get(tuple(sorted((r["code_a"], r["code_b"]))))
        if r["ruling"] != "same" and c and c["ruling"] and (not r["ruling"] or r["reason"].startswith("[codes] ")):
            r["ruling"], r["reason"] = c["ruling"], "[codes] " + c["reason"]
            n += 1
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"PAIRS-CH{cc}.csv: {len(rows)} row pairs · {n} ruled by their pair of codes · {sum(1 for r in rows if not r['ruling'])} waiting")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chapter")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--unruled", action="store_true")
    ap.add_argument("--codes", action="store_true")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--year")
    a = ap.parse_args()
    cc = a.chapter.zfill(2) if a.chapter else None
    if a.codes or a.apply:
        if not cc:
            sys.exit("--codes and --apply need --chapter")
        return apply(cc) if a.apply else codepairs(cc, a.year)
    found = pairs(cc)
    if a.unruled:
        n = 0
        for x in found:
            o = on_file(x["chapter"]).get((x["row_a"], x["row_b"]))
            if not o or o["ruling"] != "different" or not o["reason"].strip():
                n += 1
                print(f"UNRULED {x['chapter']} {x['row_a']} ({x['code_a']}) · {x['row_b']} ({x['code_b']}) · {x['overlap']}")
        print(f"pairs {len(found)} · unruled {n}")
        sys.exit(1 if n else 0)
    for x in found:
        print(f"{x['row_a']} {x['code_a']} · {x['row_b']} {x['code_b']} · {x['overlap']}\n    A: {' '.join(x['sa'].split())}\n    B: {' '.join(x['sb'].split())}")
    print(f"pairs {len(found)}")
    if a.write:
        if not cc:
            sys.exit("--write needs --chapter")
        print(f"PAIRS-CH{cc}.csv written · {write(cc, found)} waiting for a ruling")


if __name__ == "__main__":
    main()
