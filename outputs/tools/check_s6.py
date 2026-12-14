#!/usr/bin/env python3
"""check_s6.py - the per-unit proof check of S6 pattern sorting (Maths 041), her plan of 2026-12-12 (step C).

It only READS the vault (/home/claude/vault, through the kit's table(), ERRATA applied) and the unit's work files.
It writes nothing but its own files under outputs/logs/s6check/. Every number it prints is computed here.

  pre     --unit U                 before the gate commit: (1) mat_s6.py check --unit U and mat_gate.py check U --stage OTHER;
                                   (2) coverage of the unit: TODO ids = DECISIONS ids, no PENDING, every code in REGISTRY,
                                   no DRAFT, ALIAS or SPLIT code decided. Copies TODO and DECISIONS into s6check/.
  pilot   --unit U                 for the rows classified before this plan (Batch 0): writes U__TODO.csv and
                                   U__DECISIONS.csv in s6check/ from j/CLASSIFY.csv (batch 0, leader rows), then step (2).
  sample  --unit U [--seed N]      (3) 10 % of the unit's leader rows, at least 8 (all when fewer), fixed seed written in the
                                   files -> U__SAMPLE.csv and U__BLINDSHEET.md (rows in full, the chapter's codebook, the
                                   decisions hidden: no code, no used-count, no first_instance).
  compare --unit U                 the blind reader's U__BLIND.csv against the vault -> U__DISAGREE.csv; prints agreement.
  proof   --unit U                 (4)(5) needs U__ADJUDICATE.csv for every disagreement; checks every ruling that changes a
                                   code is now in the vault; re-runs coverage on the vault; writes U__PROOF.md; PASS or FAIL.
"""
import argparse, csv, hashlib, math, os, random, subprocess, sys

KIT = os.environ.get("MAT_KIT", "/home/claude/pyqkit.py")
V = os.environ.get("MAT_VAULT", "/home/claude/vault")
OUT = os.environ.get("S6CHECK_OUT", "/home/user/maths-mining-instructions/outputs/logs/s6check")
S6 = "/mnt/project/mat_s6.py"
GATE = "/home/claude/mat_gate.py"
DEFAULT_SEED = 20261212
sys.path.insert(0, os.path.dirname(KIT))
import pyqkit as K  # noqa: E402

BAD = {"DRAFT", "ALIAS", "SPLIT"}


def rd(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def wr(p, hdr, rows):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, hdr, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def o(u, suffix):
    return os.path.join(OUT, f"{u}__{suffix}")


def line(ok, what):
    s = f"{'PASS' if ok else 'FAIL'} | {what}"
    print(s)
    return s


def vault_tables():
    reg = {r["code"]: r for r in K.table(V, "j/REGISTRY.csv")}
    cl = {r["instance_id"]: r for r in K.table(V, "j/CLASSIFY.csv")}
    inst = {r["instance_id"]: r for r in K.table(V, "l1/INSTANCES.csv")}
    return reg, cl, inst


def coverage(todo, dec, reg, inst=None):
    """Step 2 on a unit's own files: rows on the sheet = rows decided; none PENDING; codes exist; none DRAFT/ALIAS/SPLIT.
    14 Dec: an optional visually impaired alternative (vi_alt = y) may be decided without being on the sheet, as
    MAT-10 and mat_s6.py expand allow; it is counted apart, never as an error."""
    t = [r["instance_id"] for r in todo]
    d = [r["instance_id"] for r in dec]
    vi = {i for i in set(d) - set(t) if inst and (inst.get(i) or {}).get("vi_alt") == "y"}
    extra = set(d) - set(t) - vi
    res = []
    res.append(line(not (set(t) - set(d)) and not extra and len(set(d)) == len(d),
                    f"coverage: {len(t)} rows on the sheet, {len(d)} decided, {len(set(t) - set(d))} undecided, "
                    f"{len(extra)} not on the sheet, {len(d) - len(set(d))} duplicated"
                    f" (plus {len(vi)} optional VI row(s) decided: {' '.join(sorted(vi)) or 'none'})"))
    pend = [r["instance_id"] for r in dec if "PENDING" in ",".join(r.values())]
    res.append(line(not pend, f"no PENDING decision ({len(pend)} found)"))
    miss = sorted({r["code"] for r in dec if r["code"] not in reg})
    res.append(line(not miss, f"every decided code exists in REGISTRY ({len(miss)} missing{': ' + ' '.join(miss) if miss else ''})"))
    bad = sorted({f"{r['code']}[{reg[r['code']]['status']}]" for r in dec if r["code"] in reg and reg[r["code"]]["status"] in BAD})
    res.append(line(not bad, f"no DRAFT, ALIAS or SPLIT code decided ({len(bad)} found{': ' + ' '.join(bad) if bad else ''})"))
    return res


def cmd_pre(a):
    u = a.unit
    res = []
    for cmd, label in (([sys.executable, S6, "check", "--unit", u], "mat_s6.py check --unit " + u),
                       ([sys.executable, GATE, "check", u, "--stage", "OTHER"], f"mat_gate.py check {u} --stage OTHER")):
        p = subprocess.run(cmd, capture_output=True, text=True)
        txt = (p.stdout + p.stderr)
        ok = p.returncode == 0 and "CHECK PASS" in txt and "FAIL" not in txt.replace("FAILS", "")
        res.append(line(ok, f"{label}: exit {p.returncode}; {[l for l in txt.splitlines() if 'CHECK' in l][-1:] or txt.strip().splitlines()[-1:]}"))
    wd = os.path.join(V, "work")
    if not os.path.exists(os.path.join(wd, f"{u}__TODO.csv")):      # after the gate commit the unit's files sit in done/
        wd = os.path.join(V, "work", "done", f"{u}-OTHER")
    todo = rd(os.path.join(wd, f"{u}__TODO.csv"))
    dec = rd(os.path.join(wd, f"{u}__DECISIONS.csv"))
    reg, _, inst = vault_tables()
    # REGISTRY rows the unit applied are already in j/REGISTRY.csv (mat_s6.py registry); read them from there.
    res += coverage(todo, dec, reg, inst)
    wr(o(u, "TODO.csv"), ["instance_id"], todo)
    wr(o(u, "DECISIONS.csv"), list(dec[0].keys()) if dec else ["instance_id", "code"], dec)
    with open(o(u, "PRECHECK.txt"), "w") as f:
        f.write("\n".join(res) + "\n")
    print(f"pre {u}: {'PASS' if all(r.startswith('PASS') for r in res) else 'FAIL'} -> {o(u, 'PRECHECK.txt')}")
    return 0 if all(r.startswith("PASS") for r in res) else 1


def cmd_pilot(a):
    u = a.unit
    reg, cl, inst = vault_tables()
    rows = [r for r in cl.values() if r["batch"] == "0" and inst.get(r["instance_id"], {}).get("rel") != "shuffle"]
    rows.sort(key=lambda r: r["instance_id"])
    wr(o(u, "TODO.csv"), ["instance_id"], rows)
    wr(o(u, "DECISIONS.csv"), ["instance_id", "code", "cog_level", "competency", "difficulty", "confidence"], rows)
    res = coverage(rows, rows, reg)
    p = subprocess.run([sys.executable, KIT, "validate", V], capture_output=True, text=True)
    last = [l for l in p.stdout.splitlines() if "checks pass" in l or "FAIL" in l]
    res.insert(0, line(p.returncode == 0 and any("16/16" in l for l in last), "(1) no unit in flight for the pilot rows: pyqkit validate " + " ".join(last[-1:])))
    with open(o(u, "PRECHECK.txt"), "w") as f:
        f.write(f"pilot rows: CLASSIFY batch 0, {len(rows)} leader rows\n" + "\n".join(res) + "\n")
    print(f"pilot {u}: {len(rows)} rows -> {o(u, 'PRECHECK.txt')}")
    return 0 if all(r.startswith("PASS") for r in res) else 1


def render_row(i, inst, steps, cases, figs):
    r = inst[i]
    L = [f"### {i}",
         f"- chapter {r['chapter']} · topic {r['topic_id']} · q_type {r['q_type']} · marks_part {r['marks_part'] or '-'} · "
         f"q_marks {r['q_marks_printed']} · {r['year']} {r['exam']} · rel {r['rel']}",
         f"- stem: {r['stem']}"]
    if r.get("givens"):
        L.append(f"- givens: {r['givens']}")
    if r.get("unknown"):
        L.append(f"- unknown: {r['unknown']}")
    if r.get("options"):
        L.append(f"- options: {r['options']}")
    if r.get("case_id") and r["case_id"] in cases:
        L.append(f"- case passage: {cases[r['case_id']]['context']}")
    for fgr in figs.get(i, []):
        L.append(f"- figure ({fgr['fig_type']}, {fgr['printed_or_demanded']}): {fgr['description']} · values: {fgr['values']}")
    sl = steps.get(i, [])
    if sl:
        L.append("- printed scoring lines (marks): " + " | ".join(f"{s['step_text']} [{s['marks']}]" for s in sl))
    else:
        L.append("- printed scoring lines: none in the vault")
    return "\n".join(L)


def cmd_sample(a):
    u = a.unit
    seed = a.seed
    dec = rd(o(u, "DECISIONS.csv"))
    ids = sorted(r["instance_id"] for r in dec)
    n = len(ids)
    k = n if n <= 8 else max(8, math.ceil(0.10 * n))
    pick = sorted(random.Random(seed).sample(ids, k))
    reg, cl, inst = vault_tables()
    chapters = sorted({inst[i]["chapter"] for i in pick})
    wr(o(u, "SAMPLE.csv"), ["unit", "seed", "leader_rows", "sample_size", "instance_id"],
       [{"unit": u, "seed": seed, "leader_rows": n, "sample_size": k, "instance_id": i} for i in pick])
    steps = {}
    for s in K.table(V, "l1/STEP-AWARDS.csv"):
        steps.setdefault(s["instance_id"], []).append(s)
    for v in steps.values():
        v.sort(key=lambda s: int(s["step_no"] or 0))
    cases = {c["case_id"]: c for c in K.table(V, "l1/CASES.csv")}
    figs = {}
    for f in K.table(V, "l1/FIGURES.csv"):
        figs.setdefault(f["instance_id"], []).append(f)
    L = [f"# {u} · blind S6 sheet · check_s6.py · seed {seed}",
         f"Leader rows in the unit: {n}; sample {k} (10 %, at least 8; all when 8 or fewer), drawn with Python random.Random({seed}).sample over the sorted ids.",
         "",
         "Decide each row's code by MAT-10's pattern test (§3.1 to §3.4): pick the one code below whose scoring skeleton a student "
         "who has mastered it would use to score full marks on this row with no new idea. If no code passes, write NEW and describe the pattern.",
         "The decisions already made are hidden on purpose; do not open j/CLASSIFY.csv, work/, work/done/ or any S6 file.",
         "",
         "## Codebook (chapters " + ", ".join(chapters) + "; VERIFIED codes; DRAFT seeds listed for reference only, never to be chosen)"]
    for c in sorted(reg.values(), key=lambda r: r["code"]):
        if c["chapter"] in chapters and c["status"] in ("VERIFIED", "DRAFT"):
            L.append(f"- {c['code']} [{c['status']}] {c['q_type']} · {c['family']} · {c['name']} · {c['asks_you_to']} · skeleton: {c['skeleton']}")
    L += ["", "## Rows"]
    for i in pick:
        L += ["", render_row(i, inst, steps, cases, figs)]
    with open(o(u, "BLINDSHEET.md"), "w") as f:
        f.write("\n".join(L) + "\n")
    print(f"sample {u}: seed {seed}, leader rows {n}, sample {k} -> {o(u, 'BLINDSHEET.md')}")
    return 0


def cmd_compare(a):
    u = a.unit
    smp = rd(o(u, "SAMPLE.csv"))
    blind = {r["instance_id"]: r for r in rd(o(u, "BLIND.csv"))}
    reg, cl, inst = vault_tables()
    rows, agree = [], 0
    for s in smp:
        i = s["instance_id"]
        b = blind.get(i, {}).get("code", "").strip()
        vc = cl.get(i, {}).get("code", "")
        if b == vc:
            agree += 1
        else:
            rows.append({"instance_id": i, "vault_code": vc, "blind_code": b or "(missing)",
                         "blind_reason": blind.get(i, {}).get("reason", "")})
    wr(o(u, "DISAGREE.csv"), ["instance_id", "vault_code", "blind_code", "blind_reason"], rows)
    n = len(smp)
    print(f"compare {u}: sample {n}, agree {agree}, disagree {len(rows)}, agreement {100.0 * agree / n:.1f}% -> {o(u, 'DISAGREE.csv')}")
    return 0


def cmd_proof(a):
    u = a.unit
    smp = rd(o(u, "SAMPLE.csv"))
    seed = smp[0]["seed"]
    n_lead = int(smp[0]["leader_rows"])
    blind = {r["instance_id"]: r for r in rd(o(u, "BLIND.csv"))}
    dis = rd(o(u, "DISAGREE.csv"))
    adj = {r["instance_id"]: r for r in (rd(o(u, "ADJUDICATE.csv")) if os.path.exists(o(u, "ADJUDICATE.csv")) else [])}
    reg, cl, inst = vault_tables()
    res = []
    pre = open(o(u, "PRECHECK.txt")).read().strip().splitlines() if os.path.exists(o(u, "PRECHECK.txt")) else []
    res.append(line(bool(pre) and all(l.startswith(("PASS", "pilot")) for l in pre if not l.startswith("#")), "pre-commit checks (1) and (2) passed (PRECHECK.txt)"))
    todo = rd(o(u, "TODO.csv"))
    # coverage again, now on the vault after the commit and any FIX
    now = [cl[t["instance_id"]] for t in todo if t["instance_id"] in cl]
    res.append(line(len(now) == len(todo), f"vault: every sheet row has a CLASSIFY row ({len(now)} of {len(todo)})"))
    bad = sorted({f"{r['code']}[{reg.get(r['code'], {}).get('status', 'MISSING')}]" for r in now
                  if reg.get(r["code"], {}).get("status") != "VERIFIED"})
    res.append(line(not bad, f"vault: every code of the unit's rows is VERIFIED in REGISTRY ({len(bad)} not{': ' + ' '.join(bad) if bad else ''})"))
    res.append(line(len(smp) == (n_lead if n_lead <= 8 else max(8, math.ceil(0.1 * n_lead))), f"sample size {len(smp)} of {n_lead} leader rows (10 %, at least 8)"))
    res.append(line(all(s["instance_id"] in blind for s in smp), f"blind codes for every sampled row ({sum(s['instance_id'] in blind for s in smp)} of {len(smp)})"))
    unsettled = [d["instance_id"] for d in dis if d["instance_id"] not in adj]
    res.append(line(not unsettled, f"every disagreement has a ruling ({len(dis) - len(unsettled)} of {len(dis)})"))
    wrongfix = []
    for i, r in adj.items():
        fc = r.get("final_code", "")
        if cl.get(i, {}).get("code") != fc:
            wrongfix.append(f"{i}: ruling {fc}, vault {cl.get(i, {}).get('code')}")
    res.append(line(not wrongfix, f"every ruling's final code is the vault's code now ({len(wrongfix)} not{': ' + '; '.join(wrongfix) if wrongfix else ''})"))
    agree = len(smp) - len(dis)
    pct = 100.0 * agree / len(smp)
    fixes = sum(1 for r in adj.values() if r.get("final_code") != r.get("vault_code"))
    ok = all(x.startswith("PASS") for x in res)
    L = [f"# {u} · S6 proof · check_s6.py", "",
         f"- seed: {seed} (Python random.Random({seed}).sample over the sorted leader ids)",
         f"- leader rows decided in the unit: {n_lead}",
         f"- blind sample: {len(smp)}",
         f"- blind agreement: {agree} of {len(smp)} = {pct:.1f}%",
         f"- disagreements: {len(dis)}; fixes through ERRATA: {fixes}",
         f"- result: {'PASS' if ok else 'FAIL'}", "", "## Checks", ""] + [f"- {x}" for x in pre + res] + ["", "## Sample", "",
         "| instance_id | vault code | blind code | agree |", "|---|---|---|---|"]
    disid = {d["instance_id"]: d for d in dis}
    for s in smp:
        i = s["instance_id"]
        L.append(f"| {i} | {disid[i]['vault_code'] if i in disid else cl.get(i, {}).get('code', '')} | {blind.get(i, {}).get('code', '')} | {'no' if i in disid else 'yes'} |")
    L += ["", "## Disagreements and rulings", ""]
    if not dis:
        L.append("None.")
    for d in dis:
        r = adj.get(d["instance_id"], {})
        L.append(f"- **{d['instance_id']}**: vault {d['vault_code']}, blind {d['blind_code']} → ruling **{r.get('ruling', 'MISSING')}**, "
                 f"final {r.get('final_code', '')}. {r.get('reason', '')} Scheme lines cited: {r.get('scheme_lines', '')}")
    with open(o(u, "PROOF.md"), "w") as f:
        f.write("\n".join(L) + "\n")
    print(f"proof {u}: {'PASS' if ok else 'FAIL'} | sample {len(smp)} | agreement {pct:.1f}% | disagreements {len(dis)} | fixes {fixes} -> {o(u, 'PROOF.md')}")
    return 0 if ok else 1


def _detail_tables():
    steps = {}
    for s in K.table(V, "l1/STEP-AWARDS.csv"):
        steps.setdefault(s["instance_id"], []).append(s)
    for v in steps.values():
        v.sort(key=lambda s: int(s["step_no"] or 0))
    cases = {c["case_id"]: c for c in K.table(V, "l1/CASES.csv")}
    figs = {}
    for f in K.table(V, "l1/FIGURES.csv"):
        figs.setdefault(f["instance_id"], []).append(f)
    return steps, cases, figs


def _groups(chapters):
    G = rd(os.path.join(V, "work", "S6-GROUPS.csv"))
    lead = {g["group_id"]: g["instance_id"] for g in G if g["leader"] == "y"}
    return [dict(g, leader_id=lead[g["group_id"]]) for g in G
            if g["leader"] != "y" and (not chapters or g["chapter"] in chapters)]


def cmd_members(a):
    """Member check (coordinator's ask, 12 Dec): every repeat-group member that took its leader's code by script,
    shown with its own scoring lines beside its current code's skeleton, for a reader to test by MAT-10 §3.1."""
    u = a.unit
    chapters = set(c.zfill(2) for c in a.chapters.split(",")) if a.chapters else set()
    reg, cl, inst = vault_tables()
    steps, cases, figs = _detail_tables()
    M = _groups(chapters)
    wr(o(u, "MEMBERS.csv"), ["group_id", "chapter", "instance_id", "leader_id", "code_now"],
       [{"group_id": m["group_id"], "chapter": m["chapter"], "instance_id": m["instance_id"],
         "leader_id": m["leader_id"], "code_now": cl.get(m["instance_id"], {}).get("code", "")} for m in M])
    L = [f"# {u} · repeat-group member check · check_s6.py",
         f"Members (non-leader rows of the repeat groups) in chapters {', '.join(sorted(chapters)) or 'all'}: {len(M)}.",
         "For each member decide by MAT-10 §3.1 whether its current code passes (KEEP) or not (WRONG, with the VERIFIED code that passes).",
         "Write the file <unit>__CHECK.csv: group_id,instance_id,code_now,verdict,code_right,reason.", "",
         "## Codebook of the chapters (VERIFIED)"]
    chs = sorted({m["chapter"] for m in M})
    for c, g in sorted(reg.items()):
        if g["chapter"] in chs and g["status"] == "VERIFIED":
            L.append(f"- {c} {g['q_type']} · {g['name']} · {g['asks_you_to']} · skeleton: {g['skeleton']}")
    L += ["", "## Members"]
    for m in M:
        i = m["instance_id"]
        L += ["", f"{m['group_id']} · leader {m['leader_id']} · code now {cl.get(i, {}).get('code', '')}",
              render_row(i, inst, steps, cases, figs)]
    with open(o(u, "SHEET.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print(f"members {u}: {len(M)} members -> {o(u, 'SHEET.md')}")
    return 0


def cmd_members_proof(a):
    u = a.unit
    reg, cl, inst = vault_tables()
    want = {r["instance_id"]: r for r in rd(o(u, "MEMBERS.csv"))}
    chk = {r["instance_id"]: r for r in rd(o(u, "CHECK.csv"))}
    out = []
    out.append(line(set(chk) == set(want), f"every member checked ({len(set(chk) & set(want))} of {len(want)})"))
    wrong = [r for r in chk.values() if r["verdict"] == "WRONG"]
    nf = [r["instance_id"] for r in wrong if cl.get(r["instance_id"], {}).get("code") != r["code_right"]]
    out.append(line(not nf, f"every WRONG member now carries its right code in CLASSIFY ({len(nf)} not: {' '.join(nf)})"))
    bad = [i for i in want if reg.get(cl.get(i, {}).get("code", ""), {}).get("status") != "VERIFIED"]
    out.append(line(not bad, f"every member's code is VERIFIED ({len(bad)} not)"))
    ok = all(x.startswith("PASS") for x in out)
    L = [f"# {u} · PROOF · repeat-group member check", "",
         f"- members checked: {len(chk)}", f"- mismatches: {len(wrong)}", f"- fixed through ERRATA: {len(wrong) - len(nf)}", "",
         "| member | group | code before | verdict | code right | reason |", "|---|---|---|---|---|---|"]
    for r in chk.values():
        L.append(f"| {r['instance_id']} | {r['group_id']} | {r['code_now']} | {r['verdict']} | {r['code_right']} | {r['reason']} |")
    L += ["", "## Checks"] + [f"- {x}" for x in out] + ["", f"Result: {'PASS' if ok else 'FAIL'}"]
    with open(o(u, "PROOF.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print(f"members-proof {u}: {'PASS' if ok else 'FAIL'} | members {len(chk)} | mismatches {len(wrong)} | fixed {len(wrong) - len(nf)}")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    for c in ("pre", "pilot", "sample", "compare", "proof"):
        p = sp.add_parser(c)
        p.add_argument("--unit", required=True)
        if c == "sample":
            p.add_argument("--seed", type=int, default=DEFAULT_SEED)
    p = sp.add_parser("members"); p.add_argument("--unit", required=True); p.add_argument("--chapters", default="")
    p = sp.add_parser("members-proof"); p.add_argument("--unit", required=True)
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    sys.exit({"pre": cmd_pre, "pilot": cmd_pilot, "sample": cmd_sample, "compare": cmd_compare, "proof": cmd_proof, "members": cmd_members, "members-proof": cmd_members_proof}[a.cmd](a))


if __name__ == "__main__":
    main()
