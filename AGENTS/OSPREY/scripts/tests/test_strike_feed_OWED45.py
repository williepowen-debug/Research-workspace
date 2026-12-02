#!/usr/bin/env python3
"""OWED-45 (OWED-34's fourth residual) -- strike_feed.py weak-match repair: acceptance tests AC-W1..AC-W7.

Acceptance conditions (written before the code edit): ACCEPTANCE_OWED45_strike_feed_weak_match.md (same dir).

Run (stdlib only, no network, never reads the live ledger or feed dir; fixtures are dated extracts):
    python3 -B -m unittest AGENTS/OSPREY/scripts/tests/test_strike_feed_OWED45.py -v
Fails first against the released code (AC-W1, AC-W2, AC-W5 discriminate; AC-W3/W4 are must-still-pass pins):
    STRIKE_FEED_PATH=/path/to/old/strike_feed.py python3 -B -m unittest <this file>
"""
import csv, datetime as _dt, importlib.util, os, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import test_strike_feed_L624 as t624  # noqa: E402
from l1320_view import sv  # noqa: E402  L1320 re-pin: 'absorbs into X' now reads 'first hint STRONG names X' (see l1320_view.py)

MOD_PATH = t624.MOD_PATH
FIX_LEDGER = os.path.join(HERE, "fixtures", "owed45_ledger_2026-11-29.tsv")
FIX_REPLAY = os.path.join(HERE, "fixtures", "owed45_matches_replay.tsv")
D = _dt.date.fromisoformat


def module():
    spec = importlib.util.spec_from_file_location("strike_feed_under_test_owed45", MOD_PATH)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def result(m, ledger, title, carry, date):
    """Replay one candidate: its title plus the carrying tokens as the summary (the feed summaries were not kept).
    The stand-in summary spells each token as a name (capitalised), as an outlet does: since OWED-45 part 2 a word
    the CANDIDATE writes in lower case is read as an ordinary word (AC-W8 iii), so a lower-cased stand-in would
    test the harness, not the feed."""
    r = sv(m, {"title": title, "summary": " ".join(t.capitalize() for t in carry), "date": D(date)}, ledger)
    return r[0], (r[3] if len(r) > 3 else "")


def replay_rows():
    with open(FIX_REPLAY, encoding="utf-8") as f:
        return list(csv.DictReader([ln for ln in f if not ln.startswith("#")], delimiter="\t"))


# The false absorptions on record (title prefix, old row). Truth checked by hand at each headline 2026-11-29.
FALSE = [
    ("Ukrainian Drone Strike in Sochi Wounds 5", "RU-20260913-KOMYSH-UNNAMED"),
    ("Russia's largest oil refinery slammed by drones", "RU-20261111-UST-LUGA-PORT"),
    ("Finland Says It Detected Strike on Russian Warship", "RU-20261111-UST-LUGA-PORT"),
    ("Ukrainian Drones Kill 2 in Western Smolensk Region", "RU-20261111-UST-LUGA-PORT"),
    ("Annexed Crimea Begins Lifting Fuel Rationing", "RU-20261018-STPETERSBURG-PNT"),
]
# True matches the OLD rule still absorbs on today's ledger, carried by a facility-name token (AC-W3) or by two tokens
# (AC-W4): must still absorb, same row. (Syzran, Afipsky, Salavat, Slavneft-YANOS and Petersburg are NOT here: on the
# 2026-11-29 ledger each is carried by >= 4 rows, so the df rule makes them generic and the OLD rule matches nothing on
# them either -- ledger drift, not this repair; pinned in test_drift_most_struck_names_are_generic_today.)
MUST_ABSORB = [
    ("Ukraine strikes Russia's second-largest oil refinery", "RU-20261109-KIRISHI-KINEF"),
    ("Ukrainian Drone Attack Kills Woman, Sparks Fire at Leningrad Region Refinery", "RU-20261109-KIRISHI-KINEF"),
    ("Drones Strike Kaleykino Oil Pumping Station", "RU-20261119-KALEYKINO-LPDS"),
    ("Massive Ukrainian drone attack hit oil facility, bridge", "RU-20261018-RUCHYI-DEPOT"),
    ("Ukraine hits Russia's Gazpromneft-Moscow Oil Refinery", "RU-20260920-MOSCOW-REFINERY"),
    ("One Killed as Ukraine Strikes Refineries in Samara", "RU-20260922-KUIBYSHEV"),
    ("Largest oil facility in Moscow region erupts in flames", "RU-20261006-VOLODARSKAYA-LPDS"),
    ("Russian drone attack on Tanzania-flagged vessel", "RU-20260917-TANZANIA-CARGO"),
    ("Fire at oil pumping station in Russia", "RU-20261020-TAMBOV-NIKOLSKOYE-LPDS"),          # AC-W4 michurinsky,tambov
    ("Ukrainian Drone Strike Sparks Fire at Oil Transit Hub in Tambov", "RU-20261020-TAMBOV-NIKOLSKOYE-LPDS"),  # druzhba,tambov
    ("Drones strike merchant vessels in Black Sea off Bulgaria", "RU-20261006-BULGARIA-EEZ-RU"),  # AC-W4 bulgaria,marshall
]


def old_rule(m, ledger, title, carry, date):
    """The released rule, re-stated: any shared token, most shared wins, ties to ledger order (no strength test)."""
    import re
    words = set(re.findall(m.CAND_RE, (title + " " + " ".join(carry)).lower())) - m.STOP
    best = None
    for r in ledger:
        if abs((r["date"] - D(date)).days) <= 1:
            sh = words & r["words"]
            if sh and (best is None or len(sh) > best[1]):
                best = (r["id"], len(sh))
    return best[0] if best else "NONE"


class OWED45(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m = module()
        cls.ledger, _ = cls.m.load_ledger(FIX_LEDGER)
        cls.rows = replay_rows()

    def find(self, prefix, old):
        hits = [r for r in self.rows if r["title"].startswith(prefix) and r["old_match"] == old]
        self.assertTrue(hits, f"fixture lacks {prefix!r} -> {old}")
        return hits

    def test_AC_W1_W2_false_absorptions_are_not_absorbed_and_are_named(self):
        for prefix, old in FALSE:
            for r in self.find(prefix, old):
                with self.subTest(title=prefix, run=r["run_date"]):
                    match, weak = result(self.m, self.ledger, r["title"], r["carry"].split(","), r["pub_date"])
                    self.assertEqual(match, "NONE", f"{prefix} still absorbed into {match}")
                    self.assertEqual(weak, old, "the refused near-match must be named (AC-W2)")

    def test_AC_W3_W4_true_matches_still_absorb_into_the_same_row(self):
        for prefix, old in MUST_ABSORB:
            for r in self.find(prefix, old):
                with self.subTest(title=prefix, run=r["run_date"]):
                    match, _ = result(self.m, self.ledger, r["title"], r["carry"].split(","), r["pub_date"])
                    self.assertEqual(match, old)

    def test_AC_W6_direction_new_result_is_the_old_rows_or_NONE_on_the_same_ledger(self):
        changed = []
        for r in self.rows:
            carry = r["carry"].split(",")
            before = old_rule(self.m, self.ledger, r["title"], carry, r["pub_date"])
            match, weak = result(self.m, self.ledger, r["title"], carry, r["pub_date"])
            self.assertIn(match, (before, "NONE"), r["title"])
            if match != before:
                self.assertEqual(weak, before, "a refused match names the row the old rule chose")
                changed.append(r["title"][:50])
        # Pinned so a looser or tighter rule is noticed: 8 false rows caught (5 headlines) + 7 true rows that now
        # read NONE, the declared cost (Bulgaria live-blog x2, RIO on 'telegram' x2, Tambov live-blog, Volgograd on
        # 'southern', Nizhnekamsk). Makhachkala on 'caspian' is not counted: 'caspian' is already generic today.
        self.assertEqual(len(changed), 15, changed)

    def test_drift_most_struck_names_are_generic_today(self):
        _, st = self.m.load_ledger(FIX_LEDGER)
        for name in ("syzran", "afipsky", "salavat", "slavneft-yanos", "petersburg"):
            self.assertIn(name, st["generic"])

    def test_AC_W3_facility_name_token_absorbs_on_a_small_ledger(self):
        import io, os as _os
        with tempfile.TemporaryDirectory() as td:
            lp = _os.path.join(td, "L.tsv")
            with open(lp, "w", encoding="utf-8") as f:
                f.write("strike_id\tDate\tc2\tc3\tFacility\tRegion\t" + "\t".join(f"c{i}" for i in range(6, 16)) + "\n")
                f.write("RU-20260915-SYZRAN\t2026-09-15\tx\tx\tSyzran Oil Refinery (Rosneft)\tSamara Oblast\t" + "\t".join("x" for _ in range(10)) + "\n")
            led, _ = self.m.load_ledger(lp)
        self.assertEqual(result(self.m, led, "Ukrainian forces strike Russia's Syzran Oil Refinery", [], "2026-09-16")[0], "RU-20260915-SYZRAN")
        # neighbour: the same row reached only through its Region word is WEAK
        self.assertEqual(result(self.m, led, "Drone strike in Samara overnight", [], "2026-09-16"), ("NONE", "RU-20260915-SYZRAN"))

    def test_AC_W5_strong_row_beats_weak_row_whatever_the_order(self):
        def led(rows):
            return [{"id": i, "date": D("2026-11-11"), "words": set(w), "name_words": set(n), "facility": i} for i, w, n in rows]
        weak_row = ("A-WEAK", {"zedland"}, set())
        strong_row = ("B-STRONG", {"bravoport"}, {"bravoport"})
        cand = {"title": "Drone strike on Bravoport oil terminal in Zedland", "summary": "", "date": D("2026-11-12")}
        for order in ([weak_row, strong_row], [strong_row, weak_row]):
            with self.subTest(first=order[0][0]):
                self.assertEqual(sv(self.m, cand, led(order))[0], "B-STRONG")

    def test_name_head_keeps_aliases_and_cuts_prose(self):
        h = self.m.facility_head
        self.assertEqual(h("Kirishinefteorgsintez (KINEF), Kirishi — governor: drones struck"), "Kirishinefteorgsintez (KINEF), Kirishi")
        self.assertEqual(h("Slavneft-YANOS (Yaroslavl refinery / Slavneft-Yaroslavnefteorgsintez) - AVT-3 primary crude unit damaged"),
                         "Slavneft-YANOS (Yaroslavl refinery / Slavneft-Yaroslavnefteorgsintez)")
        self.assertEqual(h("Nizhnekamsk industrial cluster: Nizhnekamsk mayor says"), "Nizhnekamsk industrial cluster")
        self.assertEqual(h("Makhachkala Sea Commercial Port"), "Makhachkala Sea Commercial Port")  # no separator: whole cell
        self.assertEqual(h("Lukoil-Volgogradneftepererabotka (Volgograd refinery)"), "Lukoil-Volgogradneftepererabotka (Volgograd refinery)")  # hyphen inside a name is not a cut

    def test_end_to_end_weak_row_is_NONE_with_note_and_is_not_counted_as_matched(self):
        ledger_text = ("strike_id\tDate\tc2\tc3\tFacility\tRegion\t" + "\t".join(f"c{i}" for i in range(6, 16)) + "\n"
                       "RU-20261111-ALPHA-PORT\t2026-11-11\tx\tx\tAlpha port zone — fire at the NORTHERN PROCESSING cluster\tGulf of Zedland\t"
                       + "\t".join("x" for _ in range(10)) + "\n")
        rss = ("<rss><channel><item><title>Drone strike hits oil terminal; Zedland issues alert</title><link>https://rss.example/a</link>"
               "<description>port alert</description><pubDate>Thu, 12 Nov 2026 08:00:00 +0000</pubDate></item></channel></rss>")
        src = {"id": "rss1", "kind": "rss", "url": "https://rss.example/feed"}
        saved = t624.LEDGER
        t624.LEDGER = ledger_text
        try:
            rows, _, out = t624.run("2026-11-12", {"https://rss.example/feed": rss}, sources=(src,))
        finally:
            t624.LEDGER = saved
        r = t624.src_rows(rows, "rss1")
        self.assertEqual(len(r), 1)
        self.assertEqual(r[0]["ledger_match"], "NONE")
        # L1320 re-pin: the weak near-match moved from the note to the hint column; no MATCHED count exists any more
        self.assertIn("HINT RU-20261111-ALPHA-PORT WEAK", r[0]["hint"])
        self.assertIn("NONE=1 (of which hinted=1, STRONG first hint=0)", out)
        self.assertNotIn("MATCHED", out)


if __name__ == "__main__":
    unittest.main()
