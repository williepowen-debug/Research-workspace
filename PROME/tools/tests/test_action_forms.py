"""inbox_census.action_typed: the plain `ACTION <DESK>: <ask>` line. Temporary trees and plain strings only.
Acceptance: PROME/tools/tests/ACCEPTANCE_action_forms_2026-12-23.md (L1 to L8).
Tests:     PYTHONDONTWRITEBYTECODE=1 python3 -m unittest PROME/tools/tests/test_action_forms.py
Footprint: PYTHONDONTWRITEBYTECODE=1 python3 PROME/tools/tests/test_action_forms.py --footprint   (reads the live tree, writes nothing)
Follow-ups of 2026-12-24 (ACCEPTANCE_pmail_followups_2026-12-24.md, R4): class Followups; footprint: --footprint-followups
"""
import collections
import contextlib
import datetime as dt
import hashlib
import importlib.util
import io
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest import mock

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import inbox_census as ic  # noqa: E402
import pmail as pm  # noqa: E402

DESKS = {"PROME", "SAM", "HAWK", "VULCAN", "BRENT", "ZHAO", "WAL", "WALTER", "RED"}


# The action test as it stood before this repair (commit 3b360cc450), kept as the reference for L5 and L6.
def before(text, desk, lane, name=""):
    role = re.match(r"MSG-[A-Z0-9]+-\d{8}-\d+__([A-Z]+)__", name)
    if role:
        return role.group(1) == "ACTION"
    head = text[:4000]
    if not lane:
        return any(ic._asks(line) for line in head.splitlines())
    for line in head.splitlines()[:15]:
        if re.match(r"Role:\s*ACTION\b", line):
            return True
        if line.startswith("action:") and re.search(r"(?<![A-Za-z0-9_])" + re.escape(desk) + r"(?![A-Za-z0-9_])", line):
            return True
    return False


class ActionForms(unittest.TestCase):
    def setUp(self):
        p = mock.patch.object(ic, "known_desks", lambda repo=None: set(DESKS))
        p.start()
        self.addCleanup(p.stop)

    def check(self, want, *cases):
        for line, desk in cases:
            with self.subTest(line=line, desk=desk):
                self.assertIs(ic.action_typed(f"# Title\n\n{line}\n", desk, ""), want)

    def test_l1_named_desk_and_lists(self):
        self.check(True, ("ACTION PROME: register the row", "PROME"), ("ACTION PROME:", "PROME"),
                   ("ACTION (PROME): register", "PROME"), ("ACTION SAM (by 16:00 ET), HAWK: reply", "HAWK"),
                   ("ACTION RED, Hawk: reply", "HAWK"), ("ACTION PROME: nothing else moves; re-grade", "PROME"))
        for label in ("SAM, HAWK", "SAM and HAWK", "SAM / HAWK", "SAM/HAWK", "SAM, HAWK and VULCAN", "SAM HAWK", "SAM & HAWK"):
            self.check(True, (f"ACTION {label}: re-score", "SAM"), (f"ACTION {label}: re-score", "HAWK"))

    def test_l1_only_the_first_4000(self):
        self.assertFalse(ic.action_typed("x" * 4100 + "\nACTION SAM: late", "SAM", ""))

    def test_l2_another_desks_line(self):
        self.check(False, ("ACTION SAM: re-score", "HAWK"), ("ACTION SAM, HAWK and VULCAN: re-score", "BRENT"),
                   ("ACTION SAM AND HAWK: re-score", "BRENT"), ("ACTION (SAM, next session): re-score", "BRENT"),
                   ("ACTION WALTER: route it", "WAL"), ("ACTION WAL: read it", "WALTER"),
                   ("ACTION SAM (row WQ12): re-score", "BRENT"))
        self.check(True, ("ACTION SAM: re-score\nACTION HAWK: re-read", "HAWK"))
        self.check(False, ("ACTION SAM: re-score\nACTION HAWK: none", "HAWK"))

    def test_l3_doubt_counts(self):
        self.check(True, ("ACTION REQUIRED: reply", "SAM"), ("ACTION OWED: reply", "SAM"),
                   ("ACTION NEEDED BY FRIDAY: reply", "SAM"), ("ACTION (yours, next session): reply", "SAM"),
                   ("ACTION 1: reply", "SAM"), ("ACTION NEWDESK: reply", "SAM"),
                   ("ACTION HAWK, NEWDESK: reply", "SAM"), ("ACTION HAWK, ALL DESKS: reply", "SAM"))

    def test_l3_a_desk_in_a_remark_is_not_the_addressee(self):
        # found by the first live footprint: one packet in 43 inboxes, a real ask of each
        self.check(True, ("ACTION (at your next session; no session is opened for this packet alone unless PROME says so): do", "SAM"),
                   ("ACTION at your next session (your file; PROME never edits it): do", "SAM"))
        self.check(True, ("ACTION HAWK (KB row): do", "SAM"))  # an unknown word in capitals beside the name: doubt counts
        self.check(False, ("ACTION HAWK (row for NEWDESK): do", "SAM"), ("ACTION for HAWK/BRENT: do", "SAM"))

    def test_l3_unreadable_tree_counts(self):
        with mock.patch.object(ic, "known_desks", lambda repo=None: {"PROME"}):
            self.check(True, ("ACTION SAM: reply", "HAWK"))

    def test_l4_no_ask(self):
        self.check(False, ("ACTION PROME: none", "PROME"), ("ACTION BRENT: none owed", "BRENT"), ("ACTION SAM: n/a", "SAM"),
                   ("ACTION HAWK: no action", "HAWK"), ("ACTION ZHAO: nothing.", "ZHAO"),
                   ("ACTION REQUIRED: none", "SAM"), ("ACTION SAM (by 16:00): none", "SAM"))

    def test_l5_existing_forms_unchanged(self):
        lines = ["**ACTION SAM:** do", "**ACTION SAM:** none", "ACTION: do", "ACTION: none owed", "## ACTION", "## ACTION SAM: do",
                 "## Requested action", "**Ask:** do", "ACTIONABLE SAM: do", "ACTIONS SAM: do", "ACTION SAM do it", "plain"]
        for line in lines:
            for desk in ("SAM", "HAWK"):
                with self.subTest(line=line, desk=desk):
                    self.assertIs(ic.action_typed(line, desk, ""), before(line, desk, ""))
        self.check(True, ("**ACTION SAM:** do", "HAWK"), ("**ACTION SAM:** do\nACTION SAM: do", "HAWK"),
                   ("ACTION: none owed\nACTION HAWK: re-read", "HAWK"))

    def test_l5_names_and_lanes_unchanged(self):
        self.assertFalse(ic.action_typed("ACTION SAM: do", "SAM", "", "MSG-PROME-20261220-001__INFO__x.md"))
        self.assertTrue(ic.action_typed("ACTION SAM: none", "SAM", "", "MSG-PROME-20261220-001__ACTION__x.md"))
        self.assertFalse(ic.action_typed("ACTION SAM: do", "SAM", "WALTER"))
        self.assertTrue(ic.action_typed("Role: ACTION", "SAM", "WALTER"))
        self.assertTrue(ic.action_typed("action: SAM", "SAM", "WALTER"))
        self.assertFalse(ic.action_typed("action: SAM", "HAWK", "WALTER"))

    def test_l7_start_of_line_only(self):
        self.check(False, ("> ACTION SAM: do", "SAM"), ("- ACTION SAM: do", "SAM"), ("  ACTION SAM: do", "SAM"),
                   ("see the ACTION SAM: line", "SAM"))
        self.check(True, ("ACTION HAWK: none. ACTION SAM: do", "SAM"))  # R4.3, Amendment 1 of the 2026-12-24 follow-ups


class Followups(unittest.TestCase):
    """R4.1 to R4.4, with Amendment 1."""
    check = ActionForms.check

    def setUp(self):
        p = mock.patch.object(ic, "known_desks", lambda repo=None: DESKS | {"BOND"})
        p.start()
        self.addCleanup(p.stop)

    def test_r4_1_a_colon_in_a_bracketed_remark(self):
        for remark in ("(note: urgent)", "(at 16:00)", "[note: urgent]", "(note: see (a: b))", "(note: x) (row: 4)"):
            line = f"ACTION SAM {remark}, HAWK: re-read the row"
            self.check(True, (line, "SAM"), (line, "HAWK"))
            self.check(False, (line, "BOND"))
        self.check(False, ("ACTION SAM (at 16:00), HAWK: none", "HAWK"), ("ACTION SAM (note: urgent), HAWK: none", "HAWK"))

    def test_r4_1_unclosed_bracket_reads_as_before(self):
        self.check(True, ("ACTION SAM (note: urgent", "SAM"))
        self.check(False, ("ACTION SAM (note: urgent, HAWK: do", "BOND"), ("ACTION SAM (note: urgent) do it", "HAWK"))

    def test_r4_1_many_brackets_stay_quick(self):
        self.check(False, ("ACTION SAM " + "(a 1:2)" * 400, "HAWK"))

    def test_r4_2_other_words_after_a_known_desk_leave_doubt(self):
        for line in ("ACTION PROME and this desk: confirm", "ACTION SAM and all desks: re-check", "ACTION SAM (note: urgent) and all desks: do"):
            self.check(True, *((line, d) for d in ("SAM", "PROME", "HAWK", "BOND")))
        self.check(False, ("ACTION SAM and all desks: none", "HAWK"), ("ACTION SAM, Hawk: do", "BOND"),
                   ("ACTION SAM (and this row): do", "BOND"), ("ACTION (SAM, next session): do", "BOND"))

    def test_r4_3_each_label_on_the_line(self):
        for line in ("ACTION BOND: none required; the rates read is yours. ACTION HAWK: tradeability read",
                     "**ACTION BOND:** none. **ACTION HAWK:** read", "ACTION: none owed. ACTION HAWK: read", "## ACTION BOND: none; ACTION HAWK: read"):
            self.check(True, (line, "HAWK"))
            self.check(False, (line, "BOND"), (line, "SAM"))
        self.check(True, ("ACTION BOND: none; ACTION SAM: none; ACTION HAWK: read", "HAWK"))

    def test_r4_3_a_later_label_obeys_the_same_rule(self):
        first = "ACTION BOND: none; "
        self.check(True, (first + "ACTION SAM (note: urgent), HAWK: read", "HAWK"), (first + "ACTION SAM and all desks: read", "SAM"),
                   (first + "ACTION SAM, HAWK: read", "HAWK"))
        self.check(False, (first + "ACTION HAWK: none", "HAWK"), (first + "ACTION SAM (by 16:00): read", "HAWK"),
                   (first + "ACTION SAM and all desks: read", "HAWK"))      # F2: a later label counts only for a desk it names

    def test_f2_doubt_never_counts_for_a_later_label(self):
        prose = "ACTION BOND: none. See the ACTION HAWK line below: it is for them"
        timed = "ACTION BOND: none required; ACTION HAWK at next session: tradeability read"
        self.check(False, (prose, "BOND"), (prose, "SAM"), (timed, "BOND"), (timed, "SAM"),
                   ("ACTION BOND: none; ACTION NEWDESK: do", "BOND"), ("ACTION BOND: none; ACTION SAM (ref: L12): none", "SAM"),
                   ("ACTION BOND: none; ACTION HAWK at next session: none", "HAWK"),
                   # third read, row 1: an ordinary lower-case word is not the desk's name in a later label
                   ("ACTION RED: none. ACTION HAWK, red flag on KRE: read it", "RED"),
                   ("ACTION BOND: none. ACTION HAWK on the bond trade at the open: price it", "BOND"))
        self.check(True, (timed, "HAWK"), ("ACTION BOND and all desks: do", "HAWK"))        # the first label keeps its rules

    def test_r4_3_prose_stays_prose(self):
        self.check(False, ("see BOND's ACTION HAWK: line", "HAWK"), ("> ACTION BOND: none; ACTION HAWK: read", "HAWK"),
                   ("- ACTION BOND: none; ACTION HAWK: read", "HAWK"), ("ACTION BOND: none; no ACTION was needed: done", "HAWK"),
                   ("ACTION BOND: none; REACTION HAWK: x", "HAWK"))

    def test_r4_4_an_ask_seen_before_is_still_seen(self):
        self.check(True, ("ACTION SAM (note: urgent), HAWK: none", "SAM"), ("ACTION SAM (note: urgent): none", "SAM"))


class AskForm(unittest.TestCase):
    """R5.1 to R5.4 (ACCEPTANCE_pmail_followups_2026-12-24.md, Amendment 2)."""
    check = ActionForms.check
    setUp = Followups.setUp
    HAWK = ("**ASK HAWK, at your next session (the 12/29 wake, DOCKET line 1844, is soon enough), "
            "reply by packet to `PROME/inbox/`:**")

    def test_r5_1_forms(self):
        self.check(True, *((line, "SAM") for line in (
            "**ASK:** adopt or decline", "ASK: reply", "ASKS: reply", "**ASKS:** two", "## ASK: reply", "ASK SAM: reply", "**ASK (SAM):** read",
            "**ASK 1:** do", "ASK — SAM: do", "## ASK SAM: do", "**ASK:**", "**ASK:**\n\n1. re-date the row", "ASK SAM (note: urgent), HAWK: do")))
        self.check(True, (self.HAWK, "HAWK"), (self.HAWK + "\n\n1. Are the two series identical?", "HAWK"))
        self.assertFalse(ic.action_typed("x" * 4100 + "\nASK SAM: late", "SAM", ""))

    def test_r5_1_not_forms(self):
        self.check(False, *((line, "SAM") for line in (
            "ASKED: do", "ASKING: do", "**ASKED SAM:** do", "Ask: do", "ask: do", "**Ask:** do", "**Ask SAM:** do", "TASK: do", "ASK_SAM: do",
            "ASK SAM to do it", "## ASK", "### ASK: do")))

    def test_r5_2_no_ask(self):
        self.check(False, ("**ASK:** none", "SAM"), ("ASK PROME: none owed", "PROME"), ("**ASK (TERRY):** n/a", "TERRY"),
                   ("ASK: no action", "SAM"), ("## ASK: none", "SAM"), ("ASKS: nothing.", "SAM"))

    def test_f3_the_label_ends_outside_brackets(self):
        self.check(False, ("**ASK PROME (ref: L12):** none", "PROME"), ("ASK PROME [ref: L12]: none owed", "PROME"),
                   ("**ASK PROME (ref: L12):** do", "SAM"))
        self.check(True, ("**ASK PROME (ref: L12):** re-date the row", "PROME"), ("**ASK (ref: L12):** re-date the row", "SAM"),
                   ("ASK PROME (ref: L12 re-date the row", "PROME"),                       # unclosed: the plain reading
                   ("ACTION SAM (note: urgent): none", "SAM"))                             # ACTION keeps both readings

    def test_r5_3_whose(self):
        with mock.patch.object(ic, "known_desks", lambda repo=None: DESKS | {"TERRY"}):
            for line in ("**ASK (TERRY):** a tradeability read", "ASK TERRY: read", "**ASK TERRY:** read", "## ASK — TERRY: read"):
                self.check(True, (line, "TERRY"))
                self.check(False, (line, "PROME"))
        self.check(False, ("**ASK SAM (at 16:00), HAWK:** do", "BOND"))
        self.check(True, (self.HAWK, "PROME"), (self.HAWK, "SAM"), ("**ASK SAM and all desks:** do", "BOND"), ("ASK NEWDESK: do", "SAM"),
                   ("**ASK:** adopt or decline", "HAWK"), ("**ASK 1:** do", "HAWK"))

    def test_r5_4_overlap_starts_and_other_files(self):
        self.check(True, ("ACTION: none owed\n**ASK:** confirm the row", "SAM"), ("**ACTION SAM:** do\n**ASK:** none", "SAM"),
                   ("**ACTION HAWK:** do", "SAM"))                              # the bold ACTION form is as it was
        self.check(False, ("> **ASK:** do", "SAM"), ("- ASK SAM: do", "SAM"), (" ASK SAM: do", "SAM"), ("the ASK SAM: line", "SAM"),
                   ("ACTION: none owed\n**ASK:** none", "SAM"))
        self.assertFalse(ic.action_typed("**ASK:** do", "SAM", "WALTER"))
        self.assertFalse(ic.action_typed("**ASK:** do", "SAM", "", "MSG-PROME-20261220-001__INFO__x.md"))


class Trees(unittest.TestCase):
    def tree(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        root = Path(t.name)
        for desk in ("SAM", "HAWK", "BRENT"):
            box = root / "AGENTS" / desk / "inbox"
            box.mkdir(parents=True)
            (box / "2026-12-01_from-ZHAO_x.md").write_text("# X\n\nACTION SAM, HAWK: re-score\n", encoding="utf-8")
        (root / "AGENTS/NOINBOX").mkdir()
        return root

    def test_known_desks_need_an_inbox(self):
        root = self.tree()
        self.assertEqual(ic.known_desks(root), {"PROME", "SAM", "HAWK", "BRENT"})
        self.assertEqual(ic.known_desks(root / "absent"), {"PROME"})
        self.assertLessEqual({"PROME", "SAM", "HAWK", "BRENT"}, ic.known_desks())  # the live default resolves

    def test_r4_3_the_live_hans_packet(self):
        f = TOOLS.parents[1] / "AGENTS/TERRY/inbox/processed/2026-11-18_from-HANS_T16-ea-core-watch-fired.md"
        if not f.is_file():
            self.skipTest("the packet has moved")
        text = f.read_text(encoding="utf-8")
        self.assertTrue(ic.action_typed(text, "TERRY", "", f.name))
        self.assertFalse(ic.action_typed(text, "BOND", "", f.name))

    def test_r5_1_the_live_hawk_packet(self):
        name = "2026-12-24_from-PROME_n6-is-will-queue-981-two-questions.md"
        f = next((f for f in (TOOLS.parents[1] / "AGENTS/HAWK/inbox").rglob(name)), None)
        if f is None:
            self.skipTest("the packet has moved")
        self.assertTrue(ic.action_typed(f.read_text(encoding="utf-8"), "HAWK", "", name))

    def test_l2_l8_both_consumers_on_one_packet_in_three_inboxes(self):
        root = self.tree()
        digest = lambda: hashlib.sha256(b"".join(str(f).encode() + (f.read_bytes() if f.is_file() else b"")
                                                 for f in sorted(root.rglob("*")))).hexdigest()
        was = digest()
        recs, _ = pm.records(root)
        self.assertEqual({r["to"]: r["role"] for r in recs}, {"SAM": "ACTION", "HAWK": "ACTION", "BRENT": ""})
        got = {d: ic.desk_backlog(root, d, dt.date(2026, 12, 23), {})["action"] for d in ("SAM", "HAWK", "BRENT")}
        self.assertEqual(got, {"SAM": 1, "HAWK": 1, "BRENT": 0})
        with contextlib.redirect_stdout(io.StringIO()):
            pm.main(["box", "SAM", "--action", "--root", str(root)])
            ic.main(["SAM"])
        self.assertEqual(was, digest())


def footprint():
    """L6 and L7 on the live tree. Reads only."""
    import spawn_list as sl
    repo = TOOLS.parents[1]
    new, known = ic.action_typed, ic.known_desks()
    ups, downs, not_mine, shapes, beyond = [], [], [], collections.Counter(), collections.defaultdict(lambda: [0, set()])
    recs, _ = pm.records(repo)
    for r in recs:
        name = Path(r["path"]).name
        head = r["file"].read_bytes()[:6000].decode("utf-8", errors="replace")
        a, b = before(head, r["to"], r["lane"], name), new(head, r["to"], r["lane"], name)
        if b and not a:
            ups.append(r)
            line = next((x for x in head[:4000].splitlines() if ic._asks_desk(x, r["to"])), None)
            if line is None:  # an ASK form (2026-12-24, R5): --footprint-followups measures those
                shapes["ASK form"] += 1
                r["line"] = next(x for x in head[:4000].splitlines() if ic._asks_ask(x, r["to"]))
                continue
            label = ic._LABELLED.match(line).group(1)
            words, names = set(re.findall(r"[A-Za-z0-9_]+", label)), ic._addressees(label)
            who = "names this desk" if r["to"] in words else "mixed: a known desk and an unknown name" if names & known else "no known desk addressed"
            shapes[("parenthesis or dash" if label.lstrip()[:1] in "(—–-/" else "plain") + ", " + who] += 1
            r["line"] = line
        elif a and not b:
            downs.append(r)
        if r["lane"] or name.startswith("MSG-"):
            continue
        for x in head[:4000].splitlines():
            m = ic._LABELLED.match(x)
            if m and not b and not ic._NO_ASK.match(m.group(2).strip(" *")):
                not_mine.append((r["to"], m.group(1), r["path"]))
            kind = ("" if x.startswith(("ACTION",) + ic.ACTION_FORMS) and not re.search(r".\bACTION\s[A-Z]+:", x[12:]) else
                    "quote" if re.match(r"\s*>[\s>]*\**ACTION\s[^:]+:", x) else "bullet, plain" if re.match(r"\s*[-*+]\s+ACTION\s[^:]+:", x)
                    else "bullet, bold" if re.match(r"\s*[-*+]\s+\*\*ACTION\s[^:]+:", x)
                    else "indented" if re.match(r"\s+\**ACTION\s[^:]+:", x)
                    else "deeper heading or number" if re.match(r"(#+|\d+[.)])\s+\**ACTION\s[^:]+:", x)
                    else "mid-line, a known desk named" if any(set(re.findall(r"\w+", g)) & known for g in re.findall(r"(?<=.)\bACTION\s([^:*]{1,60}):", x)) else "")
            if kind:
                beyond[kind][0] += 1
                if not b:
                    beyond[kind][1].add(r["path"])
    print(f"mail files {len(recs)} · before ACTION {sum(before(r['file'].read_bytes()[:6000].decode('utf-8', errors='replace'), r['to'], r['lane'], Path(r['path']).name) for r in recs)}"
          f" · not-ACTION to ACTION {len(ups)} · ACTION to not-ACTION {len(downs)}")
    by = collections.Counter((r["to"], r["state"]) for r in ups)
    print("by desk (unfiled/filed): " + " · ".join(f"{d} {by[d, 'unfiled']}/{by[d, 'filed']}" for d in sorted({k[0] for k in by})))
    print(f"unfiled {sum(r['state'] == 'unfiled' for r in ups)} · filed {sum(r['state'] == 'filed' for r in ups)}")
    for k, v in shapes.most_common():
        print(f"  shape: {k}: {v}")
    print("UNFILED files that become ACTION:")
    for r in ups:
        if r["state"] == "unfiled":
            print(f"  {r['path']}  | {r['line'][:90]}")
    print(f"another desk's line only, not counted (L2): {len({x[2] for x in not_mine})} file(s)")
    for x in sorted({x[:2] for x in not_mine}):
        print(f"  {x[0]}: ACTION {x[1][:90]}")
    for k in ("quote", "bullet, plain", "bullet, bold", "indented", "deeper heading or number", "mid-line, a known desk named"):
        n, files = beyond[k]
        print(f"L7 {k}: {n} line(s); {len(files)} file(s) with one still read not-ACTION")
    today, log, live = dt.date.today(), ic.load_delivery(repo), sl.Liveness(None).last_self_commit
    roster = (repo / "PROME/ROSTER.md").read_text(encoding="utf-8")

    def counts(fn):
        ic.action_typed = fn
        try:
            desks = {d.name: (ic.desk_backlog(repo, d.name, today, log) or {}).get("action", 0) for d in sorted((repo / "AGENTS").iterdir()) if d.is_dir()}
            line = ic.owner_unconsumed(repo, today, live, roster, log)
            return desks, {h["desk"]: h["action"] for h in line["hits"]}, ic.render_owner_unconsumed(line)
        finally:
            ic.action_typed = new
    (d0, h0, s0), (d1, h1, s1) = counts(before), counts(new)
    print("aged ACTION, every desk with any (before>after): " + (" · ".join(f"{d} {d0[d]}>{d1[d]}" for d in d1 if d0[d] or d1[d]) or "none"))
    print("aged ACTION on the boot line's dark desks (before>after): " + (" · ".join(f"{d} {h0[d]}>{h1[d]}" for d in h1) or "no dark desk listed"))
    print("line before: " + s0 + "\nline after:  " + s1)
    return 0


BASE = "fb67e41e6e"  # the commit both tools stood at before the follow-ups


def old_module(name, **swap):
    """One tool as it stood at BASE, from git, in memory only."""
    import subprocess
    import types
    src = subprocess.run(["git", "show", f"{BASE}:PROME/tools/{name}.py"], capture_output=True, text=True, check=True, cwd=TOOLS).stdout
    mod = types.ModuleType(name)
    mod.__file__ = str(TOOLS / f"{name}.py")
    with mock.patch.dict(sys.modules, swap):
        exec(compile(src, f"{BASE}:{name}.py", "exec"), mod.__dict__)
    return mod


def followup_footprint():
    """R1.5, R2.5, R3.6, R4.5, R4.6 and R5.5 on the live tree, against both tools as they stood at BASE. Reads only."""
    import spawn_list as sl
    repo = TOOLS.parents[1]
    ic0 = old_module("inbox_census")
    pm0 = old_module("pmail", inbox_census=ic0)
    was = {r["path"]: r for r in pm0.records(repo)[0]}
    log, (roles, _, bad) = ic.load_delivery(repo), pm.delivery_log(repo)
    recs = [r for r in pm.records(repo, roles)[0] if r["path"] in was]
    key = lambda r: r["path"].replace("/processed/", "/")
    lane = [r for r in recs if r["lane"]]
    rows = [r for r in lane if key(r) in roles]
    print(f"F1 log rows with an unreadable stamp {bad} · lane files whose role comes from one {sum(roles[key(r)][0] is None for r in rows)}")
    moved = [r for r in lane if r["role"] != was[r["path"]]["role"]]
    print(f"R1.5 lane files {len(lane)} · with a log row {len(rows)} · role changed {len(moved)}")
    for (a, b, st), n in collections.Counter((was[r["path"]]["role"] or "none", r["role"] or "none", r["state"]) for r in moved).most_common():
        print(f"  {a} to {b}, {st}: {n}")
    print("  unfiled: " + ("; ".join(r["path"] for r in moved if r["state"] == "unfiled") or "no file"))
    print("  no log row, by lane and kind: " + str(dict(collections.Counter((r["lane"], r["kind"], r["state"]) for r in lane if key(r) not in roles))))

    names = collections.defaultdict(list)
    for r in recs:
        if r["kind"] != "signal":
            names[r["sender"], Path(r["path"]).name].append(r)
    split = [g for g in names.values() if pm.subjects_differ(g)]
    print(f"R2.5 merged packet rows marked 'subjects differ': {len(split)} of {sum(len(g) > 1 for g in names.values())} with more than one copy")
    print(f"  messages on the whole tree (before>after): {len(pm0.collapse(list(was.values())))}>{len(pm.collapse(recs))}")
    for g in split[:10]:
        for s in sorted({r["topic"] for r in g}):
            print("  " + next(f"{r['path']}  | {r['subject'][:90]}" for r in g if r["topic"] == s))

    cards = [r for r in lane if r["kind"] == "signal" and r["state"] == "unfiled"]
    per = collections.Counter(r["to"] for r in cards)
    done = collections.Counter(r["to"] for r in cards if r["logged"])
    print(f"R3.6 unfiled lane cards {len(cards)} · logged {sum(done.values())} · at desks with no board log {sum(not r['board'] for r in cards)}")
    print("  by desk (logged/unfiled): " + " · ".join(f"{d} {done[d]}/{per[d]}" for d in sorted(per)))
    print("  no board log, desks with lane mail: " + ", ".join(sorted({r["to"] for r in lane if not r["board"]})))

    known, ups, downs = ic.known_desks(), [], []
    asks, lost, ask_heading = [], [], []
    ask_form, no_ask_form = ic._asks_ask, lambda line, desk: False  # the code without R5: what stood after the second step
    none_then, shorthand = [], []
    for r in recs:
        name, head = Path(r["path"]).name, r["file"].read_bytes()[:6000].decode("utf-8", errors="replace")
        a, c = ic0.action_typed(head, r["to"], r["lane"], name), ic.action_typed(head, r["to"], r["lane"], name)
        with mock.patch.object(ic, "_asks_ask", no_ask_form):
            b = ic.action_typed(head, r["to"], r["lane"], name)
        (asks if c and not b else lost if b and not c else []).append(r)
        (ups if b and not a else downs if a and not b else []).append(r)
        if r["lane"] or name.startswith("MSG-"):
            continue
        for x in head[:4000].splitlines():
            if c and not b and "ask" not in r and ask_form(x, r["to"]):
                r["ask"] = x
            if not c and re.match(r"(\*\*|#+ )?ASKS?\b[^:]*$", x):
                ask_heading.append((r["state"], r["path"], x))
            if b and not a and "line" not in r and ic._asks_desk(x, r["to"]):
                r["line"] = x
            if not x.startswith(ic.ACTION_FORMS) and not ic._LABELLED.match(x):
                continue
            rest = x.partition(":")[2].strip(" *")
            if ic._NO_ASK.match(rest) and re.search(r"[.;,:]\s+\S", rest):
                none_then.append((r["path"], b, x))
            if any(w in known for w in re.findall(r"[;.]\s+\**([A-Z]{2,})\**\s*:", x)):
                shorthand.append((r["path"], b, x))
    print(f"R4.5 mail files {len(recs)} · not-ACTION to ACTION {len(ups)} · ACTION to not-ACTION {len(downs)}")
    by = collections.Counter((r["to"], r["state"]) for r in ups)
    print("  by desk (unfiled/filed): " + (" · ".join(f"{d} {by[d, 'unfiled']}/{by[d, 'filed']}" for d in sorted({k[0] for k in by})) or "none"))
    for r in sorted(ups, key=lambda r: r["state"], reverse=True):
        print(f"  {r['state']}  {r['path']}  | {r['line'][:150]}")
    for r in downs:
        print(f"  LOST  {r['path']}")
    today, live = dt.date.today(), sl.Liveness(None).last_self_commit
    roster = (repo / "PROME/ROSTER.md").read_text(encoding="utf-8")
    got = []
    for m, form in ((ic0, None), (ic, no_ask_form), (ic, ask_form)):
        if form:
            ic._asks_ask = form
        desks = {d.name: (m.desk_backlog(repo, d.name, today, log) or {}).get("action", 0) for d in sorted((repo / "AGENTS").iterdir()) if d.is_dir()}
        got.append((desks, m.render_owner_unconsumed(m.owner_unconsumed(repo, today, live, roster, log))))
    (d0, s0), (d1, s1), (d2, s2) = got
    print("  aged ACTION, every desk with any (before>after): " + (" · ".join(f"{d} {d0[d]}>{d1[d]}" for d in d1 if d0[d] or d1[d]) or "none"))
    print(f"  boot line text identical: {s0 == s1}\n  after: {s1}")
    print(f"R5.5 not-ACTION to ACTION {len(asks)} · ACTION to not-ACTION {len(lost)}")
    by = collections.Counter((r["to"], r["state"]) for r in asks)
    print(f"  unfiled {sum(r['state'] == 'unfiled' for r in asks)} · filed {sum(r['state'] == 'filed' for r in asks)}")
    print("  by desk (unfiled/filed): " + " · ".join(f"{d} {by[d, 'unfiled']}/{by[d, 'filed']}" for d in sorted({k[0] for k in by})))
    for r in asks:
        if r["state"] == "unfiled":
            print(f"  unfiled  {r['path']}  | {r['ask'][:150]}")
    print("  aged ACTION (before>after): " + " · ".join(f"{d} {d1[d]}>{d2[d]}" for d in d2 if d1[d] or d2[d]))
    print(f"  boot line text identical: {s1 == s2}\n  after: {s2}")
    print(f"  not a form, no colon after ASK, file reads not-ACTION: {len(ask_heading)} line(s) in {len({h[1] for h in ask_heading})} file(s), "
          f"unfiled {len({h[1] for h in ask_heading if h[0] == 'unfiled'})}")
    for h in ask_heading:
        if h[0] == "unfiled":
            print(f"    {h[1]}  | {h[2][:150]}")
    for title, hits in (("opens with none, then goes on (an upper bound: most only explain)", none_then), ("second addressee with no second ACTION word", shorthand)):
        print(f"R4.6 {title}: {len(hits)} line(s) in {len({h[0] for h in hits})} file(s), {len({h[0] for h in hits if not h[1]})} of the files read not-ACTION")
        for p, _, x in hits[:12]:
            print(f"  {p}  | {x[:200]}")
    return 0


if __name__ == "__main__":
    sys.exit(followup_footprint() if "--footprint-followups" in sys.argv else footprint() if "--footprint" in sys.argv else unittest.main())
