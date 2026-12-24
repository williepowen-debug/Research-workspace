"""Acceptance cases for tools/dispatch_card.py (Will 2026-11-16 19:21 ET). Every case runs in a temporary
repository root: no card, handoff or log row is ever written to the real BOARD or any desk."""
import contextlib, io, json, tempfile, unittest
from pathlib import Path
import dispatch_card as d

DESKS = ["CYPHER", "GIBBS", "CARL", "RED", "TERRY", "HENRY", "VIOLET", "CATO", "YEYOU", "BARON", "ATHENA"]
ROSTER = """# roster fixture
## ACTIVE (2)
### DOMAIN ACTIVE
| Agent | Domain |
|---|---|
| CYPHER | cyber |
| GIBBS | banks |
## TIER-2 — spawned as needed (1)
| HENRY | macro |
## DORMANT — revive only on explicit need (1)
| Agent | Domain | Why dormant |
|---|---|---|
| BARON | policy | dormant since 5/08 |
*(GIBBS moved dormant to ACTIVE; a mention outside the table is not a row.)*
## RETIRED — moved out of the live tree
**YEYOU** — RETIRED 2026-09-05. **GIBBS** named in passing here stays routable (live table wins).
## ARCHIVE SOURCES — do not launch (folder left in place)
ATHENA (reading / knowledge). *(VIOLET removed to ACTIVE)*
## SPECIAL
**CATO** — SPECIAL, without automatic launch or signal-routing eligibility.
**RAV** — reviewer.
"""

TAXONOMY = """# taxonomy fixture (same numbered-table form as design/CLUSTER_TAXONOMY.md)
| # | Cluster | Theme |
|---|---|---|
| 5 | **PC_STRESS** | private credit |
| 7 | **MISC** | singletons |
| 12 | **CLIMATE_MACRO** | climate |
PRIVATE_CREDIT and **GEOPOL_ENERGY** named in prose are not rows.
"""


def card(n=1, **kw):
    c = dict(id=f"SIG-W-20991231-{n:03d}", slug=f"fixture card {n} $2.6B loan", title=f"Fixture {n}: loan of $2.6B",
             body="**What.** A $1.5 billion facility at S+550; $0 position action.\n\nSecond paragraph.",
             source="test", origin=["test"], action=["CYPHER"], info=["GIBBS"], precedence="ROUTINE",
             signal_type="context", confidence=0.5, confidence_language="test", cluster="MISC", domain="TEST",
             entities=["X"], dispatch_note="test", route_origin="test", route_summary="test $0.8B")
    c.update(kw)
    return c


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        for x in DESKS:
            (self.root / "AGENTS" / x).mkdir(parents=True)
        (self.root / "AGENTS" / "WALTER" / "routed").mkdir(parents=True)
        (self.root / "BOARD").mkdir()
        (self.root / "PROME" / "inbox").mkdir(parents=True)
        (self.root / "PROME" / "ROSTER.md").write_text(ROSTER)
        (self.root / "AGENTS" / "WALTER" / "design").mkdir(parents=True)
        (self.root / d.TAXONOMY_REL).write_text(TAXONOMY)
        for f in ("route_log.tsv", "delivery_log.tsv"):
            (self.root / "AGENTS" / "WALTER" / "routed" / f).write_text("header\n")

    def tearDown(self):
        self.tmp.cleanup()

    def run_cards(self, cards, *extra):
        p = self.root / "cards.json"
        p.write_text(json.dumps(cards))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = d.main([str(p), "--root", str(self.root), *extra])
        return rc, out.getvalue()

    def files(self):
        return sorted(str(x.relative_to(self.root)) for x in self.root.rglob("*") if x.is_file() and x.name != "cards.json")

    def rows(self, name):
        return (self.root / "AGENTS/WALTER/routed" / name).read_text().splitlines()[1:]


class Dispatch(Base):
    def test_D1_card_handoffs_rows_and_bodies(self):
        rc, out = self.run_cards([card()])
        self.assertEqual(rc, 0, out)
        board = list((self.root / "BOARD").glob("SIG-W-20991231-001-*.md"))
        self.assertEqual(len(board), 1)
        text = board[0].read_text()
        self.assertIn("$1.5 billion", text)
        self.assertIn("$0 position action", text)
        for desk in ("CYPHER", "GIBBS"):
            h = (self.root / f"AGENTS/{desk}/inbox/WALTER/SIG-W-20991231-001.md").read_text()
            self.assertIn("Second paragraph.", h)
            self.assertIn("$1.5 billion", h)
        self.assertEqual(len(self.rows("delivery_log.tsv")), 2)
        self.assertEqual(len(self.rows("route_log.tsv")), 1)
        self.assertTrue(all(len(r.split("\t")) == 9 for r in self.rows("delivery_log.tsv")))

    def test_D2_pull_complete_and_board_only_rules_preserved(self):
        rc, out = self.run_cards([card(action=["RED", "TERRY"], info=["CARL", "PROME", "GIBBS"])])
        self.assertEqual(rc, 0, out)
        got = {r.split("\t")[2] + ":" + r.split("\t")[3] for r in self.rows("delivery_log.tsv")}
        self.assertEqual(got, {"RED:ACTION", "GIBBS:INFO"})
        self.assertFalse((self.root / "AGENTS/CARL/inbox").exists())
        self.assertFalse((self.root / "AGENTS/TERRY/inbox").exists())
        self.assertEqual(list((self.root / "PROME/inbox").iterdir()), [])

    def test_D3_prome_action_gets_a_packet_and_row(self):
        rc, out = self.run_cards([card(action=["PROME"], info=["VIOLET", "HENRY"])])
        self.assertEqual(rc, 0, out)
        pk = self.root / "PROME/inbox/2099-12-31_from-WALTER_SIG-W-20991231-001.md"
        self.assertIn("Role: ACTION", pk.read_text())
        prow = [r for r in self.rows("delivery_log.tsv") if r.split("\t")[2] == "PROME"]
        self.assertEqual(len(prow), 1)
        self.assertIn("board_scan rc 1 expected", prow[0])

    def test_D4_cato_refused_on_either_line_and_nothing_written(self):
        before = self.files()
        for kw in (dict(action=["CATO"]), dict(info=["GIBBS", "CATO"])):
            rc, out = self.run_cards([card(**kw)])
            self.assertEqual(rc, 2)
            self.assertIn("CATO", out)
            self.assertIn("never routed", out)
            self.assertEqual(self.files(), before)

    def test_D4b_roster_dormant_retired_archive_refused_live_names_pass(self):
        before = self.files()
        for desk in ("BARON", "YEYOU", "ATHENA"):
            rc, out = self.run_cards([card(info=["GIBBS", desk])])
            self.assertEqual(rc, 2, desk)
            self.assertIn(f"{desk} on INFO: never routed", out)
            self.assertEqual(self.files(), before)
        rc, out = self.run_cards([card(action=["GIBBS"], info=["VIOLET"])], "--check")
        self.assertEqual(rc, 0, out)

    def test_D4c_missing_or_headless_roster_fails_closed(self):
        before = self.files()
        r = self.root / "PROME" / "ROSTER.md"
        r.write_text(ROSTER.replace("## DORMANT", "## SLEEPING"))
        rc, out = self.run_cards([card()])
        self.assertEqual(rc, 2)
        self.assertIn("failed closed", out)
        r.unlink()
        rc, out = self.run_cards([card()])
        self.assertEqual(rc, 2)
        self.assertIn("ROSTER.md not found", out)
        self.assertEqual(self.files(), [f for f in before if f != "PROME/ROSTER.md"])

    def test_D5_missing_body_refused(self):
        before = self.files()
        for body in ("", "   \n", "# Heading only\n\n## another"):
            rc, out = self.run_cards([card(body=body)])
            self.assertEqual(rc, 2, body)
            self.assertIn("body is empty", out)
        self.assertEqual(self.files(), before)

    def test_D6_shell_damaged_dollar_text_refused(self):
        before = self.files()
        for kw in (dict(body="Raised .8B in notes."), dict(title="Loss of .5 billion"),
                   dict(body="price /bin/bash per share"), dict(route_summary="cut .25B")):
            rc, out = self.run_cards([card(**kw)])
            self.assertEqual(rc, 2, kw)
            self.assertIn("shell", out)
        self.assertEqual(self.files(), before)
        for ok in ("Raised $0.8B and 0.8B and 1.5 billion; $.", "S&P down 1.92%, VIX 23.02"):
            rc, out = self.run_cards([card(n=9, body=ok)], "--check")
            self.assertEqual(rc, 0, (ok, out))

    def test_D7_terry_info_unknown_desk_duplicate_refused(self):
        for kw in (dict(info=["TERRY"]), dict(action=["NOSUCHDESK"]), dict(action=["GIBBS"], info=["GIBBS"])):
            rc, _ = self.run_cards([card(**kw)])
            self.assertEqual(rc, 2, kw)

    def test_D8_one_bad_card_blocks_the_whole_batch(self):
        before = self.files()
        rc, out = self.run_cards([card(1), card(2, action=["CATO"])])
        self.assertEqual(rc, 2)
        self.assertEqual(self.files(), before)

    def test_D9_existing_card_or_handoff_refused(self):
        self.assertEqual(self.run_cards([card()])[0], 0)
        rc, out = self.run_cards([card(slug="other slug")])
        self.assertEqual(rc, 2)
        self.assertIn("already exists", out)

    def test_D10_check_mode_writes_nothing(self):
        before = self.files()
        rc, out = self.run_cards([card()], "--check")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.files(), before)

    def test_D11_post_write_body_check_catches_a_header_only_handoff(self):
        orig = d.Path.write_text

        def truncating(self, text, *a, **k):
            if "/inbox/" in str(self):
                text = text.split("\n\n", 1)[0] + "\n\n"
            return orig(self, text, *a, **k)
        with unittest.mock.patch.object(d.Path, "write_text", truncating):
            with self.assertRaises(RuntimeError):
                self.run_cards([card()])

    # D12 to D15: weekday refusal (PROME packet 2026-11-17 20:42 ET, WQ-713; live case SIG-W-20261117-014)
    def test_D12_wrong_weekday_refused_nothing_written(self):
        before = self.files()
        rc, out = self.run_cards([card(id="SIG-W-20261117-001", body="Published Thu 11/13; no card until today.")])
        self.assertEqual(rc, 2, out)
        self.assertIn("weekday mismatch", out)
        self.assertIn("Friday", out)
        self.assertEqual(self.files(), before)

    def test_D13_right_weekday_passes(self):
        rc, out = self.run_cards([card(id="SIG-W-20261117-001", title="Fed report Fri 11/13",
                                       body="Published Fri 2026-11-13; card Tue 11/17.")], "--check")
        self.assertEqual(rc, 0, out)

    def test_D14_override_with_reason_writes_and_records_it(self):
        reason = "quoted from the source's own mislabel, kept verbatim"
        rc, out = self.run_cards([card(id="SIG-W-20261117-001", body="The release said Thu 11/13.",
                                       weekday_override=reason)])
        self.assertEqual(rc, 0, out)
        self.assertIn("WEEKDAY OVERRIDDEN", out)
        text = next((self.root / "BOARD").glob("SIG-W-20261117-001-*.md")).read_text()
        self.assertIn(f'weekday_override: "{reason}"', text)

    def test_D15_override_without_a_reason_is_refused(self):
        rc, out = self.run_cards([card(id="SIG-W-20261117-001", body="Due Thu 11/13.", weekday_override="ok")])
        self.assertEqual(rc, 2, out)
        self.assertIn("weekday mismatch", out)


    def test_D16_doorbell_prompt_lists_action_without_a_row_and_never_refuses(self):
        reg = self.root / "AGENTS/WALTER/registry"
        reg.mkdir(parents=True)
        (reg / "DOORBELL_LOG.tsv").write_text(
            "# header\ndate\tdesk\tsig_id\treferent\n2099-12-31\tHENRY\tSIG-W-20991231-001\tNONE\n")
        for mode in (["--check"], []):
            rc, out = self.run_cards([card(action=["CYPHER", "HENRY"], info=["GIBBS"])], *mode)
            self.assertEqual(rc, 0, out)
            self.assertIn("DOORBELL PROMPT: 1 ACTION", out)
            self.assertIn("\tCYPHER\tSIG-W-20991231-001\t", out)
            self.assertNotIn("\tHENRY\t", out)   # has a row
            self.assertNotIn("\tGIBBS\t", out)   # INFO only

    def test_D17_doorbell_prompt_missing_log_says_unknown(self):
        rc, out = self.run_cards([card()], "--check")
        self.assertEqual(rc, 0, out)
        self.assertIn("rows for this batch are UNKNOWN", out)

    # 2026-12-09: the tool dropped corrects, kill_strings and corrects_direction from correction cards
    # (cards 20261208-020, -023, 20261209-013 had them inserted by hand; LAST_COMPLETION carry 3b).
    def correction(self, **kw):
        c = card(2, signal_type="correction", corrects=["SIG-W-20991231-001"],
                 kill_strings=["now a stop", "$2.6B"], corrects_direction="HOLDS claim leg — wording only")
        c.update(kw)
        return c

    def test_D18_correction_fields_reach_front_matter_and_index_parser(self):
        rc, out = self.run_cards([self.correction()])
        self.assertEqual(rc, 0, out)
        text = next((self.root / "BOARD").glob("SIG-W-20991231-002-*.md")).read_text()
        fm = text.split("\n---\n", 1)[0]
        self.assertIn('corrects: ["SIG-W-20991231-001"]', fm)
        self.assertIn('kill_strings: ["now a stop", "$2.6B"]', fm)
        self.assertIn('corrects_direction: "HOLDS claim leg — wording only"', fm)
        self.assertLess(fm.index("signal_type:"), fm.index("corrects:"))
        import importlib.util
        spec = importlib.util.spec_from_file_location("gbi", Path(__file__).with_name("gen_board_index.py"))
        gbi = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(gbi)
        parsed = gbi.parse_front(text)   # the index generator's own reader of the card
        self.assertNotIn(parsed.get("kill_strings", "").strip(), ("", "[]", '""', "''", "null", "~"))
        self.assertEqual(gbi.re.findall(r"SIG-W-\d{8}-\d{3}", parsed["corrects"]), ["SIG-W-20991231-001"])
        self.assertTrue(parsed["corrects_direction"].startswith('"HOLDS'))

    def test_D19_correction_without_kill_strings_or_corrects_refused(self):
        for kw, frag in ((dict(kill_strings=None), "needs kill_strings"), (dict(corrects=None), "needs corrects"),
                         (dict(kill_strings=[]), "non-empty list"), (dict(corrects=["SIG-W-20991231-002"]), "not another card"),
                         (dict(extra_fm={"kill_strings": ["x"]}), "both as a card key")):
            c = self.correction(**kw)
            for k in [k for k, v in kw.items() if v is None]:
                c.pop(k)
            rc, out = self.run_cards([c])
            self.assertEqual(rc, 2, (kw, out))
            self.assertIn(frag, out)
        self.assertEqual(list((self.root / "BOARD").glob("*.md")), [])

    def test_D19b_correction_title_with_another_type_refused(self):
        for kw in ({"title": "CORRECTION of 20991230-001: loan of $2.6B"}, {"slug": "CORRECTION-and-follow-up x"}):
            rc, out = self.run_cards([card(**kw)])
            self.assertEqual(rc, 2, out)
            self.assertIn("signal_type", out)
            self.assertEqual(list((self.root / "BOARD").glob("*.md")), [])
        rc, out = self.run_cards([card(title="Stocks enter a market correction, down 10%")])
        self.assertEqual(rc, 0, out)

    def test_D20_non_correction_card_unchanged_and_commit_paths_printed(self):
        rc, out = self.run_cards([card()])
        self.assertEqual(rc, 0, out)
        fm = next((self.root / "BOARD").glob("SIG-W-20991231-001-*.md")).read_text().split("\n---\n", 1)[0]
        self.assertNotIn("kill_strings", fm)
        self.assertNotIn("corrects", fm)
        self.assertIn("Commit paths (new files", out)
        self.assertIn("  AGENTS/CYPHER/inbox/WALTER/SIG-W-20991231-001.md", out)
        self.assertIn("  BOARD/SIG-W-20991231-001-", out)
        self.assertIn("AGENTS/WALTER/routed/route_log.tsv AGENTS/WALTER/routed/delivery_log.tsv BOARD/INDEX.md", out)

SMALL_BODY = """# Small items, fixture

All titles only: reported, page not read.

| # | Item | Source | Owner | Note |
|---|---|---|---|---|
| 1 | Alpha item | FT | GIBBS | a |
| 2 | Beta item | BBC | HENRY, VIOLET | b |
| 3 | Gamma item | FT | combo:none | c |
| 4 | Delta item | FT | VIOLET (GIBBS) | d |

Footer note for every desk."""


def small(n=1, **kw):
    base = dict(title=f"Small items fixture {n}", body=SMALL_BODY, action=["CYPHER"], info=["GIBBS", "HENRY", "VIOLET"])
    base.update(kw)
    return card(n, **base)


class SmallItems(Base):
    """WQ-849 E acceptance tests (CUTOVER.md, 'Item E, tests the card tool must pass')."""

    def handoff(self, desk, n=1):
        return (self.root / f"AGENTS/{desk}/inbox/WALTER/SIG-W-20991231-{n:03d}.md").read_text()

    def table_rows(self, text):
        return [ln for ln in text.splitlines() if ln.startswith("| ") and not ln.startswith("| #")]

    def test_E1_each_owner_gets_header_slice_line_and_only_its_rows(self):
        rc, out = self.run_cards([small()])
        self.assertEqual(rc, 0, out)
        g = self.handoff("GIBBS")
        self.assertIn("rows 2 of 4 (#1, #4); whole card at /BOARD/SIG-W-20991231-001-", g)
        self.assertIn("All titles only", g)
        self.assertIn("| # | Item | Source | Owner | Note |", g)
        self.assertIn("Footer note for every desk.", g)
        self.assertEqual([r.split("|")[1].strip() for r in self.table_rows(g)], ["1", "4"])
        self.assertEqual([r.split("|")[1].strip() for r in self.table_rows(self.handoff("HENRY"))], ["2"])

    def test_E2_row_for_two_owners_goes_to_both(self):
        rc, out = self.run_cards([small()])
        self.assertEqual(rc, 0, out)
        self.assertIn("Beta item", self.handoff("HENRY"))
        self.assertIn("Beta item", self.handoff("VIOLET"))
        self.assertIn("Delta item", self.handoff("GIBBS"))
        self.assertIn("Delta item", self.handoff("VIOLET"))

    def test_E3_combo_none_row_in_no_copy_and_on_board(self):
        rc, out = self.run_cards([small()])
        self.assertEqual(rc, 0, out)
        for desk in ("GIBBS", "HENRY", "VIOLET"):
            self.assertNotIn("Gamma item", self.handoff(desk))
        self.assertIn("Gamma item", next((self.root / "BOARD").glob("SIG-W-20991231-001-*.md")).read_text())

    def test_E4_action_recipient_gets_whole_card(self):
        rc, out = self.run_cards([small()])
        self.assertEqual(rc, 0, out)
        c = self.handoff("CYPHER")
        for item in ("Alpha", "Beta", "Gamma", "Delta"):
            self.assertIn(f"{item} item", c)
        self.assertNotIn("rows ", c.split("\n\n", 1)[1].splitlines()[0])

    def test_E5_union_of_copies_plus_none_rows_equals_board_rows(self):
        rc, out = self.run_cards([small(action=["TERRY"])])
        self.assertEqual(rc, 0, out)
        board = next((self.root / "BOARD").glob("SIG-W-20991231-001-*.md")).read_text()
        seen = set()
        for desk in ("GIBBS", "HENRY", "VIOLET"):
            seen |= set(self.table_rows(self.handoff(desk)))
        none_rows = {r for r in self.table_rows(board) if "combo:none" in r}
        self.assertEqual(seen | none_rows, set(self.table_rows(board)))

    def test_E6_ordinary_card_written_whole_to_every_recipient(self):
        rc, out = self.run_cards([card(body=SMALL_BODY)])
        self.assertEqual(rc, 0, out)
        for desk in ("CYPHER", "GIBBS"):
            self.assertIn("Gamma item", self.handoff(desk))
            self.assertNotIn("whole card at", self.handoff(desk))

    def test_E7_owner_not_on_recipient_lines_refuses_the_batch(self):
        rc, out = self.run_cards([card(2), small(info=["GIBBS", "HENRY"])])
        self.assertEqual(rc, 2, out)
        self.assertIn("names owner VIOLET, who is not on the action or info line", out)
        self.assertEqual(self.files(), ["AGENTS/WALTER/design/CLUSTER_TAXONOMY.md",
                                        "AGENTS/WALTER/routed/delivery_log.tsv", "AGENTS/WALTER/routed/route_log.tsv",
                                        "PROME/ROSTER.md"])

    def test_E8_unowned_row_and_missing_table_refuse(self):
        rc, out = self.run_cards([small(body=SMALL_BODY.replace("combo:none", "someone"))])
        self.assertEqual(rc, 2, out)
        self.assertIn("names no desk; name one or write combo:none", out)
        rc, out = self.run_cards([small(body="Small items with no table at all.")])
        self.assertEqual(rc, 2, out)
        self.assertIn("no table with an Owner column", out)
        rc, out = self.run_cards([small(body="Small items with no table at all.", small_items=False)])
        self.assertEqual(rc, 0, out)

    def test_E10_crlf_body_refused_before_anything_is_written(self):
        rc, out = self.run_cards([small(body=SMALL_BODY.replace("\n", "\r\n"))])
        self.assertEqual(rc, 2, out)
        self.assertIn("carriage return", out)
        self.assertEqual(self.files(), ["AGENTS/WALTER/design/CLUSTER_TAXONOMY.md",
                                        "AGENTS/WALTER/routed/delivery_log.tsv", "AGENTS/WALTER/routed/route_log.tsv",
                                        "PROME/ROSTER.md"])

    def test_E11_blank_line_inside_owner_table_refused(self):
        rc, out = self.run_cards([small(body=SMALL_BODY.replace("| 2 | Beta", "\n| 2 | Beta"))])
        self.assertEqual(rc, 2, out)
        self.assertIn("table line after the owner table ends", out)

    def test_E9_desk_with_no_rows_gets_whole_card(self):
        rc, out = self.run_cards([small(info=["GIBBS", "HENRY", "VIOLET", "CARL"])])
        self.assertEqual(rc, 0, out)  # CARL is INFO by BOARD: no copy at all
        rc, out = self.run_cards([small(2, info=["GIBBS", "HENRY", "VIOLET", "CYPHER"], action=["TERRY"])])
        self.assertEqual(rc, 0, out)  # CYPHER on INFO owns no row: whole card, no slice line
        c = self.handoff("CYPHER", 2)
        self.assertIn("Gamma item", c)
        self.assertNotIn("whole card at", c)


class SearchSummaryLabel(Base):
    """WILL_QUEUE 889 A (Will 2026-12-10 18:49 ET): an unlabelled search-summary figure is refused."""

    def test_S1_unlabelled_search_summary_figure_refused_nothing_written(self):
        before = self.files()
        rc, out = self.run_cards([card(body="| 1 | Citigroup IB revenue to fall about 10% y/y | search summaries of Reuters |")])
        self.assertEqual(rc, 2, out)
        self.assertIn("reported, page not read", out)
        self.assertEqual(self.files(), before)

    def test_S2_each_mark_form_refused(self):
        for body in ("Yen at 160.63 [S]", "Yen at 160.63 (S)", "Snippet: yen at 160.63", "A search summary gives 160.63"):
            rc, out = self.run_cards([card(body=body)], "--check")
            self.assertEqual(rc, 2, (body, out))

    def test_S3_labelled_line_passes(self):
        for body in ("Yen at 160.63 [S], reported, page not read", "Yen at 160.63 (search summary; page not read)",
                     "Yen at 160.63, snippet only", "| Yen 160.63 | Bloomberg | **S** only |",
                     "Statement: pause until Q1 2027 | S only; statement text not read |"):
            rc, out = self.run_cards([card(body=body)], "--check")
            self.assertEqual(rc, 0, (body, out))

    def test_S4_page_read_figure_and_figure_free_snippet_pass(self):
        for body in ("Yen at 160.63 [P]", "Ransomware at Finzly claimed | search snippet [S] |",
                     "Follows SIG-W-20261210-014 [S]", "| 3 | search run 14:30 ET [S] |"):
            rc, out = self.run_cards([card(body=body)], "--check")
            self.assertEqual(rc, 0, (body, out))

    def test_S5_date_counts_as_a_figure_and_title_is_checked(self):
        rc, out = self.run_cards([card(body="Thune cancelled a 12/7 procedural vote [S]")], "--check")
        self.assertEqual(rc, 2, out)
        rc, out = self.run_cards([card(title="Yen 160.63 per a search summary")], "--check")
        self.assertEqual(rc, 2, out)
        self.assertIn("title line 1", out)

    def test_S7_ordinary_words_do_not_pass_an_unlabelled_line(self):
        """PROME's reader on d5a1c523e0, blocking cases 1 to 4 (2026-12-10 18:57 ET)."""
        for body in ("The company reported revenue of $5B [S]", "Strike killed 12 people [S]",
                     "Oracle CDS 405 [S], rated by Moody's only", "Oracle CDS 405 [S]; downgrade rumour unverified",
                     "Claim, unverified: yen at 160.63 [S]", "Oracle CDS 405 [S]; not found elsewhere"):
            rc, out = self.run_cards([card(body=body)], "--check")
            self.assertEqual(rc, 2, (body, out))

    def test_S8_mark_variants_and_table_first_cell_refused(self):
        """Reader cautions 7 and 8, taken."""
        for body in ("Oracle CDS 405 {S}", "Oracle CDS 405 [ S ]", "Oracle CDS 405 [S1]", "Oracle CDS 405 ［S］",
                     "Oracle CDS 405 per a search result", "Oracle CDS 405, search-summarised",
                     "| 405 | Oracle CDS [S] |"):
            rc, out = self.run_cards([card(body=body)], "--check")
            self.assertEqual(rc, 2, (body, out))

    def test_S9_plural_s_and_word_marks_beside_P_pass(self):
        """Reader cautions 9 (plural half), 10 and 11, taken; a ticker '(S)' stays a mark (declined)."""
        for body in ("Bank(s) cut 50 jobs, per filing [P]", "Oracle CDS 405 [P]; search summaries had it wrong",
                     "Code snippet published 2026-12-10 [P]"):
            rc, out = self.run_cards([card(body=body)], "--check")
            self.assertEqual(rc, 0, (body, out))
        rc, out = self.run_cards([card(body="Oracle CDS 405 [P]; Moody's cut reported 12/7 [S]")], "--check")
        self.assertEqual(rc, 2, out)

    def test_S10_web_search_is_a_mark(self):
        """Second read item 7, taken: 'web search' / 'WebSearch' mark a line; beside a [P] they pass like other words."""
        for body in ("WebSearch results: CDS 405", "per web search: CDS 405", "Two web searches put CDS at 405", "web searching gives 405",
                     "CDS 405 (web-search)"):
            rc, out = self.run_cards([card(body=body)], "--check")
            self.assertEqual(rc, 2, (body, out))
        for body in ("per web search: CDS 405, reported, page not read", "CDS 405 per filing [P]; web search found more",
                     "A web search found no report of an outage"):
            rc, out = self.run_cards([card(body=body)], "--check")
            self.assertEqual(rc, 0, (body, out))

    def test_S11_honest_label_variants_pass(self):
        """Second read items 10 and 11, taken: hyphen, any space, 'yet', "wasn't", '[S] only' and 'S-only'."""
        for body in ("CDS 405 [S], page-not-read", "CDS 405 [S], page not yet read", "CDS 405 [S], page  not read",
                     "CDS 405 [S], page not read", "CDS 405 [S]; the page wasn't read", "CDS 405 [S]; page has not been read",
                     "CDS 405 [S] only", "CDS 405, S-only", "CDS 405 (S-only)", "CDS 405 {S} only", "Ransomware S-only, 12 firms"):
            rc, out = self.run_cards([card(body=body)], "--check")
            self.assertEqual(rc, 0, (body, out))
        for body in ("the U.S only added 50K jobs [S]", "Moody's only cut 12 [S]", "page read; CDS 405 [S]",
                     "CDS 405 [S]; pages not yet in the index"):
            rc, out = self.run_cards([card(body=body)], "--check")
            self.assertEqual(rc, 2, (body, out))

    def test_S6_one_unlabelled_card_blocks_the_batch(self):
        before = self.files()
        rc, out = self.run_cards([card(1), card(2, body="Oracle CDS 405 [S]")])
        self.assertEqual(rc, 2, out)
        self.assertEqual(self.files(), before)



class ClusterName(Base):
    """Will 2026-12-20 19:39 ET, ruling item 2: unknown cluster names and an unreadable or empty taxonomy are
    refused before any write, and one bad card leaves the whole batch unwritten."""

    def test_C1_valid_clusters_pass_and_write(self):
        rc, out = self.run_cards([card(1, cluster="PC_STRESS"), card(2, cluster="CLIMATE_MACRO")])
        self.assertEqual(rc, 0, out)
        self.assertEqual(len(list((self.root / "BOARD").glob("SIG-W-*.md"))), 2)

    def test_C2_unknown_names_refused(self):
        for bad in ("PRIVATE_CREDIT", "CLIMATE_PHYSICAL", "GEOPOL_ENERGY", "pc_stress", "MARKET_VOL", ""):
            rc, out = self.run_cards([card(cluster=bad)], "--check")
            self.assertEqual(rc, 2, bad)
            self.assertIn("is not a AGENTS/WALTER/design/CLUSTER_TAXONOMY.md cluster", out, bad)

    def test_C3_mixed_batch_leaves_everything_unwritten(self):
        before = self.files()
        rc, out = self.run_cards([card(1, cluster="PC_STRESS"), card(2, cluster="GEOPOL_ENERGY"),
                                  card(3, cluster="MISC")])
        self.assertEqual(rc, 2, out)
        self.assertIn("REFUSED, nothing written", out)
        self.assertIn("SIG-W-20991231-002: cluster 'GEOPOL_ENERGY'", out)
        self.assertNotIn("SIG-W-20991231-001: cluster", out)
        self.assertEqual(self.files(), before)
        self.assertEqual(self.rows("route_log.tsv"), [])
        self.assertEqual(self.rows("delivery_log.tsv"), [])

    def test_C4_missing_taxonomy_refuses_every_card(self):
        (self.root / d.TAXONOMY_REL).unlink()
        before = self.files()
        rc, out = self.run_cards([card(1), card(2)])
        self.assertEqual(rc, 2, out)
        self.assertEqual(out.count("taxonomy check failed closed"), 2)
        self.assertEqual(self.files(), before)

    def test_C5_empty_or_unparsed_taxonomy_refuses_every_card(self):
        for text in ("", "# no table\n| a | b |\n", "| 1 | MISC | not bold |\n"):
            (self.root / d.TAXONOMY_REL).write_text(text)
            before = self.files()
            rc, out = self.run_cards([card(1), card(2)], "--check")
            self.assertEqual(rc, 2, repr(text))
            self.assertIn("yields no cluster name", out)
            self.assertEqual(self.files(), before)

    def test_C6_unreadable_taxonomy_refuses(self):
        tax = self.root / d.TAXONOMY_REL
        tax.unlink()
        tax.mkdir()  # a directory at the path: not a readable file
        rc, out = self.run_cards([card()], "--check")
        self.assertEqual(rc, 2, out)
        self.assertIn("taxonomy check failed closed", out)

    def test_C7_plan_called_directly_with_empty_set_fails_closed(self):
        errs, _ = d.plan(card(), self.root, "test", set())
        self.assertTrue(any("taxonomy check failed closed" in e for e in errs))

    def test_C8_root_override_is_respected(self):
        # the fixture lacks AI_INFRA_CAPEX, which the live taxonomy has: the fixture root must decide
        rc, out = self.run_cards([card(cluster="AI_INFRA_CAPEX")], "--check")
        self.assertEqual(rc, 2, out)

    def test_C10_non_string_cluster_is_an_ordinary_refusal(self):
        before = self.files()
        for bad in (["PC_STRESS"], None, 5, {"x": 1}):
            rc, out = self.run_cards([card(1, cluster=bad), card(2)])
            self.assertEqual(rc, 2, repr(bad))
            self.assertIn("REFUSED, nothing written", out)
            self.assertEqual(self.files(), before)

    def test_C9_live_taxonomy_has_the_five_correction_targets(self):
        live = d.taxonomy_clusters(d.ROOT)
        self.assertTrue({"PC_STRESS", "CLIMATE_MACRO", "HYDROCARBON_INFRA"} <= live)
        self.assertFalse({"PRIVATE_CREDIT", "CLIMATE_PHYSICAL", "GEOPOL_ENERGY"} & live)


class RowCorrections(Base):
    """WQ-970: a correction to one row of a small-items card goes to the desks that held the row."""
    BODY = ("Intro.\n\n| # | Item | Owner |\n|---|---|---|\n| 1 | one | CYPHER |\n| 2 | two | CYPHER, GIBBS |\n"
            "| 3 | three | VIOLET |\n| 4 | four | combo:none |\n\nEnd.")

    def setUp(self):
        super().setUp()
        reg = self.root / "AGENTS" / "WALTER" / "registry"
        reg.mkdir(parents=True, exist_ok=True)
        self.reg = reg / "CORRECTIONS.tsv"
        self.reg.write_text("# note\n" + "\t".join(d.REGISTER_COLS) + "\n")

    def old(self, n=1, **kw):
        c = dict(title="Small items 1", body=self.BODY, action=[], info=["CYPHER", "GIBBS", "VIOLET", "RED", "PROME"])
        c.update(kw)
        rc, out = self.run_cards([card(n, **c)])
        self.assertEqual(rc, 0, out)

    def fix(self, rows, n=9, **kw):
        c = dict(signal_type="correction", corrects=["SIG-W-20991231-001"], kill_strings=["zzz"], action=[], info=[],
                 corrects_rows={"SIG-W-20991231-001": rows}, reported_by=[],
                 register=dict(summary="said 1; IS 2", direction="HOLDS"))
        if isinstance(rows, list):
            c["outside_text"] = {"SIG-W-20991231-001": "does not carry it"}
        c.update(kw)
        return self.run_cards([card(n, **c)])

    def refused(self, got, *words):
        self.assertEqual(got[0], 2, got[1])
        for w in words:
            self.assertIn(w, got[1])
        self.assertEqual(self.sent(), set())
        self.assertEqual(len(self.reg.read_text().splitlines()), 2)

    def edit(self, path, a, b):
        t = path.read_text()
        self.assertIn(a, t)
        path.write_text(t.replace(a, b, 1))

    def sent(self, n=9):
        return {x.name for x in (self.root / "AGENTS").iterdir()
                if (x / "inbox" / "WALTER" / f"SIG-W-20991231-{n:03d}.md").exists()}

    def ok(self, got, want):
        self.assertEqual(got[0], 0, got[1])
        self.assertEqual(self.sent(), set(want))
        row = self.reg.read_text().splitlines()[-1].split("\t")
        self.assertEqual(row[0], "COR-20991231-09")
        fm = next((self.root / "BOARD").glob("SIG-W-20991231-009-*")).read_text()
        info = json.loads(next(x for x in fm.splitlines() if x.startswith("info: "))[6:])
        action = json.loads(next(x for x in fm.splitlines() if x.startswith("action: "))[8:])
        self.assertEqual(set(row[3].split(",")), set(action) | set(info))
        self.assertEqual(set(row[3].split(",")) - {"RED", "PROME", "CARL", "TERRY"}, set(want))
        return fm

    def test_R1_row_held_by_one_desk(self):
        self.old()
        fm = self.ok(self.fix(["1"]), {"CYPHER"})
        self.assertIn('correction_delivery: "ROW-HOLDERS"', fm)

    def test_R2_row_with_two_owners(self):
        self.old()
        self.ok(self.fix(["2"]), {"CYPHER", "GIBBS"})

    def test_R3_action_recipient_of_corrected_card_included(self):
        self.old(action=["HENRY"])
        self.ok(self.fix(["1"]), {"CYPHER", "HENRY"})

    def test_R4_info_desk_with_whole_card_included(self):
        self.old(info=["CYPHER", "GIBBS", "VIOLET", "HENRY"])
        self.ok(self.fix(["1"]), {"CYPHER", "HENRY"})

    def test_R5_card_from_before_slicing_goes_wide(self):
        self.old()
        log = self.root / "AGENTS" / "WALTER" / "routed" / "delivery_log.tsv"
        log.write_text(log.read_text().replace(" Small-items slice.", ""))
        self.assertIn("WIDE", self.ok(self.fix(["1"]), {"CYPHER", "GIBBS", "VIOLET"}))

    def test_R6_one_hand_made_copy_goes_wide(self):
        self.old()
        log = self.root / "AGENTS" / "WALTER" / "routed" / "delivery_log.tsv"
        log.write_text(log.read_text().replace(" Small-items slice.", "", 1))
        self.assertIn("WIDE", self.ok(self.fix(["1"]), {"CYPHER", "GIBBS", "VIOLET"}))

    def test_R7_two_rows_is_the_union(self):
        self.old()
        self.ok(self.fix(["1", "3"]), {"CYPHER", "VIOLET"})

    def test_R8_reporter_included_and_text_outside_table_is_wide(self):
        self.old()
        self.ok(self.fix(["1"], reported_by=["HENRY"]), {"CYPHER", "HENRY"})

    def test_R9_text_outside_table_goes_to_everyone(self):
        self.old()
        self.assertIn("WIDE", self.ok(self.fix("all"), {"CYPHER", "GIBBS", "VIOLET"}))

    def test_R10_refusals_write_nothing(self):
        self.old()
        before = self.reg.read_text()
        for bad in (dict(rows=["99"]), dict(rows=["1"], info=["CYPHER"]), dict(rows=["1"], corrects_rows=None),
                    dict(rows=["1"], register=None), dict(rows=["1"], reported_by=None),
                    dict(rows=["1"], correction_delivery="ROW-HOLDERS")):
            rc, out = self.fix(bad.pop("rows"), **bad)
            self.assertEqual(rc, 2, out)
            self.assertEqual(self.sent(), set())
        self.assertEqual(self.reg.read_text(), before)

    def test_R11_single_topic_correction_unchanged(self):
        self.assertEqual(self.run_cards([card(1, action=[], info=["CYPHER", "GIBBS"])])[0], 0)
        rc, out = self.run_cards([card(9, signal_type="correction", corrects=["SIG-W-20991231-001"],
                                       kill_strings=["x"], action=[], info=["CYPHER", "GIBBS"])])
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.sent(), {"CYPHER", "GIBBS"})
        self.assertEqual(len(self.reg.read_text().splitlines()), 2)

    def test_R12_mixed_small_items_and_single_topic(self):
        self.old()
        self.assertEqual(self.run_cards([card(2, action=[], info=["HENRY"])])[0], 0)
        self.ok(self.fix(["1"], corrects=["SIG-W-20991231-001", "SIG-W-20991231-002"]), {"CYPHER", "HENRY"})

    def test_R13_banner_on_corrected_card_does_not_break_the_read(self):
        self.old()
        b = next((self.root / "BOARD").glob("SIG-W-20991231-001-*"))
        b.write_text(b.read_text().replace("\n---\n", "\n---\n> CORRECTED: row 1 said zzz, see 008\n", 1))
        self.ok(self.fix(["1"]), {"CYPHER"})

    def test_R14_title_carries_the_claim_in_other_words_and_field_absent(self):
        self.old(title="Small items 1: Fitch downgrades mortgage banks")
        self.refused(self.fix(["1"], outside_text={}), "Fitch downgrades mortgage banks", "Intro.", "End.", "FILENAME")

    def test_R15_declared_carries_it_goes_to_everyone(self):
        self.old()
        fm = self.ok(self.fix(["1"], outside_text={"SIG-W-20991231-001": "carries it"}), {"CYPHER", "GIBBS", "VIOLET"})
        self.assertIn('correction_delivery: "WIDE', fm)

    def test_R16_kill_string_in_title_intro_slug_or_second_row(self):
        self.old(title="Small items 1: 16% of loans", slug="Small-items-1-rate-cut-7.5pct")
        self.refused(self.fix(["1"], kill_strings=["16% of loans"]), "title")
        self.refused(self.fix(["1"], kill_strings=["rate cut 7.5%"]), "filename")
        self.refused(self.fix(["1"], kill_strings=["intro"]), "text outside the table")
        self.refused(self.fix(["1"], kill_strings=["two"]), "row 2, not named")

    def test_R17_kill_string_in_the_named_row_only_is_narrow(self):
        self.old()
        self.ok(self.fix(["2"], kill_strings=["two"]), {"CYPHER", "GIBBS"})

    def test_R18_desk_logged_whole_then_slice_keeps_the_whole_card(self):
        self.old()
        log = self.root / "AGENTS" / "WALTER" / "routed" / "delivery_log.tsv"
        row = next(x for x in log.read_text().splitlines() if "\tVIOLET\t" in x)
        log.write_text(row.replace(" Small-items slice.", "") + "\n" + log.read_text())
        self.assertIn("VIOLET", self.sent_after(self.fix(["1"])))

    def sent_after(self, got):
        self.assertEqual(got[0], 0, got[1])
        return self.sent()

    def test_R19_logged_desk_not_on_the_card_goes_wide_and_is_included(self):
        self.old()
        log = self.root / "AGENTS" / "WALTER" / "routed" / "delivery_log.tsv"
        row = next(x for x in log.read_text().splitlines() if "\tVIOLET\t" in x)
        log.write_text(log.read_text() + row.replace("\tVIOLET\t", "\tHENRY\t") + "\n")
        self.assertIn("WIDE", self.ok(self.fix(["1"]), {"CYPHER", "GIBBS", "VIOLET", "HENRY"}))

    def test_R20_owner_cell_edited_after_dispatch_goes_wide(self):
        self.old()
        self.edit(next((self.root / "BOARD").glob("SIG-W-20991231-001-*")), "| 2 | two | CYPHER, GIBBS |", "| 2 | two | GIBBS |")
        self.assertIn("WIDE", self.ok(self.fix(["2"]), {"CYPHER", "GIBBS", "VIOLET"}))


import unittest.mock  # noqa: E402

if __name__ == "__main__":
    unittest.main()
