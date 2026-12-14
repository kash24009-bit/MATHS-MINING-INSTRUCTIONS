#!/usr/bin/env python3
"""s6_extra_proof_2024.py - proof files for the 2024 S6 units that decide no rows by a blind-sampled sheet
(her plan of 2026-12-14, step C; the 2024 twin of s6_extra_proof.py, which is fixed to the 2025 units).

Reads only the vault (through the kit, so ERRATA apply), its work/done part files and outputs/logs/s6check;
writes only outputs/logs/s6check/<unit>__PROOF.md for:
  S6-FOLLOW-2024      repeats and shuffles that copied a code by script; every repeat checked by S6-MEMBERS-2024,
                      every shuffle checked to carry its origin's code now
  S6-GFIX-09B         the three members the member check found wrong, re-decided by expand --any
  S6-REVIEW-2024-1    review of chapters 01-05 (no change)
  S6-REVIEW-2024-2    review of chapters 06-10 (one merge) with S6-REVIEW-2024-2B (the merged code's name widened)
  S6-REVIEW-2024-3    review of chapters 11-13 (one merge) with S6-REVIEW-2024-3B (the merged code's name widened)
Every number is computed here.
"""
import csv, os, sys
sys.path.insert(0, "/home/claude")
import pyqkit as K  # noqa: E402

V = "/home/claude/vault"
D = "/home/user/maths-mining-instructions/outputs/logs/s6check"
DONE = os.path.join(V, "work", "done")


def rd(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write(unit, head, checks, extra=None):
    ok = all(c[1] for c in checks)
    txt = [f"# {unit} · proof (s6_extra_proof_2024.py)", "", head, ""] + (extra or []) + \
          [f"- {'PASS' if c[1] else 'FAIL'} | {c[0]}" for c in checks] + ["", f"RESULT: {'PASS' if ok else 'FAIL'}", ""]
    open(os.path.join(D, f"{unit}__PROOF.md"), "w", encoding="utf-8").write("\n".join(txt))
    print(f"{'PASS' if ok else 'FAIL'} | {unit}__PROOF.md")
    return ok


def main():
    canon, reg = K.canon_map(V)
    ins = {r["instance_id"]: r for r in K.table(V, "l1/INSTANCES.csv")}
    cls = {r["instance_id"]: r for r in K.table(V, "j/CLASSIFY.csv")}
    errata = K.table(V, "l1/ERRATA.csv")
    eids = {e["errata_id"] for e in errata}
    mem = {r["instance_id"]: r for r in rd(os.path.join(D, "S6-MEMBERS-2024__CHECK.csv"))}

    def now(i):
        return canon(cls[i]["code"]) if i in cls else ""

    # S6-FOLLOW-2024
    rows = rd(os.path.join(DONE, "S6-FOLLOW-2024-OTHER", "S6-FOLLOW-2024__CLASSIFY.csv"))
    lines, checks, reps, shufs = [], [], 0, 0
    allgood = True
    for r in rows:
        i = r["instance_id"]
        rel, to = ins[i]["rel"], ins[i]["rel_to"]
        if rel == "shuffle":
            shufs += 1
            good = now(i) == now(to) and now(i) != ""
            how = f"shuffle of {to} (now {now(to)})"
        else:
            reps += 1
            m = mem.get(i, {})
            right = m.get("code_right") or m.get("code_now", "")
            good = m.get("verdict") in ("KEEP", "WRONG") and canon(right) == now(i)
            how = f"member check {m.get('verdict', '-')} {m.get('code_right', '')}".strip()
        allgood &= good
        lines.append(f"| {i} | {r['code']} | {now(i)} | {how} | {'PASS' if good else 'FAIL'} |")
    checks.append((f"FOLLOW rows: {len(rows)} ({reps} repeats checked by S6-MEMBERS-2024, {shufs} shuffles checked against their origin)", len(rows) == reps + shufs))
    checks.append(("every FOLLOW row's vault code is the checked code (member check) or its origin's code (shuffle)", allgood))
    write("S6-FOLLOW-2024", "The group-follow unit wrote member rows with their leader's code and shuffle rows with their origin's code by script.",
          checks, ["| row | code written by FOLLOW | code in the vault now | checked by | result |", "|---|---|---|---|---|"] + lines + [""])

    # S6-GFIX-09B
    dec = rd(os.path.join(DONE, "S6-GFIX-09B-OTHER", "S6-GFIX-09B__DECISIONS.csv")) if os.path.exists(os.path.join(DONE, "S6-GFIX-09B-OTHER", "S6-GFIX-09B__DECISIONS.csv")) else rd(os.path.join(D, "S6-GFIX-09B__DECISIONS.csv"))
    checks = []
    for d in dec:
        i = d["instance_id"]
        m = mem.get(i, {})
        checks.append((f"{i}: decided {d['code']}, member check {m.get('verdict')} {m.get('code_right')}, vault now {now(i)}",
                       m.get("verdict") == "WRONG" and canon(m.get("code_right", "")) == canon(d["code"]) == now(i)))
    e9 = [e for e in errata if "S6-GFIX-09B" in (e.get("reason", "") + e.get("evidence", "") + e.get("errata_id", ""))]
    checks.append((f"ERRATA rows citing S6-GFIX-09B: {len(e9)}", len(e9) > 0))
    write("S6-GFIX-09B", "Correction unit for the three repeat-group members S6-MEMBERS-2024 found on a wrong code (MAT-10 §6, expand --any; the member check is the independent reading).", checks)

    # S6-REVIEW-2024-1
    dec1 = os.path.join(D, "S6-REVIEW-2024-1__DECISIONS.md")
    e1 = [e for e in errata if "S6-REVIEW-2024-1" in (e.get("reason", "") + e.get("evidence", ""))]
    write("S6-REVIEW-2024-1", "Review of chapters 01 to 05 by MAT-10 §9 step 1. It changed no row and no code (one cross-chapter pair queued as Q-139), so it has no part files and no blind sample.",
          [("the decisions log exists (S6-REVIEW-2024-1__DECISIONS.md)", os.path.exists(dec1)),
           (f"ERRATA rows citing S6-REVIEW-2024-1: {len(e1)}", not e1),
           ("no committed part files for S6-REVIEW-2024-1", not os.path.exists(os.path.join(DONE, "S6-REVIEW-2024-1-OTHER")))])

    # S6-REVIEW-2024-2 and -3 (one merge each, then the merged code's name widened in the B unit)
    for u, frm, to, newname in (("S6-REVIEW-2024-2", "MA-09-019", "MA-09-018", "Recognise a linear differential equation (MCQ)"),
                                ("S6-REVIEW-2024-3", "MA-13-040", "MA-13-013", "Read a conditional probability, or its complement, from case data")):
        e = rd(os.path.join(DONE, f"{u}-OTHER", f"{u}__ERRATA.csv"))
        c = rd(os.path.join(DONE, f"{u}-OTHER", f"{u}__CLASSIFY.csv"))
        checks = [(f"the decisions log exists ({u}__DECISIONS.md)", os.path.exists(os.path.join(D, f"{u}__DECISIONS.md")))]
        for x in e:
            i = x["row_id"]
            checks.append((f"{x['errata_id']}: {i} {x['field']} {x['old']} -> {x['new']}; vault now {cls.get(i, {}).get('code', '')}",
                           x["errata_id"] in eids and cls.get(i, {}).get("code") == x["new"]))
        al = reg.get(frm, {})
        checks.append((f"{frm} status {al.get('status')} alias_of {al.get('alias_of')}", al.get("status") == "ALIAS" and al.get("alias_of") == to))
        left = [i for i, r in cls.items() if r["code"] == frm]
        checks.append((f"CLASSIFY rows still on {frm}: {len(left)}", not left))
        checks.append((f"rows decided by a sheet: {len(c)} (merge only, so no blind sample)", len(c) == 0))
        checks.append((f"{to} name now '{reg.get(to, {}).get('name')}' ({u}B)", reg.get(to, {}).get("name") == newname))
        write(u, f"Review by MAT-10 §9 step 1: one merge ({frm} into {to}), no split, no re-code; {u}B widened {to}'s name and asks to hold the merged rows ({u}__DECISIONS.md).", checks)

    # S6-GFIX-13: applies the CH13 blind ruling (FIX) to 2024-6511-Q11 and its shuffles
    adj = [a for a in rd(os.path.join(D, "S6-CH13-r1116__ADJUDICATE.csv")) if a.get("ruling", list(a.values())[3]) == "FIX"]
    e13 = rd(os.path.join(DONE, "S6-GFIX-13-OTHER", "S6-GFIX-13__ERRATA.csv"))
    dec13 = rd(os.path.join(DONE, "S6-GFIX-13-OTHER", "S6-GFIX-13__DECISIONS.csv"))
    checks = []
    for a in adj:
        vals = list(a.values())
        i, final = vals[0], vals[4]
        checks.append((f"S6-CH13-r1116 ruling FIX on {i}: final {final}; S6-GFIX-13 decided "
                       f"{next((d['code'] for d in dec13 if d['instance_id'] == i), '-')}; vault now {now(i)}",
                       now(i) == canon(final) and any(d["instance_id"] == i and canon(d["code"]) == canon(final) for d in dec13)))
    for x in e13:
        i = x["row_id"]
        checks.append((f"{x['errata_id']}: {i} {x['field']} {x['old']} -> {x['new']}; vault now {cls.get(i, {}).get(x['field'], '')}",
                       x["errata_id"] in eids and cls.get(i, {}).get(x["field"]) == x["new"]))
    sh = [x["row_id"] for x in e13 if x["field"] == "code" and ins[x["row_id"]]["rel"] == "shuffle"]
    checks.append((f"shuffles carried with their origin: {len(sh)}", all(now(i) == now(ins[i]["rel_to"]) for i in sh)))
    write("S6-GFIX-13", "Correction unit for the one blind-check disagreement of S6-CH13-r1116 ruled FIX (its ruling and blind reading are in that unit's proof); it writes the ruled code to the row and its shuffles.", checks)

    # S6-REVIEW-2024-2B and -3B: registry name and asks widened, no row changed
    for u, code in (("S6-REVIEW-2024-2B", "MA-09-018"), ("S6-REVIEW-2024-3B", "MA-13-013")):
        new = rd(os.path.join(DONE, f"{u}-OTHER", f"{u}__REGISTRY.csv"))
        before = rd(os.path.join(DONE, f"{u}-OTHER", f"{u}__REGISTRY-BEFORE.csv"))
        c = rd(os.path.join(DONE, f"{u}-OTHER", f"{u}__CLASSIFY.csv"))
        r = reg.get(code, {})
        nb = next((b for b in before if b["code"] == code), {})
        nn = next((b for b in new if b["code"] == code), {})
        eu = [e for e in errata if u in (e.get("reason", "") + e.get("evidence", ""))]
        checks = [(f"{code} name was '{nb.get('name')}', now '{r.get('name')}'", r.get("name") == nn.get("name") and nb.get("name") != nn.get("name")),
                  (f"{code} asks now as the unit wrote it ({len(nn.get('asks_you_to', '').split())} words, starts 'Asks you to')",
                   r.get("asks_you_to") == nn.get("asks_you_to") and nn.get("asks_you_to", "").startswith("Asks you to")),
                  (f"{code} status {r.get('status')}", r.get("status") == "VERIFIED"),
                  (f"CLASSIFY rows written: {len(c)}; ERRATA rows citing {u}: {len(eu)}", len(c) == 0 and not eu)]
        write(u, f"Registry-only unit after {u[:-1]}'s merge: widens {code}'s name and asks to hold the merged rows; no row changes, so no blind sample.", checks)


if __name__ == "__main__":
    main()
