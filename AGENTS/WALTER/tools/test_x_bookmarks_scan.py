#!/usr/bin/env python3
"""
test_x_bookmarks_scan.py — acceptance matrix (A-rows) for x_bookmarks_scan.py.
Pure-logic + process-level isolation; live OAuth/API paths (L1-L4) are for the live
first-run. Updated 2026-10-03 after coldread read-1 (exclusion-set model; --mark stage;
all-or-nothing isolation). Run:  python3 this.py  (or -m unittest ...; both must pass).
"""
import importlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

# Isolate BOTH module paths before import (A8). The module derives the unset one
# beside the set one, so setting both to one tmp dir is the clean test setup.
_TMP = tempfile.mkdtemp(prefix="xbm_test_")
os.environ["WALTER_X_ENV"] = str(Path(_TMP) / ".env")
os.environ["WALTER_X_SEEN"] = str(Path(_TMP) / "seen.json")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import x_bookmarks_scan as xbm  # noqa

TOOL = str(Path(__file__).resolve().parent / "x_bookmarks_scan.py")
PY = sys.executable


def bm(pid, author="a1", text="hello", created="2026-10-03T00:00:00Z"):
    return xbm.parse_bookmark({"id": pid, "author_id": author, "text": text, "created_at": created},
                              {"a1": "qtr"})


STOPS_FIXTURE = """# stop list fixture
## NEVER

| Site | Why |
|---|---|
| CME (cmegroup.com and every host under it) | asked in writing |

## RE-CHECKED 2026-12-10 (Will's one-time exception)

| Site | Result 12/10 | State now |
|---|---|---|
| www.artemis.bm | 200, full page | **OPEN again.** next read confirms |
| stooq.com (daily CSV) | 200 but HTML | **UNCLEAR, not cleared.** owner reads once |
| files.floridados.gov | 400 at root | **INCONCLUSIVE, not cleared.** |
| Cboe quote service (cdn.cboe.com) · ukmto.org | block page again | **STOPPED for good** |

## STOPPED (a CAPTCHA)

| Site | What it returned | First recorded |
|---|---|---|
| Bloomberg | paywall | 12/02 |
| www.cftc.gov (THE WHOLE HOST) | challenge | 11/30 |
| thehill.com | CAPTCHA | 12/08 |
| kalshi.com (the website, fee schedule PDF included) | challenge | 12/09 |
| www.bls.gov (the BLS website; schedule pages) | 403 | 12/09 |
| cutoday.info · maine.gov attorney-general breach list | block page | 12/09 |
| Federal Register site · Cboe quote service | challenge | 12/04 |

## ONE LOGGED TRY STILL OPEN (the owning desk's, once)

| Site | What it returned |
|---|---|
| open.example.org | bare 403 |
"""


class FakeResp:
    def __init__(self, code, ctype, content):
        self.status_code, self.headers, self.content = code, {"Content-Type": ctype}, content


class PureLogic(unittest.TestCase):
    def tmp(self, name):
        return str(Path(tempfile.mkdtemp(prefix="xbm_")) / name)

    # A1 (new model): exclusion-set, API order preserved, NO floor -----------
    def test_select_new_is_set_membership_order_preserved(self):
        items = [bm("1200"), bm("1000"), bm("950")]   # API newest-bookmarked-first order
        out = xbm.select_new(items, seen_ids=["1000"])
        self.assertEqual([b["id"] for b in out], ["1200", "950"])   # 1000 seen; order kept

    def test_old_post_bookmarked_today_is_surfaced(self):
        # X1/CX7 regression: a low (old) post ID not in seen MUST surface
        out = xbm.select_new([bm("1500000000000000000")], seen_ids=["1974000000000000000"])
        self.assertEqual(len(out), 1)

    def test_seen_never_refires(self):
        self.assertEqual(xbm.select_new([bm("5000")], ["5000"]), [])

    def test_idless_item_always_surfaced(self):
        p = xbm.parse_bookmark({"id": None, "text": ""}, {})
        self.assertEqual(len(xbm.select_new([p], seen_ids=["anything"])), 1)

    # A4 / CX4b -------------------------------------------------------------
    def test_malformed_surfaced_with_warnings(self):
        p = xbm.parse_bookmark({"id": None, "text": ""}, {})
        self.assertIsNone(p["id"])
        self.assertTrue(any("MALFORMED" in w for w in p["warn"]))
        self.assertTrue(any("EMPTY TEXT" in w for w in p["warn"]))

    def test_non_string_text_never_raises(self):
        p = xbm.parse_bookmark({"id": "1", "author_id": "a1", "text": 12345}, {"a1": "u"})
        self.assertEqual(p["text"], "12345")    # coerced, not crashed (CX4b)
        for junk in [{}, {"id": 0}, {"text": "x"}, {"id": "9", "author_id": "z"}]:
            xbm.parse_bookmark(junk, {})         # must not raise

    # A5 / CX2 — every corruption shape refuses with the fix instruction ------
    def test_corrupt_seen_shapes_fail_closed(self):
        for content in ["{ not json", "[]", '"x"', '{"consumed": null}',
                        '{"consumed": "1200"}']:
            p = self.tmp("seen.json")
            Path(p).write_text(content, encoding="utf-8")
            with self.assertRaises(SystemExit) as cm:
                xbm.load_seen(p)
            self.assertIn("REFUSING", str(cm.exception.code))

    def test_non_utf8_seen_refuses(self):
        p = self.tmp("seen.json")
        Path(p).write_bytes(b"\xff\xfe\x00garbage")
        with self.assertRaises(SystemExit) as cm:
            xbm.load_seen(p)
        self.assertIn("REFUSING", str(cm.exception.code))

    def test_nested_list_consumed_refuses(self):
        # CX-I1: {"consumed": [["1"]]} passed the old shape check then crashed --mark
        p = self.tmp("seen.json")
        Path(p).write_text('{"consumed": [["1"]]}', encoding="utf-8")
        with self.assertRaises(SystemExit) as cm:
            xbm.load_seen(p)
        self.assertIn("REFUSING", str(cm.exception.code))

    def test_bool_id_and_nonstring_pilot_refused(self):
        # read-3 e5/e6: a bool is not a valid id; a non-string pilot marker is invalid
        for content in ['{"consumed": [true]}', '{"consumed": [], "pilot_start_id": {"x": 1}}']:
            p = self.tmp("seen.json")
            Path(p).write_text(content, encoding="utf-8")
            with self.assertRaises(SystemExit):
                xbm.load_seen(p)

    def test_int_consumed_normalized_to_str(self):
        # read-3 f2: int ids must be normalized so --mark's set-union never mixes int/str
        p = self.tmp("seen.json")
        Path(p).write_text('{"consumed": [123, "124"], "pilot_start_id": null}', encoding="utf-8")
        self.assertEqual(xbm.load_seen(p)["consumed"], ["123", "124"])

    def test_missing_seen_is_empty_not_error(self):
        d = xbm.load_seen(self.tmp("nope.json"))
        self.assertEqual(d["consumed"], [])

    # A6 / CX3 --------------------------------------------------------------
    def test_rewrite_env_preserves_collapses_crlf(self):
        p = self.tmp(".env")
        Path(p).write_bytes(b"# c\r\nX_CLIENT_ID=abc\r\nDUP=1\r\nDUP=2\r\n")
        xbm.rewrite_env({"X_BOOKMARK_ACCESS_TOKEN": "tok", "DUP": "NEW"}, p)
        raw = Path(p).read_bytes()
        env = xbm.load_env(p)
        self.assertIn(b"\r\n", raw)                     # CRLF preserved (CX3c)
        self.assertIn(b"# c", raw)
        self.assertEqual(env["X_CLIENT_ID"], "abc")
        self.assertEqual(env["X_BOOKMARK_ACCESS_TOKEN"], "tok")
        self.assertEqual(env["DUP"], "NEW")             # duplicate collapsed (CX3b)
        self.assertEqual(raw.decode().count("DUP="), 1)

    def test_load_env_strips_quotes(self):
        p = self.tmp(".env")
        Path(p).write_text('X_CLIENT_ID="abc"\n')
        self.assertEqual(xbm.load_env(p)["X_CLIENT_ID"], "abc")   # CX3d

    def test_load_env_tolerates_bom(self):
        p = self.tmp(".env")
        Path(p).write_bytes("﻿X_CLIENT_ID=cid\n".encode("utf-8"))   # CX-H2
        self.assertEqual(xbm.load_env(p).get("X_CLIENT_ID"), "cid")

    # A7 --------------------------------------------------------------------
    def test_save_seen_ids_only_rejects_stray_key(self):
        p = self.tmp("seen.json")
        xbm.save_seen({"consumed": ["111", "222"], "pilot_start_id": "2026-10-03T00:00:00Z"}, p)
        raw = Path(p).read_text()
        self.assertNotIn("hello", raw)
        self.assertIn("111", raw)
        with self.assertRaises(ValueError):             # explicit, survives python -O (not an assert)
            xbm.save_seen({"consumed": [], "pilot_start_id": None, "text": "leak"}, p)

    def test_save_seen_rejects_nested_element(self):
        # X11: an inner dict with text must NOT be writable into consumed
        p = self.tmp("seen.json")
        with self.assertRaises(ValueError):
            xbm.save_seen({"consumed": [{"id": "1", "text": "LEAK"}], "pilot_start_id": None}, p)

    def test_save_seen_rejects_bool_and_nonstring_pilot(self):
        p = self.tmp("seen.json")
        with self.assertRaises(ValueError):
            xbm.save_seen({"consumed": [True], "pilot_start_id": None}, p)
        with self.assertRaises(ValueError):
            xbm.save_seen({"consumed": [], "pilot_start_id": {"x": 1}}, p)

    def test_idless_dedup_key_stable_and_consumable(self):
        # X10: an id-less item gets a stable content key, so it stops re-firing once marked
        a = xbm.parse_bookmark({"text": "no id", "author_id": "a1"}, {})
        b = xbm.parse_bookmark({"text": "no id", "author_id": "a1"}, {})
        self.assertEqual(a["dedup_key"], b["dedup_key"])
        self.assertTrue(a["dedup_key"].startswith("noid:"))
        self.assertEqual(xbm.select_new([a], seen_ids=[a["dedup_key"]]), [])

    # 2026-10-04 dig-by-default enrichment (§9a) ----------------------------
    def test_enrichment_populates_and_dedup_key_unchanged(self):
        item = {"id": "900", "author_id": "a1", "created_at": "2026-10-04T00:00:00Z",
                "text": "headline https://t.co/x",
                "note_tweet": {"text": "the full long body the 280-char text truncates"},
                "attachments": {"media_keys": ["m1"]},
                "entities": {"urls": [{"expanded_url": "https://www.bloomberg.com/news/x"},
                                      {"expanded_url": "https://x.com/self/status/900"}]}}
        media = {"m1": {"media_key": "m1", "type": "photo", "url": "https://pbs.twimg.com/media/z.jpg"}}
        p = xbm.parse_bookmark(item, {"a1": "u"}, media)
        self.assertEqual(p["full_text"], "the full long body the 280-char text truncates")
        self.assertEqual(p["media"], [{"type": "photo", "url": "https://pbs.twimg.com/media/z.jpg"}])
        self.assertEqual(p["links"], ["https://www.bloomberg.com/news/x"])   # x.com self-link excluded
        self.assertIn("media", p["dig"])
        self.assertIn("link", p["dig"])
        self.assertIn("pointer", p["dig"])                                   # short body + link
        # CRITICAL INVARIANT: enrichment must NOT shift the dedup_key (seen/mark set stability)
        plain = xbm.parse_bookmark({"id": "900", "author_id": "a1",
                                    "created_at": "2026-10-04T00:00:00Z",
                                    "text": "headline https://t.co/x"}, {"a1": "u"})
        self.assertEqual(p["dedup_key"], plain["dedup_key"])

    def test_link_filter_is_host_based_not_substring(self):
        # CATO 2026-10-04: substring "x.com" wrongly dropped vox.com / fox.com / x.com-in-query
        item = {"id": "901", "author_id": "a1", "text": "x",
                "entities": {"urls": [
                    {"expanded_url": "https://www.vox.com/a"},
                    {"expanded_url": "https://www.fox.com/b"},
                    {"expanded_url": "https://example.com/p?ref=x.com"},
                    {"expanded_url": "https://x.com/self/status/901"},
                    {"expanded_url": "https://t.co/abc"}]}}
        p = xbm.parse_bookmark(item, {"a1": "u"})
        self.assertIn("https://www.vox.com/a", p["links"])
        self.assertIn("https://www.fox.com/b", p["links"])
        self.assertIn("https://example.com/p?ref=x.com", p["links"])
        self.assertNotIn("https://x.com/self/status/901", p["links"])      # self host excluded
        self.assertTrue(all("t.co/abc" not in ln for ln in p["links"]))     # shortener excluded

    def test_long_form_note_tweet_links_extracted(self):
        # CATO 2026-10-04: long-form posts carry URLs only in note_tweet.entities
        item = {"id": "902", "author_id": "a1", "text": "short",
                "note_tweet": {"text": "long body",
                               "entities": {"urls": [{"expanded_url": "https://www.reuters.com/x"}]}}}
        p = xbm.parse_bookmark(item, {"a1": "u"})
        self.assertIn("https://www.reuters.com/x", p["links"])

    def test_malformed_enrichment_metadata_never_raises(self):
        # CATO 2026-10-04: malformed note_tweet/attachments/entities/url-entries must not abort
        for bad in [
            {"id": "1", "text": "t", "attachments": "oops"},
            {"id": "2", "text": "t", "attachments": ["m1"]},
            {"id": "3", "text": "t", "attachments": {"media_keys": "notalist"}},
            {"id": "4", "text": "t", "attachments": {"media_keys": [None, 5, True]}},
            {"id": "5", "text": "t", "entities": ["notadict"]},
            {"id": "6", "text": "t", "entities": {"urls": "nope"}},
            {"id": "7", "text": "t", "entities": {"urls": ["notadict", {"expanded_url": None}]}},
            {"id": "8", "text": "t", "note_tweet": "stringnote"},
            {"id": "9", "text": "t", "note_tweet": {"entities": "bad"}},
        ]:
            p = xbm.parse_bookmark(bad, {})          # must not raise
            self.assertIsInstance(p["links"], list)
            self.assertIsInstance(p["media"], list)

    # 2026-12-10 quoted posts (bookmark 2130764835923378178: 'Interesting...' quoting a
    # bank-index bear-market claim reached WALTER as one word plus a dropped x.com link) -----
    def _quote_page(self, with_quoted=True):
        data = [{"id": "2130764835923378178", "author_id": "a1",
                 "created_at": "2026-12-09T20:41:39.000Z",
                 "text": "Interesting… https://t.co/4REgZUXWZY",
                 "referenced_tweets": [{"type": "quoted", "id": "777"}],
                 "entities": {"urls": [{"expanded_url": "https://x.com/macropaperr/status/777"}]}}]
        inc = {"users": [{"id": "a1", "username": "gamesblazer06"},
                         {"id": "a2", "username": "macropaperr"}],
               "media": [{"media_key": "mq", "type": "photo", "url": "https://pbs.twimg.com/media/bkx.png"}],
               "tweets": ([{"id": "777", "author_id": "a2", "created_at": "2026-12-09T19:40:00.000Z",
                            "text": "US BANK INDEX HAS NOW ENTERED A BEAR MARKET. KBW Nasdaq Bank Index is now down 20% from its peak",
                            "attachments": {"media_keys": ["mq"]}}] if with_quoted else [])}
        return data, inc

    def test_quoted_post_text_author_and_chart_reach_the_bookmark(self):
        data, inc = self._quote_page()
        xbm.attach_quoted(data, inc)
        users = {u["id"]: u["username"] for u in inc["users"]}
        media = {m["media_key"]: m for m in inc["media"]}
        p = xbm.parse_bookmark(data[0], users, media)
        self.assertIsNotNone(p["quoted"])
        self.assertIn("BEAR MARKET", p["quoted"]["text"])
        self.assertEqual(p["quoted"]["username"], "macropaperr")
        self.assertEqual(p["quoted"]["media"], [{"type": "photo", "url": "https://pbs.twimg.com/media/bkx.png"}])
        self.assertIn("quote", p["dig"])
        self.assertIn("media", p["dig"])                        # the quoted chart is a dig input
        self.assertEqual(p["links"], [])                        # the x.com quote link stays filtered
        self.assertEqual(p["warn"], [])
        plain = xbm.parse_bookmark({"id": "2130764835923378178", "author_id": "a1",
                                    "created_at": "2026-12-09T20:41:39.000Z",
                                    "text": "Interesting… https://t.co/4REgZUXWZY"}, users)
        self.assertEqual(p["dedup_key"], plain["dedup_key"])    # seen/mark set unchanged

    def test_quoted_post_missing_from_includes_warns(self):
        data, inc = self._quote_page(with_quoted=False)
        xbm.attach_quoted(data, inc)
        p = xbm.parse_bookmark(data[0], {"a1": "gamesblazer06"}, {})
        self.assertIsNone(p["quoted"])
        self.assertTrue(any("QUOTED POST NOT RETURNED" in w for w in p["warn"]))

    def test_quoted_rendered_in_scan_output(self):
        data, inc = self._quote_page()
        xbm.attach_quoted(data, inc)
        p = xbm.parse_bookmark(data[0], {"a1": "gamesblazer06", "a2": "macropaperr"},
                               {"mq": inc["media"][0]})
        d = Path(tempfile.mkdtemp(prefix="xbm_quote_"))
        orig_env, orig_seen, orig_fetch = xbm.ENV_PATH, xbm.SEEN, xbm.fetch_new_bookmarks
        xbm.ENV_PATH, xbm.SEEN = d / ".env", d / "seen.json"
        (d / ".env").write_text("X_BOOKMARK_ACCESS_TOKEN=t\nX_USER_ID=1\n")
        xbm.save_seen({"consumed": [], "pilot_start_id": None}, d / "seen.json")
        p["quoted"]["links"] = ["https://www.bloomberg.com/news/articles/x?accessToken=1"]
        xbm.fetch_new_bookmarks = lambda env, seen: xbm.select_new([p], seen["consumed"])
        stops = d / "SITE_STOPS.md"
        stops.write_text(STOPS_FIXTURE)
        orig_stops, orig_get = xbm.SITE_STOPS, xbm._require_requests
        xbm.SITE_STOPS = stops

        class FakeRequests:                      # no network in tests
            @staticmethod
            def get(url, timeout=None):
                return FakeResp(200, "image/png", b"PNG")
        xbm._require_requests = lambda: FakeRequests
        out = io.StringIO()
        try:
            with redirect_stdout(out):
                xbm.main([])
        finally:
            xbm.fetch_new_bookmarks = orig_fetch
            xbm.ENV_PATH, xbm.SEEN = orig_env, orig_seen
            xbm.SITE_STOPS, xbm._require_requests = orig_stops, orig_get
        text = out.getvalue()
        self.assertIn("QUOTING @macropaperr", text)
        self.assertIn("ENTERED A BEAR MARKET", text)
        self.assertIn("https://pbs.twimg.com/media/bkx.png", text)
        self.assertIn("DIG: quote, media", text)
        self.assertIn("[media] 1 image(s) saved", text)
        self.assertIn("2130764835923378178_quoted_1.png", text)     # saved path shown beside the chart
        self.assertIn("STOP-LISTED (SITE_STOPS: Bloomberg)", text)

    # 2026-12-10 items 1-3 (Will 23:22 ET 12/9 "yes build 1, 2 and 3") ------------------
    def test_load_site_stops_reads_never_and_stopped_only(self):
        f = Path(self.tmp("SITE_STOPS.md"))
        f.write_text(STOPS_FIXTURE)
        rows = xbm.load_site_stops(f)
        cells = [c for c, _, _ in rows]
        self.assertIn("CME (cmegroup.com and every host under it)", cells)
        self.assertIn("Bloomberg", cells)
        self.assertIn("www.cftc.gov (THE WHOLE HOST)", cells)
        self.assertNotIn("open.example.org", " ".join(cells))     # ONE LOGGED TRY section excluded
        self.assertIsNone(xbm.load_site_stops(Path(self.tmp("absent.md"))))

    def test_stop_match_strengths(self):
        f = Path(self.tmp("SITE_STOPS.md"))
        f.write_text(STOPS_FIXTURE)
        rows = xbm.load_site_stops(f)
        self.assertEqual(xbm.stop_match("https://www.bloomberg.com/news/x", rows)[1], "STOP")
        self.assertEqual(xbm.stop_match("https://www.cftc.gov/dea/x", rows)[1], "STOP")
        self.assertEqual(xbm.stop_match("https://thehill.com/x", rows)[1], "STOP")
        self.assertEqual(xbm.stop_match("https://www.thehill.com/x", rows)[1], "STOP")   # www. = bare
        # CATO 2026-12-10: a stopped host does not swallow separately identified hosts
        self.assertIsNone(xbm.stop_match("https://sub.thehill.com/x", rows))
        self.assertIsNone(xbm.stop_match("https://publicreporting.cftc.gov/x", rows))
        self.assertEqual(xbm.stop_match("https://cftc.gov/x", rows)[1], "STOP")
        self.assertIsNone(xbm.stop_match("https://api.bls.gov/x", rows))
        self.assertEqual(xbm.stop_match("https://www.bls.gov/x", rows)[1], "STOP")
        self.assertIsNone(xbm.stop_match("https://api.elections.kalshi.com/x", rows))
        self.assertEqual(xbm.stop_match("https://kalshi.com/fees.pdf", rows)[1], "STOP")
        # ... unless the row says every host under it (CME)
        for u in ("https://www.cmegroup.com/x", "https://cmegroup.com/x", "https://data.cmegroup.com/x"):
            self.assertEqual(xbm.stop_match(u, rows)[1], "STOP")
        # a row naming a page beside the host is CHECK; a named site's subdomain is CHECK
        self.assertEqual(xbm.stop_match("https://www.maine.gov/ag/x", rows)[1], "CHECK")
        self.assertEqual(xbm.stop_match("https://cutoday.info/x", rows)[1], "STOP")
        self.assertEqual(xbm.stop_match("https://news.bloomberg.com/x", rows)[1], "CHECK")
        self.assertEqual(xbm.stop_match("https://bloombergtax.com/x", rows)[1], "CHECK")
        # PROME's RE-CHECKED section: OPEN clears, UNCLEAR/INCONCLUSIVE flag CHECK, STOPPED stops
        self.assertIsNone(xbm.stop_match("https://www.artemis.bm/news/x", rows))
        self.assertEqual(xbm.stop_match("https://stooq.com/q/d/l/?s=kre.us", rows)[1], "CHECK")
        self.assertEqual(xbm.stop_match("https://files.floridados.gov/a.pdf", rows)[1], "CHECK")
        self.assertEqual(xbm.stop_match("https://cdn.cboe.com/api/x.json", rows)[1], "STOP")
        self.assertEqual(xbm.stop_match("https://www.ukmto.org/x", rows)[1], "STOP")
        self.assertIsNone(xbm.stop_match("https://www.reuters.com/x", rows))
        self.assertIsNone(xbm.stop_match("https://open.example.org/x", rows))
        self.assertIsNone(xbm.stop_match("https://www.reuters.com/x", None))
        # name-only row: the row name starts with the link's label -> CHECK, never STOP
        self.assertEqual(xbm.stop_match("https://www.federalregister.gov/d/x", rows)[1], "CHECK")
        self.assertEqual(xbm.stop_match("https://www.cboe.com/us/x", rows)[1], "CHECK")
        # a host-bearing row never matches by that reverse name rule
        self.assertIsNone(xbm.stop_match("https://www.thehi.com/x", rows))

    def test_save_media_saves_x_images_only_and_stops_on_refusal(self):
        d = Path(tempfile.mkdtemp(prefix="xbm_media_"))
        b = {"id": "1", "dedup_key": "1",
             "media": [{"type": "photo", "url": "https://pbs.twimg.com/media/a.jpg"},
                       {"type": "photo", "url": "https://evil.example.com/b.png"}],
             "quoted": {"media": [{"type": "photo", "url": "https://pbs.twimg.com/media/c.png"}]},
             "reply_to": None}
        calls = []

        def ok(url, timeout=None):
            calls.append(url)
            return FakeResp(200, "image/jpeg", b"JPG")
        n, msg = xbm.save_media([b], d, get=ok)
        self.assertEqual((n, msg), (2, None))
        self.assertNotIn("https://evil.example.com/b.png", calls)      # only X's image server
        self.assertTrue(b["media"][0]["saved"].endswith("1_1.jpg"))
        self.assertTrue(b["quoted"]["media"][0]["saved"].endswith("1_quoted_1.png"))
        b2 = {"id": "2", "dedup_key": "2", "media": [{"url": "https://pbs.twimg.com/media/x.png"},
                                                      {"url": "https://pbs.twimg.com/media/y.png"}]}
        seen = []

        def refuse(url, timeout=None):
            seen.append(url)
            return FakeResp(403, "text/html", b"challenge")
        n, msg = xbm.save_media([b2], d, get=refuse)
        self.assertEqual(n, 0)
        self.assertIn("HTTP 403", msg)
        self.assertEqual(len(seen), 1)                                   # stops at the first refusal
        self.assertNotIn("saved", b2["media"][0])

    def test_reply_parent_attached(self):
        data = [{"id": "5", "author_id": "a1", "text": "@bob yes, this",
                 "referenced_tweets": [{"type": "replied_to", "id": "4"}]}]
        xbm.attach_quoted(data, {"tweets": [{"id": "4", "author_id": "a2", "text": "the parent claim"}]})
        p = xbm.parse_bookmark(data[0], {"a1": "u", "a2": "bob"})
        self.assertEqual((p["reply_to"]["username"], p["reply_to"]["text"]), ("bob", "the parent claim"))
        self.assertIsNone(p["quoted"])

    def test_attach_quoted_and_parse_tolerate_malformed_shapes(self):
        for data, inc in [([{"id": "1", "text": "t", "referenced_tweets": "oops"}], {}),
                          ([{"id": "2", "text": "t", "referenced_tweets": [None, {"type": "quoted"}]}], {"tweets": "bad"}),
                          ([{"id": "3", "text": "t", "referenced_tweets": [{"type": "replied_to", "id": "9"}]}],
                           {"tweets": [{"id": "9", "text": "parent"}]}),
                          ("notalist", None)]:
            xbm.attach_quoted(data, inc)                         # must not raise
            for item in data if isinstance(data, list) else []:
                p = xbm.parse_bookmark(item, {})
                self.assertIsNone(p["quoted"]) if item["id"] == "3" else None
        p = xbm.parse_bookmark({"id": "4", "text": "t", "_quoted": "notadict"}, {})
        self.assertIsNone(p["quoted"])

    def test_request_asks_x_for_quoted_posts(self):
        import inspect
        src = inspect.getsource(xbm.api_get_bookmarks)
        for needed in ("referenced_tweets.id", "referenced_tweets.id.author_id",
                       "referenced_tweets.id.attachments.media_keys", "attach_quoted("):
            self.assertIn(needed, src)

    # A9 --------------------------------------------------------------------
    def test_boot_line_shape(self):
        self.assertEqual(xbm.format_boot_line(3, 2), "3 new bookmarks since last launch, 2 dispatched")
        self.assertEqual(xbm.format_boot_line(1, 0), "1 new bookmark since last launch, 0 dispatched")

    # A10 / CX5b ------------------------------------------------------------
    def test_not_authorized_exits_zero(self):
        Path(os.environ["WALTER_X_ENV"]).write_text("# empty\n", encoding="utf-8")
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = xbm.main([])
        self.assertEqual(rc, 0)
        self.assertIn("Not authorized", buf.getvalue())

    def test_half_authorized_exits_zero(self):
        Path(os.environ["WALTER_X_ENV"]).write_text("X_BOOKMARK_ACCESS_TOKEN=t\n", encoding="utf-8")
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = xbm.main([])
        self.assertEqual(rc, 0)
        self.assertIn("Partially authorized", buf.getvalue())


class Isolation(unittest.TestCase):
    # A8 (read-2 CX-F/F2) — a PARTIAL or RELATIVE test config must REFUSE, never fall back
    # to a live file under a TEST MODE banner. And the live file must stay untouched.
    def _run_tool(self, env_overrides, cwd=None):
        env = {k: v for k, v in os.environ.items() if k not in ("WALTER_X_ENV", "WALTER_X_SEEN")}
        env.update(env_overrides)
        return subprocess.run([PY, TOOL], env=env, cwd=cwd, capture_output=True, text=True)

    def test_partial_config_refuses(self):
        tmp = tempfile.mkdtemp(prefix="xbm_iso_")
        r = self._run_tool({"WALTER_X_ENV": str(Path(tmp) / ".env")})   # only one var
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("REFUSING", r.stdout + r.stderr)

    def test_relative_test_path_refuses(self):
        r = self._run_tool({"WALTER_X_ENV": "a.env", "WALTER_X_SEEN": "b.json"},
                           cwd=str(Path(__file__).resolve().parent.parent))   # cwd = AGENTS/WALTER
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("REFUSING", r.stdout + r.stderr)

    def test_empty_var_refuses_not_traceback(self):
        r = self._run_tool({"WALTER_X_ENV": ""})   # CX-F2: empty var
        self.assertIn("REFUSING", r.stdout + r.stderr)
        self.assertNotIn("Traceback", r.stderr)

    def test_live_seen_file_untouched_in_test_mode(self):
        # the letter of acceptance L29: a test-mode write never touches the live seen-file
        live = Path(__file__).resolve().parent.parent / "registry" / "x_bookmarks_seen.json"
        before = live.read_bytes() if live.exists() else None
        xbm.save_seen({"consumed": ["x"], "pilot_start_id": None})   # module SEEN is the test tmp
        after = live.read_bytes() if live.exists() else None
        self.assertEqual(before, after)
        self.assertNotIn("registry/x_bookmarks_seen.json", str(xbm.SEEN))


class MarkFlow(unittest.TestCase):
    # X2/CX8 — stage on report, consume exactly the stage on --mark, IDs only -----
    def test_mark_consumes_only_staged_ids_no_body(self):
        d = Path(tempfile.mkdtemp(prefix="xbm_mark_"))
        orig_env, orig_seen = xbm.ENV_PATH, xbm.SEEN   # restore after, or later tests read this .env
        xbm.ENV_PATH = d / ".env"
        xbm.SEEN = d / "seen.json"
        (d / ".env").write_text("X_BOOKMARK_ACCESS_TOKEN=t\nX_USER_ID=1\n")
        xbm.save_seen({"consumed": [], "pilot_start_id": None}, d / "seen.json")
        orig_fetch = xbm.fetch_new_bookmarks
        # report run sees one item; a second bookmark appears only if a re-fetch happens
        state = {"n": 0}

        def fake_fetch(env, seen):
            state["n"] += 1
            items = [bm("500", text="SECRET ALPHA")]
            if state["n"] > 1:
                items.append(bm("600", text="SECRET BRAVO"))
            return xbm.select_new(items, seen["consumed"])
        xbm.fetch_new_bookmarks = fake_fetch
        try:
            with redirect_stdout(io.StringIO()):
                xbm.main([])            # stages ["500"]
                review_path = d / "review.json"
                xbm.workflow.review_template(xbm.SEEN, review_path)
                review = json.loads(review_path.read_text())
                for item in review["items"]:
                    item.update(disposition="DISPATCH", read_state="fully_read")
                review_path.write_text(json.dumps(review))
                xbm.main(["--mark", "--review", str(review_path)])  # exact stage, no refetch
        finally:
            xbm.fetch_new_bookmarks = orig_fetch
            xbm.ENV_PATH, xbm.SEEN = orig_env, orig_seen
        raw = (d / "seen.json").read_text()
        consumed = json.loads(raw)["consumed"]
        self.assertEqual(consumed, ["500"])          # only staged, 600 never consumed (CX8b)
        self.assertNotIn("SECRET", raw)              # IDs only, no body (CX8a)

    def test_mark_refuses_untimestamped_or_legacy_stage(self):
        # read-3 b3/b4/b5: an unverifiable stage (no stamp, legacy list, staged_at<=0) is refused
        d = Path(tempfile.mkdtemp(prefix="xbm_mark2_"))
        orig_env, orig_seen = xbm.ENV_PATH, xbm.SEEN
        xbm.ENV_PATH, xbm.SEEN = d / ".env", d / "seen.json"
        (d / ".env").write_text("X_BOOKMARK_ACCESS_TOKEN=t\nX_USER_ID=1\n")
        xbm.save_seen({"consumed": [], "pilot_start_id": None}, d / "seen.json")
        try:
            for stage in ('{"ids": ["9"]}', '["9"]', '{"ids": ["9"], "staged_at": 0}'):
                xbm._pending_path().write_text(stage)
                with redirect_stdout(io.StringIO()):
                    xbm.main(["--mark"])
                self.assertEqual(xbm.load_seen(d / "seen.json")["consumed"], [])
        finally:
            xbm.ENV_PATH, xbm.SEEN = orig_env, orig_seen


if __name__ == "__main__":
    unittest.main(verbosity=2)
