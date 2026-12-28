#!/usr/bin/env python3
"""mat_s6_verification.py - writes outputs/reports/MAT-S6-VERIFICATION.md (her plan of 2026-12-12, step G2).

Reads only outputs/logs/s6check/*__PROOF.md and *__PRECHECK.txt, the committed part files in the vault's work/done/,
and the output of mat_final_check.py. Every number is parsed or counted here, never typed.
"""
import csv, glob, os, re, subprocess, sys
sys.path.insert(0, "/home/claude")
import pyqkit as K  # noqa: E402

R = "/home/user/maths-mining-instructions/outputs"
S6 = os.path.join(R, "logs", "s6check")
DONE = "/home/claude/vault/work/done"
ORDER = ["S6-B0-PILOT", "S6-FOLLOW-2025", "S6-CH01-r0951", "S6-CH02-r0958", "S6-CH03-r1002", "S6-CH04-r1008", "S6-CH05-r1013",
         "S6-CH06-r1020", "S6-CH07-r1026", "S6-CH08-r1035", "S6-CH09-r1040", "S6-GFIX-09", "S6-CH10-r1047", "S6-CH11-r1057",
         "S6-CH12-r1103", "S6-CH13-r0420", "S6-MEMBERS-01-10", "S6-MEMBERS-11-13", "S6-REVIEW-1", "S6-REVIEW-2", "S6-REVIEW-3"]
ORDER_2024 = ["S6-FOLLOW-2024", "S6-CH01-r1031", "S6-CH02-r1037", "S6-CH03-r1040", "S6-CH04-r1043", "S6-GFIX-04", "S6-CH05-r1047",
              "S6-CH06-r1052", "S6-CH07-r1056", "S6-CH08-r1059", "S6-CH09-r1102", "S6-CH10-r1105", "S6-CH11-r1110", "S6-CH12-r1114",
              "S6-CH13-r1116", "S6-GFIX-13", "S6-MEMBERS-2024", "S6-GFIX-09B", "S6-REVIEW-2024-1", "S6-REVIEW-2024-2",
              "S6-REVIEW-2024-2B", "S6-REVIEW-2024-3", "S6-REVIEW-2024-3B"]
WHAT_2024 = {"S6-FOLLOW-2024": "group follow (members copy the leader)", "S6-GFIX-04": "applies chapter 04's fix to 2024-6511-Q32A",
             "S6-GFIX-13": "applies chapter 13's blind-check fix", "S6-MEMBERS-2024": "member check, every repeat group with a 2024 row",
             "S6-GFIX-09B": "applies the member check's fixes", "S6-REVIEW-2024-1": "review, chapters 01-05",
             "S6-REVIEW-2024-2": "review, chapters 06-10", "S6-REVIEW-2024-2B": "widens MA-09-018's name after the merge",
             "S6-REVIEW-2024-3": "review, chapters 11-13", "S6-REVIEW-2024-3B": "widens MA-13-013's name after the merge"}
ORDER_2023 = ["S6-FOLLOW-2023", "S6-CH01-r1148", "S6-CH02-r1152", "S6-CH03-r1154", "S6-CH04-r1157", "S6-CH05-r1201", "S6-GFIX-2023-05",
              "S6-CH06-r1208", "S6-CH07-r1213", "S6-CH08-r1216", "S6-GFIX-2023-08", "S6-CH09-r1221", "S6-GFIX-2023-09", "S6-CH10-r1224",
              "S6-CH11-r1229", "S6-GFIX-2023-11", "S6-CH12-r1236", "S6-CH13-r1239", "S6-MEMBERS-2023", "S6-GFIX-2023-M",
              "S6-REVIEW-2023-1", "S6-REVIEW-2023-1C", "S6-REVIEW-2023-2", "S6-REVIEW-2023-2B", "S6-REVIEW-2023-2C",
              "S6-REVIEW-2023-3", "S6-REVIEW-2023-3B"]
WHAT_2023 = {"S6-FOLLOW-2023": "group follow (repeats copy the earlier leader)",
             "S6-GFIX-2023-05": "applies chapter 05's blind ruling (new MA-05-051)", "S6-GFIX-2023-08": "applies chapter 08's blind ruling",
             "S6-GFIX-2023-09": "re-decides group member 2023-6511-Q28A", "S6-GFIX-2023-11": "applies chapter 11's blind ruling (new MA-11-042)",
             "S6-MEMBERS-2023": "member check, every repeat group", "S6-GFIX-2023-M": "applies the member check's fixes",
             "S6-REVIEW-2023-1": "review, chapters 01-05", "S6-REVIEW-2023-1C": "the merge 050 -> 011 as a re-code",
             "S6-REVIEW-2023-2": "review, chapters 06-10", "S6-REVIEW-2023-2B": "widens MA-10-060 after the merge",
             "S6-REVIEW-2023-2C": "two re-codes (Q-183, 2024C-65S2-Q14)", "S6-REVIEW-2023-3": "review, chapters 11-13",
             "S6-REVIEW-2023-3B": "widens MA-11-006 after the merge"}
ORDER_2022 = ["S6-FOLLOW-2022", "S6-CH07-2022", "S6-CH08-2022", "S6-CH09-2022", "S6-CH10-2022", "S6-CH11-2022", "S6-CH13-2022",
              "S6-AUDIT-2022", "S6-WORDING-2022-1", "S6-WORDING-2022-2", "S6-WORDING-2022-3"]
WHAT_2022 = {"S6-FOLLOW-2022": "group follow (one word-for-word repeat)", "S6-AUDIT-2022": "the five-year audit's changes, all chapters",
             "S6-WORDING-2022-1": "wording after the audit, chapters 01-05", "S6-WORDING-2022-2": "wording after the audit, chapters 06-09",
             "S6-WORDING-2022-3": "wording after the audit, chapters 10-13"}
AUD = os.path.join(R, "logs", "s6audit")
TWI = os.path.join(R, "logs", "s6twists")
WHAT = {"S6-B0-PILOT": "step B: the 58 rows sorted at Batch 0", "S6-FOLLOW-2025": "group follow (members copy the leader)",
        "S6-GFIX-09": "re-decided the chapter 09 members", "S6-MEMBERS-01-10": "member check, chapters 01-10",
        "S6-MEMBERS-11-13": "member check, chapters 11-13", "S6-REVIEW-1": "review, chapters 01-05",
        "S6-REVIEW-2": "review, chapters 06-10", "S6-REVIEW-3": "review, chapters 11-13"}


def num(pat, txt, g=1):
    m = re.search(pat, txt, re.M)
    return m.group(g) if m else None


def count_csv(p):
    if not os.path.exists(p):
        return 0
    with open(p, newline="", encoding="utf-8") as f:
        return sum(1 for _ in csv.DictReader(f))


def errata_count(u, errata):
    """ERRATA rows the unit wrote: its committed part file when this session holds it, else the vault's ERRATA rows that
    name the unit, plus its merge rows ("S6 merge A -> B", the merge named in the unit's proof)."""
    p = os.path.join(DONE, f"{u}-OTHER", f"{u}__ERRATA.csv")
    if os.path.exists(p):
        return count_csv(p)
    proof = open(os.path.join(S6, f"{u}__PROOF.md"), encoding="utf-8").read() if os.path.exists(os.path.join(S6, f"{u}__PROOF.md")) else ""
    n = 0
    for e in errata:
        r = e.get("reason", "")
        if re.match(r"S6 pattern sorting " + re.escape(u) + r"[ (]", r):
            n += 1
        m = re.match(r"S6 merge (\S+ -> \S+) \(ALIAS\)", r)
        if m and m.group(1) in proof:
            n += 1
    return n


def build(order, what, errata):
    rows, tot = [], {"sheet": 0, "decided": 0, "cls": 0, "sample": 0, "agree": 0, "dis": 0, "fix": 0, "err": 0, "mem": 0, "mis": 0,
                     "pass": 0, "lines": 0}
    for u in order:
        p = os.path.join(S6, f"{u}__PROOF.md")
        txt = open(p, encoding="utf-8").read() if os.path.exists(p) else ""
        res = "PASS" if re.search(r"^(?:- )?result: PASS\s*$", txt, re.M | re.I) else "FAIL"
        npass = len(re.findall(r"^- PASS \|", txt, re.M))
        nfail = len(re.findall(r"^- FAIL \|", txt, re.M))
        sheet = num(r"(\d+) rows on the sheet", txt)
        decided = num(r"rows on the sheet, (\d+) decided", txt)
        cls = num(r"CHECK PASS [^:]+: (\d+) CLASSIFY rows", txt)
        sample = num(r"^- blind sample: (\d+)", txt)
        agree = num(r"^- blind agreement: (\d+) of (\d+)", txt)
        pct = num(r"^- blind agreement: .* = ([\d.]+%)", txt)
        dis = num(r"^- disagreements: (\d+)", txt)
        fix = num(r"fixes through ERRATA: (\d+)", txt)
        mem = num(r"^- members checked: (\d+)", txt)
        mis = num(r"^- mismatches: (\d+)", txt)
        err = errata_count(u, errata)
        if u.startswith("S6-FOLLOW-"):
            n = count_csv(os.path.join(DONE, f"{u}-OTHER", f"{u}__CLASSIFY.csv"))
            if not n:  # part file not in this session: count the rows its proof lists, one table line each
                n = len(re.findall(r"^\| 20\d\d\S* \| MA-\d\d-\d+ \|", txt, re.M))
            sheet = decided = cls = str(n)
        for k, v in (("sheet", sheet), ("decided", decided), ("cls", cls), ("sample", sample), ("agree", agree), ("dis", dis),
                     ("fix", fix), ("mem", mem), ("mis", mis)):
            tot[k] += int(v) if v else 0
        tot["err"] += err
        tot["pass"] += npass
        tot["lines"] += npass + nfail
        agr = f"{agree} of {sample} ({pct})" if sample and agree is not None else "-"
        rows.append(f"| {u} | {what.get(u, 'chapter ' + u[5:7])} | {sheet or '-'} | {decided or '-'} | {cls or '-'} | {sample or '-'} | {agr} | "
                    f"{dis or ('0' if sample else '-')} | {fix or '0'} | {err} | {(mem + ' / ' + mis) if mem else '-'} | {npass} of {npass + nfail} · {res} |")
    return rows, tot


def rd(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def audit_table():
    """One line per chapter of the five-year audit and of the twist map, counted from their files."""
    second = rd(os.path.join(AUD, "SECOND-RULINGS.csv"))
    ins = {r["instance_id"]: r["chapter"] for r in K.table("/home/claude/vault", "l1/INSTANCES.csv")}
    ch_rows = rd(os.path.join(AUD, "CHANGED-ROWS.csv"))
    k0 = "instance_id" if "instance_id" in ch_rows[0] else list(ch_rows[0])[0]
    words = [r for n in "123" for r in rd(os.path.join(AUD, f"WORDING-RULINGS-S6-WORDING-2022-{n}.csv"))]
    tw = rd(os.path.join(R, "reports", "MAT-TWISTS.csv"))
    out, tot = [], [0] * 11
    for i in range(1, 14):
        c = f"{i:02d}"
        rul = rd(os.path.join(AUD, f"CH{c}__RULINGS.csv"))
        pairs = rd(os.path.join(AUD, f"PAIRS-CH{c}.csv"))
        s2 = [r for r in second if r["chapter"] == c]
        w = [r for r in words if r["chapter"] == c and r["n"].isdigit()]
        t = [r for r in tw if r["code"][3:5] == c]
        px = open(os.path.join(TWI, f"CH{c}__PROOF.md"), encoding="utf-8").read()
        m = re.search(r"blind sample (\d+) · agreed at once (\d+)", px)
        v = [len(rul), len(pairs), sum(r["verdict"] == "accept" for r in s2), sum(r["verdict"] == "refuse" for r in s2),
             sum(ins[r[k0]] == c for r in ch_rows), sum(not r["verdict"].startswith("refuse") for r in w), sum(r["verdict"].startswith("refuse") for r in w),
             len({r["code"] for r in t}), len(t), int(m.group(1)), int(m.group(2))]
        tot = [a + b for a, b in zip(tot, v)]
        fmt = lambda v: " | ".join(str(x) for x in v[:9]) + f" | {v[10]} of {v[9]}"
        out.append(f"| {c} | {fmt(v)} | {'FAIL' if re.search(r'^- FAIL', px, re.M) else 'PASS'} |")
    out.append(f"| **All** | {fmt(tot)} | |")
    return out


def total_row(label, n, tot):
    pct = f"{100 * tot['agree'] / tot['sample']:.1f}%" if tot["sample"] else "-"
    return (f"| **{label}** | {n} units | {tot['sheet']} | {tot['decided']} | {tot['cls']} | {tot['sample']} | "
            f"{tot['agree']} of {tot['sample']} ({pct}) | {tot['dis']} | {tot['fix']} | {tot['err']} | {tot['mem']} / {tot['mis']} | "
            f"{tot['pass']} of {tot['lines']} |")


def main():
    errata = K.table("/home/claude/vault", "l1/ERRATA.csv")
    rows, tot = build(ORDER, WHAT, errata)
    total = total_row("Totals", len(ORDER), tot)
    rows24, tot24 = build(ORDER_2024, WHAT_2024, errata)
    total24 = total_row("Totals 2024", len(ORDER_2024), tot24)
    rows23, tot23 = build(ORDER_2023, WHAT_2023, errata)
    total23 = total_row("Totals 2023", len(ORDER_2023), tot23)
    rows22, tot22 = build(ORDER_2022, WHAT_2022, errata)
    total22 = total_row("Totals 2022", len(ORDER_2022), tot22)
    both = {k: tot[k] + tot24[k] + tot23[k] + tot22[k] for k in tot}
    total_all = total_row("Totals, all sorted years", len(ORDER) + len(ORDER_2024) + len(ORDER_2023) + len(ORDER_2022), both)
    cov = subprocess.run([sys.executable, "/mnt/project/mat_s6.py", "coverage"], capture_output=True, text=True, cwd="/home/claude").stdout.rstrip()
    fc = subprocess.run([sys.executable, os.path.join(R, "tools", "mat_final_check.py")], capture_output=True, text=True).stdout.strip()
    out = ["# MAT-S6-VERIFICATION · Mathematics (041) · S6 pattern sorting, batches B04 (12 and 14 Dec 2026) B05 (2024, 14 Dec 2026), B06 (2023, 21 Dec 2026) and B07 (2022, the five-year audit and the twist map, 28 Dec 2026)", "",
           "Written by outputs/tools/mat_s6_verification.py from the proof files in outputs/logs/s6check and the committed part files. "
           "Each sorted unit got the per-unit check of her plan (step C): the tool and gate checks, coverage, a blind 10% sample "
           "(at least 8; all rows when 8 or fewer) with the fixed seed 20261212, every disagreement ruled by MAT-10's pattern test.", "",
           "Columns: sheet rows (leader rows on the unit's sheet) · decided · CLASSIFY rows written (with shuffle copies) · blind sample · "
           "blind agreement · disagreements · fixes through ERRATA after the blind check · ERRATA rows the unit wrote · "
           "members checked / mismatches · proof check lines passed.", "",
           "| unit | what | sheet rows | decided | CLASSIFY rows | sample | agreement | disagreements | fixes | ERRATA | members / mismatches | checks |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"] + rows + [total, "",
           "## The 2024 units, batch B05 (14 Dec 2026)", "",
           "Same columns and the same per-unit check. S6-FOLLOW-2024's rows were written by script from their leader or origin; "
           "its proof checks each one against the member check or the origin's code now.", "",
           "| unit | what | sheet rows | decided | CLASSIFY rows | sample | agreement | disagreements | fixes | ERRATA | members / mismatches | checks |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"] + rows24 + [total24, "",
           "## The 2023 units, batch B06 (21 Dec 2026)", "",
           "Same columns and the same per-unit check (MAT-2023-PROMPT.md step C). Each chapter unit's blind 10% sample is in its proof; "
           "every disagreement was ruled on a page-image crop (copies in outputs/logs/crops-2023/) and written by an S6-GFIX unit.", "",
           "| unit | what | sheet rows | decided | CLASSIFY rows | sample | agreement | disagreements | fixes | ERRATA | members / mismatches | checks |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"] + rows23 + [total23, "",
           "## The 2022 units and the audit's change units, batch B07 (28 Dec 2026)", "",
           "Same columns and the same per-unit check (MAT-2022-PROMPT.md step C1). Chapter 08 was sampled twice: the first blind reader had seen codes before its file was "
           "on disk, so a second clean sample with a new seed was read; both results are kept (S6-CH08-2022__SEED1-* and __BLIND.csv).", "",
           "| unit | what | sheet rows | decided | CLASSIFY rows | sample | agreement | disagreements | fixes | ERRATA | members / mismatches | checks |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"] + rows22 + [total22, total_all, "",
           "## The five-year audit (2022 to 2026 and the sample paper) and the twist map, chapter by chapter", "",
           "Audit: a fresh reader read every question on every code of the chapter; every change it proposed went to a second reader, and only what "
           "MAT-10 §3 requires was changed, through ERRATA. Twist map: the shapes of every pattern asked in two or more board years; a second reader labelled a blind sample.", "",
           "Columns: rulings on file (CH<nn>__RULINGS.csv) · row pairs of close wording with different codes when listed, all ruled (PAIRS-CH<nn>.csv; a few share one code since the changes, so the final check counts those that still differ) · pattern changes accepted / refused · "
           "rows whose code changed · wording changes taken (accepted or amended) / refused · patterns on the twist map · shapes · blind labels agreed at once · twist proof.", "",
           "| chapter | rulings | pairs ruled | changes accepted | refused | rows changed | wordings taken | refused | patterns mapped | shapes | blind agreement | proof |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"] + audit_table() + ["",
           "Notes",
           "- The S6-B0-PILOT row is step B (the 58 classify rows already in the vault, checked before any new sorting).",
           "- The S6-FOLLOW-2025 rows were group members given their leader's code; S6-GFIX-09 re-decided them (blind-checked) and the member check confirmed them (its proof lists each row).",
           "- The review units decide no rows by a sheet except S6-REVIEW-3, whose re-coded leader row was blind-checked; S6-REVIEW-1 changed nothing and S6-REVIEW-2 made one merge (their proofs list the checks).",
           "- Chapter 12 decided one row beyond its sheet: the optional visually-impaired alternative of the sample paper's Q25 (the tool and the gate accept it; check_s6 counts it apart).",
           "- 2024: S6-GFIX-04 re-decided the row the chapter 04 reader found on a wrong code (its own blind check is in its proof); "
           "S6-GFIX-13 applied chapter 13's FIX ruling; S6-GFIX-09B applied the mismatches of S6-MEMBERS-2024; the B units only widen a "
           "merged code's name. The 2024 proofs of the units without a sheet are written by s6_extra_proof_2024.py.",
           "- 2023: the GFIX units apply the three blind rulings (chapters 05, 08, 11), one group member the chapter 09 reader found, and the three "
           "members S6-MEMBERS-2023 found WRONG (G0010's 2024 leader moved with its identical 2023 repeat); the B and C units widen a kept code or re-code "
           "rows after a review merge. The 2023 proofs of the units without a sheet are written by s6_extra_proof_2023.py.",
           "- 2022: the audit's leader decisions are in S6-AUDIT-2022__DECISIONS.csv; the three wording units change names, asks and skeletons only. "
           "The proofs of the 2022 units without a sheet are written by s6_extra_proof_2022.py.",
           "- The totals add each unit's own column, so rows re-decided by S6-FOLLOW-2025, S6-GFIX-09 and S6-REVIEW-3 count again. The rows of the vault, each sorted once, are the coverage below.",
           "", "Coverage (mat_s6.py coverage):", "", "```", cov, "```",
           "", "## The final proof check (mat_final_check.py)", "", "```", fc, "```", ""]
    path = os.path.join(R, "reports", "MAT-S6-VERIFICATION.md")
    open(path, "w", encoding="utf-8").write("\n".join(out))
    print(total)
    print(total24)
    print(total23)
    print(total22)
    print(total_all)
    print(fc.splitlines()[-1])


if __name__ == "__main__":
    main()
