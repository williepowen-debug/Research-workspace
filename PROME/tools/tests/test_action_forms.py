"""inbox_census.action_typed: the plain `ACTION <DESK>: <ask>` line. Temporary trees and plain strings only.
Acceptance: PROME/tools/tests/ACCEPTANCE_action_forms_2026-12-23.md (L1 to L8).
Tests:     PYTHONDONTWRITEBYTECODE=1 python3 -m unittest PROME/tools/tests/test_action_forms.py
Footprint: PYTHONDONTWRITEBYTECODE=1 python3 PROME/tools/tests/test_action_forms.py --footprint   (reads the live tree, writes nothing)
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
                   ("see the ACTION SAM: line", "SAM"), ("ACTION HAWK: none. ACTION SAM: do", "SAM"))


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
            line = next(x for x in head[:4000].splitlines() if ic._asks_desk(x, r["to"]))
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


if __name__ == "__main__":
    sys.exit(footprint() if "--footprint" in sys.argv else unittest.main())
