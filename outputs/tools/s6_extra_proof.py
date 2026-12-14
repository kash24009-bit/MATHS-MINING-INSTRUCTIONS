#!/usr/bin/env python3
"""s6_extra_proof.py - proof files for the S6 units that decide no new rows by a sheet (her plan of 2026-12-12, step G5).

Reads only the vault (through the kit, so ERRATA apply) and outputs/logs/s6check; writes only
outputs/logs/s6check/<unit>__PROOF.md for:
  S6-FOLLOW-2025  the group-follow step (members copy their leader's code), re-checked by S6-GFIX-09 and S6-MEMBERS-01-10
  S6-REVIEW-1     review of chapters 01-05 (no change: no part files)
  S6-REVIEW-2     review of chapters 06-10 (one merge, no row decided)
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


def main():
    canon, reg = K.canon_map(V)
    cls = {r["instance_id"]: r for r in K.table(V, "j/CLASSIFY.csv")}
    errata = K.table(V, "l1/ERRATA.csv")
    out = []

    # S6-FOLLOW-2025
    rows = rd(os.path.join(DONE, "S6-FOLLOW-2025-OTHER", "S6-FOLLOW-2025__CLASSIFY.csv"))
    mem = {r["instance_id"]: r for r in rd(os.path.join(D, "S6-MEMBERS-01-10__CHECK.csv"))}
    gfix = {r["instance_id"] for r in rd(os.path.join(D, "S6-GFIX-09__DECISIONS.csv"))}
    gblind = {r["instance_id"]: r for r in rd(os.path.join(D, "S6-GFIX-09__BLIND.csv"))}
    lines, ok = [], True
    for r in rows:
        i = r["instance_id"]
        now = canon(cls[i]["code"]) if i in cls else ""
        m = mem.get(i, {})
        good = (i in gfix) and m.get("verdict") == "KEEP" and m.get("code_right") == now
        ok &= good
        lines.append(f"| {i} | {r['code']} | {now} | {'yes' if i in gfix else 'no'} | "
                     f"{gblind.get(i, {}).get('code', '-')} | {m.get('verdict', '-')} {m.get('code_right', '')} | {'PASS' if good else 'FAIL'} |")
    txt = ["# S6-FOLLOW-2025 · proof (s6_extra_proof.py)", "",
           f"The group-follow unit wrote {len(rows)} member rows with their leader's code. Every one was re-decided "
           "by S6-GFIX-09 (blind-checked there) and checked again by the member check S6-MEMBERS-01-10.", "",
           "| row | code written by FOLLOW | code in the vault now | re-decided in GFIX-09 | GFIX-09 blind code | member check | result |",
           "|---|---|---|---|---|---|---|"] + lines + ["",
           f"- {'PASS' if ok else 'FAIL'} | every FOLLOW row was re-decided, blind-checked or member-checked, and its vault code is the checked code",
           "", f"RESULT: {'PASS' if ok else 'FAIL'}", ""]
    open(os.path.join(D, "S6-FOLLOW-2025__PROOF.md"), "w", encoding="utf-8").write("\n".join(txt))
    out.append(("S6-FOLLOW-2025", ok))

    # S6-REVIEW-1 (no part files: decisions only)
    dec1 = os.path.join(D, "S6-REVIEW-1__DECISIONS.md")
    e1 = [e for e in errata if "S6-REVIEW-1" in (e.get("reason", "") + e.get("evidence", ""))]
    ok1 = os.path.exists(dec1) and not e1 and not os.path.exists(os.path.join(DONE, "S6-REVIEW-1-OTHER"))
    txt = ["# S6-REVIEW-1 · proof (s6_extra_proof.py)", "",
           "Review of chapters 01 to 05 by MAT-10 §9 step 1. It changed no row and no code, so it has no part files, no gate unit and no blind sample.", "",
           f"- {'PASS' if os.path.exists(dec1) else 'FAIL'} | the decisions log exists (S6-REVIEW-1__DECISIONS.md)",
           f"- {'PASS' if not e1 else 'FAIL'} | ERRATA rows citing S6-REVIEW-1: {len(e1)}",
           f"- {'PASS' if not os.path.exists(os.path.join(DONE, 'S6-REVIEW-1-OTHER')) else 'FAIL'} | no committed part files for S6-REVIEW-1",
           "", f"RESULT: {'PASS' if ok1 else 'FAIL'}", ""]
    open(os.path.join(D, "S6-REVIEW-1__PROOF.md"), "w", encoding="utf-8").write("\n".join(txt))
    out.append(("S6-REVIEW-1", ok1))

    # S6-REVIEW-2 (one merge)
    e2 = rd(os.path.join(DONE, "S6-REVIEW-2-OTHER", "S6-REVIEW-2__ERRATA.csv"))
    c2 = rd(os.path.join(DONE, "S6-REVIEW-2-OTHER", "S6-REVIEW-2__CLASSIFY.csv"))
    checks = []
    for e in e2:
        i, old, new = e["row_id"], e["old"], e["new"]
        now = cls.get(i, {}).get("code", "")
        checks.append((f"{e['errata_id']}: {i} {e['field']} {old} -> {new}; vault now {now}", now == new and e["errata_id"] in {x["errata_id"] for x in errata}))
    aliases = [c for c, r in reg.items() if r.get("status") == "ALIAS" and "S6-REVIEW-2" in (r.get("note", "") + r.get("alias_of", ""))]
    al = reg.get("MA-10-015", {})
    checks.append((f"MA-10-015 status {al.get('status')} alias_of {al.get('alias_of')}", al.get("status") == "ALIAS" and al.get("alias_of") == "MA-10-009"))
    left = [i for i, r in cls.items() if r["code"] == "MA-10-015"]
    checks.append((f"CLASSIFY rows still on MA-10-015: {len(left)}", not left))
    checks.append((f"rows decided by a sheet: {len(c2)} (merge only, so no blind sample)", len(c2) == 0))
    ok2 = all(c[1] for c in checks)
    txt = ["# S6-REVIEW-2 · proof (s6_extra_proof.py)", "",
           "Review of chapters 06 to 10 by MAT-10 §9 step 1: one merge, no split, no re-code (S6-REVIEW-2__DECISIONS.md).", ""] + \
          [f"- {'PASS' if c[1] else 'FAIL'} | {c[0]}" for c in checks] + ["", f"RESULT: {'PASS' if ok2 else 'FAIL'}", ""]
    open(os.path.join(D, "S6-REVIEW-2__PROOF.md"), "w", encoding="utf-8").write("\n".join(txt))
    out.append(("S6-REVIEW-2", ok2))
    for u, ok in out:
        print(f"{'PASS' if ok else 'FAIL'} | {u}__PROOF.md")


if __name__ == "__main__":
    main()
