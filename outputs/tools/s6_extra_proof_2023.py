#!/usr/bin/env python3
"""s6_extra_proof_2023.py - proof files for the 2023 S6 units that decide no rows by a blind-sampled sheet
(her plan of 2026-12-21, MAT-2023-PROMPT.md step C; the 2023 twin of s6_extra_proof_2024.py).

Reads only the vault (through the kit, so ERRATA apply), its work/done part files and outputs/logs/s6check;
writes only outputs/logs/s6check/<unit>__PROOF.md for:
  S6-FOLLOW-2023        repeats and shuffles that copied a code by script; every repeat checked by S6-MEMBERS-2023,
                        every shuffle checked to carry its origin's code now
  S6-GFIX-2023-05/-08/-11  the blind-check disagreements of S6-CH05-r1201, S6-CH08-r1216, S6-CH11-r1229 ruled FIX
                        on the page image (ADJUDICATE), written to the row and its shuffles (05 and 11 issue a new code)
  S6-GFIX-2023-09       repeat-group member 2023-6511-Q28A re-decided (found by the S6-CH09-r1221 reader)
  S6-GFIX-2023-M        the three members S6-MEMBERS-2023 found WRONG (G0010 with its 2024 leader, so one code)
  S6-REVIEW-2023-1/-1C  review of chapters 01-05: one merge done as a re-code (q_types differ), 050 -> ALIAS of 011
  S6-REVIEW-2023-2/-2B/-2C  review of chapters 06-10: one merge (076 into 060), name widened, two re-codes (Q-183)
  S6-REVIEW-2023-3/-3B  review of chapters 11-13: one merge (041 into 006), asks widened
Every number is computed here.
"""
import csv, os, sys
sys.path.insert(0, "/home/claude")
import pyqkit as K  # noqa: E402

V = "/home/claude/vault"
D = "/home/user/maths-mining-instructions/outputs/logs/s6check"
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
    txt = [f"# {unit} · proof (s6_extra_proof_2023.py)", "", head, ""] + (extra or []) + \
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
    mem = {r["instance_id"]: r for r in rd(os.path.join(D, "S6-MEMBERS-2023__CHECK.csv"))}
    allok = True

    def now(i):
        return canon(cls[i]["code"]) if i in cls else ""

    def errata_checks(unit):
        out = []
        for x in part(unit, "ERRATA"):
            i, f = x["row_id"], x["field"]
            out.append((f"{x['errata_id']}: {i} {f} {x['old']} -> {x['new']}; vault now {cls.get(i, {}).get(f, '')}",
                        x["errata_id"] in eids and cls.get(i, {}).get(f) == x["new"]))
        return out

    def shuffles_follow(unit):
        rows = {x["row_id"] for x in part(unit, "ERRATA") if x["field"] == "code"}
        sh = [i for i in rows if ins[i]["rel"] == "shuffle"]
        return (f"shuffles re-pointed with their origin: {len(sh)}; every one carries its origin's code now",
                all(now(i) == now(ins[i]["rel_to"]) for i in sh))

    # S6-FOLLOW-2023
    rows = part("S6-FOLLOW-2023", "CLASSIFY")
    lines, reps, shufs, good_all = [], 0, 0, True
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
        good_all &= good
        lines.append(f"| {i} | {r['code']} | {now(i)} | {how} | {'PASS' if good else 'FAIL'} |")
    allok &= write("S6-FOLLOW-2023", "The group-follow unit wrote repeat rows with their earlier leader's code and their shuffles with their origin's code by script.",
                   [(f"FOLLOW rows: {len(rows)} ({reps} repeats checked by S6-MEMBERS-2023, {shufs} shuffles checked against their origin)", len(rows) == reps + shufs and len(rows) > 0),
                    ("every FOLLOW row's vault code is the checked code (member check) or its origin's code (shuffle)", good_all)],
                   ["| row | code written by FOLLOW | code in the vault now | checked by | result |", "|---|---|---|---|---|"] + lines + [""])

    # S6-GFIX-2023-05, -08, -11: blind rulings FIX on the page image
    for u, ch, newcode in (("S6-GFIX-2023-05", "S6-CH05-r1201", "MA-05-051"), ("S6-GFIX-2023-08", "S6-CH08-r1216", ""),
                           ("S6-GFIX-2023-11", "S6-CH11-r1229", "MA-11-042")):
        adj = [a for a in rd(os.path.join(D, f"{ch}__ADJUDICATE.csv")) if a.get("ruling") == "FIX"]
        dec = part(u, "DECISIONS")
        checks = [(f"{ch} rulings FIX: {len(adj)}, each with an existing crop", len(adj) > 0 and all(os.path.exists(a["crop"]) for a in adj))]
        for a in adj:
            i, final = a["instance_id"], a["final_code"]
            checks.append((f"{ch} ruling FIX on {i}: final {final}; {u} decided "
                           f"{next((d['code'] for d in dec if d['instance_id'] == i), '-')}; vault now {now(i)}",
                           now(i) == canon(final) and any(d["instance_id"] == i and canon(d["code"]) == canon(final) for d in dec)))
        if newcode:
            r = reg.get(newcode, {})
            checks.append((f"{newcode} in REGISTRY: status {r.get('status')}, issued {r.get('issued_batch')}, first instance {r.get('first_instance')}",
                           r.get("status") == "VERIFIED" and r.get("issued_batch") == "B06"))
        checks += errata_checks(u) + [shuffles_follow(u)]
        allok &= write(u, f"Correction unit for the blind-check disagreement of {ch} ruled FIX on the page image (ruling, crop and blind reading in that unit's ADJUDICATE and PROOF files).", checks)

    # S6-GFIX-2023-09: group member re-decided
    dec = part("S6-GFIX-2023-09", "DECISIONS")
    checks = [(f"{d['instance_id']}: decided {d['code']}; vault now {now(d['instance_id'])}; member check {mem.get(d['instance_id'], {}).get('verdict')} {mem.get(d['instance_id'], {}).get('code_right')}",
               now(d["instance_id"]) == canon(d["code"]) and canon(mem.get(d["instance_id"], {}).get("code_right", "")) == canon(d["code"])) for d in dec]
    checks += errata_checks("S6-GFIX-2023-09")
    allok &= write("S6-GFIX-2023-09", "Correction unit for repeat-group member 2023-6511-Q28A (G0024): the S6-CH09-r1221 reader found its printed lines are a linear equation, not its leader's separable one; S6-MEMBERS-2023 then read it independently.",
                   [(f"decisions: {len(dec)}", len(dec) == 1)] + checks)

    # S6-GFIX-2023-M: members found WRONG
    dec = {d["instance_id"]: d for d in part("S6-GFIX-2023-M", "DECISIONS")}
    wrong = [m for m in mem.values() if m["verdict"] == "WRONG"]
    lead = {r["instance_id"]: r["group_id"] for r in rd(os.path.join(V, "work", "S6-GROUPS.csv"))}
    leader_of = {r["group_id"]: r["instance_id"] for r in rd(os.path.join(V, "work", "S6-GROUPS.csv")) if r["leader"] == "y"}

    def decided(i):  # decided directly, or through its group leader (expand --any carries a leader's repeats)
        d = dec.get(i) or dec.get(leader_of.get(lead.get(i, ""), ""))
        return canon(d["code"]) if d else ""
    checks = [(f"members WRONG: {len(wrong)}; each decided in S6-GFIX-2023-M (itself or through its group leader) to the checker's code and carried in the vault",
               all(decided(m["instance_id"]) == canon(m["code_right"]) == now(m["instance_id"]) for m in wrong))]
    for i, d in dec.items():
        checks.append((f"{i}: decided {d['code']}; vault now {now(i)}", now(i) == canon(d["code"])))
    g10 = [r["instance_id"] for r in rd(os.path.join(V, "work", "S6-GROUPS.csv")) if r["group_id"] == "G0010"]
    checks.append((f"G0010 rows {', '.join(g10)} share one code now ({', '.join(now(i) for i in g10)})", len({now(i) for i in g10}) == 1))
    checks += errata_checks("S6-GFIX-2023-M") + [shuffles_follow("S6-GFIX-2023-M")]
    allok &= write("S6-GFIX-2023-M", "Correction unit for the repeat-group members S6-MEMBERS-2023 found on a wrong code (MAT-10 §6, expand --any); G0010's 2024 leader is the identical question, so it takes the same code.", checks)

    # reviews
    for u, frm, to, recode_unit, reg_unit in (("S6-REVIEW-2023-1", "MA-05-050", "MA-05-011", "S6-REVIEW-2023-1C", "S6-REVIEW-2023-1C"),
                                              ("S6-REVIEW-2023-2", "MA-10-076", "MA-10-060", "S6-REVIEW-2023-2C", "S6-REVIEW-2023-2B"),
                                              ("S6-REVIEW-2023-3", "MA-11-041", "MA-11-006", "", "S6-REVIEW-2023-3B")):
        checks = [(f"the decisions log exists ({u}__DECISIONS.md)", os.path.exists(os.path.join(D, f"{u}__DECISIONS.md")))]
        al = reg.get(frm, {})
        checks.append((f"{frm} status {al.get('status')} alias_of {al.get('alias_of')}", al.get("status") == "ALIAS" and al.get("alias_of") == to))
        left = [i for i, r in cls.items() if r["code"] == frm]
        checks.append((f"CLASSIFY rows still on {frm}: {len(left)}", not left))
        for uu in (u, recode_unit):
            if uu and os.path.isdir(os.path.join(DONE, f"{uu}-OTHER")):
                checks += errata_checks(uu)
                c = part(uu, "CLASSIFY")
                checks.append((f"{uu}: CLASSIFY rows written {len(c)} (re-pointing only, so no blind sample)", len(c) == 0))
        if recode_unit:
            checks.append(shuffles_follow(recode_unit))
        new = part(reg_unit, "REGISTRY")
        before = part(reg_unit, "REGISTRY-BEFORE")
        nn = next((b for b in new if b["code"] == to), {})
        nb = next((b for b in before if b["code"] == to), {})
        r = reg.get(to, {})
        checks.append((f"{to} widened in {reg_unit}: name '{r.get('name')}'; asks {len(r.get('asks_you_to', '').split())} words",
                       nn and r.get("name") == nn.get("name") and r.get("asks_you_to") == nn.get("asks_you_to")
                       and (nb.get("name") != nn.get("name") or nb.get("asks_you_to") != nn.get("asks_you_to"))
                       and r.get("asks_you_to", "").startswith("Asks you to") and r.get("status") == "VERIFIED"))
        allok &= write(u, f"Review by MAT-10 §9 step 1: one merge ({frm} into {to}); see {u}__DECISIONS.md for every code and pair tested.", checks)

    # the B and C units of the reviews, each with its own proof (the review proof above covers them together)
    for uu, kind, codes in (("S6-REVIEW-2023-1C", "re-code + registry", ("MA-05-011", "MA-05-050")),
                            ("S6-REVIEW-2023-2B", "registry", ("MA-10-060",)),
                            ("S6-REVIEW-2023-2C", "re-code", ()),
                            ("S6-REVIEW-2023-3B", "registry", ("MA-11-006",))):
        checks = [(f"{uu}: committed part files present", os.path.isdir(os.path.join(DONE, f"{uu}-OTHER")))]
        checks += errata_checks(uu)
        if part(uu, "ERRATA"):
            checks.append(shuffles_follow(uu))
        new = part(uu, "REGISTRY")
        for c in codes:
            nn = next((b for b in new if b["code"] == c), {})
            r = reg.get(c, {})
            checks.append((f"{c} in REGISTRY as {uu} wrote it: status {r.get('status')}, name '{r.get('name')}'",
                           bool(nn) and all(r.get(k) == nn.get(k) for k in ("name", "asks_you_to", "status", "alias_of"))))
        c = part(uu, "CLASSIFY")
        checks.append((f"CLASSIFY rows written: {len(c)} (no new rows, so no blind sample)", len(c) == 0))
        allok &= write(uu, f"Sub-unit of {uu[:-1]} ({kind}); its decisions are in {uu[:-1]}__DECISIONS.md.", checks)
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
