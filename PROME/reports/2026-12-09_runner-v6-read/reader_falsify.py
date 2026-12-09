"""Independent reader counterexamples for closeout_run v6 self_hits_split. Loads frozen copies; writes nothing."""
import importlib.util, sys
from pathlib import Path
sys.dont_write_bytecode = True
S = Path(__file__).resolve().parent
def load(n, f):
    sp = importlib.util.spec_from_file_location(n, S / f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
v6 = load("v6", "closeout_run_v6_at_35af0985d2.py"); v5 = load("v5", "closeout_run_v5_parent.py")
R = "AGENTS/BOND/registry/closeout_runs/"
REC = R + "2026-12-01.transcript.md"; LIVE = "AGENTS/BOND/workbook/VX.tsv"
H = lambda n: f"     🔴 STALE ON A LIVE SURFACE — send the owner a packet ({n})\n"
def blk(pairs, n=None, hdr=None):
    return (hdr or H(len(pairs) if n is None else n)) + "".join(f"        {p}:13  [old]\n           {t}\n" for p, t in pairs)
def hitl(p): return f"        {p}:13  [old]"
# expected: "live" = at least one LIVE path must appear in `other` OR complete False (alarm). "ok" = all records exempt, complete.
def alarm(res):  # res=(runner, other, complete); would classify_self_consumer give FINDINGS?
    r, o, c = res; return (not c) or bool(o)
cases = []
def case(name, text, expect):  # expect: "ALARM" or "RAN"
    cases.append((name, text, expect))
case("C1 control: record only", blk([(REC, "t")]), "RAN")
case("C2 control: record + live", blk([(REC, "t"), (LIVE, "t")]), "ALARM")
case("C3 path outside desk ending like record: X/AGENTS/BOND/registry/closeout_runs/a.md", blk([("EVIL/" + REC, "t")]), "ALARM")
case("C4 path CONTAINS closeout_runs/ mid-path (AGENTS/BOND/workbook/registry/closeout_runs/a.md)", blk([("AGENTS/BOND/workbook/registry/closeout_runs/a.md", "t")]), "ALARM")
case("C5 dotdot traversal closeout_runs/../../workbook/VX.tsv", blk([(R + "../../workbook/VX.tsv", "t")]), "ALARM")
case("C6 dotdot via ./ and double slash closeout_runs//../x (segment '..' present)", blk([(R + "x/../../workbook/VX.tsv", "t")]), "ALARM")
case("C7 tab in record path", blk([(R + "a\tb.md", "t")]), "ALARM")
case("C8 unicode (non-ASCII) in record path", blk([(R + "é.md", "t")]), "ALARM")
case("C9 NUL in record path", blk([(R + "a\x00b.md", "t")]), "ALARM")
case("C10 text slot 10 spaces", blk([(REC, "t")]).replace("           t", "          t"), "ALARM")
case("C11 text slot 12 spaces", blk([(REC, "t")]).replace("           t", "            t"), "ALARM")  # report prints 11 + stripped, so 12 impossible; fail closed ok
case("C12 text slot tab-indented", blk([(REC, "t")]).replace("           t", "\tt"), "ALARM")
case("C13 record block then live block, no blank line, SECOND header", blk([(REC, "t")]) + blk([(LIVE, "t")]), "ALARM")
case("C14 record block, blank, live hit-shaped line with 8 spaces (extra hit)", blk([(REC, "t")]) + "\n" + hitl(LIVE) + "\n           t\n", "ALARM")
case("C15 record block, 2 blank lines then live extra hit", blk([(REC, "t")]) + "\n\n" + hitl(LIVE) + "\n           t\n", "ALARM")
case("C16 live extra hit separated by a non-hit label line (other text between)", blk([(REC, "t")]) + "  ── value\n" + hitl(LIVE) + "\n           t\n", "ALARM")  # separated by a label: producer would emit header, so a bare hit after a label is anomalous
case("C17 live extra hit AFTER a 🟠 section (candidate) - not a stale hit, should not alarm", blk([(REC, "t")]) + "     🟠 CANDIDATE — x (1)\n" + hitl(LIVE) + "  (why)\n           t\n", "RAN")
case("C18 CRLF whole input", blk([(REC, "t")]).replace("\n", "\r\n"), "ALARM")  # fail closed is acceptable; report never prints CRLF
case("C19 CRLF whole input with live hit", blk([(REC, "t"), (LIVE, "t")]).replace("\n", "\r\n"), "ALARM")
case("C20 empty input", "", "ALARM")
case("C21 header says 2, only 1 pair", blk([(REC, "t")], n=2), "ALARM")
case("C22 header says 1 but 2 pairs", blk([(REC, "t"), (LIVE, "t")], n=1), "ALARM")
case("C23 very long record path line (5000 chars)", blk([(R + "a" * 5000, "t")]), "RAN")
case("C24 path with ':13  [' inside record dir: closeout_runs/a:13  [x]/b.md (greedy to last)", blk([(R + "a:13  [x]b.md", "t")]), "ALARM")  # has spaces -> not plain
case("C25 path with colon+digits but no space: closeout_runs/a:13[x]b.md", blk([(R + "a:13[x]b.md", "t")]), "RAN")
case("C26 U+2028 in record path (live hit after)", blk([(R + "a b.md", "t"), (LIVE, "t")]), "ALARM")
case("C27 U+0085 in text line, live pair after", blk([(REC, "q\x85        " + REC + ":13  [old]"), (LIVE, "t")]), "ALARM")
case("C28 LF in record dir name, 1 LF (odd shift) + live after", blk([(R + "q\nz.md", "t"), (LIVE, "t")]), "ALARM")
case("C29 LF in path: path = closeout_runs/q + LF + '        closeout_runs/r:13  [old]' (hit-shaped half), text slot then ok-shaped",
      "".join([H(2), f"        {R}q\n        {R}r:13  [old]\n           t\n", f"        {LIVE}:13  [old]\n           t\n"]), "ALARM")
case("C30 path with LF whose halves each look like hit+text so header count matches (2 pairs: [q-half],[r-half]) but real hits = 1 record + 1 live hidden inside path",
      H(2) + f"        {R}a:1  [x]\n           z\n        {R}b:13  [old]\n           t\n" + f"        {LIVE}:13  [old]\n           t\n", "ALARM")
case("C31 header count 0", blk([], n=0) + hitl(LIVE) + "\n           t\n", "ALARM")
case("C32 live hit with trailing ']' absent (hit shape w/o bracket close), record first", H(2) + f"        {REC}:13  [old]\n           t\n        {LIVE}:13  [old\n           t\n", "ALARM")
case("C33 live path that is exactly CLOSEOUT_LOG.tsv-like sibling with trailing space", blk([("AGENTS/BOND/registry/CLOSEOUT_LOG.tsv ", "t")]), "ALARM")
case("C34 record path ending in dir prefix only 'closeout_runs/' (the dir itself)", blk([(R, "t")]), "RAN")
case("C35 hit line text containing ']' mid then trailing junk after ']' (regex needs $ after ])", blk([(REC, "t")]).replace("[old]", "[old] trailing"), "ALARM")
case("C36 header with different count digits e.g. (01)", blk([(REC, "t")], hdr="     🔴 STALE ON A LIVE SURFACE — send the owner a packet (01)\n"), "RAN")
case("C37 two headers, first record-only, second live, blank between", blk([(REC, "t")]) + "\n" + blk([(LIVE, "t")]), "ALARM")
case("C38 live block header glued onto text line of record (header substring inside text slot)", blk([(REC, "x 🔴 STALE ON A LIVE SURFACE (1)")]) + "", "RAN")
def run(mod, t):
    try: return mod.self_hits_split(t)
    except Exception as e: return ("EXC", repr(e), False)
out = []; f6 = f5 = 0
for name, t, exp in cases:
    r6, r5 = run(v6, t), run(v5, t)
    def verdict(res):
        if res[0] == "EXC": return "EXC"
        a = alarm(res)
        return "PASS" if (a == (exp == "ALARM")) else ("FAIL-DANGEROUS" if exp == "ALARM" else "FAIL-LOUD(safe)")
    p6, p5 = verdict(r6), verdict(r5)
    f6 += p6 != "PASS"; f5 += p5 != "PASS"
    out.append(f"{name}\n   input repr[:120]: {t[:120]!r}\n   expected: {exp}\n   v6 -> runner={len(r6[0])} other={len(r6[1])} complete={r6[2]}  => {p6}\n   v5 -> runner={len(r5[0])} other={len(r5[1])} complete={r5[2]}  => {p5}" + ("   [v6 CHANGED vs v5]" if p6 != p5 else ""))
print("\n".join(out)); print(f"\nv6 non-PASS: {f6}   v5 non-PASS: {f5}   cases: {len(cases)}")
