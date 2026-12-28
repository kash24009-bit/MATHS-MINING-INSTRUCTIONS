#!/usr/bin/env python3
"""mat_twists.py - the twist map (her MAT-2022-PROMPT, step C3): what the board has done with each pattern, never what it
might do. Read only on the vault. Files in outputs/logs/s6twists/ ; result outputs/reports/MAT-TWISTS.csv and
outputs/instructor/MAT/teacher/CH<nn>-TWISTS.md.

  sheet   --chapter 07    the reader's sheet: every pattern of the chapter asked in two or more board years (2022 to 2026),
                          with every question on it, newest first -> CH07__SHEET.md
  check   --chapter 07    CH07__SHAPES.csv (code,shape,given,asked,twist,instance_ids): every question of every such pattern
                          stands in exactly one shape of its own pattern; the twist is on the list; nothing is blank
  sample  --chapter 07 [--seed N]   10 % of the questions, at least 8 -> CH07__BLINDSHEET.md (no labels) and CH07__SAMPLE.csv
  compare --chapter 07    CH07__BLIND.csv (instance_id,twist,reason) against the map -> CH07__DISAGREE.csv
  proof   --chapter 07    every disagreement has a ruling in CH07__ADJUDICATE.csv (instance_id,map_twist,blind_twist,final,reason)
                          and the map carries it -> CH07__PROOF.md, PASS or FAIL
  build                   the CSV and the pages from every CH<nn>__SHAPES.csv; years and marks are computed from the vault;
                          each page at most 25 KB (it says so when one is larger)
"""
import argparse, csv, math, os, random, re, sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mat_full as F  # noqa: E402

K, V = F.K, F.V
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "logs", "s6twists")
CSVP = os.path.join(ROOT, "reports", "MAT-TWISTS.csv")
PAGES = os.path.join(ROOT, "instructor", "MAT", "teacher")
TW = ["straight", "reversed", "data-form", "disguised", "combined", "condition-changed", "proof-asked", "find-the-error", "extra-step", "other"]
SC = ["code", "shape", "given", "asked", "twist", "instance_ids"]
SEED = 20261212
MAX = 25 * 1024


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


def o(cc, s):
    return os.path.join(OUT, f"CH{cc}__{s}")


class Vault:
    def __init__(s):
        s.I, s.steps, s.figs, s.cases = F.tables()
        s.C = {r["instance_id"]: r["code"] for r in K.table(V, "j/CLASSIFY.csv")}
        s.R = {r["code"]: r for r in K.table(V, "j/REGISTRY.csv")}
        s.S = {r["topic_id"]: r["status"] for r in K.table(V, "j/SYLLABUS.csv")}
        s.shuf, s.rows, s.years = defaultdict(list), defaultdict(list), defaultdict(set)
        for r in s.I.values():
            c = s.C.get(r["instance_id"])
            if not c or r.get("vi_alt") == "y":
                continue
            if s.board(r):
                s.years[c].add(r["year"])
            if r["rel"] == "shuffle":
                s.shuf[r["rel_to"]].append(r["instance_id"])
            else:
                s.rows[c].append(r["instance_id"])
        for c in s.rows:
            s.rows[c].sort(key=lambda i: (-(K.year_int(s.I[i]) or 0), i))

    @staticmethod
    def board(r):
        return "SQP" not in r["paper_id"] and r["year"] != "2027"

    def codes(s, cc):
        return sorted(c for c in s.rows if s.R[c]["chapter"] == cc and len(s.years[c]) >= 2)

    def marks(s, i):
        return s.I[i]["marks_part"] or s.I[i]["q_marks_printed"]


def short(t, n):
    t = " ".join((t or "").split())
    return t if len(t) <= n else t[: n - 1] + "~"


def qline(T, i, n=420, lines=True):
    r = T.I[i]
    x = f"- {i} · {T.marks(i)}m · {short(r['stem'], n)}"
    if r["q_type"] in ("MCQ", "AR"):
        x += f" · OPTIONS {short(r['options'], 150)}"
    if r["case_id"] and r["case_id"] in T.cases:
        x += f" · CASE {short(T.cases[r['case_id']]['context'], 200)}"
    for f in T.figs.get(i, [])[:1]:
        x += f" · FIGURE {short(f['description'], 120)}"
    if lines and r["q_type"] not in ("MCQ", "AR"):
        x += " · LINES " + (" / ".join(f"{short(s['step_text'], 55)} [{s['marks']}]" for s in T.steps.get(i, [])[:6]) or "none")
    return x


def head(T, c):
    g = T.R[c]
    return [f"### {c} · {g['q_type']} · {g['name']}", f"asks: {g['asks_you_to']} · skeleton: {short(g['skeleton'], 350)}"]


def cmd_sheet(a, T, cc):
    L = [f"# CH{cc} · twist sheet · patterns asked in two or more board years", ""]
    n = 0
    for c in T.codes(cc):
        L += head(T, c)
        for i in T.rows[c]:
            L.append(qline(T, i))
            n += 1
        L.append("")
    os.makedirs(OUT, exist_ok=True)
    open(o(cc, "SHEET.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"sheet CH{cc}: {len(T.codes(cc))} patterns, {n} questions, {os.path.getsize(o(cc, 'SHEET.md')) // 1024} KB")
    return 0


def problems(T, cc, S):
    p, want = [], {i: c for c in T.codes(cc) for i in T.rows[c]}
    seen = Counter(i for r in S for i in r["instance_ids"].split())
    for r in S:
        if r["twist"] not in TW:
            p.append(f"{r['code']} {r['shape']}: twist '{r['twist']}' is not on the list")
        if any(not r[k].strip() for k in SC):
            p.append(f"{r['code']} {r['shape']}: a blank cell")
        for i in r["instance_ids"].split():
            if want.get(i) != r["code"]:
                p.append(f"{i}: listed under {r['code']}, the vault says {want.get(i) or T.C.get(i) or 'no such row'}")
    p += [f"{i}: in no shape" for i in want if not seen[i]] + [f"{i}: in {n} shapes" for i, n in seen.items() if n > 1]
    k = Counter((r["code"], r["shape"]) for r in S)
    p += [f"{c}: two shapes named '{s}'" for (c, s), n in k.items() if n > 1]
    return p


def cmd_check(a, T, cc):
    S = rd(o(cc, "SHAPES.csv"))
    p = problems(T, cc, S)
    for x in p[:40]:
        print("  x " + x)
    print(f"{'TWISTS FAIL' if p or not S else 'TWISTS PASS'} CH{cc} | patterns {len(T.codes(cc))} | questions {sum(len(T.rows[c]) for c in T.codes(cc))} | shapes {len(S)} | "
          + ", ".join(f"{t} {n}" for t, n in Counter(r["twist"] for r in S).most_common()))
    return 1 if p or not S else 0


def cmd_sample(a, T, cc):
    ids = sorted(i for c in T.codes(cc) for i in T.rows[c])
    k = len(ids) if len(ids) <= 8 else max(8, math.ceil(0.10 * len(ids)))
    pick = sorted(random.Random(a.seed).sample(ids, k))
    wr(o(cc, "SAMPLE.csv"), ["seed", "questions", "instance_id"], [{"seed": a.seed, "questions": len(ids), "instance_id": i} for i in pick])
    L = [f"# CH{cc} · blind twist sheet · {k} of {len(ids)} questions · seed {a.seed}", "Give each question marked >> one twist from the list in the brief. The other questions of the pattern are there only to show its usual form.", ""]
    for c in T.codes(cc):
        mine = [i for i in pick if T.C[i] == c]
        if mine:
            L += head(T, c)
            L += [">> " + qline(T, i, 700)[2:] for i in mine]
            L += [qline(T, i, 200, False) for i in T.rows[c] if i not in mine][:8] + [""]
    open(o(cc, "BLINDSHEET.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"sample CH{cc}: {k} of {len(ids)}, seed {a.seed}")
    return 0


def twist_of(S):
    return {i: r["twist"] for r in S for i in r["instance_ids"].split()}


def cmd_compare(a, T, cc):
    m, smp = twist_of(rd(o(cc, "SHAPES.csv"))), rd(o(cc, "SAMPLE.csv"))
    b = {r["instance_id"]: r for r in rd(o(cc, "BLIND.csv"))}
    miss = [s["instance_id"] for s in smp if s["instance_id"] not in b]
    dis = [{"instance_id": s["instance_id"], "map_twist": m.get(s["instance_id"], ""), "blind_twist": b[s["instance_id"]]["twist"],
            "blind_reason": b[s["instance_id"]]["reason"]} for s in smp if s["instance_id"] in b and b[s["instance_id"]]["twist"] != m.get(s["instance_id"])]
    wr(o(cc, "DISAGREE.csv"), ["instance_id", "map_twist", "blind_twist", "blind_reason"], dis)
    print(f"compare CH{cc}: sample {len(smp)}, missing {len(miss)}, agree {len(smp) - len(dis) - len(miss)}, disagree {len(dis)}")
    return 1 if miss else 0


def cmd_proof(a, T, cc):
    S, smp, dis = rd(o(cc, "SHAPES.csv")), rd(o(cc, "SAMPLE.csv")), rd(o(cc, "DISAGREE.csv"))
    b, adj, m = {r["instance_id"]: r for r in rd(o(cc, "BLIND.csv"))}, {r["instance_id"]: r for r in rd(o(cc, "ADJUDICATE.csv"))}, twist_of(S)
    n = int(smp[0]["questions"])
    res = [(not problems(T, cc, S), "every question of every pattern asked in two or more board years stands in one shape"),
           (len(smp) == (n if n <= 8 else max(8, math.ceil(0.1 * n))), f"blind sample {len(smp)} of {n} questions (10 %, at least 8)"),
           (all(s["instance_id"] in b for s in smp), "a blind label for every sampled question"),
           (all(d["instance_id"] in adj and adj[d["instance_id"]]["reason"].strip() for d in dis), f"every disagreement ruled with a reason ({len(dis)})"),
           (all(m.get(i) == r["final"] for i, r in adj.items()), "the map carries every ruling")]
    ok = all(x for x, _ in res)
    ch = sum(1 for r in adj.values() if r["final"] != r["map_twist"])
    L = [f"# CH{cc} · twist map proof · mat_twists.py", "", f"- seed {smp[0]['seed']} · questions {n} · blind sample {len(smp)} · agreed at once {len(smp) - len(dis)} ({100 * (len(smp) - len(dis)) / len(smp):.0f} %) · disagreements {len(dis)}, map changed in {ch}", ""]
    L += [f"- {'PASS' if x else 'FAIL'} | {t}" for x, t in res] + ["", "| question | map | blind | final | why |", "|---|---|---|---|---|"]
    for d in dis:
        r = adj.get(d["instance_id"], {})
        L.append(f"| {d['instance_id']} | {d['map_twist']} | {d['blind_twist']} | {r.get('final', 'NO RULING')} | {r.get('reason', '').replace('|', '/')} |")
    open(o(cc, "PROOF.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"proof CH{cc}: {'PASS' if ok else 'FAIL'} | sample {len(smp)} | agreed {len(smp) - len(dis)} | disagreements {len(dis)} | map changed {ch}")
    return 0 if ok else 1


def ref(T, i):
    r = T.I[i]
    q = "Q" + str(int(re.sub(r"\D", "", r["q_no"]) or 0)) + (f"({r['side'].lower()})" if r["side"] else "") + (f"({r['part']})" if r["part"] and not re.fullmatch(r"d\d", r["part"]) else "")
    nm = "2026-27 sample paper" if not T.board(r) else r["year"] + (" comp" if r["exam"] == "COMPT" else "") + " " + r["paper_code"]
    return f"{nm} {q}"


def cmd_build(a, T, cc):
    rows, big = [], []
    for c2 in [f"{n:02d}" for n in range(1, 14)]:
        S = rd(o(c2, "SHAPES.csv"))
        if not S:
            print(f"  CH{c2}: no shapes yet")
            continue
        if problems(T, c2, S):
            sys.exit(f"REFUSED: CH{c2} does not pass check")
        for r in S:
            ids = sorted(r["instance_ids"].split(), key=lambda i: (-(K.year_int(T.I[i]) or 0), i))
            full = ids + sorted(x for i in ids for x in T.shuf.get(i, []))
            ys = sorted({T.I[i]["year"] for i in full if T.board(T.I[i])}, reverse=True)
            if any(not T.board(T.I[i]) for i in full):
                ys = ["sample 2026-27"] + ys
            rows.append({"code": r["code"], "shape": r["shape"], "what is given": r["given"], "what is asked": r["asked"], "twist": r["twist"],
                         "instance_ids": " ".join(full), "years": " ".join(ys) if "sample 2026-27" not in ys else "; ".join(ys), "marks": " ".join(sorted({T.marks(i) for i in full}, key=float)),
                         "_ids": ids, "_new": max(K.year_int(T.I[i]) or 0 for i in ids), "_n": len(full)})
        L = [f"# Chapter {c2} · how the board has turned each pattern · 2022 to 2026", "",
             "For every pattern asked in two or more board years: the shapes it has taken, newest first. Each shape says what was given, what was asked, the twist, the marks and where it was asked (one set named; \"+n\" more sets or questions of the same shape). Only what the board has printed.", ""]
        left = []
        for c in T.codes(c2):
            g = T.R[c]
            if T.S.get(g["topic_id"], "IN") != "IN":
                left.append(c)
                continue
            L.append(f"## {c} · {g['name']}")
            for r in sorted((x for x in rows if x["code"] == c), key=lambda x: (-x["_new"], -x["_n"])):
                refs, seen = [], set()
                for i in r["_ids"]:                        # newest question of every year
                    if T.I[i]["year"] not in seen:
                        seen.add(T.I[i]["year"])
                        refs.append(ref(T, i))
                more = len(r["_ids"]) - len(refs)
                L.append(f"- **{r['twist']}** · {r['shape']}: {r['what is given']} → {r['what is asked']} · {r['marks'].replace(' ', ', ')} marks · {'; '.join(refs)}{f' (+{more})' if more > 0 else ''}")
            L.append("")
        if left:
            L.append(f"Left out because the topic is no longer in the syllabus: {', '.join(left)} (their shapes stay in MAT-TWISTS.csv).")
        p = os.path.join(PAGES, f"CH{c2}-TWISTS.md")
        open(p, "w", encoding="utf-8").write("\n".join(L) + "\n")
        sz = os.path.getsize(p)
        if sz > MAX:
            big.append((c2, sz))
        print(f"  CH{c2}-TWISTS.md {sz / 1024:.1f} KB · {len(S)} shapes")
    wr(CSVP, ["code", "shape", "what is given", "what is asked", "twist", "instance_ids", "years", "marks"], rows)
    t = Counter(r["twist"] for r in rows)
    print(f"MAT-TWISTS.csv: {len(rows)} shapes of {len({r['code'] for r in rows})} patterns over {sum(r['_n'] for r in rows)} rows · " + ", ".join(f"{k} {n}" for k, n in t.most_common()))
    for c2, sz in big:
        print(f"  TOO LARGE CH{c2}-TWISTS.md {sz} bytes (limit {MAX})")
    return 1 if big else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["sheet", "check", "sample", "compare", "proof", "build"])
    ap.add_argument("--chapter")
    ap.add_argument("--seed", type=int, default=SEED)
    a = ap.parse_args()
    if a.cmd != "build" and not a.chapter:
        sys.exit("--chapter needed")
    T = Vault()
    sys.exit(globals()["cmd_" + a.cmd](a, T, (a.chapter or "00").zfill(2)))


if __name__ == "__main__":
    main()
