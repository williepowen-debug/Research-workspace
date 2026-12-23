"""pmail.py: index, mailbox view and search over inbox mail. Temporary trees only.
Acceptance: PROME/tools/tests/ACCEPTANCE_pmail_index_2026-12-23.md.
Run: PYTHONDONTWRITEBYTECODE=1 python3 -m unittest PROME/tools/tests/test_pmail.py
"""
import contextlib
import hashlib
import importlib.util
import io
from pathlib import Path
import tempfile
import unittest

TOOLS = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("pmail", TOOLS / "pmail.py")
pm = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pm)


def tree(test):
    t = tempfile.TemporaryDirectory()
    test.addCleanup(t.cleanup)
    root = Path(t.name)
    files = {
        "AGENTS/BRENT/inbox/2026-12-23_from-FALCON_basra-exports.md": "# Basra exports limited\n\nThree tankers hit; loading continues.\n",
        "AGENTS/BRENT/inbox/processed/2026-12-20_from-FALCON_older.md": "# Older note\n\nA tanker near Kharg.\n",
        "AGENTS/BRENT/inbox/WALTER/SIG-W-20261222-021.md": "# SIG-W-20261222-021 — Gulf shipping\nRole: INFO\n\nUKMTO adds a tanker strike.\n",
        "AGENTS/BRENT/inbox/WALTER/processed/SIG-W-20261201-003.md": "# SIG-W-20261201-003 — Rig count\n\nBaker Hughes rig count fell.\n",
        "AGENTS/BRENT/inbox/README.md": "scaffold\n",
        "AGENTS/BRENT/inbox/IMG_0001.PNG": "not text",
        "AGENTS/BRENT/inbox/notes-without-a-date.md": "no heading here\nsecond line\n",
        "AGENTS/TERRY/inbox/2026-12-23_from-PROME_RULING-wq958.md": "---\n# PROME -> TERRY: RULING\n\nThe card is rejected.\n",
        "AGENTS/TERRY/inbox/MSG-PROME-20260714-001__ACTION__x.md": "# Direct message\n",
        "AGENTS/NOINBOX/STATUS.md": "# no inbox here\n",
        "PROME/inbox/processed/2026-12-23_from-BOND_5y-tips-graded.md": "# The 5-year sale went well\n\nIndirect 72.31%.\n",
    }
    for rel, text in files.items():
        f = root / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text, encoding="utf-8")
    return root


def run(root, *argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        pm.main(list(argv) + ["--root", str(root)])
    return out.getvalue()


def digest(root):
    h = hashlib.sha256()
    for f in sorted(root.rglob("*")):
        h.update(str(f.relative_to(root)).encode())
        if f.is_file():
            h.update(f.read_bytes())
    return h.hexdigest()


class PmailTests(unittest.TestCase):
    def test_a1_a2_a3_every_mail_file_once_with_its_fields(self):
        root = tree(self)
        recs, skipped = pm.records(root)
        self.assertEqual(len(recs), 8)
        self.assertEqual(skipped, dict(scaffold=1, non_text=1, unreadable=0))
        by = {Path(r["path"]).name: r for r in recs}
        r = by["2026-12-23_from-FALCON_basra-exports.md"]
        self.assertEqual((str(r["date"]), r["to"], r["sender"], r["kind"], r["state"], r["subject"]),
                         ("2026-12-23", "BRENT", "FALCON", "packet", "unfiled", "Basra exports limited"))
        self.assertEqual((by["SIG-W-20261222-021.md"]["sender"], by["SIG-W-20261222-021.md"]["kind"],
                          by["SIG-W-20261222-021.md"]["lane"], str(by["SIG-W-20261222-021.md"]["date"])),
                         ("WALTER", "signal", "WALTER", "2026-12-22"))
        self.assertEqual(by["SIG-W-20261201-003.md"]["state"], "filed")
        self.assertEqual(by["2026-12-20_from-FALCON_older.md"]["state"], "filed")
        self.assertEqual((by["MSG-PROME-20260714-001__ACTION__x.md"]["sender"], by["MSG-PROME-20260714-001__ACTION__x.md"]["kind"]),
                         ("PROME", "direct"))
        odd = by["notes-without-a-date.md"]
        self.assertEqual((odd["date"], odd["sender"], odd["kind"], odd["subject"]), (None, "?", "other", "no heading here"))
        self.assertEqual(by["2026-12-23_from-PROME_RULING-wq958.md"]["subject"], "PROME -> TERRY: RULING")
        self.assertEqual(by["2026-12-23_from-BOND_5y-tips-graded.md"]["to"], "PROME")
        self.assertFalse(any("NOINBOX" in r["path"] for r in recs))

    def test_a4_box_and_sent(self):
        root = tree(self)
        box = run(root, "box", "brent")
        self.assertIn("BRENT's inbox, unfiled · 3 match(es)", box)
        self.assertNotIn("older.md", box)
        self.assertIn("  2026-12-23  FALCON → BRENT  [packet · unfiled]  Basra exports limited", box)
        self.assertIn("  undated     ? → BRENT  [other · unfiled]  no heading here", box)
        self.assertLess(box.index("basra-exports"), box.index("SIG-W-20261222-021"))   # newest first
        self.assertLess(box.index("SIG-W-20261222-021"), box.index("notes-without-a-date"))  # undated last
        self.assertIn("5 match(es)", run(root, "box", "BRENT", "--all"))
        sent = run(root, "sent", "FALCON")
        self.assertIn("sent by FALCON · 2 message(s) in 2 file(s)", sent)
        self.assertIn("1 message(s) in 1 file(s)", run(root, "sent", "FALCON", "--since", "2026-12-21"))

    def test_a5_search_terms_filters_and_the_count(self):
        root = tree(self)
        out = run(root, "search", "tanker")
        self.assertIn("3 message(s) in 3 file(s)", out)                       # two bodies and one card body
        self.assertIn("… Three tankers hit; loading continues.", out)
        self.assertIn("  2026-12-22  WALTER → BRENT  [signal · unfiled · INFO]  SIG-W-20261222-021 — Gulf shipping", out)
        self.assertIn("1 message(s) in 1 file(s)", run(root, "search", "TANKER", "kharg"))          # every term, case ignored
        self.assertIn("0 message(s) in 0 file(s)", run(root, "search", "tanker", "--subject-only"))
        self.assertIn("1 message(s) in 1 file(s)", run(root, "search", "rig", "count", "--subject-only"))
        self.assertIn("1 message(s) in 1 file(s)", run(root, "search", "tanker", "--from", "walter"))
        self.assertIn("2 message(s) in 2 file(s)", run(root, "search", "tanker", "--unfiled"))
        self.assertIn("1 message(s) in 1 file(s)", run(root, "search", "tanker", "--until", "2026-12-21"))
        self.assertIn("0 message(s) in 0 file(s)", run(root, "search", "tanker", "--to", "TERRY"))
        self.assertIn("1 message(s) in 1 file(s)", run(root, "search", "tanker", "--kind", "signal"))
        limited = run(root, "search", "tanker", "--limit", "1")
        self.assertIn("3 message(s) in 3 file(s), 1 shown", limited)
        self.assertEqual(limited.count(".md\n"), 1)
        self.assertIn("1 message(s) in 1 file(s)", run(root, "search", "wq958"))                     # file name counts

    def test_a6_read_only_and_tsv(self):
        root = tree(self)
        before = digest(root)
        for argv in (("box", "BRENT", "--all"), ("sent", "PROME"), ("search", "tanker"), ("stats",), ("search", "sale", "--tsv")):
            run(root, *argv)
        self.assertEqual(digest(root), before)
        tsv = run(root, "search", "sale", "--tsv").splitlines()
        self.assertEqual(tsv[0], "date\tfrom\tto\tkind\tstate\trole\tsubject\tpath")
        self.assertEqual(tsv[1].split("\t")[:5], ["2026-12-23", "BOND", "PROME", "packet", "filed"])
        self.assertIn("stats · 8 message(s) in 8 file(s)", run(root, "stats"))

    # Second part (B1 to B5): copies collapse, roles, new, between
    def more(self):
        root = tree(self)
        extra = {
            "AGENTS/FALCON/inbox/WALTER/SIG-W-20261222-021.md": "# SIG-W-20261222-021 — Gulf shipping\nRole: ACTION\n\nUKMTO adds a tanker strike.\n",
            "AGENTS/HAWK/inbox/WALTER/processed/SIG-W-20261222-021-handoff.md": "# SIG-W-20261222-021 — Gulf shipping\nRole: INFO\n\nUKMTO adds a tanker strike.\n",
            "AGENTS/FALCON/inbox/2026-12-22_from-BRENT_question-on-loadings.md": "# BRENT -> FALCON: a question\n\n**ACTION FALCON:** say which terminal.\n",
            "AGENTS/BRENT/inbox/2026-12-21_from-PROME_note.md": "# PROME -> BRENT: note\n\nACTION: none owed.\n",
            "AGENTS/BRENT/inbox/2026-12-24_from-TERRY_ask.md": "# TERRY -> BRENT: ask\n\n**ACTION BRENT:** price the spread.\n",
            "AGENTS/HAWK/inbox/2026-12-23_from-FALCON_basra-exports.md": "# Basra exports limited\n\nThree tankers hit; loading continues.\n",
        }
        for rel, text in extra.items():
            f = root / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(text, encoding="utf-8")
        return root

    def test_b1_copies_collapse_and_copies_flag(self):
        root = self.more()
        out = run(root, "search", "gulf", "shipping")
        self.assertIn("1 message(s) in 3 file(s)", out)
        self.assertIn("WALTER → BRENT, FALCON, HAWK  [signal · 3 copies, 2 unfiled · ACTION for FALCON]", out)
        self.assertIn("3 match(es)", run(root, "search", "gulf", "shipping", "--copies"))
        sent = run(root, "sent", "FALCON")
        self.assertIn("2 message(s) in 3 file(s)", sent)                      # one packet in two inboxes is one message
        self.assertIn("FALCON → BRENT, HAWK  [packet · 2 copies, 2 unfiled]", sent)
        self.assertIn("1 message(s) in 1 file(s)", run(root, "search", "rig", "count"))   # a single copy is not merged

    def test_b2_roles_action_first_and_filter(self):
        root = self.more()
        by = {r["path"]: r["role"] for r in pm.records(root)[0]}
        self.assertEqual(by["AGENTS/BRENT/inbox/2026-12-24_from-TERRY_ask.md"], "ACTION")
        self.assertEqual(by["AGENTS/BRENT/inbox/2026-12-21_from-PROME_note.md"], "")        # "ACTION: none owed" asks nothing
        self.assertEqual(by["AGENTS/BRENT/inbox/2026-12-23_from-FALCON_basra-exports.md"], "")
        self.assertEqual(by["AGENTS/BRENT/inbox/WALTER/SIG-W-20261222-021.md"], "INFO")
        self.assertEqual(by["AGENTS/FALCON/inbox/WALTER/SIG-W-20261222-021.md"], "ACTION")
        self.assertEqual(by["AGENTS/TERRY/inbox/MSG-PROME-20260714-001__ACTION__x.md"], "ACTION")
        box = run(root, "box", "BRENT")
        self.assertIn("[packet · unfiled · ACTION]  TERRY -> BRENT: ask", box)
        root2 = self.more()
        (root2 / "AGENTS/BRENT/inbox/2026-12-25_from-CORAL_fyi.md").write_text("# newer, no ask\n", encoding="utf-8")
        box = run(root2, "box", "BRENT")
        self.assertLess(box.index("TERRY -> BRENT: ask"), box.index("newer, no ask"))        # ACTION before a newer plain row
        only = run(root, "box", "BRENT", "--action")
        self.assertIn("1 match(es)", only)

    def test_b3_new_since_given_date_and_unknown_commit(self):
        root = self.more()
        out = run(root, "new", "BRENT", "--since", "2026-12-22")
        self.assertIn("new for BRENT, since 2026-12-22 (given) · 3 match(es)", out)
        self.assertLess(out.index("TERRY -> BRENT: ask"), out.index("Basra exports limited"))
        self.assertNotIn("PROME -> BRENT: note", out)                                        # dated 12/21
        self.assertIn("no inbox by that name", run(root, "new", "NOBODY", "--since", "2026-12-01"))
        old = pm.last_own_commit
        try:
            pm.last_own_commit = lambda desk: None
            out = run(root, "new", "BRENT")
            self.assertIn("last own commit UNKNOWN, so this is the whole unfiled inbox", out)
            self.assertIn("notes-without-a-date", out)
            pm.last_own_commit = lambda desk: "2026-12-23"
            out = run(root, "new", "BRENT")
            self.assertIn("dated on or after 2026-12-23, the day of BRENT's last own commit (day resolution", out)
            self.assertIn("2 match(es)", out)
        finally:
            pm.last_own_commit = old

    def test_b4_between_both_directions_oldest_first(self):
        root = self.more()
        out = run(root, "between", "falcon", "BRENT")
        self.assertIn("between FALCON and BRENT, oldest first · 3 match(es)", out)
        self.assertLess(out.index("Older note"), out.index("BRENT → FALCON"))
        self.assertLess(out.index("BRENT → FALCON"), out.index("Basra exports limited"))
        self.assertIn("  2026-12-22  BRENT → FALCON  [packet · unfiled · ACTION]  BRENT -> FALCON: a question", out)


if __name__ == "__main__":
    unittest.main()
