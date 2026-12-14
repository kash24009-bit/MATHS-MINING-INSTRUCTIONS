#!/usr/bin/env python3
"""mat_s6_verification.py - writes outputs/reports/MAT-S6-VERIFICATION.md (her plan of 2026-12-12, step G2).

Reads only outputs/logs/s6check/*__PROOF.md and *__PRECHECK.txt, the committed part files in the vault's work/done/,
and the output of mat_final_check.py. Every number is parsed or counted here, never typed.
"""
import csv, glob, os, re, subprocess, sys

R = "/home/user/maths-mining-instructions/outputs"
S6 = os.path.join(R, "logs", "s6check")
DONE = "/home/claude/vault/work/done"
ORDER = ["S6-B0-PILOT", "S6-FOLLOW-2025", "S6-CH01-r0951", "S6-CH02-r0958", "S6-CH03-r1002", "S6-CH04-r1008", "S6-CH05-r1013",
         "S6-CH06-r1020", "S6-CH07-r1026", "S6-CH08-r1035", "S6-CH09-r1040", "S6-GFIX-09", "S6-CH10-r1047", "S6-CH11-r1057",
         "S6-CH12-r1103", "S6-CH13-r0420", "S6-MEMBERS-01-10", "S6-MEMBERS-11-13", "S6-REVIEW-1", "S6-REVIEW-2", "S6-REVIEW-3"]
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


def main():
    rows, tot = [], {"sheet": 0, "decided": 0, "cls": 0, "sample": 0, "agree": 0, "dis": 0, "fix": 0, "err": 0, "mem": 0, "mis": 0,
                     "pass": 0, "lines": 0}
    for u in ORDER:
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
        err = count_csv(os.path.join(DONE, f"{u}-OTHER", f"{u}__ERRATA.csv"))
        if u == "S6-FOLLOW-2025":
            sheet = decided = cls = str(count_csv(os.path.join(DONE, f"{u}-OTHER", f"{u}__CLASSIFY.csv")))
        for k, v in (("sheet", sheet), ("decided", decided), ("cls", cls), ("sample", sample), ("agree", agree), ("dis", dis),
                     ("fix", fix), ("mem", mem), ("mis", mis)):
            tot[k] += int(v) if v else 0
        tot["err"] += err
        tot["pass"] += npass
        tot["lines"] += npass + nfail
        agr = f"{agree} of {sample} ({pct})" if sample and agree is not None else "-"
        rows.append(f"| {u} | {WHAT.get(u, 'chapter ' + u[5:7])} | {sheet or '-'} | {decided or '-'} | {cls or '-'} | {sample or '-'} | {agr} | "
                    f"{dis or ('0' if sample else '-')} | {fix or '0'} | {err} | {(mem + ' / ' + mis) if mem else '-'} | {npass} of {npass + nfail} · {res} |")
    pct = f"{100 * tot['agree'] / tot['sample']:.1f}%" if tot["sample"] else "-"
    total = (f"| **Totals** | {len(ORDER)} units | {tot['sheet']} | {tot['decided']} | {tot['cls']} | {tot['sample']} | "
             f"{tot['agree']} of {tot['sample']} ({pct}) | {tot['dis']} | {tot['fix']} | {tot['err']} | {tot['mem']} / {tot['mis']} | "
             f"{tot['pass']} of {tot['lines']} |")
    cov = subprocess.run([sys.executable, "/mnt/project/mat_s6.py", "coverage"], capture_output=True, text=True, cwd="/home/claude").stdout.rstrip()
    fc = subprocess.run([sys.executable, os.path.join(R, "tools", "mat_final_check.py")], capture_output=True, text=True).stdout.strip()
    out = ["# MAT-S6-VERIFICATION · Mathematics (041) · S6 pattern sorting, batch B04 (12 and 14 Dec 2026)", "",
           "Written by outputs/tools/mat_s6_verification.py from the proof files in outputs/logs/s6check and the committed part files. "
           "Each sorted unit got the per-unit check of her plan (step C): the tool and gate checks, coverage, a blind 10% sample "
           "(at least 8; all rows when 8 or fewer) with the fixed seed 20261212, every disagreement ruled by MAT-10's pattern test.", "",
           "Columns: sheet rows (leader rows on the unit's sheet) · decided · CLASSIFY rows written (with shuffle copies) · blind sample · "
           "blind agreement · disagreements · fixes through ERRATA after the blind check · ERRATA rows the unit wrote · "
           "members checked / mismatches · proof check lines passed.", "",
           "| unit | what | sheet rows | decided | CLASSIFY rows | sample | agreement | disagreements | fixes | ERRATA | members / mismatches | checks |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"] + rows + [total, "",
           "Notes",
           "- The S6-B0-PILOT row is step B (the 58 classify rows already in the vault, checked before any new sorting).",
           "- The S6-FOLLOW-2025 rows were group members given their leader's code; S6-GFIX-09 re-decided them (blind-checked) and the member check confirmed them (its proof lists each row).",
           "- The review units decide no rows by a sheet except S6-REVIEW-3, whose re-coded leader row was blind-checked; S6-REVIEW-1 changed nothing and S6-REVIEW-2 made one merge (their proofs list the checks).",
           "- Chapter 12 decided one row beyond its sheet: the optional visually-impaired alternative of the sample paper's Q25 (the tool and the gate accept it; check_s6 counts it apart).",
           "- The totals add each unit's own column, so rows re-decided by S6-FOLLOW-2025, S6-GFIX-09 and S6-REVIEW-3 count again. The rows of the vault, each sorted once, are the coverage below.",
           "", "Coverage (mat_s6.py coverage):", "", "```", cov, "```",
           "", "## The final proof check (mat_final_check.py)", "", "```", fc, "```", ""]
    path = os.path.join(R, "reports", "MAT-S6-VERIFICATION.md")
    open(path, "w", encoding="utf-8").write("\n".join(out))
    print(total)
    print(fc.splitlines()[-1])


if __name__ == "__main__":
    main()
