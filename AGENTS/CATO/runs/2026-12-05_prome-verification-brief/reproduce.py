"""Read-only evidence for the December 5 CATO brief, not an installed checker.

Run from the Git root: python3 -B AGENTS/CATO/runs/2026-12-05_prome-verification-brief/reproduce.py
Extracts only named pure functions with AST; never runs owner entry points.
Prints observations, not a whole-tool acceptance verdict. No network or writes.
"""
import ast
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[4]


def selected(path, functions, constants=()):
    tree = ast.parse((ROOT / path).read_text())
    nodes = []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in functions:
            nodes.append(node)
        elif isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id in constants for t in node.targets
        ):
            nodes.append(node)
    ns = {"re": re, "ROOT": ROOT}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(path), "exec"), ns)
    return ns


bond_path = "AGENTS/BOND/monitors/closeout_run.py"
b = selected(bond_path,
             {"classify_consumer", "self_hits_split", "classify_self_consumer"},
             {"RUNNER_RECORDS", "_STALE_HDR", "_HIT_LINE"})
record = "AGENTS/BOND/registry/closeout_runs/example.md"
live = "AGENTS/BOND/workbook/VX.tsv"


def hit(path):
    return f"        {path}:13  [old]"


def block(paths):
    return f"🔴 STALE ON A LIVE SURFACE ({len(paths)})\n" + "\n".join(
        hit(p) + "\nsource text" for p in paths
    )


cases = []
for label, text, expected in [
    ("ordinary runner record", block([record]), "RAN"),
    ("ordinary live hit", block([live]), "FINDINGS"),
    ("record-looking sibling", block(["AGENTS/BOND/registry/CLOSEOUT_LOG.tsv_notes.md"]), "FINDINGS"),
]:
    actual, reason = b["classify_self_consumer"](1, text)
    cases.append(dict(case=label, expected=expected, actual=actual, reason=reason))
for sep in ["\x0c", "\x85", "\u2028", "\x1c"]:
    text = "🔴 STALE ON A LIVE SURFACE (2)\n" + hit(record) + "\nquoted text" + sep + hit(record) + "\n" + hit(live) + "\nlive source text"
    actual, reason = b["classify_self_consumer"](1, text)
    cases.append(dict(case=f"embedded U+{ord(sep):04X}", expected="FINDINGS", actual=actual, reason=reason))

page_path = "PROME/tools/levels_page.py"
p = selected(page_path, {"page_line"})
views = {desk: p["page_line"](desk) for desk in ["KREW", "QUBE"]}
summary_path = "PROME/state/levels_page/summary.csv"
with (ROOT / summary_path).open(newline="") as f:
    saved = [{k: r[k] for k in ["ticker", "view", "built"]} for r in csv.DictReader(f)]

inputs = [bond_path, page_path, summary_path, "AGENTS/KREW/INSTRUMENT_VIEW.md", "AGENTS/KREW/THESIS.md"]
print(json.dumps({
    "head": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
    "input_sha256": {s: hashlib.sha256((ROOT / s).read_bytes()).hexdigest() for s in inputs},
    "bond_pure_function_cases": cases,
    "current_page_line_results": views,
    "saved_summary": saved,
    "limits": "Pure-function probes and saved output only; no complete runner/build, live site, market source, or owner repair tested."
}, indent=2))
