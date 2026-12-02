#!/usr/bin/env python3
"""OWED-45 part 3 -- F7: one bad byte must not cost a whole run silently; F3: a lexicon written as a string is read.

Acceptance conditions (written before the code edit): ACCEPTANCE_OWED45_strike_feed_weak_match.md, Part 3 (AC-F7a..e).
Reader that found it: PROME/reports/2026-11-29_fix-now-waves/OSPREY_FEED_REPAIR_READ2.md (cases F1, F3, F4, F5, F7).

Run (stdlib only, no network, never reads the live ledger, KB or feed dir):
    python3 -B -m unittest AGENTS/OSPREY/scripts/tests/test_strike_feed_OWED45c.py -v
"""
import contextlib, csv, datetime as _dt, io, json, os, sys, tempfile, types, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import test_strike_feed_OWED45b as t45b  # noqa: E402

RUN = "2026-10-01"
RSS = ("<rss><channel><item><title>Drone strikes Consortium berth at Zedport</title><link>https://rss.example/a</link>"
       "<description>a tanker berth was hit</description><pubDate>Thu, 01 Oct 2026 08:00:00 +0000</pubDate></item></channel></rss>")
LEDGER_ROW = t45b.row("RU-ZC", "2026-09-30", "Zedcorp Consortium terminal", "Black Sea", notes="a berth")
KB_TEXT = "KB-1\tthe consortium of shippers said\n"


def run_main(td, cfg_obj=None, cfg_text=None, kb_bytes=None, ledger_bytes=None, argv_extra=()):
    """Build a temp config/ledger/KB, run the real main() with fetch and today injected. Return (rc, stdout, stderr, feed_dir)."""
    m = t45b.module()

    class FixedDate(_dt.date):
        @classmethod
        def today(cls): return _dt.date.fromisoformat(RUN)
    m.dt = types.SimpleNamespace(date=FixedDate, datetime=_dt.datetime, timedelta=_dt.timedelta)
    m.fetch = lambda url, timeout=25: RSS
    lp = os.path.join(td, "STRIKES.tsv")
    with open(lp, "wb") as f:
        f.write(ledger_bytes if ledger_bytes is not None else (t45b.HDR + LEDGER_ROW).encode("utf-8"))
    kp = os.path.join(td, "KB.tsv")
    with open(kp, "wb") as f:
        f.write(kb_bytes if kb_bytes is not None else KB_TEXT.encode("utf-8"))
    feed = os.path.join(td, "feed")
    if cfg_text is None:
        cfg = {"sources": [{"id": "rss1", "kind": "rss", "url": "https://rss.example/feed"}], "days_back": 10, "ledger": lp,
               "lexicon": [kp], "out_dir": feed, "context_tokens": ["drone", "strike"], "maritime_tokens": ["tanker"],
               "asset_tokens": ["tanker", "berth"], "place_tokens": []}
        if cfg_obj:
            cfg.update(cfg_obj(kp) if callable(cfg_obj) else cfg_obj)
        cfg_text = json.dumps(cfg)
    cp = os.path.join(td, "cfg.json")
    with open(cp, "w", encoding="utf-8") as f:
        f.write(cfg_text)
    argv, out, err = sys.argv, io.StringIO(), io.StringIO()
    sys.argv = ["strike_feed.py", "--config", cp, *argv_extra]
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = m.main()
    finally:
        sys.argv = argv
    return rc, out.getvalue(), err.getvalue(), feed, m


def read_feed(feed):
    with open(os.path.join(feed, f"FEED_CANDIDATES_{RUN}.tsv"), encoding="utf-8") as f:
        return list(csv.DictReader([ln for ln in f if not ln.startswith("#")], delimiter="\t"))


def read_matches(feed):
    with open(os.path.join(feed, f"HINTS_{RUN}.tsv"), encoding="utf-8") as f:  # L1320 re-pin: HINTS replaces MATCHES (same header lines)
        return f.read()


class OWED45c(unittest.TestCase):
    def test_AC_F7a_bad_kb_byte_keeps_the_run_and_is_named(self):
        with tempfile.TemporaryDirectory() as td:
            kb = b"KB-1\tthe consortium of shippers said \xff\xfe here\n"
            rc, out, err, feed, _ = run_main(td, kb_bytes=kb, argv_extra=("--quiet",))
            self.assertEqual(rc, 0)
            rows = read_feed(feed)
            mt = read_matches(feed)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["ledger_match"], "NONE")            # 'consortium' still read as ordinary: the rest of the KB survives
        self.assertIn("NOT VALID UTF-8, bytes replaced:", mt)
        self.assertIn("KB.tsv 2", mt)
        self.assertIn("not valid UTF-8 replaced", err)               # --quiet does not silence it
        self.assertEqual(out, "")

    def test_AC_F7a_declared_cost_a_split_word_can_regain_strength(self):
        with tempfile.TemporaryDirectory() as td:
            kb = b"KB-1\tthe conso\xffrtium of shippers said\n"      # the only lower-case 'consortium' is the broken one
            rc, _, err, feed, _ = run_main(td, kb_bytes=kb)
            self.assertEqual(rc, 0)
            rows = read_feed(feed)
            mt = read_matches(feed)
        # L1320 re-pin: the declared cost now shows as a STRONG first hint, never an absorption (the row stays NONE)
        self.assertEqual(rows[0]["ledger_match"], "NONE")
        self.assertIn("HINT RU-ZC STRONG", rows[0]["hint"])           # declared cost: Part 1 behaviour for that one word
        self.assertIn("NOT VALID UTF-8", mt)
        self.assertIn("WARNING", err)

    def test_AC_F7a_a_real_replacement_character_in_the_kb_is_not_counted_as_a_bad_byte(self):
        with tempfile.TemporaryDirectory() as td:
            kb = ("KB-1\tthe consortium � said\n").encode("utf-8")
            rc, _, err, feed, _ = run_main(td, kb_bytes=kb)
            self.assertEqual(rc, 0)
            mt = read_matches(feed)
        self.assertNotIn("NOT VALID UTF-8", mt)
        self.assertEqual(err, "")

    def test_AC_F7b_missing_lexicon_goes_to_stderr_even_quiet(self):
        with tempfile.TemporaryDirectory() as td:
            rc, out, err, feed, _ = run_main(td, cfg_obj=lambda kp: {"lexicon": [kp, os.path.join(td, "absent.tsv")]}, argv_extra=("--quiet",))
            self.assertEqual(rc, 0)
            mt = read_matches(feed)
        self.assertIn("MISSING: ", mt)
        self.assertIn("lexicon NOT read", err)
        self.assertIn("absent.tsv", err)

    def test_AC_F7c_bad_ledger_byte_exits_2_and_writes_a_dated_RUN_FAILED_tell(self):
        with tempfile.TemporaryDirectory() as td:
            led = (t45b.HDR + LEDGER_ROW).encode("utf-8") + b"\xff\n"
            rc, _, err, feed, m = run_main(td, ledger_bytes=led)
            self.assertEqual(rc, 2)
            rows = read_feed(feed)
            mt = read_matches(feed)
        self.assertEqual(len(rows), 1)
        self.assertTrue(rows[0]["title"].startswith("RUN_FAILED"))
        self.assertTrue(rows[0]["title"].startswith(m.NOT_READ_TITLES))
        self.assertIn("utf-8", rows[0]["note"].lower())
        self.assertIn("RUN_FAILED", mt.splitlines()[0])
        self.assertIn("cannot read config/ledger", err)

    def test_AC_F7c_failed_run_does_not_overwrite_an_earlier_good_run_today(self):
        with tempfile.TemporaryDirectory() as td:
            rc1, _, _, feed, _ = run_main(td)
            self.assertEqual(rc1, 0)
            good_feed, good_mt = read_feed(feed), read_matches(feed)
            led = (t45b.HDR + LEDGER_ROW).encode("utf-8") + b"\xff\n"
            rc2, _, err, _, _ = run_main(td, ledger_bytes=led)
            self.assertEqual(rc2, 2)
            self.assertEqual(read_feed(feed), good_feed)
            self.assertEqual(read_matches(feed), good_mt)
        self.assertIn("NOT overwritten", err)

    def test_AC_F7c_unreadable_config_writes_the_tell_to_the_default_dir(self):
        m = t45b.module()

        class FixedDate(_dt.date):
            @classmethod
            def today(cls): return _dt.date.fromisoformat(RUN)
        m.dt = types.SimpleNamespace(date=FixedDate, datetime=_dt.datetime, timedelta=_dt.timedelta)
        with tempfile.TemporaryDirectory() as td:
            m.ROOT = td                                              # never the live desk directory
            cp = os.path.join(td, "cfg.json")
            with open(cp, "w", encoding="utf-8") as f:
                f.write("{not json")
            argv, err = sys.argv, io.StringIO()
            sys.argv = ["strike_feed.py", "--config", cp]
            try:
                with contextlib.redirect_stderr(err):
                    rc = m.main()
            finally:
                sys.argv = argv
            self.assertEqual(rc, 2)
            fp = os.path.join(td, m.DEFAULT_OUT_DIR, f"FEED_CANDIDATES_{RUN}.tsv")
            self.assertTrue(os.path.exists(fp))
            with open(fp, encoding="utf-8") as f:
                self.assertIn("RUN_FAILED", f.read())

    def test_AC_F7d_lexicon_as_a_string_is_read(self):
        with tempfile.TemporaryDirectory() as td:
            rc, _, err, feed, _ = run_main(td, cfg_obj=lambda kp: {"lexicon": kp})
            self.assertEqual(rc, 0)
            rows = read_feed(feed)
            mt = read_matches(feed)
        self.assertEqual(rows[0]["ledger_match"], "NONE")            # the reader's F3: absorbed RU-ZC before the fix
        self.assertNotIn("MISSING", mt)
        self.assertEqual(err, "")

    def test_AC_F7d_other_non_list_lexicons_are_fatal_with_the_tell(self):
        for bad in (None, 123, [123]):
            with self.subTest(lexicon=bad):
                with tempfile.TemporaryDirectory() as td:
                    rc, _, err, feed, _ = run_main(td, cfg_obj={"lexicon": bad})
                    self.assertEqual(rc, 2)
                    rows = read_feed(feed)
                self.assertTrue(rows[0]["title"].startswith("RUN_FAILED"))
                self.assertIn("lexicon", err)

    def test_AC_F7e_clean_kb_output_has_no_warning_and_matches_part2_shape(self):
        with tempfile.TemporaryDirectory() as td:
            rc, out, err, feed, _ = run_main(td)
            self.assertEqual(rc, 0)
            rows = read_feed(feed)
            mt = read_matches(feed)
        self.assertEqual(err, "")
        self.assertEqual(rows[0]["ledger_match"], "NONE")
        self.assertIn("HINT RU-ZC WEAK", rows[0]["hint"])   # L1320 re-pin: the weak near-match moved from the note to the hint column
        self.assertNotIn("NOT VALID UTF-8", mt)
        self.assertNotIn("RUN_FAILED", mt)
        self.assertIn("NONE=1", out)


if __name__ == "__main__":
    unittest.main()
