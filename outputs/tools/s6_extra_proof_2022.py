#!/usr/bin/env python3
"""s6_extra_proof_2022.py - proof files for the 2022 S6 units that decide no rows by a blind-sampled sheet
(her plan of 2026-12-28, MAT-2022-PROMPT.md steps C1 and C2; the 2022 twin of s6_extra_proof_2023.py).

Reads only the vault (through the kit, so ERRATA apply), its work/done part files, outputs/logs/s6check and
outputs/logs/s6audit; writes only outputs/logs/s6check/<unit>__PROOF.md for:
  S6-FOLLOW-2022         the word-for-word repeat that copied its earlier leader's code by script
  S6-AUDIT-2022          the pattern changes the second reader accepted in the five-year audit (moves, new codes, merges)
  S6-WORDING-2022-1/2/3  the names, asks and skeletons reworded after the audit (no row changes its code)
Every number is computed here.
"""
import csv, os, re, sys
sys.path.insert(0, "/home/claude")
import pyqkit as K  # noqa: E402

V = "/home/claude/vault"
R = "/home/user/maths-mining-instructions/outputs/logs"
D = os.path.join(R, "s6check")
A = os.path.join(R, "s6audit")
DONE = os.path.join(V, "work", "done")


def rd(p):
    if not os.path.exists(p):
        return []
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def part(unit, kind):
    return rd(os.path.join(DONE, f"{unit}-OTHER", f"{unit}__{kind}.csv"))


def write(unit, head, checks, extra=None):
    ok = all(c[1] for c in checks)
    txt = [f"# {unit} · proof (s6_extra_proof_2022.py)", "", head, ""] + (extra or []) + \
          [f"- {'PASS' if c[1] else 'FAIL'} | {c[0]}" for c in checks] + ["", f"RESULT: {'PASS' if ok else 'FAIL'}", ""]
    open(os.path.join(D, f"{unit}__PROOF.md"), "w", encoding="utf-8").write("\n".join(txt))
    print(f"{'PASS' if ok else 'FAIL'} | {unit}__PROOF.md")
    return ok


def main():
    canon, _ = K.canon_map(V)
    reg = {g["code"]: g for g in K.table(V, "j/REGISTRY.csv")}
    ins = {r["instance_id"]: r for r in K.table(V, "l1/INSTANCES.csv")}
    cls = {r["instance_id"]: r for r in K.table(V, "j/CLASSIFY.csv")}
    eids = {e["errata_id"] for e in K.table(V, "l1/ERRATA.csv")}
    now = lambda i: canon(cls[i]["code"]) if i in cls else ""
    allok = True

    rows = part("S6-FOLLOW-2022", "CLASSIFY")
    rep = rd(os.path.join(A, "REPEATS.csv"))
    ch = []
    for r in rows:
        i = r["instance_id"]
        g = [x for x in rep if i in " ".join(str(v) for v in x.values())]
        ch.append((f"{i}: code written {r['code']}, vault now {now(i)}; on the audit's word-for-word repeat list: {len(g)} group(s)",
                   canon(r["code"]) == now(i) and len(g) >= 1))
    allok &= write("S6-FOLLOW-2022", "The group-follow unit: a 2022 question printed word for word in an earlier-sorted year takes that question's code by script.",
                   [(f"FOLLOW rows: {len(rows)}", len(rows) > 0)] + ch)

    u = "S6-AUDIT-2022"
    second = rd(os.path.join(A, "SECOND-RULINGS.csv"))
    acc = [r for r in second if r["verdict"] == "accept"]
    er = part(u, "ERRATA")
    bad = [x["errata_id"] for x in er if x["errata_id"] not in eids or cls.get(x["row_id"], {}).get(x["field"]) != x["new"]]
    codes = {x["row_id"] for x in er if x["field"] == "code"}
    changed = {(r.get("instance_id") or list(r.values())[0]) for r in rd(os.path.join(A, "CHANGED-ROWS.csv"))}
    dec = {d["instance_id"]: d["code"] for d in part(u, "DECISIONS")}
    new = [g for g in part(u, "REGISTRY") if g["code"] not in {b["code"] for b in part(u, "REGISTRY-BEFORE")}]
    al = [g for g in part(u, "REGISTRY-BEFORE") if g["status"] == "VERIFIED" and reg[g["code"]]["status"] == "ALIAS"]
    left = [i for i, c in cls.items() if c["code"] in {g["code"] for g in al}]
    checks = [(f"pattern proposals: {len(second)}, each ruled by a second reader ({len(acc)} accepted, {len(second) - len(acc)} refused), every ruling with its reason",
               len(second) > 0 and all(r["verdict"] in ("accept", "refuse") and r["reason"].strip() for r in second)),
              (f"ERRATA rows written: {len(er)}; not in the vault as written: {len(bad)}", len(er) > 0 and not bad),
              (f"rows whose code changed: {len(changed)} on the audit's list (CHANGED-ROWS.csv), {len(codes)} in the unit's ERRATA, the rest through the merges", codes <= changed),
              (f"leader decisions: {len(dec)}; every one is the row's code now", all(now(i) == canon(c) for i, c in dec.items())),
              (f"new codes: {', '.join(g['code'] for g in new)}; each VERIFIED now", bool(new) and all(reg[g["code"]]["status"] == "VERIFIED" for g in new)),
              (f"merged codes: {', '.join(g['code'] + ' -> ' + reg[g['code']]['alias_of'] for g in al)}; rows still on them: {len(left)}", bool(al) and not left),
              (f"shuffles among the changed rows: {sum(ins[i]['rel'] == 'shuffle' for i in changed)}; every one carries its origin's code now",
               all(now(i) == now(ins[i]["rel_to"]) for i in changed if ins[i]["rel"] == "shuffle"))]
    allok &= write(u, "The five-year audit's change unit: only what the second reader accepted under MAT-10 §3 (rulings in outputs/logs/s6audit/SECOND-RULINGS.csv and CH<nn>__RULINGS.csv).", checks)

    for n in ("1", "2", "3"):
        u = f"S6-WORDING-2022-{n}"
        rg = part(u, "REGISTRY")
        before = {b["code"]: b for b in part(u, "REGISTRY-BEFORE")}
        rul = rd(os.path.join(A, f"WORDING-RULINGS-{u}.csv"))
        vk = next((k for k in (rul[0] if rul else {}) if k in ("verdict", "ruling")), "verdict")
        miss = [g["code"] for g in rg if any(reg[g["code"]][k] != g[k] for k in ("name", "asks_you_to", "skeleton", "topic_id", "status"))]
        long_ = [g["code"] for g in rg if len(re.sub(r"\((?:MCQ|A-R)\)", "", reg[g["code"]]["name"]).split()) > 12 or len(reg[g["code"]]["asks_you_to"].split()) > 30]
        moved = [g["code"] for g in rg if g["code"] in before and (before[g["code"]]["topic_id"] != g["topic_id"] or before[g["code"]]["status"] != g["status"])]
        num = [r for r in rul if r["n"].isdigit()]
        cnt = {k: sum(r[vk].startswith(k) for r in num) for k in ("accept", "amend", "refuse")}
        checks = [(f"wording proposals ruled by a second reader: {len(num)} ({', '.join(f'{k} {v}' for k, v in cnt.items())}); changes the second reader added: {len(rul) - len(num)}", len(num) > 0 and sum(cnt.values()) == len(num)),
                  (f"codes reworded: {len(rg)}; not in the vault as written: {len(miss)}{' ' + ' '.join(miss[:5]) if miss else ''}", bool(rg) and not miss),
                  (f"names within 12 words and asks within 30 words: {len(rg) - len(long_)} of {len(rg)}", not long_),
                  (f"topic or status changed by the unit: {len(moved)}", not moved),
                  (f"CLASSIFY rows written: {len(part(u, 'CLASSIFY'))} (no row changes its code, so no blind sample)", not part(u, "CLASSIFY"))]
        allok &= write(u, "Wording unit after the audit: names, asks and skeletons made true for every row of the code; a second reader ruled each proposal.", checks)
    sys.exit(0 if allok else 1)


if __name__ == "__main__":
    main()
