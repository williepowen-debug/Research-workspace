#!/usr/bin/env python3
"""OWED-45 part 2 -- an ORDINARY word inside a ledger row's facility NAME must not absorb a different strike.

Acceptance conditions (written before the code edit): ACCEPTANCE_OWED45_strike_feed_weak_match.md, Part 2 (AC-W8..W13).
Independent read that found the residual: PROME/reports/2026-11-29_fix-now-waves/OSPREY_FEED_REPAIR_READ.md (A1-A5, C2, D5).

Run (stdlib only, no network, never reads the live ledger, KB or feed dir; the live ledger of 2026-11-29 is a byte copy):
    python3 -B -m unittest AGENTS/OSPREY/scripts/tests/test_strike_feed_OWED45b.py -v
"""
import contextlib, csv, datetime as _dt, importlib.util, io, json, os, random, re, sys, tempfile, types, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import test_strike_feed_L624 as t624  # noqa: E402
from l1320_view import sv  # noqa: E402  L1320 re-pin: 'absorbs into X' now reads 'first hint STRONG names X' (see l1320_view.py)

MOD_PATH = t624.MOD_PATH
LIVE = os.path.join(HERE, "fixtures", "owed45b_ledger_live_2026-11-29.tsv")  # byte copy of STRIKES.tsv, 2026-11-29
D = _dt.date.fromisoformat
HDR = "strike_id\tDate\tc2\tc3\tFacility\tRegion\t" + "\t".join(f"c{i}" for i in range(6, 16)) + "\n"


def module():
    spec = importlib.util.spec_from_file_location("strike_feed_under_test_owed45b", MOD_PATH)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def row(sid, date, facility, region, notes="x"):
    return f"{sid}\t{date}\tx\tx\t{facility}\t{region}\t" + "\t".join("x" for _ in range(9)) + f"\t{notes}\n"


def small_ledger(m, rows, lexicon_text=None):
    with tempfile.TemporaryDirectory() as td:
        lp = os.path.join(td, "L.tsv")
        with open(lp, "w", encoding="utf-8") as f:
            f.write(HDR + "".join(rows))
        lex = []
        if lexicon_text is not None:
            kp = os.path.join(td, "KB.tsv")
            with open(kp, "w", encoding="utf-8") as f:
                f.write(lexicon_text)
            lex = [kp]
        return m.load_ledger(lp, lexicon_paths=lex)


def cand(title, date, summary=""):
    return {"title": title, "summary": summary, "date": D(date)}


def part1_rule(m, cand_, ledger):
    """Part 1 (commit 0d64dead68), re-stated: strong = a facility-name token shared, or >= 2 tokens shared;
    key (strong, len(shared)); weak best -> NONE. Used only to measure the direction of Part 2."""
    words = set(re.findall(m.CAND_RE, (cand_["title"] + " " + cand_["summary"][:600]).lower())) - m.STOP
    best = None
    for r in ledger:
        if abs((r["date"] - cand_["date"]).days) <= 1:
            sh = words & r["words"]
            if not sh:
                continue
            strong = bool(sh & r["name_words"]) or len(sh) >= 2
            key = (strong, len(sh))
            if best is None or key > best[0]:
                best = (key, r["id"])
    if not best:
        return "NONE"
    return best[1] if best[0][0] else "NONE"


# The reader's five live-ledger cases, verbatim (OSPREY_FEED_REPAIR_READ.md section 2a).
READER_A = [
    ("A1", "Ukrainian drones hit Astrakhan gas processing plant, fire reported", "2026-09-10", "RU-20260909-PUROVSKY-GCPP"),
    ("A2", "Drone strikes unnamed tanker in Sea of Azov", "2026-10-01", "RU-20260930-UNNAMED-VESSEL"),
    ("A3", "Russian missile hits commercial ship in Odesa port", "2026-09-24", "RU-20260923-CARGO-SHIP-RU"),
    ("A4", "Ukraine strikes Baltic Fleet patrol ship in Kaliningrad", "2026-08-13", "RU-20260812-SHESKHARIS-RESTRIKE"),
    ("A5", "Drones hit unidentified fuel depot in Bryansk", "2026-10-15", "RU-20261014-SARATOV-ENERGY-UNIDENTIFIED"),
]


class OWED45b(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m = module()
        cls.live, cls.st = cls.m.load_ledger(LIVE)
        cls.by_id = {r["id"]: r for r in cls.live}

    # ---- AC-W9: the reproduction -------------------------------------------------------------------------
    def test_AC_W9_reader_A1_to_A5_are_NONE_and_name_the_old_row(self):
        for tag, title, date, old in READER_A:
            with self.subTest(case=tag):
                self.assertEqual(part1_rule(self.m, cand(title, date), self.live), old, "fixture drift: Part 1 no longer absorbs this")
                r = sv(self.m, cand(title, date), self.live)
                self.assertEqual(r[0], "NONE", f"{tag} still absorbed into {r[0]} on {r[1]}")
                self.assertEqual(r[3], old, "the refused near-match is named (AC-W2)")

    # ---- AC-W8 / AC-W10: the property, over the whole live ledger, not a word list ---------------------------
    def test_AC_W8_no_ordinary_name_token_absorbs_alone_anywhere_on_the_live_ledger(self):
        ordinary = self.st["ordinary_name_tokens"]
        for w in ("unnamed", "processing", "commercial", "fleet", "unidentified"):
            self.assertIn(w, ordinary)
        self.assertGreater(len(ordinary), 5, "the property must reach words beyond the reader's five")
        n = 0
        for r in self.live:
            for w in sorted(r["name_words"] - r["ident"]):
                n += 1
                c = cand(f"Drones hit {w.capitalize()} site, officials say", r["date"].isoformat())
                with self.subTest(row=r["id"], word=w):
                    self.assertEqual(sv(self.m, c, self.live)[0], "NONE")
        self.assertGreater(n, 5)

    def test_AC_W8_two_ordinary_words_are_still_no_identity(self):
        c = cand("Gas Condensate Processing plant hit overnight", "2026-09-10")
        self.assertEqual(part1_rule(self.m, c, self.live), "RU-20260909-PUROVSKY-GCPP")
        self.assertEqual(sv(self.m, c, self.live)[0], "NONE")

    def test_AC_W10_a_sixth_word_the_code_has_never_seen(self):
        rows = [row("RU-20261201-QUARRY", "2026-12-01", "Quarry depot — fire after drone attack", "Zedland Oblast"),
                row("RU-20261120-OTHER", "2026-11-20", "Bravoport terminal", "Kappaville", notes="crews worked at a quarry nearby")]
        led, st = small_ledger(self.m, rows)
        self.assertIn("quarry", st["ordinary_name_tokens"])
        self.assertEqual(sv(self.m, cand("Drones hit Quarry site in Bryansk", "2026-12-01"), led)[:1], ("NONE",))
        # the boundary: if nothing we hold writes it in lower case, it is an identity (the declared blind spot) ...
        rows2 = [rows[0], row("RU-20261120-OTHER", "2026-11-20", "Bravoport terminal", "Kappaville")]
        led2, _ = small_ledger(self.m, rows2)
        self.assertEqual(sv(self.m, cand("Drones hit Quarry site in Bryansk", "2026-12-01"), led2)[0], "RU-20261201-QUARRY")
        # ... unless the candidate itself writes it in lower case (AC-W8 iii)
        r = sv(self.m, cand("Drones hit a quarry site in Bryansk", "2026-12-01"), led2)
        self.assertEqual((r[0], r[3]), ("NONE", "RU-20261201-QUARRY"))

    def test_AC_W8_lexicon_file_demotes_and_a_missing_one_is_reported(self):
        rows = [row("RU-20261201-ZC", "2026-12-01", "Zedcorp Consortium terminal — fire", "Zedland")]
        led, _ = small_ledger(self.m, rows)
        self.assertEqual(sv(self.m, cand("Drone hits Consortium berth", "2026-12-01"), led)[0], "RU-20261201-ZC")
        led, st = small_ledger(self.m, rows, lexicon_text="KB-1\tthe pipeline consortium said loadings resumed\n")
        self.assertEqual(sv(self.m, cand("Drone hits Consortium berth", "2026-12-01"), led)[0], "NONE")
        self.assertEqual(sv(self.m, cand("Drone hits Zedcorp berth", "2026-12-01"), led)[0], "RU-20261201-ZC")
        with tempfile.TemporaryDirectory() as td:
            lp = os.path.join(td, "L.tsv")
            with open(lp, "w", encoding="utf-8") as f:
                f.write(HDR + rows[0])
            _, st = self.m.load_ledger(lp, lexicon_paths=[os.path.join(td, "absent.tsv")])
        self.assertEqual(st["lexicon"], [])
        self.assertEqual(len(st["lexicon_missing"]), 1)

    def test_AC_W8_names_written_lower_case_in_urls_paths_and_quotes_stay_identities(self):
        notes = "see https://news.example/syzran-refinery-fire and domain/energy-strikes/syzran.md; token `syzran`; carrier 'syzran'"
        led, st = small_ledger(self.m, [row("RU-SYZ", "2026-09-15", "Syzran Oil Refinery (Rosneft)", "Samara Oblast", notes=notes)])
        self.assertNotIn("syzran", st["ordinary_name_tokens"])
        self.assertEqual(sv(self.m, cand("Drones hit Syzran refinery", "2026-09-16"), led)[0], "RU-SYZ")
        # but an ordinary lower-case use in prose does demote it
        led, _ = small_ledger(self.m, [row("RU-SYZ", "2026-09-15", "Syzran Oil Refinery (Rosneft)", "Samara Oblast", notes="the syzran unit")])
        self.assertEqual(sv(self.m, cand("Drones hit Syzran refinery", "2026-09-16"), led)[0], "NONE")

    def test_AC_W8_hyphen_compound_with_an_ordinary_part_is_ordinary(self):
        rows = [row("RU-LIB", "2026-10-28", "Liberian-flagged containership — hit", "Black Sea", notes="a tanker flagged in Liberia")]
        led, st = small_ledger(self.m, rows)
        self.assertIn("liberian-flagged", st["ordinary_name_tokens"])
        self.assertEqual(sv(self.m, cand("Drone hits Liberian-flagged bulk carrier off Odesa", "2026-10-28"), led)[0], "NONE")

    # ---- AC-W11: neighbours that must still pass --------------------------------------------------------------
    def test_AC_W11_true_duplicates_on_real_names_still_absorb(self):
        cases = [("Drones hit Purovsky plant in Yamal", "2026-09-09", "RU-20260909-PUROVSKY-GCPP"),
                 ("Tanker Armada Leader struck off Sochi", "2026-09-12", "RU-20260912-ARMADA-LEADER")]
        for title, date, sid in cases:
            with self.subTest(title=title):
                self.assertIn(sid, self.by_id)
                self.assertEqual(sv(self.m, cand(title, date), self.live)[0], sid)

    def test_AC_W11_every_identity_name_token_still_absorbs_into_a_row_that_carries_it(self):
        n = 0
        for r in self.live:
            for w in sorted(r["name_words"] & r["ident"]):
                n += 1
                c = cand(f"Drones hit {w.upper()} overnight", r["date"].isoformat())  # all caps, as D1
                with self.subTest(row=r["id"], word=w):
                    got = sv(self.m, c, self.live)[0]
                    self.assertIn(got, self.by_id, f"{w} no longer absorbs")
                    self.assertIn(w, self.by_id[got]["name_words"] & self.by_id[got]["ident"])
                    self.assertLessEqual(abs((self.by_id[got]["date"] - r["date"]).days), 1)
        self.assertGreater(n, 100)

    # ---- AC-W12: reader C2 --------------------------------------------------------------------------------------
    def test_AC_W12_reader_C2_facility_name_row_beats_two_prose_words_either_order(self):
        w2 = row("RU-W2", "2026-11-11", "Alpha port — fire near Zedland ferry pier at Kappaville", "Gulf of Zedland, Kappaville")
        s = row("RU-S", "2026-11-12", "Bravoport oil terminal", "Somewhere")
        c = cand("Drone strike on Bravoport oil terminal near Kappaville, Zedland coast", "2026-11-12")
        for order in ([w2, s], [s, w2]):
            with self.subTest(first=order[0][:5]):
                led, _ = small_ledger(self.m, order)
                self.assertEqual(sv(self.m, c, led)[0], "RU-S")
        # neighbour: with no name-row present, the two identity words still absorb (AC-W4 unchanged)
        led, _ = small_ledger(self.m, [w2])
        self.assertEqual(sv(self.m, c, led)[0], "RU-W2")

    # ---- AC-W13: reader D5 --------------------------------------------------------------------------------------
    def test_AC_W13_reader_D5_hyphen_glued_name_is_named_never_absorbed(self):
        led, _ = small_ledger(self.m, [row("RU-SYZ", "2026-09-15", "Syzran Oil Refinery", "Samara Oblast")])
        r = sv(self.m, cand("Drones hit Syzran-based refinery", "2026-09-16"), led)
        self.assertEqual((r[0], r[3]), ("NONE", "RU-SYZ"))
        r = sv(self.m, cand("Drones hit Syzran-based refinery in Samara", "2026-09-16"), led)  # part + region: still weak
        self.assertEqual((r[0], r[3]), ("NONE", "RU-SYZ"))

    # ---- AC-W6: direction against Part 1, deterministic fuzz on the live ledger ------------------------------
    def test_AC_W6_direction_against_part1_on_the_live_ledger(self):
        rng = random.Random(20261129)
        vocab = sorted({w for r in self.live for w in r["words"]})
        filler = ["drone", "strike", "fire", "overnight", "plant", "tanker", "depot", "officials"]
        dates = sorted({r["date"] for r in self.live})
        swaps = absorbed_to_none = 0
        for _ in range(6000):
            ws = [rng.choice(vocab) for _ in range(rng.randint(1, 4))] + rng.sample(filler, 2)
            ws = [w.capitalize() if rng.random() < 0.8 else w for w in ws]
            c = cand(" ".join(ws), (rng.choice(dates) + _dt.timedelta(days=rng.randint(-2, 2))).isoformat())
            old = part1_rule(self.m, c, self.live)
            new = sv(self.m, c, self.live)
            if old == "NONE":
                self.assertEqual(new[0], "NONE", f"NONE -> absorbed: {c}")
            elif new[0] == "NONE":
                absorbed_to_none += 1
            elif new[0] != old:
                swaps += 1
                nr, orow = self.by_id[new[0]], self.by_id[old]
                # the candidate's identity words: its tokens minus those it writes itself in lower case (AC-W8 iii)
                cw = set(re.findall(self.m.CAND_RE, c["title"].lower())) - self.m.ordinary_words(c["title"])
                self.assertTrue(cw & nr["name_words"] & nr["ident"], f"swap {old}->{new[0]} without a name match: {c}")
                # AC-W6: a swap only toward MORE identity evidence -- the old row had no facility-name identity match,
                # or fewer identity tokens shared (its lead came from ordinary words)
                self.assertTrue(not (cw & orow["name_words"] & orow["ident"]) or len(cw & nr["ident"]) > len(cw & orow["ident"]),
                                f"swap {old}->{new[0]} not toward more identity evidence: {c}")
        self.assertGreater(absorbed_to_none, 0)


class OWED45bEndToEnd(unittest.TestCase):
    def test_end_to_end_unnamed_tanker_is_NONE_named_in_MATCHES_and_header_lists_lexicon(self):
        m = module()

        class FixedDate(_dt.date):
            @classmethod
            def today(cls): return _dt.date.fromisoformat("2026-10-01")
        m.dt = types.SimpleNamespace(date=FixedDate, datetime=_dt.datetime, timedelta=_dt.timedelta)
        rss = ("<rss><channel><item><title>Drone strikes unnamed tanker in Sea of Azov</title><link>https://rss.example/a</link>"
               "<description>a tanker was hit</description><pubDate>Thu, 01 Oct 2026 08:00:00 +0000</pubDate></item></channel></rss>")
        m.fetch = lambda url, timeout=25: rss
        with tempfile.TemporaryDirectory() as td:
            lp = os.path.join(td, "STRIKES.tsv")
            with open(lp, "w", encoding="utf-8") as f:
                f.write(HDR + row("RU-20260930-UNNAMED-VESSEL", "2026-09-30", "Unnamed vessel — possibly an oil tanker", "Black Sea",
                                  notes="an unnamed hull"))
            kp = os.path.join(td, "KB.tsv")
            with open(kp, "w", encoding="utf-8") as f:
                f.write("KB-1\tx\n")
            cfg = {"sources": [{"id": "rss1", "kind": "rss", "url": "https://rss.example/feed"}], "days_back": 10, "ledger": lp,
                   "lexicon": [kp, os.path.join(td, "absent.tsv")], "out_dir": os.path.join(td, "feed"),
                   "context_tokens": ["drone", "strike"], "maritime_tokens": ["tanker"], "asset_tokens": ["tanker"], "place_tokens": []}
            cp = os.path.join(td, "cfg.json")
            with open(cp, "w", encoding="utf-8") as f:
                json.dump(cfg, f)
            argv, out = sys.argv, io.StringIO()
            sys.argv = ["strike_feed.py", "--config", cp]
            try:
                with contextlib.redirect_stdout(out):
                    self.assertEqual(m.main(), 0)
            finally:
                sys.argv = argv
            with open(os.path.join(td, "feed", "FEED_CANDIDATES_2026-10-01.tsv"), encoding="utf-8") as f:
                feed = list(csv.DictReader([ln for ln in f if not ln.startswith("#")], delimiter="\t"))
            with open(os.path.join(td, "feed", "HINTS_2026-10-01.tsv"), encoding="utf-8") as f:  # L1320: HINTS replaces MATCHES
                mt = f.read()
        self.assertEqual(len(feed), 1)
        self.assertEqual(feed[0]["ledger_match"], "NONE")
        self.assertIn("HINT RU-20260930-UNNAMED-VESSEL WEAK", feed[0]["hint"])   # L1320 re-pin (was the note)
        self.assertIn("HINT1_WEAK:RU-20260930-UNNAMED-VESSEL", mt)                # L1320 re-pin (was NOT_ABSORBED_WEAK)
        self.assertIn("facility-name tokens read as ORDINARY words", mt)
        self.assertIn("unnamed", mt.split("ORDINARY words")[1].split("\n")[0])
        self.assertIn("MISSING: ", mt)
        self.assertNotIn("MATCHED", out.getvalue())   # L1320 re-pin: no MATCHED count exists any more


if __name__ == "__main__":
    unittest.main()
