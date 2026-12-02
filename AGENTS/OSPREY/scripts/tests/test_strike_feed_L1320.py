#!/usr/bin/env python3
"""DOCKET L1320 -- strike_feed.py WITHOUT ABSORPTION: acceptance tests AC-N1..AC-N7 (AC-N8 = the other five files).

Acceptance conditions (written before the code edit, committed alone first): ACCEPTANCE_L1320_strike_feed_no_absorption.md.
Old code for the side-by-side test: fixtures/strike_feed_pre_L1320_e9df7fe734.py (byte copy of the script at e9df7fe734).
Live ledger: fixtures/l1320_ledger_live_2026-12-01.tsv (byte copy of STRIKES.tsv at f1b73759d5).

Run (stdlib only, no network, never reads the live ledger, KB or feed dir):
    python3 -B -m unittest AGENTS/OSPREY/scripts/tests/test_strike_feed_L1320.py -v
Fails first against the released code:
    STRIKE_FEED_PATH=AGENTS/OSPREY/scripts/tests/fixtures/strike_feed_pre_L1320_e9df7fe734.py python3 -B -m unittest <this file>

READER: add your own counterexamples to READER_TITLES (title, ISO date[, summary]); each is run end to end through
main() on the live-ledger fixture and must come out as a NONE row (AC-N7).
"""
import contextlib, csv, datetime as _dt, email.utils, html, importlib.util, io, json, os, sys, tempfile, types, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import test_strike_feed_L624 as t624  # noqa: E402

MOD_PATH = t624.MOD_PATH
OLD_PATH = os.path.join(HERE, "fixtures", "strike_feed_pre_L1320_e9df7fe734.py")
LIVE = os.path.join(HERE, "fixtures", "l1320_ledger_live_2026-12-01.tsv")
REPLAY = os.path.join(HERE, "fixtures", "owed45_matches_replay.tsv")
CONFIG = os.path.join(os.path.dirname(HERE), "strike_feed_config.json")   # real keep-rule tokens (read-only)
RUN = "2026-12-01"
FEED_URL = "https://rss.example/feed"

# The independent reader's own titles go here: (title, "YYYY-MM-DD") or (title, "YYYY-MM-DD", summary).
READER_TITLES = []

# The author's two (AC-N7): a nationality adjective and a transliteration, each beside a same-day ledger row.
AUTHOR_TITLES = [
    ("Maltese-flagged tanker hit by drone off Bulgaria", "2026-10-13"),
    ("Drones hit Novoshakhtinskiy refinery in Rostov region, fire at storage tanks", "2026-11-28"),
]

# The six probes of the proposal (2026-11-30): three Gulf hits on their real dates, three moved beside ledger rows.
PROBES = [
    ("Tanker Leader struck by drone near Khasab, Oman", "2026-11-27", None),
    ("Saudi VLCC Dorra hit by projectile off Limah, Oman", "2026-11-28", None),
    ("Tug hit 10 nm NE of Dibba, UAE", "2026-11-28", None),
    ("Tanker Leader struck by drone near Khasab, Oman", "2026-09-12", "RU-20260912-ARMADA-LEADER"),
    ("Liberian-flagged tanker Leader hit by drone", "2026-09-13", "RU-20260912-ARMADA-LEADER"),
    ("Aframax tanker struck by drone off Novorossiysk", "2026-10-06", "RU-20261006-AFRAMAX-RIO-SOCHI"),
]
# Nurlino 11/30, the 49th committed absorption (MATCHES_2026-11-30.tsv), not in the 11/29 replay fixture.
NURLINO = ("Ukraine Strikes Nurlino Oil Pumping Station Near Ufa", "2026-11-29", ["nurlino"])


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def rss(items):
    """items: (title, iso_date, summary). One RSS document, items in the given order."""
    out = []
    for i, (t, d, s) in enumerate(items):
        dd = _dt.datetime.fromisoformat(d + "T08:00:00+00:00")
        out.append(f"<item><title>{html.escape(t)}</title><link>https://rss.example/{i}</link>"
                   f"<description>{html.escape(s)}</description><pubDate>{email.utils.format_datetime(dd)}</pubDate></item>")
    return "<rss><channel>" + "".join(out) + "</channel></rss>"


def run_main(items, path=None, ledger=LIVE, days=120, patch=None, keep_all=True):
    """Run main() on one injected RSS source. Returns (rc, feed_rows, hints_text or None, stdout, stderr, files, feed_text).
    keep_all (default): the keep rule is NOT under test here, so an asset token of one space keeps every item (the replayed
    summaries are stand-ins; the real summaries were not kept). keep_all=False uses the live config tokens."""
    m = load(path or MOD_PATH, "strike_feed_under_test_l1320")

    class FixedDate(_dt.date):
        @classmethod
        def today(cls): return _dt.date.fromisoformat(RUN)
    m.dt = types.SimpleNamespace(date=FixedDate, datetime=_dt.datetime, timedelta=_dt.timedelta)
    page = rss(items)
    m.fetch = lambda url, timeout=25: page
    if patch:
        patch(m)
    with open(CONFIG, encoding="utf-8") as f:
        real = json.load(f)
    with tempfile.TemporaryDirectory() as td:
        cfg = {"sources": [{"id": "rss1", "kind": "rss", "url": FEED_URL}], "days_back": days, "ledger": ledger,
               "out_dir": os.path.join(td, "feed")}
        for k in ("context_tokens", "maritime_tokens", "asset_tokens", "place_tokens"):
            cfg[k] = real[k]
        if keep_all:
            cfg["asset_tokens"] = real["asset_tokens"] + [" "]
        cp = os.path.join(td, "cfg.json")
        with open(cp, "w", encoding="utf-8") as f:
            json.dump(cfg, f)
        argv, out, err = sys.argv, io.StringIO(), io.StringIO()
        sys.argv = ["strike_feed.py", "--config", cp]
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                rc = m.main()
        finally:
            sys.argv = argv
        fd = os.path.join(td, "feed")
        files = sorted(os.listdir(fd))
        with open(os.path.join(fd, f"FEED_CANDIDATES_{RUN}.tsv"), encoding="utf-8") as f:
            text = f.read()
        rows = list(csv.DictReader([ln for ln in text.splitlines(True) if not ln.startswith("#")], delimiter="\t"))
        hp = os.path.join(fd, f"HINTS_{RUN}.tsv")
        hints = open(hp, encoding="utf-8").read() if os.path.exists(hp) else None
    return rc, rows, hints, out.getvalue(), err.getvalue(), files, text


def replay_items():
    with open(REPLAY, encoding="utf-8") as f:
        rows = list(csv.DictReader([ln for ln in f if not ln.startswith("#")], delimiter="\t"))
    # summary stand-in: the carrying tokens spelled as names, as in the OWED-45 harness (feed summaries were not kept)
    items = [(r["title"], r["pub_date"], " ".join(t.capitalize() for t in r["carry"].split(","))) for r in rows]
    items.append((NURLINO[0], NURLINO[1], " ".join(t.capitalize() for t in NURLINO[2])))
    return items, [r["old_match"] for r in rows] + ["RU-20261128-NURLINO-NPS"]


class AC_N1_N5_ReplayAndProbes(unittest.TestCase):
    def test_AC_N5_all_49_historical_absorptions_are_NONE_rows_none_missing(self):
        items, _ = replay_items()
        self.assertEqual(len(items), 49)
        rc, rows, hints, out, err, _, _ = run_main(items)
        self.assertEqual(rc, 0, err)
        self.assertEqual(len(rows), 49, "every replayed candidate must be a row (none dropped by the keep rule or the writer)")
        self.assertEqual([r["title"] for r in rows], [t for t, _, _ in items])
        for r in rows:
            with self.subTest(title=r["title"][:50], date=r["pub_date"]):
                self.assertEqual(r["ledger_match"], "NONE")
        self.assertIn("conservation OK: rss1 kept=49 written=49", out)

    def test_AC_N5_six_probes_are_NONE_and_the_counterfactuals_hint_the_row_that_used_to_absorb_them(self):
        rc, rows, hints, out, err, _, _ = run_main([(t, d, "") for t, d, _ in PROBES])
        self.assertEqual(rc, 0, err)
        self.assertEqual(len(rows), 6)
        for r, (t, d, want) in zip(rows, PROBES):
            with self.subTest(title=t, date=d):
                self.assertEqual(r["ledger_match"], "NONE")
                if want is None:
                    self.assertEqual(r["hint"], "", "on its real date the Gulf hit shares no token with a +/-1 day row")
                else:
                    self.assertTrue(r["hint"].startswith(f"HINT {want} "), r["hint"])

    def test_AC_N1_no_candidate_row_ever_carries_a_ledger_strike_id(self):
        items, _ = replay_items()
        led = load(MOD_PATH, "sf_ids").load_ledger(LIVE)[0]
        ids = {r["id"] for r in led}
        rc, rows, _, _, _, _, text = run_main(items + [(t, d, "") for t, d, _ in PROBES] + [(t, d, "") for t, d in AUTHOR_TITLES])
        self.assertEqual(rc, 0)
        for r in rows:
            self.assertIn(r["ledger_match"], ("NONE", "UNDATED"))
            self.assertNotIn(r["ledger_match"], ids)
        self.assertNotIn("MATCHED", text, "the word MATCHED appears nowhere in the FEED file (AC-N2)")

    def test_AC_N1_undated_candidate_is_an_UNDATED_row_without_hint(self):
        m = load(MOD_PATH, "sf_undated")
        led = m.load_ledger(LIVE)[0]
        self.assertEqual(m.diff({"title": "Tanker Leader struck", "summary": "", "date": None}, led), ("UNDATED", []))


class AC_N2_N3_HintsAndFile(unittest.TestCase):
    HDR = "strike_id\tDate\tc2\tc3\tFacility\tRegion\t" + "\t".join(f"c{i}" for i in range(6, 16)) + "\n"

    def ledger(self, td, rows):
        p = os.path.join(td, "L.tsv")
        with open(p, "w", encoding="utf-8") as f:
            f.write(self.HDR + "".join(f"{sid}\t{d}\tx\tx\t{fac}\t{reg}\t" + "\t".join("x" for _ in range(10)) + "\n" for sid, d, fac, reg in rows))
        return p

    def test_AC_N2_overlap_two_named_in_ranking_order_rest_counted_and_HINTS_rows(self):
        with tempfile.TemporaryDirectory() as td:
            lp = self.ledger(td, [("RU-A-WEAK", "2026-11-30", "Depot — north of Zedland", "Zedland"),
                                  ("RU-B-STRONG", "2026-11-30", "Bravoport oil terminal", "Qland"),
                                  ("RU-C-WEAK", "2026-11-30", "Pumping station — Zedland area", "Zedland")])
            rc, rows, hints, out, err, files, _ = run_main([("Drone strike on Bravoport oil terminal in Zedland", "2026-11-30", "")], ledger=lp)
        self.assertEqual(rc, 0, err)
        h = rows[0]["hint"]
        self.assertTrue(h.startswith("HINT RU-B-STRONG STRONG"), h)          # strong first whatever the ledger order
        self.assertIn("; HINT RU-A-WEAK WEAK", h)                            # then ledger order among equals
        self.assertIn("+1 more sharing row(s) not named", h)
        self.assertEqual(rows[0]["ledger_match"], "NONE")
        hl = [ln.split("\t") for ln in hints.splitlines() if not ln.startswith("#")]
        self.assertEqual(hl[0], ["run_date", "pub_date", "source", "title", "url", "ledger_match", "carrying_tokens", "ledger_facility"])
        self.assertEqual([x[5] for x in hl[1:]], ["HINT1_STRONG:RU-B-STRONG", "HINT2_WEAK:RU-A-WEAK"])
        self.assertIn(f"HINTS_{RUN}.tsv", files)
        self.assertNotIn(f"MATCHES_{RUN}.tsv", files, "AC-N3: MATCHES is no longer written")
        self.assertIn("NO ROW HERE IS AN ABSORPTION", hints)

    def test_AC_N2_strong_beats_weak_in_both_ledger_orders(self):
        for order in (0, 1):
            with tempfile.TemporaryDirectory() as td:
                rws = [("RU-A-WEAK", "2026-11-30", "Depot — north of Zedland", "Zedland"), ("RU-B-STRONG", "2026-11-30", "Bravoport oil terminal", "Qland")]
                lp = self.ledger(td, rws if order == 0 else rws[::-1])
                rc, rows, *_ = run_main([("Drone strike on Bravoport oil terminal in Zedland", "2026-11-30", "")], ledger=lp)
            with self.subTest(order=order):
                self.assertTrue(rows[0]["hint"].startswith("HINT RU-B-STRONG STRONG"))

    def test_AC_N2_no_sharing_row_means_empty_hint_and_no_HINTS_row(self):
        rc, rows, hints, *_ = run_main([("Tug hit 10 nm NE of Dibba, UAE", "2026-11-28", "")])
        self.assertEqual((rows[0]["ledger_match"], rows[0]["hint"]), ("NONE", ""))
        self.assertEqual(len([ln for ln in hints.splitlines() if not ln.startswith("#")]), 1)   # header only


class AC_N4_Conservation(unittest.TestCase):
    def test_live_keep_rule_drops_are_named_here_not_hidden(self):
        """Not a property of L1320 (filter recall is out of scope): pins how many of the probes and replayed titles the
        LIVE keep rule would drop, so the number is on the record. A dropped item is never a row and never counted kept."""
        rc, rows, *_ = run_main([(t, d, "") for t, d, _ in PROBES], keep_all=False)
        self.assertEqual(rc, 0)
        self.assertEqual(sorted(r["title"] for r in rows), sorted(PIN_LIVE_FILTER_PROBES_KEPT))

    def test_clean_run_prints_kept_and_written(self):
        rc, rows, _, out, *_ = run_main([(t, d, "") for t, d in AUTHOR_TITLES])
        self.assertEqual(rc, 0)
        self.assertIn("conservation OK: rss1 kept=2 written=2", out)

    def test_a_writer_that_drops_a_row_fails_the_run_loudly_at_the_artifact(self):
        def drop_last(m):
            real = m.write_feed
            m.write_feed = lambda path, rows, extra_header="": real(path, rows[:-1], extra_header)
        rc, rows, _, out, err, _, text = run_main([(t, d, "") for t, d in AUTHOR_TITLES], patch=drop_last)
        self.assertEqual(rc, 2)
        self.assertTrue(rows[0]["title"].startswith("RUN_FAILED (conservation: rss1: kept=2 written=1"), rows[0]["title"])
        self.assertTrue(text.startswith("# ⛔ RUN_FAILED"))
        self.assertIn("RUN_FAILED conservation check", err)

    def test_a_ranking_that_returns_a_strike_id_fails_the_run(self):
        def absorbing(m):
            m.diff = lambda cand, ledger: ("RU-20260912-ARMADA-LEADER", [])
        rc, rows, _, out, err, _, _ = run_main([("Tanker Leader struck by drone near Khasab, Oman", "2026-09-12", "")], patch=absorbing)
        self.assertEqual(rc, 2)
        self.assertIn("carries the ledger strike_id RU-20260912-ARMADA-LEADER", err)
        self.assertTrue(rows[0]["title"].startswith("RUN_FAILED"))

    def test_conservation_check_counts_from_disk_not_from_memory(self):
        m = load(MOD_PATH, "sf_cons")
        with tempfile.TemporaryDirectory() as td:
            p = os.path.join(td, "F.tsv")
            m.write_feed(p, [["d", "", "s1", "FETCH_FAILED", "", "", "", "x"], ["d", "", "s1", "t", "u", "", "NONE", "", ""]])
            self.assertEqual(m.conservation_check(p, {"s1": 1}, set()), ([], {"s1": 1}))
            self.assertEqual(m.conservation_check(p, {"s1": 2}, set())[0], ["s1: kept=2 written=1"])
            self.assertEqual(m.conservation_check(p, {}, set())[0], ["s1: kept=0 written=1"])


class AC_N6_OldAgainstNew(unittest.TestCase):
    def test_same_rows_same_order_only_absorptions_turn_NONE_and_first_hint_names_the_old_row(self):
        items, _ = replay_items()
        items = items + [(t, d, "") for t, d, _ in PROBES] + [(t, d, "") for t, d in AUTHOR_TITLES]
        rc_o, old, *_ = run_main(items, path=OLD_PATH)
        rc_n, new, *_ = run_main(items)
        self.assertEqual((rc_o, rc_n), (0, 0))
        self.assertEqual(len(old), len(new))
        absorbed = weak = 0
        for o, n in zip(old, new):
            with self.subTest(title=o["title"][:50]):
                for k in ("run_date", "pub_date", "source", "title", "url", "matched_tokens"):
                    self.assertEqual(o[k], n[k])
                if o["ledger_match"] not in ("NONE", "UNDATED"):
                    absorbed += 1
                    self.assertEqual(n["ledger_match"], "NONE")
                    self.assertTrue(n["hint"].startswith(f"HINT {o['ledger_match']} STRONG"), n["hint"])
                else:
                    self.assertEqual(n["ledger_match"], o["ledger_match"])
                    if o["note"].startswith("WEAK near-match NOT absorbed: "):
                        weak += 1
                        wid = o["note"].split(": ", 1)[1].split(" ", 1)[0]
                        self.assertTrue(n["hint"].startswith(f"HINT {wid} WEAK"), n["hint"])
                    else:
                        self.assertEqual(n["hint"], "")
        # Pinned so a change in the ranking is noticed (live ledger 2026-12-01, no KB lexicon in this harness):
        self.assertEqual((absorbed, weak), PIN_OLD_ABSORBED_WEAK, (absorbed, weak))


# The live keep rule keeps 4 of the 6 probe titles on the title alone: "Saudi VLCC Dorra hit by projectile" and "Tug hit 10 nm NE
# of Dibba" carry no keep token ("VLCC" is not "tanker"). Filter recall, out of scope (decision packet); pinned so it is on record.
PIN_LIVE_FILTER_PROBES_KEPT = ["Tanker Leader struck by drone near Khasab, Oman", "Tanker Leader struck by drone near Khasab, Oman",
                               "Liberian-flagged tanker Leader hit by drone", "Aframax tanker struck by drone off Novorossiysk"]
# 57 inputs (49 replay + 6 probes + 2 author), live ledger 2026-12-01, no KB lexicon: the old code absorbed 17 and named 18 WEAK.
PIN_OLD_ABSORBED_WEAK = (17, 18)


class AC_N7_ReaderAndAuthorTitles(unittest.TestCase):
    def test_every_reader_and_author_title_is_a_NONE_row(self):
        items = [(x[0], x[1], x[2] if len(x) > 2 else "") for x in READER_TITLES + AUTHOR_TITLES]
        rc, rows, *_ = run_main(items)
        self.assertEqual(rc, 0)
        self.assertEqual(len(rows), len(items), "a title the keep rule drops is a FILTER question (not in scope); name it")
        for r in rows:
            with self.subTest(title=r["title"]):
                self.assertEqual(r["ledger_match"], "NONE")


if __name__ == "__main__":
    unittest.main()
