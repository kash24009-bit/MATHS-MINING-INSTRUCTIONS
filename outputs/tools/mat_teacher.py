#!/usr/bin/env python3
"""mat_teacher.py - the teacher edition of the Mathematics (041) 2027 map (her plan of 2026-12-12, step F).

Reads only: the vault (/home/claude/vault: l1/INSTANCES.csv, l1/CASES.csv, j/CLASSIFY.csv, j/REGISTRY.csv,
j/SYLLABUS.csv, through the kit's own readers, so ERRATA apply) and the Instructor's files
(outputs/instructor/MAT/INSTRUCTOR-TIERS.csv, INSTRUCTOR-REPORT.md, INSTRUCTOR-CALIBRATION.md, INSTRUCTOR-RUN.json).
Writes only: outputs/instructor/MAT/teacher/ (one CHnn.md per chapter, MATHS-2027-OVERVIEW.md, TEACHER-RUN.json).
Every number it writes is computed here from those files.

Edition 2026-12-28 (her MAT-2022-PROMPT, step D): Term 2 (exam T2) and Term 1 papers count as board papers; years and
papers are counted only where the chapter was covered: a year in which no board paper asked anything from the chapter
(2022 for chapters 01 to 06 and 12: the Term 2 paper did not cover them) is left out of both denominators, the same
rule as the Physics edition; patterns of a deleted topic stand apart at the end, outside the learning order.
"""
import csv, hashlib, json, os, re, sys
from collections import defaultdict, Counter

V = "/home/claude/vault"
E = "/home/user/maths-mining-instructions/outputs/instructor/MAT"
OUT = os.path.join(E, "teacher")
sys.path.insert(0, "/home/claude")
import pyqkit as K  # noqa: E402

TYPE_WORDS = {
    "MCQ": "multiple choice",
    "AR": "assertion and reason",
    "NUM": "find or evaluate, with working",
    "APP": "application or word problem",
    "PRF": "proof (prove, show that or verify)",
    "CON": "justify, or check with a reason",
    "DEF": "definition or standard result",
    "GRF": "graph or region",
    "DGM": "figure",
    "CMP": "compare",
}
DIFF = {"E": "Easy", "M": "Medium", "H": "Hard"}
BOARD = ("MAIN", "COMPT", "T1", "T2")
DELETED = "topic deleted or under deletion check"      # the Instructor's own reason for such a pattern
CAP = 25600          # bytes, a chapter file (her plan of 2026-12-12, step F)
CAP_OVERVIEW = 10240  # bytes, the overview
NOTE_CONT = "The chapter continues in {nxt}, numbering carried on."


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def fmt_marks(vals):
    def f(x):
        x = float(x)
        return str(int(x)) if x == int(x) else ("%g" % x)
    vs = sorted({float(v) for v in vals})
    if not vs:
        return None
    w = [f(v) for v in vs]
    s = w[0] if len(w) == 1 else ", ".join(w[:-1]) + " or " + w[-1]
    return s + (" mark" if len(w) == 1 and vs[0] == 1 else " marks")


def ref(r):
    """'2025 · 65/1/1 · Q23', with 'compartment' for a compartment paper and the part and choice side."""
    y = r["year"] + (" compartment" if r["exam"] == "COMPT" else "")
    q = "Q" + r["q_no"]
    part = "" if re.fullmatch(r"d\d+", r["part"] or "") else r["part"]  # -d1/-d2 split one unlabelled stem; not printed
    if part:
        q += " (" + part + ")"
    if r["side"]:
        q += "(" + r["side"].lower() + ")" if part else " (" + r["side"].lower() + ")"
    return f"{y} · {r['paper_code']} · {q}"


def row_marks(r):
    m = r["marks_part"] or r["q_marks_printed"]
    return m if m not in ("", None) else None


def main():
    os.makedirs(OUT, exist_ok=True)
    run_path = os.path.join(E, "INSTRUCTOR-RUN.json")
    run_before = sha(run_path)
    run = json.load(open(run_path))
    tiers = list(csv.DictReader(open(os.path.join(E, "INSTRUCTOR-TIERS.csv"), encoding="utf-8")))
    tiers.sort(key=lambda t: int(t["rank"]))
    inst = K.table(V, "l1/INSTANCES.csv")
    cases = K.table(V, "l1/CASES.csv")
    syl = K.table(V, "j/SYLLABUS.csv")
    canon, reg = K.canon_map(V)
    code_of = {r["instance_id"]: canon(r["code"]) for r in K.table(V, "j/CLASSIFY.csv") if r["code"]}
    chap_name = {}
    for s in syl:
        chap_name.setdefault(s["chapter"], s["chapter_name"])

    board = [r for r in inst if r["exam"] in BOARD and r.get("vi_alt", "") != "y"]
    board_years = sorted({r["year"] for r in board})
    all_papers = sorted({r["paper_id"] for r in board})
    cov = defaultdict(set)                      # chapter -> board years whose papers cover it
    for r in board:
        cov[r["chapter"]].add(r["year"])
    pap_y = defaultdict(set)
    for r in board:
        pap_y[r["year"]].add(r["paper_id"])
    by_code = defaultdict(list)
    for r in board:
        c = code_of.get(r["instance_id"])
        if c:
            by_code[c].append(r)
    by_id = {r["instance_id"]: r for r in inst}
    sqp_codes = {code_of.get(r["instance_id"]) for r in inst if r["exam"] == "SQP"}

    def newest_key(r):
        return (-int(r["year"]), 0 if r["exam"] == "COMPT" else 1, r["paper_code"], int(re.sub(r"\D", "", r["q_no"]) or 0), r["part"], r["side"])

    run_out = {"edition": "2026-12-28", "inputs": {}, "files": {}, "patterns": {}}
    for rel in ("l1/INSTANCES.csv", "l1/CASES.csv", "j/CLASSIFY.csv", "j/REGISTRY.csv", "j/SYLLABUS.csv", "l1/ERRATA.csv"):
        run_out["inputs"][rel] = sha(os.path.join(V, rel))
    for f in ("INSTRUCTOR-TIERS.csv", "INSTRUCTOR-REPORT.md", "INSTRUCTOR-CALIBRATION.md", "INSTRUCTOR-RUN.json"):
        run_out["inputs"]["instructor/" + f] = sha(os.path.join(E, f))

    per_chapter = defaultdict(list)
    for t in tiers:
        per_chapter[t["chapter"]].append(t)
    calib_line = next((l.strip() for l in open(os.path.join(E, "INSTRUCTOR-CALIBRATION.md"), encoding="utf-8")
                       if l.startswith("Weights chosen")), "")
    preview = run.get("preview", False)
    stamp = "PREVIEW (not every year is closed)" if preview else "all mined years closed"

    for fn in os.listdir(OUT):  # parts of an earlier run are rebuilt below, never left stale
        if re.fullmatch(r"CH\d\d-\d+\.md", fn):
            os.remove(os.path.join(OUT, fn))
    for ch in sorted(per_chapter):
        cy = sorted(cov[ch])
        P = len(set().union(*(pap_y[y] for y in cy)))
        gone = [y for y in board_years if y not in cov[ch]]
        out_of = [t for t in per_chapter[ch] if t["reason"] == DELETED]
        order = [t for t in per_chapter[ch] if t["reason"] != DELETED]
        run_out.setdefault("chapters", {})[ch] = {"years": cy, "papers": P}
        head = [f"# Chapter {ch} · {chap_name.get(ch, '')} · Mathematics 2027 · teacher edition · {stamp}",
                "",
                f"Patterns in this chapter: {len(order)}. Numbered in the Mining Instructor's learning order. "
                f"Board papers counted: {P} ({', '.join(cy)}, main and compartment). "
                + (f"The {' and '.join(gone)} board papers did not cover this chapter, so years count out of {len(cy)}. " if gone else "")
                + "No chance figures are shown: see MATHS-2027-OVERVIEW.md for why. "
                f"How the board has turned each pattern: CH{ch}-TWISTS.md.",
                ""]
        items = []
        for i, t in enumerate(order, 1):
            c = t["code"]
            rows = by_code.get(c, [])
            papers = {r["paper_id"] for r in rows}
            ny = int(t["n_years"] or 0)
            if ny:
                asked = f"asked in {ny} of {len(cy)} years ({t['years']}), in {len(papers)} of {P} papers"
            else:
                asked = f"not yet on a board paper (0 of {len(cy)} years, 0 of {P} papers); on the 2027 sample paper"
            mk = fmt_marks([row_marks(r) for r in rows if row_marks(r)])
            came = f"came as {mk}" if mk else "no board marks yet"
            seen, proof = set(), []
            for r in sorted(rows, key=newest_key):
                root = by_id.get(r["rel_to"], r) if r["rel"] == "shuffle" else r  # a shuffle is the same question as its origin
                k = (root["paper_id"], root["q_no"])
                if k in seen:
                    continue
                seen.add(k)
                proof.append(r)
                if len(proof) == 3:
                    break
            ptxt = "; ".join(ref(r) for r in proof) if proof else "none on a board paper yet"
            name = t["name"].rstrip(".")
            asks = t["asks_you_to"].strip()
            asks = asks[0].lower() + asks[1:] if asks else asks
            typ = TYPE_WORDS.get(t["q_type"], t["q_type"])
            extra = ""
            if t["keep_return"] == "Return":
                extra = f" · returned for now ({t['reason']}): learn it last, never skip it"
            if c in sqp_codes and ny:
                extra += " · also on the 2027 sample paper"
            items.append(f"{i}. **{name}.** It {asks} · {asked} · {came} · {t['difficulty']} · "
                         f"type: {typ}{extra} · PROOF: {ptxt} ({c})")
            run_out["patterns"][c] = {"chapter": ch, "n": i, "n_years": ny, "papers": len(papers),
                                     "proof": [r["instance_id"] for r in proof], "tier": t["keep_return"],
                                     "difficulty": t["difficulty"]}
        if out_of:
            items.append("")
            items.append("## Topic deleted, or under a deletion check, for 2026-27: outside the learning order")
            for t in out_of:
                c = t["code"]
                rows = by_code.get(c, [])
                items.append(f"- {t['name'].rstrip('.')} · asked in {int(t['n_years'] or 0)} of {len(cy)} years ({t['years'] or 'none'}), "
                             f"in {len({r['paper_id'] for r in rows})} of {P} papers ({c})")
                run_out["patterns"][c] = {"chapter": ch, "n": 0, "n_years": int(t["n_years"] or 0),
                                          "papers": len({r["paper_id"] for r in rows}), "proof": [], "tier": "deleted",
                                          "difficulty": t["difficulty"]}
        # size cap: a chapter file over CAP is cut at pattern boundaries into CHnn.md, CHnn-2.md, ...
        chunks, cur = [], []
        for it in items:
            if cur and len(("\n".join(head + cur + [it, "", "", NOTE_CONT])).encode("utf-8")) >= CAP:
                chunks.append(cur)
                cur = []
            cur.append(it)
        chunks.append(cur)
        for k, chunk in enumerate(chunks, 1):
            fn = f"CH{ch}.md" if k == 1 else f"CH{ch}-{k}.md"
            h = list(head)
            if len(chunks) > 1:
                h[0] += f" · part {k} of {len(chunks)}"
            body = h + chunk + [""]
            if k < len(chunks):
                body += [NOTE_CONT.format(nxt=f"CH{ch}-{k + 1}.md"), ""]
            open(os.path.join(OUT, fn), "w", encoding="utf-8").write("\n".join(body))

    # overview
    n_all = len(tiers)
    tiers = [t for t in tiers if t["reason"] != DELETED]
    per_chapter = defaultdict(list)
    for t in tiers:
        per_chapter[t["chapter"]].append(t)
    tc = Counter(t["keep_return"] for t in tiers)
    fc = Counter(t["frequency"] for t in tiers)
    dc = Counter(t["difficulty"] for t in tiers)
    rc = Counter(t["reason"] for t in tiers if t["keep_return"] == "Return")
    trust_line = next((l.strip()[2:] for l in open(os.path.join(E, "INSTRUCTOR-REPORT.md"), encoding="utf-8")
                       if l.startswith("- Chance figures")), "")
    ov = [f"# Mathematics 2027 · teacher edition · overview · {stamp}", "",
          "## Read this first: how far the counts can be trusted",
          f"The vault holds {len(board_years)} board years ({', '.join(board_years)}). The Mining Instructor's own words: "
          f"\"{trust_line}\" and \"{calib_line}\". So no percentage chance is shown anywhere in this edition, "
          "only counts of years and papers. The learning order inside a chapter is the Instructor's rank "
          "(expected marks per unit of difficulty); use it as a map of what the board asks, not as a forecast.",
          "A 2024 question part that asks two things was mined as one row (the 2025 and 2026 rows split such parts); "
          "it counts once, under its own pattern.",
          "The 2022 papers are Term 2 papers (chapters 07 to 11 and 13). A chapter they did not cover counts its years "
          "out of the other four, so no pattern looks rarer than it is.", "",
          "## The sort", "",
          f"- Patterns in the learning order: {len(tiers)} in {len(per_chapter)} chapters "
          f"({n_all - len(tiers)} more belong to deleted topics and stand apart in their chapter). Kept: Core {tc.get('Keep - Core', 0)}, "
          f"Likely {tc.get('Keep - Likely', 0)}, Possible {tc.get('Keep - Possible', 0)}. "
          f"Returned for now: {tc.get('Return', 0)} ("
          + "; ".join(f"{v} {k}" for k, v in sorted(rc.items())) + "), still listed in their chapter.",
          f"- Asked in every board year that covered the chapter: {fc.get('Every year', 0)}. In most years: {fc.get('Most years', 0)}. "
          f"In some years: {fc.get('Some years', 0)}. "
          f"In one year: {fc.get('Once', 0)}. Only on the 2027 sample paper: {fc.get('Sample paper only', 0)}.",
          f"- Difficulty: Easy {dc.get('Easy', 0)}, Medium {dc.get('Medium', 0)}, Hard {dc.get('Hard', 0)}.", "",
          "## Chapters", "",
          "| chapter | patterns | years counted | every year | most years | some years | one year | sample paper only | returned | files |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for ch in sorted(per_chapter):
        ts = per_chapter[ch]
        f2 = Counter(t["frequency"] for t in ts)
        files = sorted((fn for fn in os.listdir(OUT) if re.fullmatch(rf"CH{ch}(-\d+)?\.md", fn)),
                       key=lambda fn: (len(fn), fn))
        ov.append(f"| {ch} {chap_name.get(ch, '')} | {len(ts)} | {len(cov[ch])} | {f2.get('Every year', 0)} | {f2.get('Most years', 0)} | "
                  f"{f2.get('Some years', 0)} | {f2.get('Once', 0)} | {f2.get('Sample paper only', 0)} | "
                  f"{sum(1 for t in ts if t['keep_return'] == 'Return')} | {', '.join(files + [f'CH{ch}-TWISTS.md'])} |")
    ov += ["", "## Case-based questions, by chapter and year", "",
           "Each case is one board question with sub-parts (paper · question number). Compartment papers are marked C.", ""]
    pc = {}
    for r in inst:
        pc.setdefault(r["paper_id"], (r["year"], r["exam"], r["paper_code"]))
    cg = defaultdict(lambda: defaultdict(list))
    for c in cases:
        y, ex, code = pc.get(c["paper_id"], ("UNK", "", c["paper_id"]))
        label = ("sample paper" if ex == "SQP" else (code or c["paper_id"])) + (" C" if ex == "COMPT" else "") + " Q" + c["q_no"]
        yl = y + (" sample paper" if ex == "SQP" else "")
        cg[c["chapter"]][yl].append((0 if ex != "COMPT" else 1, code, int(c["q_no"]), label))
    ncase = 0
    for ch in sorted(cg):
        parts = []
        for yl in sorted(cg[ch], reverse=True):
            items = sorted(cg[ch][yl])
            ncase += len(items)
            parts.append(f"{yl} ({len(items)}): " + ", ".join(x[3] for x in items))
        ov.append(f"- **{ch} {chap_name.get(ch, '')}** · " + " · ".join(parts))
    ov += ["", f"Cases listed: {ncase}.", ""]
    open(os.path.join(OUT, "MATHS-2027-OVERVIEW.md"), "w", encoding="utf-8").write("\n".join(ov))
    run_out["cases_listed"] = ncase

    for fn in sorted(os.listdir(OUT)):
        if fn.endswith(".md"):
            run_out["files"][fn] = {"sha256": sha(os.path.join(OUT, fn)), "bytes": os.path.getsize(os.path.join(OUT, fn))}
    run_after = sha(run_path)
    run_out["instructor_run_sha256_before"] = run_before
    run_out["instructor_run_sha256_after"] = run_after
    json.dump(run_out, open(os.path.join(OUT, "TEACHER-RUN.json"), "w"), indent=1, sort_keys=True)
    big = [(fn, v["bytes"]) for fn, v in run_out["files"].items()
           if v["bytes"] >= (CAP_OVERVIEW if fn.startswith("MATHS") else CAP)]
    print(f"teacher: {len(run_out['patterns'])} patterns in {len(per_chapter)} chapter files + overview; "
          f"cases {ncase}; over cap: {big or 'none'}; INSTRUCTOR-RUN.json unchanged: {run_before == run_after}")


if __name__ == "__main__":
    main()
