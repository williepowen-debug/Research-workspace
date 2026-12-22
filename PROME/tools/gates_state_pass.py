#!/usr/bin/env python3
"""GATES.tsv state-cell and terminal-row pass, driven by a spec file (reusable; precedent: gates_step3_pass_2026-10-03.py).

Carries the two contracts of PROME/GATES_README.md: the state-cell contract (lead token + one line + a history pointer,
whole cell at most 220 characters; history never in the cell) and the terminal-row archive (rows RESOLVED, LAPSED or
RETIRED seven or more days ago move VERBATIM to PROME/archive/GATES_TERMINAL_ROWS_<date>.tsv). Only the `state` column of
named rows changes; every other cell of every kept row is untouched. Every pre-cut state cell goes VERBATIM, with its
crc32, to PROME/archive/GATES_STATE_HISTORY_<date>_<tag>.md. Use it for one row at a mirror as well as for a batch.

  python3 PROME/tools/gates_state_pass.py --spec <spec.json> --plan    # writes the PLAN record, changes nothing else
  python3 PROME/tools/gates_state_pass.py --spec <spec.json> --apply   # refuses to overwrite an existing archive file

spec.json: {"date": "YYYY-MM-DD", "tag": "slug", "docket": "DOCKET line N", "plan": "PROME/plans/<file>.md",
            "state": {"<gate_id>": "<new cell WITHOUT the pointer>"}, "terminal": ["<gate_id>", ...],
            "held": {"<gate_id>": "<why this row is left as it is>"}}
"""
import sys, os, json, zlib, subprocess
ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
TSV = os.path.join(ROOT, "PROME/GATES.tsv")
STATE, NCOL = 5, 12
TERMINAL_LEADS = ("RESOLVED", "LAPSED", "RETIRED")

def lead(cell):
    return cell.split(" — ", 1)[0]

def main(argv):
    if "--spec" not in argv or not ({"--plan", "--apply"} & set(argv)):
        print(__doc__); return 2
    spec = json.load(open(argv[argv.index("--spec") + 1], encoding="utf-8"))
    date, tag = spec["date"], spec["tag"]
    hist_rel = f"PROME/archive/GATES_STATE_HISTORY_{date}_{tag}.md"
    term_rel = f"PROME/archive/GATES_TERMINAL_ROWS_{date}.tsv"
    ptr = f" · hist→STATE_HISTORY_{date}_{tag}"
    raw = open(TSV, encoding="utf-8", newline="").read()
    assert "\r" not in raw, "CRLF in GATES.tsv"
    lines = raw.split("\n")
    if lines[-1] == "": lines = lines[:-1]
    hdr = [l for l in lines if l.startswith("#")]
    rows = [l.split("\t") for l in lines if not l.startswith("#")]
    head, data = rows[0], rows[1:]
    assert head[STATE] == "state" and len(head) == NCOL
    ids = [r[0] for r in data]
    assert len(ids) == len(set(ids)), "duplicate gate_id"
    for g in list(spec.get("state", {})) + list(spec.get("terminal", [])):
        assert g in ids, f"no such row: {g}"
    assert not (set(spec.get("state", {})) & set(spec.get("terminal", []))), "a row is both cut and archived"
    hist = [f"# GATES state history, pass of {date} ({tag}; {spec['docket']}): pre-cut state cells of PROME/GATES.tsv, VERBATIM",
            "Each section is the byte-exact pre-cut `state` cell of the named gate_id. `entry-crc32` is zlib.crc32 over the cell (UTF-8); `bytes` is its UTF-8 length. Recompute, never trust. The one-line successor is in the TSV; the owner's file stays the grading surface.", ""]
    plan = [f"# GATES.tsv state-cell and terminal-row pass: PLAN ({date}, {tag}; {spec['docket']})", "",
            "No TSV change until `--apply`. Rules carried: `PROME/GATES_README.md` state-cell contract (WQ-131) and terminal-row archive (WQ-166).",
            "",
            "**Invariants the result read checks:** only the `state` cell of the rows named below changes · every lead token (the text before the first ` — `) unchanged · every pre-cut cell byte-identical in the history file (crc32) · each archived row byte-identical in the terminal file (crc32) · every kept row has 12 columns · no row is lost: kept + archived = before.",
            ""]
    cut = 0
    for r in data:
        g = r[0]
        if g not in spec.get("state", {}): continue
        old, new = r[STATE], spec["state"][g] + ptr
        assert lead(new) == lead(old), f"lead token changed: {g}: {lead(old)!r} -> {lead(new)!r}"
        assert len(new) <= 220, f"{g}: {len(new)} characters"
        assert "\t" not in new and "\n" not in new
        hist += [f"## {g} · state: pre-cut cell, rotated {date}", f"entry-crc32: {zlib.crc32(old.encode())} · bytes: {len(old.encode())}", old, ""]
        plan.append(f"### {g}: {len(old)} → {len(new)} characters\nOLD (whole cell):\n> {old}\n\nNEW:\n> {new}\n")
        r[STATE] = new; cut += 1
    term_ids = spec.get("terminal", [])
    keep = [r for r in data if r[0] not in term_ids]
    term = [r for r in data if r[0] in term_ids]
    for t in term:
        assert t[STATE].startswith(TERMINAL_LEADS), f"not terminal: {t[0]}"
    for r in keep:
        assert len(r) == NCOL, r[0]
    term_lines = ["\t".join(t) for t in term]
    if term:
        plan.append(f"### Terminal rows → `{term_rel}` (verbatim; per-row crc32)\n" + "\n".join(
            f"- {t[0]}: state leads `{t[STATE][:110]}` · review_by `{t[11][:60]}` · {len(l.encode())} B · crc32 {zlib.crc32(l.encode())}" for t, l in zip(term, term_lines)) + "\n")
    if spec.get("held"):
        plan.append("### Rows left as they are, with the reason\n" + "\n".join(f"- {g}: {why}" for g, why in spec["held"].items()) + "\n")
    over = [(r[0], len(r[STATE])) for r in keep if len(r[STATE]) > 220]
    plan.append("### After the pass\n- state cells cut: %d · terminal rows archived: %d · rows kept: %d\n- kept rows still over 220 characters: %s\n" % (
        cut, len(term), len(keep), ", ".join(f"{g} ({n})" for g, n in over) or "none"))
    stamp = f" · {date} pass ({tag}; {spec['docket']}): {len(term)} terminal rows → archive/GATES_TERMINAL_ROWS_{date}.tsv; {cut} state cells cut → archive/GATES_STATE_HISTORY_{date}_{tag}.md."
    out = "\n".join([hdr[0] + stamp] + hdr[1:] + ["\t".join(head)] + ["\t".join(r) for r in keep]) + "\n"
    if "--plan" in argv:
        open(os.path.join(ROOT, spec["plan"]), "w", encoding="utf-8").write("\n".join(plan))
        print(f"plan written: {spec['plan']} · cells {cut} · terminal {len(term)} · kept {len(keep)} · still over 220: {len(over)}")
        return 0
    hp, tp = os.path.join(ROOT, hist_rel), os.path.join(ROOT, term_rel)
    assert not os.path.exists(hp), f"exists, refusing to overwrite: {hist_rel}"
    assert not (term and os.path.exists(tp)), f"exists, refusing to overwrite: {term_rel}"
    if cut:
        open(hp, "w", encoding="utf-8", newline="").write("\n".join(hist))
    if term:
        th = [f"# {term_rel}: TERMINAL fire-ledger rows ARCHIVED VERBATIM from PROME/GATES.tsv on {date} (WQ-166 rule: RESOLVED, LAPSED or RETIRED seven or more days before the pass; {spec['docket']}): " + " · ".join(t[0] for t in term) + ".",
              "# INTEGRITY: the rows below are byte-identical to the removed lines; per-row crc32 (zlib, UTF-8) in the last comment line. Recompute, never trust. Anything that cites a gate_id keeps citing it; grep this file.",
              "# COLUMNS = the live file's header line, copied verbatim:", "\t".join(head)]
        open(tp, "w", encoding="utf-8", newline="").write("\n".join(th + term_lines + ["# per-row crc32: " + " · ".join(f"{t[0]}={zlib.crc32(l.encode())}" for t, l in zip(term, term_lines))]) + "\n")
    open(TSV, "w", encoding="utf-8", newline="").write(out)
    print(f"applied · cells {cut} · terminal {len(term)} · kept {len(keep)} · still over 220: {len(over)}")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
