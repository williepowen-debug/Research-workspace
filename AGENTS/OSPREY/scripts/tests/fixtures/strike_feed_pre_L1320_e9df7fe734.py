#!/usr/bin/env python3
"""OSPREY strike feed — fetch-and-diff, no classification (PAT-048 instrument-light).

Built 2026-09-09 on Will's word ("all approved go ahead"), spec in
AGENTS/DAEDALUS/inbox/2026-09-08_from-OSPREY_BUILD-SPEC-strike-feed-*.md.

What it does:  fetch a small config-listed set of dated sources (a weekly maritime
security bulletin index, a vessel-intelligence blog, four RSS feeds), keep items whose
title/summary matches any config token, and DIFF them against STRIKES.tsv on
date +/-1 day + shared facility/vessel token. Emits one TSV per run under
domain/energy-strikes/FEED_CANDIDATES_YYYY-MM-DD.tsv. Fetch failures are ROWS,
never silent skips (an absent feed must look different from a quiet one).

What it must NOT do: classify, score, write STATUS/KB, commit, push, or fetch
paywalled sources. A human rows every NONE.

Usage:  python3 scripts/strike_feed.py [--days N] [--config PATH] [--quiet]
Exit codes: 0 = ran (see summary); 2 = config/ledger unreadable (today's FEED/MATCHES then hold a RUN_FAILED
tell unless an earlier run today wrote them; OWED-45 part 3). A lexicon problem never stops the run: it is
named on stderr and in the MATCHES header.
"""
import argparse, csv, datetime as dt, html, io, json, os, re, sys, urllib.request, urllib.error
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # AGENTS/OSPREY
UA = {"User-Agent": "research-bot/1.0",  # WQ-735 A (Will 2026-11-23): honest client name; was a browser string
      "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8", "Accept-Language": "en-US,en;q=0.8,ru;q=0.5,uk;q=0.5"}
COLS = ["run_date", "pub_date", "source", "title", "url", "matched_tokens", "ledger_match", "note"]

def fetch(url, timeout=25):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", errors="replace")

def norm(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()

def tokens_in(text, tokens):
    t = text.lower()
    hits = []
    for k in tokens:
        if len(k) <= 5 and re.fullmatch(r"[a-z\-]+", k):
            if re.search(r"(?<![a-z])" + re.escape(k) + r"(?![a-z])", t): hits.append(k)
        elif k in t:
            hits.append(k)
    return hits

def parse_rss(xml_text):
    items = []
    try:
        root = ET.fromstring(xml_text.encode("utf-8"))
    except ET.ParseError as e:
        raise RuntimeError(f"rss parse error: {e}")
    ns = {"atom": "http://www.w3.org/2005/Atom", "dc": "http://purl.org/dc/elements/1.1/"}
    for it in root.iter("item"):
        title = norm(it.findtext("title"))
        link = (it.findtext("link") or "").strip()
        desc = norm(it.findtext("description"))
        pub = it.findtext("pubDate") or it.findtext("dc:date", namespaces=ns) or ""
        d = None
        try:
            d = parsedate_to_datetime(pub).date() if pub else None
        except Exception:
            m = re.search(r"(\d{4})-(\d{2})-(\d{2})", pub)
            d = dt.date(int(m[1]), int(m[2]), int(m[3])) if m else None
        items.append({"title": title, "url": link, "summary": desc, "date": d})
    if not items:  # Atom
        for it in root.iter("{http://www.w3.org/2005/Atom}entry"):
            title = norm(it.findtext("atom:title", namespaces=ns))
            l = it.find("atom:link", ns); link = l.get("href") if l is not None else ""
            pub = it.findtext("atom:published", namespaces=ns) or it.findtext("atom:updated", namespaces=ns) or ""
            m = re.search(r"(\d{4})-(\d{2})-(\d{2})", pub)
            items.append({"title": title, "url": link, "summary": norm(it.findtext("atom:summary", namespaces=ns)), "date": dt.date(int(m[1]), int(m[2]), int(m[3])) if m else None})
    return items

def parse_html_index(html_text, link_pattern, base):
    seen, out, n_listing = {}, [], 0
    for m in re.finditer(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', html_text, flags=re.S | re.I):
        href, inner = m.group(1), norm(m.group(2))
        # urljoin FIRST, then test link_pattern (DAEDALUS 9/10 finding (3)): an absolute-host
        # pattern silently yields zero items the moment the publisher serves relative hrefs.
        if href.startswith("/") or not re.match(r"[a-z]+:", href):
            from urllib.parse import urljoin; href = urljoin(base, href)
        if link_pattern not in href:
            continue
        listing, n_listing = n_listing, n_listing + 1
        if href in seen:
            # L661 AC14 (READ 3 ⚠️2): a duplicate keeps its FIRST listing's data, but every later listing is kept as a
            # POSITION -- a featured copy at the top must not erase the list position below it.
            seen[href]["occ"].append(listing); continue
        # date guesses: in the slug or the anchor text
        d = single_date(href + " " + inner)
        seen[href] = {"title": inner or href.rsplit("/", 1)[-1], "url": href, "summary": "", "date": d, "occ": [listing]}
        out.append(seen[href])
    return out

MONTHS = "january|february|march|april|may|june|july|august|september|october|november|december"
_SEP = r"[\s\-–]+"
WIN_RE = (r"(\d{1,2})(?:st|nd|rd|th)?" + _SEP + r"(?:(" + MONTHS + r")" + _SEP + r")?(?:to" + _SEP + r")?"
          r"(\d{1,2})(?:st|nd|rd|th)?" + _SEP + r"(" + MONTHS + r")" + _SEP + r"(\d{4})")
# L661 AC16 (READ 3 ⚠️3; L624 pass-1 residue 2): the two-year form, "29th December 2026 - 4th January 2027" or
# "29th-december-2026-4th-january-2027". The left digit boundary is belt-and-braces, NOT a guard (L661 read 1 MR6:
# near-equivalent on any realistic text); the guards are the 0-14-day span and leftmost precedence (AC22).
WIN2_RE = (r"(?<!\d)(\d{1,2})(?:st|nd|rd|th)?" + _SEP + r"(" + MONTHS + r")" + _SEP + r"(\d{4})" + _SEP + r"(?:to" + _SEP + r")?"
           r"(\d{1,2})(?:st|nd|rd|th)?" + _SEP + r"(" + MONTHS + r")" + _SEP + r"(\d{4})")
# The legacy single-date guess (slug or anchor text), unchanged since 9/9; one home so the index parser and the
# L661 slug reading cannot drift apart.
SINGLE_DATE_RE = (r"(\d{1,2})(?:st|nd|rd|th)?[- ]+(?:to[- ]+)?(?:\d{1,2}(?:st|nd|rd|th)?[- ]+)?(" + MONTHS + r")[- ]+(\d{4})")
YEAR_CLASS_DAYS = 180   # L661 AC15: title vs slug more than this far apart = a year-class disagreement (the live -1 mis-slug is 1 d)

def single_date(text):
    mm = re.search(SINGLE_DATE_RE, (text or "").lower())
    if not mm:
        return None
    try: return dt.datetime.strptime(f"{mm[1]} {mm[2]} {mm[3]}", "%d %B %Y").date()
    except ValueError: return None

def slug_reading(url):
    """The slug's own date reading: its window, else its single date as a one-day window, else (None, None)."""
    s, e = bulletin_window(url)
    if s is not None:
        return (s, e)
    d = single_date(url)
    return (d, d) if d else (None, None)

def gap_days(w1, w2):
    """Days between two (start, end) windows; 0 if they overlap or touch."""
    return max(0, (max(w1[0], w2[0]) - min(w1[1], w2[1])).days)

def governing_window_match(t):
    """(match, form) of the window that governs lower-cased text t: form 2 = two-year, 1 = one-year, (None, 0) = none.
    L661 AC22 (read 1 ❌1): the window whose match STARTS FIRST governs. A two-year pair later in the text (e.g. a
    "next report, covering ..." clause after the title's own window) must never override the leftmost one-year window:
    that made a STALE bulletin read fresh. One home for the precedence: bulletin_window and AC27 both read it here."""
    m2 = re.search(WIN2_RE, t)
    m1 = re.search(WIN_RE, t)
    if m2 and (m1 is None or m2.start() <= m1.start()):
        return m2, 2
    return (m1, 1) if m1 else (None, 0)

# L661 AC27 (read 2 ❌1): word-bounded month tokens, full name or 3-letter abbreviation ("sept" included).
MONTH_TOKEN_RE = (r"\b(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sep(?:t(?:ember)?)?"
                  r"|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\b")

def date_text_outside_window(title):
    """L661 AC27: True when the anchor title carries a month token outside its governing window match (or carries a
    month token and has no governing match). Fail-closed doubt, not a parse: a yearless, abbreviated or late-placed own
    window is invisible to the window regexes, so a later window in the same text could otherwise govern unnoticed."""
    t = (title or "").lower()
    toks = [m.span() for m in re.finditer(MONTH_TOKEN_RE, t)]
    if not toks:
        return False
    g, _ = governing_window_match(t)
    if g is None:
        return True
    return any(e <= g.start() or s >= g.end() for s, e in toks)

def bulletin_window(text):
    """(start, end) of a dated-window bulletin ("21st - 27th September 2026", "28th-september-4th-october-2026",
    "22-29-june-2026"), or (None, None). L624: staleness and newest-selection key on the window END -- the
    legacy slug date is the FIRST day of a within-month window and the LAST day of a cross-month one."""
    t = (text or "").lower()
    g, form = governing_window_match(t)
    # When the two-year form governs (AC22, governing_window_match), it is final: an implausible one stays
    # unparsed (fails closed).
    if form == 2:
        m2 = g
        try:
            start = dt.datetime.strptime(f"{m2[1]} {m2[2]} {m2[3]}", "%d %B %Y").date()
            end = dt.datetime.strptime(f"{m2[4]} {m2[5]} {m2[6]}", "%d %B %Y").date()
        except ValueError:
            return (None, None)
        if not (0 <= (end - start).days <= 14):   # also forces the second year to be the first or the first + 1
            return (None, None)
        return (start, end)
    m = g
    if not m:
        return (None, None)
    d1, m1, d2, m2, y = int(m[1]), m[2], int(m[3]), m[4], int(m[5])
    try:
        end = dt.datetime.strptime(f"{d2} {m2} {y}", "%d %B %Y").date()
        mon1 = m1 or m2
        y1 = y - 1 if dt.datetime.strptime(mon1, "%B").month > end.month else y
        start = dt.datetime.strptime(f"{d1} {mon1} {y1}", "%d %B %Y").date()
    except ValueError:
        return (None, None)
    if not (0 <= (end - start).days <= 14):
        return (None, None)
    return (start, end)

def pick_newest(items, today):
    """L624 (read-1 X2): the followed bulletin is the link with the latest window END, never items[0] --
    document order put an older 'most read' link first and the real newest was dropped with no trace.
    Window read from the anchor TITLE first, slug second (a live slug, ...-7th-13th-september-2026-1, is
    titled 14th-20th September). A START after the run date is a typo and ineligible as newest.
    L624 pass 2 (read-2 ❌8): a date defect on the REAL newest (past-year typo, title year typo, format drift)
    must never be skipped silently. The live index is newest-first in document order, so every matching link
    ABOVE the followed one, and every link with no usable date anywhere on the index, is a DOUBT link: it could
    be newer than what was followed. Doubt links are returned for naming; the caller fails the row closed.
    L661 (READ 3 residue) adds three doubt tells, each still "could this be newer, or is the followed date wrong":
    AC14 "above" is measured against the followed link's LOWEST listing (a featured duplicate keeps its list position);
    AC13 a dated link below every listing of the followed one whose END is earlier than a dated link listed below it
    (out of date order -- the tell for a date-typo'd newer bulletin on a page that is not newest-first);
    AC15 a title window and a slug reading more than YEAR_CLASS_DAYS apart, on the followed link or on a link whose
    slug reading would be newer than the followed one (a reading that starts after the run date is impossible, ignored).
    Returns (item, eligible, doubts, n_dated); doubts = [(link, [reasons])] in document order (the followed link itself
    appears only under AC15); eligible=False => no usable date => the row reads BULLETIN_UNDATED."""
    dated, unusable = [], {}
    for i, it in enumerate(items):
        s, e = bulletin_window(it["title"]); basis = "title"
        it["title_win"] = (s, e)
        if s is None:
            s, e = bulletin_window(it["url"]); basis = "slug"
        if s is None and it["date"]:
            s = e = it["date"]; basis = "slug date"
        occ = it.get("occ") or [i]
        it["win"], it["win_basis"], it["pos"], it["first"], it["last"] = (s, e), basis, i, occ[0], occ[-1]
        if s is None:
            unusable[i] = "no parseable date"; continue
        if s > today:
            unusable[i] = f"FUTURE start {s.isoformat()}"; continue
        dated.append((e, -i, it))
    if dated:
        followed, eligible = max(dated, key=lambda x: (x[0], x[1]))[2], True
    else:
        followed, eligible = items[0], False
    why = {i: [] for i in range(len(items))}
    for i, it in enumerate(items):
        if it is followed:
            continue
        if it["first"] < followed["first"]:
            why[i].append("above the followed link")
        elif it["first"] < followed["last"]:   # AC14
            why[i].append(f"above the followed link's lower listing (matching link {followed['last'] + 1} on the page)")
        if i in unusable:
            why[i].append(unusable[i])
    if eligible:
        below = [it for it in items if it["first"] > followed["last"] and it["pos"] not in unusable]
        for k, it in enumerate(below):   # AC13
            later = [x for x in below[k + 1:] if x["win"][1] > it["win"][1]]
            if later:
                x = max(later, key=lambda y: y["win"][1])
                why[it["pos"]].append(f"out of date order: END {it['win'][1].isoformat()} listed above {x['url']} END {x['win'][1].isoformat()}"
                                      " -- may be a date-typo'd newer bulletin")
        fe = followed["win"][1]
        for i, it in enumerate(items):   # AC15
            tw = it["title_win"]
            if tw[0] is None:
                continue
            sr = slug_reading(it["url"])
            if sr[0] is None or sr[0] > today or gap_days(tw, sr) <= YEAR_CLASS_DAYS:
                continue
            txt = (f"title/slug dates disagree by {gap_days(tw, sr)} d: title window {tw[0].isoformat()}..{tw[1].isoformat()},"
                   f" slug {sr[0].isoformat()}..{sr[1].isoformat()}")
            if it is followed:
                why[i].append(txt + " -- the followed link's own date is in doubt")
            elif sr[1] > fe:
                why[i].append(txt + f" -- the slug reading is later than the followed END {fe.isoformat()}")
    if date_text_outside_window(followed["title"]):   # AC27 (read 2 ❌1): eligible or not, only ever adds a doubt
        why[followed["pos"]].append("anchor text carries date text outside its window -- the followed link's own date is in doubt")
    doubts = [(it, why[i]) for i, it in enumerate(items) if why[i]]
    return followed, eligible, doubts, len(dated)

NOT_READ_TITLES = ("FETCH_FAILED", "EMPTY_FEED", "PARSER_STALE", "RUN_FAILED")
NOT_READ_MATCHES = ("BULLETIN_STALE", "BULLETIN_UNDATED", "BULLETIN_NEWEST_UNSURE")
CADENCE_DAYS = 10   # weekly bulletin (7 d) + ~3 d publication lag: below this days_back, an on-time bulletin can read STALE

DF_MAX = 4          # a token shared by >=4 ledger rows is a CATEGORY, not an identity (DAEDALUS 9/10)
CAND_RE = r"[a-z\u0430-\u044f\u0451\u0456\u0457\u0454\u04390-9\-]{5,}"
PROPER_RE = r"[A-Za-z\u0410-\u044f\u0401\u0451\u0406\u0456\u0407\u0457\u0404\u04540-9\-]{5,}"

LEX_RE = r"[A-Za-z\u0410-\u044f\u0401\u0451\u0406\u0456\u0407\u0457\u0404\u04540-9\-]{4,}"

def ordinary_words(text):
    """Words written ENTIRELY in lower case, standalone, in `text` -- the desk's own evidence that a word is an
    ordinary word, not a name (OWED-45 part 2, 2026-11-29, AC-W8). URLs, file paths, back-ticked spans and single
    quoted tokens ('rostov') are removed first: those are where a NAME gets written in lower case."""
    t = re.sub(r"`[^`]*`", " ", text or "")
    t = re.sub(r"(?<![A-Za-z0-9])['\"\u2018\u201c][a-z0-9\-]+['\"\u2019\u201d](?![A-Za-z0-9])", " ", t)
    t = re.sub(r"\S*(?:https?://|www\.|/|\\)\S*", " ", t)
    t = re.sub(r"\S+\.(?:md|tsv|py|json|html?)\b", " ", t)
    return {w for w in re.findall(LEX_RE, t) if w == w.lower() and w[0].isalpha()}

def is_ordinary(tok, ordinary):
    """A token is ORDINARY if it, or any hyphen part of 4+ characters, is written in lower case in our record."""
    return tok in ordinary or any(len(p) >= 4 and p in ordinary for p in tok.split("-"))

def load_ledger(path, lexicon_paths=()):
    """Return (rows, stats). Ledger match tokens are PROPER-NOUN tokens of the raw
    Facility+Region cell, minus any token carried by >= DF_MAX rows.

    Why (DAEDALUS review 2026-09-10, measured hold-one-out on this ledger): the v1 rule
    -- any shared lower-cased token >=5 chars not on STOP -- absorbed 15/99 real distinct
    events (terse) into a DIFFERENT strike_id, i.e. DELETED them, because region words
    (tatarstan, bashkortostan, novorossiysk) and generic words (tanker, re-struck, night)
    carried the match. Rows skipped by the parser are COUNTED and printed: the ledger you
    diff against must be visibly the ledger on disk."""
    rows, skipped = [], []
    total = 0
    with open(path, encoding="utf-8") as f:
        ledger_text = f.read()
    ordinary = ordinary_words(ledger_text)
    lex_read, lex_missing, lex_replaced = [], [], {}
    for lp in lexicon_paths:
        try:
            with open(lp, "rb") as lf:
                raw = lf.read()
        except OSError:
            lex_missing.append(lp); continue
        # OWED-45 part 3 (F7, AC-F7a): a byte that is not UTF-8 costs the word it sits in, never the run.
        txt = raw.decode("utf-8", errors="replace")
        bad = txt.count("�") - raw.decode("utf-8", errors="ignore").count("�")
        if bad:
            lex_replaced[lp] = bad
        ordinary |= ordinary_words(txt)
        lex_read.append(lp)
    for ln in io.StringIO(ledger_text):  # same line semantics as iterating the file (not str.splitlines)
        if ln.startswith("#") or ln.startswith("strike_id\t") or not ln.strip():
            continue
        total += 1
        c = ln.rstrip("\n").split("\t")
        if len(c) < 16:
            skipped.append(f"{(c[0] if c else '?')}: short row ({len(c)} cols)"); continue
        try: d = dt.date.fromisoformat(c[1][:10])
        except ValueError:
            skipped.append(f"{c[0]}: unparseable date {c[1][:12]!r}"); continue
        cell = c[4] + " " + c[5]
        words = {w.lower() for w in re.findall(PROPER_RE, cell) if w[0].isupper()} - STOP
        head = facility_head(c[4])
        name_words = {w.lower() for w in re.findall(PROPER_RE, head) if w[0].isupper()} - STOP
        rows.append({"id": c[0], "date": d, "words": words, "name_words": name_words & words, "facility": c[4][:60]})
    df = {}
    for r in rows:
        for w in r["words"]: df[w] = df.get(w, 0) + 1
    generic = {w for w, n in df.items() if n >= DF_MAX}
    for r in rows:
        r["words"] = r["words"] - generic
        r["name_words"] = r["name_words"] - generic
        # OWED-45 part 2 (AC-W8): only an IDENTITY token gives a match strength; an ordinary word gives none.
        r["ident"] = {w for w in r["words"] if not is_ordinary(w, ordinary)}
    ord_names = sorted({w for r in rows for w in r["name_words"] - r["ident"]})
    stats = {"total": total, "usable": len(rows), "skipped": skipped, "generic": sorted(generic),
             "lexicon": lex_read, "lexicon_missing": lex_missing, "lexicon_replaced": lex_replaced, "ordinary_name_tokens": ord_names}
    return rows, stats

STOP = {"russia", "russian", "ukraine", "ukrainian", "drone", "drones", "strike", "struck", "attack", "attacks", "refinery", "region", "oblast", "black", "after", "with", "from", "that", "this", "were", "have", "been", "over", "into", "near", "said", "says", "kills", "killed", "military", "forces", "general", "staff", "vessel", "vessels", "cargo", "crude", "terminal", "facility", "facilities", "krasnodar", "leningrad", "waters", "approaches", "district", "republic", "port", "marine"}

FACILITY_HEAD_SEP = r" [—–-] |: |; |\. "

def facility_head(facility):
    """The facility's NAME: the Facility cell before its first ' — ', ' – ', ' - ', ': ', '; ' or '. '.
    Parentheses stay (they carry aliases: KINEF, AO PNT, Kapotnya). OWED-45 repair 2026-11-29."""
    return re.split(FACILITY_HEAD_SEP, facility or "", maxsplit=1)[0]

def diff(cand, ledger):
    """Return (ledger_match, carrying_tokens, ledger_facility, weak_near_match_id).

    A <strike_id> result is a CLAIM, not a fact -- it is the row a human does not open,
    so it must carry the evidence for its own match (DAEDALUS review finding (2)).

    OWED-45 part 2 (2026-11-29, same acceptance file, AC-W8..W13): strength counts IDENTITY tokens only
    (r["ident"]: not written in lower case anywhere in the ledger or the desk's KB, and not in lower case in
    the candidate's own text). An ordinary word ('unnamed', 'processing', 'fleet') carries no strength even
    inside the facility name, and does not count toward the two-token rule; it can still NAME a weak
    near-match. Ranking: strong first, then a facility-name match, then more identity tokens, then more
    shared whole tokens, then more shared hyphen parts, then ledger order. Hyphen parts of a candidate token ('syzran-based') can only name a
    weak near-match, never make a match strong (AC-W13).

    OWED-45 repair (2026-11-29; acceptance scripts/tests/ACCEPTANCE_OWED45_strike_feed_weak_match.md):
    a match ABSORBS the candidate only when it is STRONG -- at least one shared token is in the row's
    facility NAME (facility_head), or two or more tokens are shared. A single shared token from the
    Facility prose or the Region cell ('crimea', 'finland', 'processing', 'tankers' -- every false
    absorption on record 9/15-11/27) is WEAK: the candidate stays NONE, so a human dispositions it, and
    the near-match is returned for the note and the committed audit trail. A strong row beats a weak
    one whatever the ledger order; among equals, more shared tokens wins, then ledger order."""
    if not cand["date"]:
        return ("UNDATED", [], "", "")
    raw = cand["title"] + " " + cand["summary"][:600]
    words = set(re.findall(CAND_RE, raw.lower())) - STOP
    parts = {p for w in words if "-" in w for p in w.split("-") if len(p) >= 5} - words - STOP
    cand_ordinary = ordinary_words(raw)
    best = None
    for r in ledger:
        if abs((r["date"] - cand["date"]).days) <= 1:
            shared = (words | parts) & r["words"]
            if not shared:
                continue
            ident = (words & r.get("ident", r["words"])) - cand_ordinary
            name_hit = bool(ident & r.get("name_words", set()))
            strong = name_hit or len(ident) >= 2
            # hyphen parts rank last: they may NAME a weak near-match, never decide between rows (AC-W13)
            key = (strong, name_hit, len(ident), len(words & r["words"]), len(shared))
            if best is None or key > best[0]:
                best = (key, r["id"], sorted(shared), r["facility"])
    if not best:
        return ("NONE", [], "", "")
    if not best[0][0]:
        return ("NONE", best[2], best[3], best[1])
    return (best[1], best[2], best[3], "")

DEFAULT_OUT_DIR = "domain/energy-strikes/feed"

def run_failed_tell(cfg, err):
    """OWED-45 part 3 (F7, AC-F7c): a fatal load error still leaves today's two dated files, so a reader who opens
    'the newest FEED_CANDIDATES file' (boot 5b) reads RUN_FAILED instead of an older day's run. Never overwrites a
    file an earlier run wrote today. Best effort: a failure here is reported on stderr and does not change rc 2."""
    try:
        od = cfg.get("out_dir") if isinstance(cfg, dict) else None
        od = os.path.join(ROOT, od if isinstance(od, str) and od else DEFAULT_OUT_DIR)
        today = dt.date.today().isoformat()
        os.makedirs(od, exist_ok=True)
        msg = str(err).replace("\t", " ").replace("\n", " ")[:300]
        fp, mp = os.path.join(od, f"FEED_CANDIDATES_{today}.tsv"), os.path.join(od, f"MATCHES_{today}.tsv")
        if os.path.exists(fp):
            print(f"strike_feed: {os.path.relpath(fp, ROOT)} already exists from an earlier run today; NOT overwritten with the RUN_FAILED tell", file=sys.stderr)
        else:
            with open(fp, "w", encoding="utf-8", newline="") as f:
                f.write("# OSPREY strike feed — RUN_FAILED: the run could not load its config or ledger, so NO source was read. Treat every source as NOT read for this date.\n")
                w = csv.writer(f, delimiter="\t", lineterminator="\n"); w.writerow(COLS)
                w.writerow([today, "", "ALL", "RUN_FAILED (config/ledger unreadable; no source read — treat as NOT read)", "", "", "", msg])
        if not os.path.exists(mp):
            with open(mp, "w", encoding="utf-8", newline="") as f:
                f.write(f"# OSPREY strike feed — RUN_FAILED {today}: no source was read and nothing was matched. Error: {msg}\n")
                w = csv.writer(f, delimiter="\t", lineterminator="\n")
                w.writerow(["run_date", "pub_date", "source", "title", "url", "ledger_match", "carrying_tokens", "ledger_facility"])
        print(f"strike_feed: RUN_FAILED tell written under {os.path.relpath(od, ROOT)} for {today}", file=sys.stderr)
    except Exception as ex:
        print(f"strike_feed: could not write the RUN_FAILED tell either: {ex}", file=sys.stderr)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join(HERE, "strike_feed_config.json"))
    ap.add_argument("--days", type=int, default=None)
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    cfg = None
    try:
        with open(a.config, encoding="utf-8") as cf:
            cfg = json.load(cf)
        lex = cfg.get("lexicon", [])
        if isinstance(lex, str):   # OWED-45 part 3 (F3, AC-F7d): a single path written as a string means a one-item list
            lex = [lex]
        if not isinstance(lex, list) or not all(isinstance(x, str) for x in lex):
            raise ValueError(f"config 'lexicon' must be a list of paths, got {lex!r}")
        ledger, lstats = load_ledger(os.path.join(ROOT, cfg["ledger"]), lexicon_paths=[os.path.join(ROOT, lp) for lp in lex])  # OWED-45 part 2
    except Exception as e:
        print(f"strike_feed: cannot read config/ledger: {e}", file=sys.stderr)
        run_failed_tell(cfg, e)   # OWED-45 part 3 (F7, AC-F7c): the newest dated file must never silently be an older day's
        return 2
    for lp in lstats["lexicon_missing"]:   # AC-F7b: said where a reader looks, --quiet included
        print(f"strike_feed: WARNING lexicon NOT read (missing or unreadable): {os.path.relpath(lp, ROOT)}; ordinary-word demotion uses the remaining lexicon only", file=sys.stderr)
    for lp, n in lstats["lexicon_replaced"].items():   # AC-F7a
        print(f"strike_feed: WARNING lexicon {os.path.relpath(lp, ROOT)}: {n} byte(s) not valid UTF-8 replaced; the words they sit in may read as names (see MATCHES header)", file=sys.stderr)
    days = a.days or cfg.get("days_back", 10)
    today = dt.date.today(); cutoff = today - dt.timedelta(days=days)
    atok = [t.lower() for t in cfg["asset_tokens"]]; ptok = [t.lower() for t in cfg["place_tokens"]]; ctok = [t.lower() for t in cfg["context_tokens"]]; mtok = [t.lower() for t in cfg.get("maritime_tokens", [])]
    out_rows, summary, match_rows = [], [], []
    for src in cfg["sources"]:
        sid = src["id"]
        followed, f_notes, f_label, f_sum = None, [], "", ""
        try:
            txt = fetch(src["url"])
            if src["kind"] == "rss":
                items = parse_rss(txt)
            else:
                items = parse_html_index(txt, src.get("link_pattern", ""), src["url"])
        except Exception as e:
            out_rows.append([today.isoformat(), "", sid, "FETCH_FAILED", src["url"], "", "", str(e)[:120]])
            summary.append(f"{sid}: FETCH_FAILED ({str(e)[:60]})"); continue
        n_index = len(items)
        if src.get("follow_newest") and items:
            # L624: ONE followed bulletin -- the newest by window END (pick_newest). Every other index link is
            # dropped here, on body success AND on body failure (read-1 X1: on failure the whole index used to
            # bypass the age filter). Its freshness is LABELLED, never silently assumed (read-1 X2/d_stale).
            followed, eligible, doubts, n_dated = pick_newest(items, today)
            followed["followed"] = True
            s, e = followed["win"]
            single = followed["win_basis"] == "slug date"   # L661 AC16: one date, no window -- its END is unknown
            stale = ""
            if eligible:
                followed["date"] = e   # read-2 ⚠️16: ONE governing date per bulletin -- the window END staleness keys on
                if e < cutoff:
                    cause = (("the real newest may be a named doubt link, or " if doubts else "") + "publisher stopped, or index cached" if days >= CADENCE_DAYS else
                             f"days_back {days} < {CADENCE_DAYS} (weekly cadence + publication lag), so an on-time bulletin can read STALE at this window; re-run at the default days_back before reading this as a stopped publisher")
                    if single:
                        cause = ("the date is a single slug/anchor date with no window END (it may be the window START), so an on-time bulletin"
                                 " can read STALE up to ~7 days early (the live index carries 8-day windows); or " + cause)
                    stale = (f"latest dated bulletin window ends {e.isoformat()} < cutoff {cutoff.isoformat()} = run − days_back {days} d"
                             f" ({(today - e).days} d before run): {cause}")
            if not eligible:
                f_label = "BULLETIN_UNDATED — read manually; no usable bulletin date, freshness unknown: treat as NOT read until opened"
            elif doubts:
                f_label = (f"BULLETIN_NEWEST_UNSURE — {len(doubts)} doubt link(s): an index link could be newer than the followed bulletin, or the followed"
                           " bulletin's own date is in doubt (named in note): open the index and the named link(s) — treat as NOT read"
                           + (f"; the followed bulletin is also BULLETIN_STALE ({stale})" if stale else ""))
            elif stale:
                f_label = f"BULLETIN_STALE — {stale} — treat as NOT read"
            else:
                f_label = "BULLETIN — read manually"
            f_sum = f_label.split(" — ")[0]
            if eligible:
                where = f"latest window END of {n_dated} dated index link(s), position {followed['pos'] + 1} of {n_index} in document order"
                if len(followed.get("occ", [])) > 1:
                    n_listings = sum(len(x.get("occ", [0])) for x in items)
                    where += (f"; the followed link is listed {len(followed['occ'])} times (matching links "
                              + ", ".join(str(o + 1) for o in followed["occ"]) + f" of {n_listings}): a link above its lowest listing is a doubt link")
                if single:
                    f_notes.append(f"single date {s.isoformat()} (slug date: no window parsed, so window END unknown; this date may be the window START);"
                                   f" pub_date = this date; {where}")
                else:
                    f_notes.append(f"window {s.isoformat()}..{e.isoformat()} ({followed['win_basis']}); pub_date = window END; {where}")
            if doubts:
                f_notes.append(f"{len(doubts)} doubt link(s), NOT read unless marked FOLLOWED: "
                               + "; ".join(f"{d['url']} [{'FOLLOWED LINK: ' if d is followed else ''}{', '.join(why)}]" for d, why in doubts[:5])
                               + (f"; +{len(doubts) - 5} more" if len(doubts) > 5 else ""))
            try:
                body = norm(fetch(followed["url"]))
                followed["summary"] = body[:20000]
                if len(body) < 1500:
                    f_notes.append(f"[body not machine-readable — client-rendered page; open the URL] (body {len(body)} chars"
                                   + ("; EMPTY — possible bot-block stub" if not body else "") + ")")
                items = [followed]
            except Exception as ex:
                states = " + ".join(re.findall(r"BULLETIN_[A-Z_]+", f_label))
                out_rows.append([today.isoformat(), followed["date"].isoformat() if followed["date"] else "", sid, "FETCH_FAILED (newest post)", followed["url"], "", "",
                                 str(ex)[:120] + (" | " + states if states else "") + " | " + "; ".join(f_notes)])
                items = []  # the FETCH_FAILED row IS this source's one row
                f_sum = "FETCH_FAILED (newest post)"   # read-2 ⚠️17: the summary must not read like a successful read
        kept = 0
        # Guard applies to EVERY source kind (DAEDALUS finding (3)): an html_index yielding
        # zero items used to emit no row at all — a dead scraper looked like a quiet week.
        if not n_index:
            out_rows.append([today.isoformat(), "", sid, "EMPTY_FEED (HTTP 200, zero items — indistinguishable from a bot-block stub; treat as NOT read)", src["url"], "", "", f"kind={src['kind']}"])
        elif n_index < int(src.get("expect_min_items", 0) or 0):
            out_rows.append([today.isoformat(), "", sid, f"PARSER_STALE ({n_index} items < expect_min_items {src['expect_min_items']} — the parser, not the source, is the likely cause; treat as NOT fully read)", src["url"], "", "", ""])
        for it in items:
            # The age-filter exemption covers exactly ONE item, the followed bulletin (L624 read-1 ❌9); its
            # freshness is carried by f_label instead (BULLETIN_STALE / BULLETIN_UNDATED count as NOT read).
            if it["date"] and it["date"] < cutoff and not it.get("followed"):
                continue
            note, carry, lfac, weak = "", [], "", ""
            text = it["title"] + " " + it["summary"]
            ah, ph, ch, mh = tokens_in(text, atok), tokens_in(text, ptok), tokens_in(text, ctok), tokens_in(text, mtok)
            if it.get("followed"):
                hit = ["BULLETIN"] + ah + mh
                match = f_label
                note = "; ".join(f_notes)
            else:
                # keep rule: an ASSET token; OR a PLACE token with a strike/drone or maritime token; OR maritime + strike/drone
                if not (ah or (ph and (ch or mh)) or (mh and ch)):
                    continue
                hit = ah + ph + mh + ch
                match, carry, lfac, weak = diff(it, ledger)
                if weak:
                    note = (f"WEAK near-match NOT absorbed: {weak} shares only {','.join(carry)}, no identity word in its facility name | ledger facility: {lfac}"
                            " — row it, or dismiss it with a reason (OWED-45: a Region/prose word, or an ordinary word such as 'unnamed', is not an identity)")
                elif carry:
                    note = f"matched on: {','.join(carry)} | ledger facility: {lfac} — CLAIM, not a fact: confirm this is the facility in the headline before dismissing"
            out_rows.append([today.isoformat(), it["date"].isoformat() if it["date"] else "", sid, it["title"][:200], it["url"], ",".join(hit[:8]), match, note])
            if carry and not it.get("followed"):
                match_rows.append([today.isoformat(), it["date"].isoformat() if it["date"] else "", sid, it["title"][:200], it["url"],
                                   f"NOT_ABSORBED_WEAK:{weak}" if weak else match, ",".join(carry), lfac])
            kept += 1
        summary.append(f"{sid}: {n_index} items, {kept} kept" + (f" (followed: {f_sum})" if followed is not None else ""))
    os.makedirs(os.path.join(ROOT, cfg["out_dir"]), exist_ok=True)
    outp = os.path.join(ROOT, cfg["out_dir"], f"FEED_CANDIDATES_{today.isoformat()}.tsv")
    with open(outp, "w", encoding="utf-8", newline="") as f:
        f.write("# OSPREY strike feed — fetch-and-diff output. NONE = no STRIKES.tsv row within ±1 day sharing a PROPER-NOUN facility/vessel token (df<4, and not an ordinary word our records write in lower case) in its facility name, or two such tokens anywhere (a weaker near-match is named in the note as WEAK, OWED-45): a human rows it or dismisses it with a reason. A <strike_id> row is a CLAIM, not a fact — its note carries the tokens that made the match; confirm the named ledger facility is the one in the headline before dismissing. FETCH_FAILED / EMPTY_FEED / PARSER_STALE (title) and BULLETIN_STALE / BULLETIN_UNDATED / BULLETIN_NEWEST_UNSURE (ledger_match) mean the source was NOT read (absent ≠ quiet; stale ≠ quiet; a possibly-newer link not read ≠ quiet).\n")
        w = csv.writer(f, delimiter="\t", lineterminator="\n"); w.writerow(COLS)
        for r in out_rows: w.writerow([str(x).replace("\t", " ") for x in r])
    # The COMMITTED audit trail: one line per <strike_id> match with its carrying evidence.
    # FEED_CANDIDATES_*.tsv is git-ignored, so without this file the precision side of the
    # feed is unfalsifiable after the run (DAEDALUS finding (b)); recall alone cannot see a
    # false absorption, because a false <strike_id> produces no NONE row and no KB mention.
    mp = os.path.join(ROOT, cfg["out_dir"], f"MATCHES_{today.isoformat()}.tsv")
    with open(mp, "w", encoding="utf-8", newline="") as f:
        f.write(f"# OSPREY strike feed — COMMITTED match audit trail, run {today.isoformat()}. One row per candidate the diff absorbed into an existing strike_id.\n")
        f.write(f"# ledger: {lstats['total']} data lines, {lstats['usable']} usable, {len(lstats['skipped'])} skipped" + (f" ({'; '.join(lstats['skipped'])})" if lstats["skipped"] else "") + f"; {len(lstats['generic'])} generic tokens dropped at df>={DF_MAX}: {','.join(lstats['generic'])}\n")
        f.write("# lexicon (OWED-45 part 2): ledger + " + (", ".join(os.path.relpath(p, ROOT) for p in lstats["lexicon"]) or "nothing else")
                + (f" (MISSING: {', '.join(os.path.relpath(p, ROOT) for p in lstats['lexicon_missing'])})" if lstats["lexicon_missing"] else "")
                + (f" (NOT VALID UTF-8, bytes replaced: {', '.join(f'{os.path.relpath(p, ROOT)} {n}' for p, n in lstats['lexicon_replaced'].items())})" if lstats["lexicon_replaced"] else "")
                + f"; {len(lstats['ordinary_name_tokens'])} facility-name tokens read as ORDINARY words (no match strength): {','.join(lstats['ordinary_name_tokens'])}\n")
        f.write("# Each row is a CLAIM. Precision leg of the acceptance test: of N rows here, M confirmed at the named ledger facility.\n")
        f.write("# A ledger_match of NOT_ABSORBED_WEAK:<strike_id> is NOT an absorption: no identity token in that row's facility name and fewer than two identity tokens shared (a Region/prose word, or an ordinary word); the candidate was emitted as NONE (OWED-45, 2026-11-29). Exclude these rows from N.\n")
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["run_date", "pub_date", "source", "title", "url", "ledger_match", "carrying_tokens", "ledger_facility"])
        for r in match_rows: w.writerow([str(x).replace("\t", " ") for x in r])
    weak_n = sum(1 for r in match_rows if str(r[5]).startswith("NOT_ABSORBED_WEAK:")); none_n = sum(1 for r in out_rows if r[6] == "NONE"); fail_n = sum(1 for r in out_rows if str(r[3]).startswith(NOT_READ_TITLES) or str(r[6]).startswith(NOT_READ_MATCHES))
    if not a.quiet:
        print(f"ledger {lstats['total']} lines, {lstats['usable']} usable, {len(lstats['skipped'])} skipped" + (f" ({'; '.join(lstats['skipped'])})" if lstats["skipped"] else ""))
        print(f"strike_feed {today}: {len(out_rows)} rows -> {os.path.relpath(outp, ROOT)} | NONE={none_n} (of which WEAK near-match={weak_n}) NOT_READ={fail_n} MATCHED={len(match_rows) - weak_n} (audit -> {os.path.relpath(mp, ROOT)}) | " + " · ".join(summary))
    return 0

if __name__ == "__main__":
    sys.exit(main())
