#!/usr/bin/env python3
"""levels_page.py — build the data files behind the QQQ and KRE levels page (WILL_QUEUE 827 A and 828 A, Will 2026-12-03).

The page is a DRAWING of records the desks already keep; this script adds no level of its own.
  levels   <- AGENTS/QUBE/workbook/CHART_MARKS.tsv and AGENTS/KREW/workbook/CHART_MARKS.tsv (append-only ledgers):
              markings, and the outcome, met, filled and correction rows that cite them
  others   <- other desks' KRE lines, drawn under the owner's name and never as a KREW marking:
              AGENTS/REGINALD/registry/THRESHOLDS.tsv (metric KRE-PRICE) and AGENTS/HENRY/registry/KRE_BANDS.tsv
  calls    <- AGENTS/{QUBE,KREW}/workbook/PREDICTIONS.tsv (scored calls)
  dates    <- AGENTS/{QUBE,KREW}/workbook/CALENDAR.tsv (market dates with the desk's measured effect) and
              PROME/DOCKET.tsv (PENDING rows dated today or later whose first owner is KREW or QUBE alone)
  view     <- the line beginning "**Page line (UNSCORED, dated YYYY-MM-DD):**" in each desk's INSTRUMENT_VIEW.md
              (a note may follow the date inside the parentheses, such as a time; the page prints the date only)
  odds     <- the line beginning "**Odds state (dated YYYY-MM-DD):**" in the same file, whose first word is ON or OFF
              (the desk's own state for its scored calls; no line, or one that cannot be read, is UNAVAILABLE: the
              page never assumes ON, infers nothing from other prose, and never restarts or recomputes odds)
  note     <- the line beginning "**Ex-dividend" in the same file, copied whole and shown beside each level and call
              whose price is a dollar amount the note itself names
  prices   <- Yahoo daily bars, unadjusted closes (the basis the ledgers name), settled sessions only
  relative <- KRE against KBWB and SMH against QQQ, on dividend-adjusted closes (a ratio of unadjusted closes
              jumps on ex-dividend dates); context only, no desk level depends on it
What the script computes itself, each from a desk's own written rule and labelled on the page: a level's distance
from the last close; which markings sit within 0.5% of each other (one area); how many dated turns a marking rests
on and which are provisional (fewer than 10 sessions since the turn: the ledgers' selection rule).
The nearest level above and below is picked by position alone, from every recorded level, whatever its state: no
desk defines an "active" subset, so the script does not invent one. Each pick carries the owner's latest state.
Dates: the files hold market dates from 14 days back and PENDING desk grades from 60 days back, so the page (which
knows today's New York date) can show a passed market date as recent history and a passed grade as overdue.

Run from the repository root:  .venv/bin/python -I PROME/tools/levels_page.py [--offline] [--allow-evening] [--out DIR] [--selftest]
  --offline  build from the desks' own running price files instead of a fresh pull (they may end a session or two
             earlier; the relative line is then left out, and the page says it was not checked against a fresh pull)
  --out DIR  write the files to DIR instead of PROME/state/levels_page/ (for checking a build without touching the
             files that mirror what is published)
A normal build (WILL_QUEUE 976 A, Will 2026-12-23) checks each fund's fresh pull against the desk's running price file
over the 495 most recent dates in that file: it fills at most three dates the pull lacks and says so on the page, and
it REFUSES (exit 2, nothing written for either fund) when more are missing, when a close differs by more than a cent,
or when the pull or the desk file cannot be used. It never swaps in the saved file for a failed pull. A date missing
from BOTH is not detected, and the desk files are earlier captures from the same vendor, not a second source.
Writes CSV files to PROME/state/levels_page/ and prints one line per file. It publishes nothing. To republish,
PROME uploads the seven CSV files to the artifact as assets and points each dataset at its new file address
(the page itself, PROME/state/levels_page/index.html, changes only when the drawing changes). Prices are as of the last settled close in the file, never live
(root rule #4 governs any fill). One vendor. Rebuilt after each settled close on days PROME is in session (828 A).
"""
import argparse, csv, datetime as dt, pathlib, re, subprocess, sys
import pandas as pd

ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / ".git").exists())
OUT = ROOT / "PROME/state/levels_page"
DESKS = {
    "QQQ": {"desk": "QUBE", "saved": "AGENTS/QUBE/collection/prices/QQQ.csv",
            "peer": "SMH", "rel": "peer/fund", "rel_name": "Chips (SMH) against QQQ"},
    "KRE": {"desk": "KREW", "saved": "AGENTS/KREW/collection/prices/KRE.csv",
            "peer": "KBWB", "rel": "fund/peer", "rel_name": "KRE against the large banks (KBWB)"},
}
NEAR = 0.005        # markings within 0.5% of each other are one area: the ledgers' own "within 0.5% of a level" tolerance
WINDOW = 495        # the desk file's most recent dates a fresh pull is checked against (a two-year pull holds about 502)
MAX_FILL = 3        # missing dates filled per fund per build: Will's number (WILL_QUEUE 976, condition 2)
MAX_DIFF = 0.01     # dollars two closes for one date may differ by (condition 4)
PROVISIONAL = 10    # a turn with fewer than 10 sessions after it is provisional: the ledgers' selection rule
OPS = {"<": "under", "<=": "at or under", ">": "over", ">=": "at or over"}
DRAWABLE = {"high", "low", "zone", "gap", "average", "trend line"}
ET = dt.timezone(dt.timedelta(hours=-5))  # EST; the settled-bar cut below only needs the hour


EVENING_FROM = dt.date(2026, 12, 7)  # NYSE Arca trades these funds nearly round the clock from Sun 2026-12-06 21:00 ET (QUBE OBS-QUB-034)


def iso_head(cell):
    """A ledger's Resolve_By cell may carry words after the date ("2026-12-31 (IMMOVABLE: ...)"); the page parses a bare date.
    Return the leading YYYY-MM-DD when the cell starts with one, else the cell unchanged."""
    cell = (cell or "").strip()
    m = re.match(r"\d{4}-\d{2}-\d{2}", cell)
    return m[0] if m else cell


def settled_cut(now):
    """Last date whose daily bar is a settled close: today only after 16:30 ET, else yesterday."""
    return now.date() if (now.hour, now.minute) >= (16, 30) else now.date() - dt.timedelta(days=1)


def evening_refusal(now, offline, allow):
    """From 2026-12-07 a fresh pull at or after 20:00 ET may return a bar dated today that is not the 16:00 close.
    Returns the refusal text, or None when the run may go on. Fails closed: nobody has checked the vendor's bars yet."""
    if offline or allow or now.date() < EVENING_FROM or now.hour < 20:
        return None
    return ("levels_page: REFUSED. It is " + now.strftime("%H:%M ET") + ", at or after 20:00 ET, and from 2026-12-07 the vendor's bar dated today "
            "may include the evening session. Run between 16:30 and 20:00 ET, or use --offline, or pass --allow-evening after checking "
            "the last close against the official 16:00 close.")


class Refused(Exception):
    """One fund's prices cannot be used. The text names the fund and every finding; the build then writes nothing."""


def pull_bars(ticker):
    """The vendor's two years of daily bars, unadjusted Close and Adj Close. The one place this script goes to the network."""
    import yfinance as yf
    return yf.Ticker(ticker).history(period="2y", auto_adjust=False)


def days(dates):
    return ", ".join(d.date().isoformat() for d in dates)


def read_desk_closes(ticker):
    """The desk's running price file as a Series of closes by date, NaN where the Close is blank, not a number, zero or negative.
    Opened for reading only. Raises Refused when the file cannot serve as a reference."""
    k = DESKS[ticker]; where = f"{ticker}: {k['desk']}'s price file {k['saved']}"
    try:
        raw = pd.read_csv(ROOT / k["saved"], usecols=["Date", "Close"], dtype=str, index_col=False)
    except (OSError, ValueError) as e:  # missing, unreadable, or without the two columns
        raise Refused(f"{where} is missing, cannot be read, or has no Date and Close columns ({type(e).__name__}: {e})")
    d = pd.DataFrame({"date": pd.to_datetime(raw["Date"].str.strip(), format="%Y-%m-%d", errors="coerce"),
                      "close": pd.to_numeric(raw["Close"], errors="coerce").replace([float("inf"), float("-inf")], float("nan"))})
    d["close"] = d["close"].where(d["close"] > 0)  # zero or below is not a price: handled as a blank from here on
    if d["date"].isna().any():
        raise Refused(f"{where} has {int(d['date'].isna().sum())} row(s) whose Date is not YYYY-MM-DD")
    d = d.drop_duplicates()  # the same date with the same close, twice, is one date
    twice = d.loc[d["date"].duplicated(), "date"].drop_duplicates().sort_values()
    if len(twice):
        raise Refused(f"{where} holds a date more than once with different closes: {days(twice)}")
    return d.set_index("date")["close"].sort_index()


def read_pull(ticker):
    """The fresh pull as a frame of Close and Adj by date. A row whose Close is blank, zero or negative keeps its
    date with a blank Close: the date is known, and check_and_fill prices it from the desk's file or refuses."""
    hint = " --offline builds from the desk's own saved prices instead, unchecked, and the page then says so."
    try:
        h = pull_bars(ticker)
        df = h[["Close", "Adj Close"]].rename(columns={"Adj Close": "Adj"}).copy()
        df.index = pd.to_datetime(df.index.date)
    except Exception as e:
        raise Refused(f"{ticker}: the fresh pull failed or cannot be read ({type(e).__name__}: {e})." + hint)
    if len(df) <= 250:
        raise Refused(f"{ticker}: the fresh pull returned only {len(df)} rows (more than 250 are needed)." + hint)
    if df.index.has_duplicates:
        raise Refused(f"{ticker}: the fresh pull holds a date more than once: {days(df.index[df.index.duplicated()].unique())}." + hint)
    closes = df["Close"].dropna()
    df.loc[closes.index[closes <= 0], "Close"] = float("nan")
    return df.sort_index()


def check_and_fill(ticker, df, desk):
    """The fresh pull `df` against the desk's closes, both already cut to settled dates. Returns (df, filled dates).
    To fill: each date in the desk file's window the pull has no close for, and each date the pull itself holds without one,
    however old. Every finding is gathered before it refuses. It settles no conflict and makes no adjusted price: a filled row's Adj is blank."""
    k = DESKS[ticker]
    if len(desk) < WINDOW:
        raise Refused(f"{ticker}: {k['desk']}'s price file {k['saved']} holds {len(desk)} dates through the last settled one; {WINDOW} are needed to check a fresh pull")
    ref = desk.tail(WINDOW); found = []
    known = df.index; df = df.dropna(subset=["Close"])
    both = ref.index.intersection(df.index); missing = ref.index.union(known).difference(df.index)
    gap = (df["Close"].reindex(both) - ref.reindex(both)).abs()
    off = gap.index[gap > MAX_DIFF + 1e-6]
    if len(off):
        found.append(f"{ticker}: CONFLICT, for the owning desk {k['desk']} ({k['saved']}): {len(off)} close(s) differ by more than ${MAX_DIFF:.2f}. Neither value was chosen.\n"
                     + "\n".join(f"    {d.date()}  fresh pull {df.at[d, 'Close']:.4f}  {k['desk']} file {ref[d]:.4f}  difference {gap[d]:.4f}" for d in off))
    if len(missing) > MAX_FILL:
        found.append(f"{ticker}: the fresh pull is missing {len(missing)} dates, or a valid close for them; at most {MAX_FILL} may be filled from {k['desk']}'s file, so none was filled: {days(missing)}")
    elif len(missing) and len(off):
        found.append(f"{ticker}: the fresh pull is also missing {len(missing)} date(s), or a valid close for them: {days(missing)}")
    blank = ref.index[ref.isna()]
    fill = desk.reindex(missing); unpriced = fill.index[fill.isna()]
    if len(unpriced):
        found.append(f"{ticker}: no price in the fresh pull or in {k['desk']}'s file for a date one of them holds: {days(unpriced)}")
    if found:
        raise Refused("\n  ".join(found))
    if len(blank):
        print(f"  {ticker}: {len(blank)} row(s) of {k['desk']}'s file have no readable close and were not compared: {days(blank)}")
    extra = df.index[df.index >= ref.index[0]].difference(ref.index)
    if len(extra):
        print(f"  {ticker}: {len(extra)} date(s) in the fresh pull are not in {k['desk']}'s file and were not compared: {days(extra)}")
    if len(missing):
        df = df.reindex(df.index.union(missing)).sort_index()
        df.loc[missing, "Close"] = fill
    return df, missing


def load_prices(ticker, offline, cut):
    """(prices with averages, source text, note for the page). Raises Refused; a failed pull never becomes a saved file."""
    k = DESKS[ticker]; note = ""
    if offline:
        desk = read_desk_closes(ticker); desk = desk[desk.index.date <= cut]
        blank = desk.index[desk.isna()]
        if len(blank.intersection(desk.tail(WINDOW).index)):
            raise Refused(f"{ticker}: {k['desk']}'s price file {k['saved']} holds dates with no readable close: {days(blank.intersection(desk.tail(WINDOW).index))}")
        df = desk.dropna().to_frame("Close")
        if len(df) < 2:
            raise Refused(f"{ticker}: {k['desk']}'s price file {k['saved']} holds fewer than two settled closes")
        src = "saved desk file, offline build, not checked against a fresh pull"
        note = f"Built offline from {k['desk']}'s own saved prices ({k['saved']}). These prices were not checked against a fresh pull."
    else:
        df = read_pull(ticker); df = df[df.index.date <= cut]
        desk = read_desk_closes(ticker)
        df, filled = check_and_fill(ticker, df, desk[desk.index.date <= cut])
        src = "Yahoo daily bars, fresh pull"
        if len(filled):
            one = len(filled) == 1
            src += f"; filled from {k['desk']}'s price file: {days(filled)}"
            note = (f"The fresh price pull had no bar for {len(filled)} trading day{'' if one else 's'}, filled here from {k['desk']}'s own price file ({k['saved']}): "
                    + "; ".join(f"{d.date()} close {df.at[d, 'Close']:.2f}" for d in filled)
                    + ". That file holds the desk's own earlier captures of the same vendor's bars, not a second source. "
                    + f"The relative line has no value on {'that date' if one else 'those dates'}, because the file has no dividend-adjusted price.")
    for w in (20, 50, 200):
        df[f"sma{w}"] = df["Close"].rolling(w).mean()
    return df.tail(505).copy(), src, note


def add_relative(ticker, df, offline):
    """Adds df['rel'], the fund against its peer on dividend-adjusted closes. Returns a note when it cannot."""
    k = DESKS[ticker]; df["rel"] = float("nan")
    if offline or "Adj" not in df:
        return "The relative line is left out of this build: it needs a fresh price pull."
    try:
        h = pull_bars(k["peer"])
        p = h["Adj Close"].copy(); p.index = pd.to_datetime(p.index.date); p = p.reindex(df.index)
        df["rel"] = df["Adj"] / p if k["rel"] == "fund/peer" else p / df["Adj"]
    except Exception as e:
        print(f"  ! {ticker}: peer pull failed ({type(e).__name__}); no relative line", file=sys.stderr)
        return "The relative line is left out of this build: the comparison fund's prices did not load."
    if df["rel"].notna().sum() < 60:
        return "The relative line is left out of this build: too few sessions of the comparison fund."
    return ""


def read_tsv(path):
    rows = [l for l in open(path, encoding="utf-8").read().split("\n") if l and not l.startswith("#")]
    return list(csv.DictReader(rows, delimiter="\t"))


def base_state(status, drawn):
    s = (status or "").strip()
    if "tracked level" in s:
        return "Recomputed each session"
    if "hindsight" in s and "not hindsight" not in s:  # a desk that writes "not hindsight" drew the marking the day it formed
        return f"Not yet tested (drawn {drawn} on past prices)"
    return "Open" if s.startswith("OPEN") else s[:40]


def outcome_state(status, row_date):
    """(rank, text) for a ledger row that cites a marking; rank 0 = not a state row (a correction or a note)."""
    s = (status or "").strip()
    d = (re.search(r"\d{4}-\d{2}-\d{2}", s) or [row_date])[0]  # the session named in Status; a backfilled row is dated the day written
    if s.startswith("TESTED-HELD"):
        return 3, f"Tested: held ({d})"
    if s.startswith("TESTED-BROKE"):
        return 3, f"Tested: broke ({d})"
    if s.startswith("RETIRED"):
        return 3, f"Retired ({d})"
    if s.startswith("FILLED"):
        return 3, f"Filled ({d})"
    if s.startswith("MET"):
        return 2, f"Met, under test since {d}"
    return 0, ""


def rests_on(kind, pts, index):
    """How many dated turns a marking rests on, and how many are provisional by the ledgers' 10-session rule."""
    if kind in ("gap", "average") or not pts:
        return "—"
    n = len(pts)
    if kind == "trend line":
        return f"{n} points"
    prov = sum(1 for d, _ in pts if int((index > pd.Timestamp(d)).sum()) < PROVISIONAL)
    return f"{n} turn{'s' if n != 1 else ''}" + (f", {prov} provisional" if prov else "")


def assign_areas(levels):
    """Markings within NEAR of each other become one area. Other desks' lines and the sloping trend line stay out."""
    own = sorted((l for l in levels if l["owner_kind"] == "own" and l["kind"] != "trend line"), key=lambda l: float(l["lo"]))
    groups = []
    for l in own:
        if groups and float(l["lo"]) <= groups[-1]["hi"] * (1 + NEAR):
            groups[-1]["rows"].append(l); groups[-1]["hi"] = max(groups[-1]["hi"], float(l["hi"]))
        else:
            groups.append({"rows": [l], "lo": float(l["lo"]), "hi": float(l["hi"])})
    for g in groups:
        if len(g["rows"]) > 1:
            for l in g["rows"]:
                l["area"] = f"{g['lo']:.2f} to {g['hi']:.2f}"; l["area_n"] = str(len(g["rows"]))
    n_own = len(own) + sum(1 for l in levels if l["owner_kind"] == "own" and l["kind"] == "trend line")
    n_areas = len(groups) + (n_own - len(own))
    return f"{n_own} markings in {n_areas} places" if n_areas < n_own else f"{n_own} markings, none overlapping"


def position(lo, hi, last_close):
    if lo <= last_close <= hi:
        return "inside", 0.0
    if last_close < lo:
        return "above price", (lo / last_close - 1) * 100
    return "below price", (hi / last_close - 1) * 100


def pct_text(p):
    """A signed percentage to one decimal; a second decimal when one decimal would print zero for a distance that is not zero."""
    s = f"{p:+.1f}"
    if p != 0 and float(s) == 0:
        s = f"{p:+.2f}"
        if float(s) == 0:
            s = "+<0.01" if p > 0 else "-<0.01"
    return s


def dist_abs(lo, hi, last_close):
    """The distance in dollars and cents from the last close to the nearer edge of the level; empty when the close is inside."""
    if lo <= last_close <= hi:
        return ""
    return f"{(lo if last_close < lo else hi) - last_close:+.2f}"


def state_note(l):
    """The owner's latest state as the tiles and the summary print it. Another desk's line is graded only by its owner."""
    if l["owner_kind"] == "other":
        return f"graded only by {l['owner']}"
    return l["status"] or "no state written"


def other_lines(ticker, last_close):
    """Other desks' lines on this fund, read from a table the owner keeps. Returns (rows, sentence)."""
    if ticker != "KRE":
        return [], ""
    rows, said = [], []
    def add(owner, rid, op, val, basis, tail, as_of, date_label):
        v = float(val); pos, dist = position(v, v, last_close)
        rows.append({"id": rid, "ticker": ticker, "owner": owner, "owner_kind": "other", "kind": f"{owner}'s line",
                     "lo": f"{v:.2f}", "hi": f"{v:.2f}", "level": f"{v:.2f}", "position": pos,
                     "dist_pct": pct_text(dist) if pos != "inside" else "0.0", "dist_abs": dist_abs(v, v, last_close),
                     "why": f"{owner} watches for a close {OPS.get(op, op)} {v:g} ({basis}){tail}",
                     "status": f"{owner}'s line: whether it has fired is graded only in {owner}'s own records",
                     "touches": "—", "drawn": as_of, "anchors": "", "desk_note": f"{date_label} {as_of}", "updates": "",
                     "area": "", "area_n": "", "fold": "", "line_x1": "", "line_y1": "", "sort": f"{v:.4f}"})
    rp = ROOT / "AGENTS/REGINALD/registry/THRESHOLDS.tsv"
    if rp.exists():
        when = subprocess.run(["git", "-C", str(ROOT), "log", "-1", "--format=%cs", "--", str(rp)], capture_output=True, text=True).stdout.strip() or "date unknown"
        n = 0
        for r in read_tsv(rp):
            if (r.get("metric") or "").strip() == f"{ticker}-PRICE" and re.fullmatch(r"[\d.]+", (r.get("threshold_value") or "").strip()):
                ex = (r.get("exit_condition") or "").strip()
                add("REGINALD", r["trigger_id"].strip(), r["threshold_op"].strip(), r["threshold_value"], (r.get("value_basis") or "").strip(),
                    f". REGINALD's acute trigger. It clears on: {ex}" if ex else ". REGINALD's acute trigger", when, "registry file last changed"); n += 1
        said.append(f"REGINALD {n} (its registry, last changed {when})")
    hp = ROOT / "AGENTS/HENRY/registry/KRE_BANDS.tsv"
    if hp.exists():
        hr = [r for r in read_tsv(hp) if (r.get("instrument") or "").strip() == ticker and re.fullmatch(r"[\d.]+", (r.get("threshold_value") or "").strip())]
        for r in hr:
            add("HENRY", r["band_id"].strip(), r["threshold_op"].strip(), r["threshold_value"], (r.get("value_basis") or "").strip(),
                f". HENRY's {(r.get('band') or '').strip()} line", (r.get("as_of") or "").strip(), "level confirmed by HENRY")
        said.append(f"HENRY {len(hr)} (its own table, levels as of {max((r.get('as_of') or '') for r in hr) if hr else 'n/a'})")
    else:
        said.append("HENRY none yet (HENRY keeps its close lines in prose; a table has been asked for)")
    return rows, "Other desks' lines drawn here under their owner's name: " + "; ".join(said) + ". They are not KREW markings, and whether one has fired is graded only by its owner."


NUM = r"\d+(?:\.\d+)?"  # a price in a desk's prose: punctuation after it (a sentence's full stop) is not part of it


def anchor_points(anchors):
    """(date, price) pairs from a ledger row's Anchors cell, written 'YYYY-MM-DD@price'."""
    return [(d, float(p)) for d, p in re.findall(rf"(\d{{4}}-\d{{2}}-\d{{2}})@({NUM})", anchors or "")]


def note_range(kind, note, pts):
    """A gap's or zone's (lo, hi): from 'gap a-b' in the Notes cell, else the lowest and highest anchor price."""
    m = re.search(rf"{kind}\s+({NUM})\s*-\s*({NUM})", note or "")
    a, b = (float(m[1]), float(m[2])) if m else (min(p for _, p in pts), max(p for _, p in pts))
    return min(a, b), max(a, b)


def build_levels(ticker, px):
    desk = DESKS[ticker]["desk"]
    rows = read_tsv(ROOT / f"AGENTS/{desk}/workbook/CHART_MARKS.tsv")
    last_close = float(px["Close"].iloc[-1]); last_date = px.index[-1]
    out, notes = {}, []
    for r in rows:
        kind = (r.get("Kind") or "").strip().lower()
        anchors = r.get("Anchors") or ""; note = r.get("Notes") or ""
        cites = (r.get("Cites") or "").strip() or (re.search(r"cites\s+(CM-[A-Z]+-\d+)", anchors) or [None, ""])[1]
        cites = (re.search(r"CM-[A-Z]+-\d+", cites or "") or [""])[0]
        if kind not in DRAWABLE:
            notes.append((cites, kind, r)); continue
        pts = anchor_points(anchors)
        lo = hi = None; label = kind; x1 = y1 = ""
        if kind in ("zone", "gap"):
            lo, hi = note_range(kind, note, pts)
        elif kind in ("high", "low"):
            lo = hi = pts[0][1]
        elif kind == "average":
            w = int(re.search(r"(\d+)-day", anchors)[1]); v = float(px[f"sma{w}"].iloc[-1])
            lo = hi = round(v, 2); label = f"{w}-day average"
        elif kind == "trend line":
            (d1, p1), (d2, p2) = pts[0], pts[1]
            idx = px.index
            i1, i2 = idx.searchsorted(pd.Timestamp(d1)), idx.searchsorted(pd.Timestamp(d2))
            if i2 == i1 or i1 >= len(idx):
                continue
            slope = (p2 - p1) / (i2 - i1); v = p1 + slope * (len(idx) - 1 - i1)
            lo = hi = round(v, 2); x1, y1 = d1, p1
        pos, dist = position(lo, hi, last_close)
        drawn = r.get("Date_Drawn") or ""
        out[r["ID"]] = {
            "id": r["ID"], "ticker": ticker, "owner": desk, "owner_kind": "own", "kind": label, "lo": f"{lo:.2f}", "hi": f"{hi:.2f}",
            "level": f"{lo:.2f}" if lo == hi else f"{lo:.2f} to {hi:.2f}",
            "position": pos, "dist_pct": pct_text(dist) if pos != "inside" else "0.0", "dist_abs": dist_abs(lo, hi, last_close),
            "why": (r.get("Why_It_Matters") or "").strip(), "status": base_state(r.get("Status"), drawn),
            "touches": rests_on(kind, pts, px.index), "drawn": drawn, "anchors": anchors.strip(), "desk_note": note.strip(),
            "updates": "", "area": "", "area_n": "", "fold": "far" if note.strip().lower() == "weekly chart" else "",
            "line_x1": x1, "line_y1": f"{y1:.2f}" if y1 != "" else "", "sort": f"{(lo + hi) / 2:.4f}", "_rank": 1,
        }
    for cites, kind, r in notes:  # rows that cite a marking never draw; they change its state or sit in front of its text
        if cites not in out:
            print(f"  ! {ticker}: ledger row {r.get('ID')} ({kind}) cites nothing drawable; not shown", file=sys.stderr); continue
        o = out[cites]; when = r.get("Date_Drawn", "")
        rank, text = outcome_state(r.get("Status"), when)
        if rank >= o["_rank"]:
            o["status"], o["_rank"] = text, rank
        txt = (r.get("Why_It_Matters") or "").strip()
        if txt:
            o["updates"] = (o["updates"] + f" ¶ {r['ID']}, written {when}: {txt}").strip(" ¶")
    levels = list(out.values())
    others, others_note = other_lines(ticker, last_close)
    levels += others
    areas = assign_areas(levels)
    return sorted(levels, key=lambda d: -float(d["sort"])), last_close, last_date, others_note, areas


def track_line(levels):
    """One sentence on how much track record the desk's own markings have; counts only, from the state cells."""
    own = [l for l in levels if l["owner_kind"] == "own"]
    n = len(own); st = lambda *k: sum(1 for l in own if l["status"].startswith(k))
    g, m, u, r = st("Tested", "Retired", "Filled"), st("Met"), st("Not yet tested"), st("Recomputed")
    parts = [f"Track record: {g} of {n} markings graded by the desk"]
    if m:
        parts.append(f"{m} met and under test")
    if u:
        parts.append(f"{u} drawn on past prices and not yet tested")
    if r:
        parts.append(f"{r} recomputed each session")
    if n - g - m - u - r:
        parts.append(f"{n - g - m - u - r} open")
    return "; ".join(parts) + "."


def page_line(desk, text=None):
    """The desk's one dated, unscored line for this page, from its INSTRUMENT_VIEW.md.

    The date in the label may be followed by a note before the closing parenthesis (a time: "dated 2026-12-04 21:2x ET");
    the page prints the date only. A line that is there but whose label cannot be read is said to be unreadable, never absent.
    `text` is for the self-test; left out, the desk's file is read.
    """
    if text is None:
        p = ROOT / f"AGENTS/{desk}/INSTRUMENT_VIEW.md"
        text = p.read_text(encoding="utf-8") if p.exists() else ""
    m = re.search(r"^\*\*Page line \(UNSCORED, dated (\d{4}-\d{2}-\d{2})(?: [^)\n]*)?\):\*\*\s*(.+)$", text, re.M)
    if m:
        return f"{desk}'s own view, UNSCORED, dated {m[1]}: " + re.sub(r"[*`]", "", m[2]).strip()
    if re.search(r"^\*\*Page line", text, re.M):
        return (f"{desk} has a page line in its own file, but its label could not be read here "
                f"(expected \"Page line (UNSCORED, dated YYYY-MM-DD)\"); its view is in its own file.")
    return f"{desk} has not written a one-line view for this page yet; its view is in its own file."


def view_text(desk, text=None):
    if text is not None:
        return text
    p = ROOT / f"AGENTS/{desk}/INSTRUMENT_VIEW.md"
    return p.read_text(encoding="utf-8") if p.exists() else ""


def page_line_date(desk, text=None):
    """The date in the desk's page-line label, or '' when the line is absent or its label cannot be read."""
    m = re.search(r"^\*\*Page line \(UNSCORED, dated (\d{4}-\d{2}-\d{2})(?: [^)\n]*)?\):\*\*", view_text(desk, text), re.M)
    return m[1] if m else ""


ODDS_LABEL = "Odds state (dated YYYY-MM-DD): ON or OFF"


def odds_state(desk, text=None, today=None):
    """(state, dated, note) from the desk's own odds-state line in its INSTRUMENT_VIEW.md.

    state is ON, OFF or UNAVAILABLE. ON or OFF is returned only for ONE line of exactly the written form; anything
    else is UNAVAILABLE, and the note says why. ON is never a default and nothing is inferred from other prose
    (Will, 2026-12-20: "Missing or unreadable status means status unavailable, never an assumed ACTIVE state").
    The script copies the desk's state; it restarts and recomputes nothing.

    The convention the desks are given (Will, 2026-12-21): exactly one current line, a bare date and a bare word,
        **Odds state (dated 2026-12-21):** ON
    replaced and re-dated each day, with explanations kept in the Page line or the owner record, not on this line.

    What this function does is FORMAT VALIDATION of that line. It also refuses some malformed or doubled input (a
    second line that starts the label or holds "odds state ... dated", a line inside a code fence or an HTML comment,
    a date that is not a date or is after today, a word joined to another, a reason that repeats ON or OFF).
    It is NOT a contradiction detector and makes no promise beyond the convention. Known inputs that read ON although
    a person would not take the file that way are listed, as accepted limitations, in
    PROME/tools/tests/ACCEPTANCE_levels_page_render_repair_2026-12-20.md. That the declared state is true and
    consistent with the rest of the desk's file is the owner's responsibility; a conflict PROME meets while
    reconciling inputs at a rebuild goes back to the owner and is never resolved to ON here.
    """
    text = view_text(desk, text)
    today = today or dt.datetime.now(ET).date()
    # Counted loosely: any line that starts an odds-state label, or holds "odds state (dated" in any capitals, spacing or markup.
    # (zero-width characters are dropped first; \W spans spaces of every kind, hyphens, brackets and markup)
    loose = re.compile(r"^[ \t>]*\*\*odds state|odds\W*state\W*dated", re.I)
    lines = [ln for ln in re.split(r"\r\n|\r|\n", text) if loose.search(re.sub(r"[\u200b-\u200f\u2060\ufeff]", "", ln))]
    unread = lambda why: ("UNAVAILABLE", "", f"{desk} has an odds-state line in its own file, but it could not be read here: {why} "
                                              f"(expected \"{ODDS_LABEL}\", then a full stop and the reason). The state is not assumed.")
    if not lines:
        return "UNAVAILABLE", "", f"{desk} has not written an odds-state line for this page. The state is not assumed; its view is in its own file."
    if len(lines) > 1:
        return unread(f"the file holds {len(lines)} such lines and the script does not choose between them")
    m = re.fullmatch(r"\*\*Odds state \(dated ([0-9]{4}-[0-9]{2}-[0-9]{2})(?: [0-9]{1,2}:[0-9]{2}(?: ET)?)?\):\*\*[ \t]*(\*\*)?(ON|OFF)(?(2)\*\*)(?:[ \t]*|[.:;][ \t]*(\S.*)?|[ \t]+[—–][ \t]+(\S.*))", lines[0].rstrip(" \t"))
    if not m:
        return unread("its label, date or word is not in the written form")
    at = text.index(lines[0])
    if any(s.start() < at < s.end() for s in re.finditer(r"<!--.*?(?:-->|\Z)|^[ \t]*(```|~~~).*?(?:^[ \t]*\1|\Z)", text, re.S | re.M)):
        return unread("it sits inside a code block or a comment")
    try:
        dated = dt.date.fromisoformat(m[1])
    except ValueError:
        return unread(f"{m[1]} is not a date")
    if dated > today:
        return unread(f"its date, {m[1]}, is after the day these files were built")
    rest = re.sub(r"[*`]", "", m[4] or m[5] or "").strip()
    if re.search(r"(?<![A-Za-z])(ON|OFF)(?![A-Za-z])", rest):
        return unread("the reason after the word holds ON or OFF again, so the line says two things")
    return m[3], m[1], f"{desk}'s own line, dated {m[1]}" + (f": {rest}" if rest else ".")


def exdiv_note(desk, text=None):
    """(note, amounts): the desk's own ex-dividend line, whole, and the dollar amounts it names. ('', set()) when there is none."""
    text = view_text(desk, text)
    m = re.search(r"^\*\*Ex-dividend[^\n]*$", text, re.M)
    if not m:
        return "", set()
    line = re.sub(r"[*`]", "", m[0]).strip()
    dated = page_line_date(desk, text)
    amounts = {round(float(a), 2) for a in re.findall(rf"\$({NUM})", line)}
    return f"{desk}'s note, from its view dated {dated or 'date not read'}: {line}", amounts


def call_mark(confidence):
    """(mark, mark_date): the leading percentage of a Confidence cell and the first date written after it.

    The cell's first figure is the desk's current mark; what follows in brackets is its history. A cell that does not
    begin with a percentage gives no mark: the page then says so and takes nothing from the history."""
    c = (confidence or "").strip()
    m = re.match(r"(\d+(?:\.\d+)?%)", c)
    if not m:
        return "", ""
    d = re.search(r"\[(\d{4}-\d{2}-\d{2})", c)
    return m[1], d[1] if d else ""


def build_calls(today, notes=None):
    rows = []
    for t, c in DESKS.items():
        note, amounts = (notes or {}).get(t, ("", set()))
        for r in read_tsv(ROOT / f"AGENTS/{c['desk']}/workbook/PREDICTIONS.tsv"):
            if not (r.get("ID") or "").strip():
                continue
            text = (r.get("Prediction") or "").strip()
            m = re.search(r"(AT OR ABOVE|AT OR BELOW|ABOVE|BELOW)\s+\$?(\d+(?:\.\d+)?)", text)
            mark, mark_date = call_mark(r.get("Confidence", ""))
            rows.append({"id": r["ID"], "ticker": t, "desk": c["desk"], "registered": r.get("Date_Made") or r.get("Date", ""),
                         "resolve_by": iso_head(r.get("Resolve_By", "")), "confidence": r.get("Confidence", ""),
                         "level": m[2] if m else "", "side": m[1].lower() if m else "",
                         "status": (r.get("Status") or "").strip(), "call": text.split(". Series:")[0][:240],
                         "mark": mark, "mark_date": mark_date,
                         "caveat": note if m and round(float(m[2]), 2) in amounts else ""})
    return rows


MARKET_BACK = 14  # days of passed market dates kept in the file: the page lists them as recent history
GRADE_BACK = 60   # days back a PENDING desk grade is kept: the page shows it as overdue until its owner closes the row


def file_date(path):
    """The date of the last commit that changed a file, or 'date unknown'."""
    return subprocess.run(["git", "-C", str(ROOT), "log", "-1", "--format=%cs", "--", str(path)], capture_output=True, text=True).stdout.strip() or "date unknown"


def build_events(today):
    rows, horizon, left_off, said, cal_dates = [], today + dt.timedelta(days=75), [], {}, {}
    for n, line in enumerate(open(ROOT / "PROME/DOCKET.tsv", encoding="utf-8").read().split("\n"), start=1):
        c = line.split("\t")
        if len(c) < 4 or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", c[0]) or not c[3].lstrip().startswith("PENDING"):
            continue
        d = dt.date.fromisoformat(c[0])
        if not (today - dt.timedelta(days=GRADE_BACK) <= d <= horizon):  # a PENDING row dated before today is still owed
            continue
        desk_first = any(c[2].strip().startswith(k["desk"]) for k in DESKS.values())
        if desk_first and re.search(r"/\s*PROME\b", c[2]):  # a desk row PROME co-owns ("QUBE/PROME", "KREW and QUBE (owners) / PROME (...)")
            left_off.append(f"L{n}")  # is process work, or the resolution of a scored call already drawn as a diamond: off the page
            continue
        for t, k in DESKS.items():
            if c[2].strip().startswith(k["desk"]):  # the desk is the row's FIRST owner; PROME's own process rows stay off the page
                title = re.sub(r"\s+", " ", c[1]).strip()
                title = re.split(r" \(|: ", title, maxsplit=1)[0]  # the row's headline only: no quoted words, no names
                title = re.sub(r"^[A-Z]+(?: AND [A-Z]+)? — ", "", title).capitalize()
                title = re.sub(r"\b(qqq|kre|krew|qube|prome|[a-z]{2,4}-\d+)\b", lambda m: m[0].upper(), title).replace("nasdaq", "Nasdaq")
                if len(title) > 110:
                    title = title[:110].rsplit(" ", 1)[0] + "…"
                rows.append({"key": f"L{n}-{t}", "date": c[0], "ticker": t, "desk": k["desk"], "what": title, "docket_line": str(n),
                             "kind": "desk grade", "effect": "", "source": f"coordinator's calendar, line {n}"})
    for t, k in DESKS.items():  # market dates the desk keeps, each with what the desk has measured the date to do
        p = ROOT / f"AGENTS/{k['desk']}/workbook/CALENDAR.tsv"
        if not p.exists():
            said[t] = f"{k['desk']} keeps no calendar file yet, so no market dates are shown for {t}."
            cal_dates[t] = ""
            continue
        cal_dates[t] = file_date(p)
        n = 0
        for i, r in enumerate(read_tsv(p), start=1):
            ds = (r.get("Date") or "").strip()
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", ds) or not (today - dt.timedelta(days=MARKET_BACK) <= dt.date.fromisoformat(ds) <= horizon):
                continue
            n += dt.date.fromisoformat(ds) >= today
            rows.append({"key": f"CAL-{t}-{i}", "date": ds, "ticker": t, "desk": k["desk"], "what": (r.get("Event") or "").strip(), "docket_line": "",
                         "kind": "market date", "effect": (r.get("Measured_Effect") or "").strip() or "not tested",
                         "source": f"{k['desk']}: {(r.get('Source') or '').strip()}"})
        said[t] = "" if n else f"{k['desk']}'s calendar file has no date in the next 75 days."
    print(f"  events: {len(rows)} shown; left off as PROME co-owned (process work or a scored call's own date): {', '.join(left_off) or 'none'}")
    return sorted(rows, key=lambda r: (r["date"], r["ticker"], r["kind"] != "market date")), said, cal_dates


def selftest():
    """Falsification set for the two guards added 2026-12-03 (WILL_QUEUE 828 corrections)."""
    t = lambda y, m, d, hh, mm: dt.datetime(y, m, d, hh, mm, tzinfo=ET)
    cases = [  # (now, offline, allow, refused?)
        (t(2026, 12, 4, 21, 0), False, False, False),   # before the change date: evening run allowed
        (t(2026, 12, 7, 16, 45), False, False, False),  # ordinary after-close run
        (t(2026, 12, 7, 19, 59), False, False, False),
        (t(2026, 12, 7, 20, 0), False, False, True),    # the boundary refuses
        (t(2026, 12, 8, 23, 30), False, False, True),
        (t(2026, 12, 8, 23, 30), True, False, False),   # offline never pulls
        (t(2026, 12, 8, 23, 30), False, True, False),   # explicit override
        (t(2026, 12, 9, 9, 0), False, False, False),    # morning: cut is yesterday; the bar dated yesterday is not guarded (declared limit)
    ]
    bad = [c for c in cases if (evening_refusal(c[0], c[1], c[2]) is not None) != c[3]]
    lv = lambda st: {"status": st, "owner_kind": "own"}
    tl = track_line([lv(base_state("OPEN (hindsight: drawn 2026-12-02)", "2026-12-02")), lv(base_state("OPEN (tracked level)", "")),
                     lv(outcome_state("TESTED-HELD", "2026-12-09")[1]), lv(outcome_state("MET 2026-12-02 close 68.45", "2026-12-03")[1]),
                     {"status": "REGINALD's line", "owner_kind": "other"}])
    ok_tl = tl == "Track record: 1 of 4 markings graded by the desk; 1 met and under test; 1 drawn on past prices and not yet tested; 1 recomputed each session."
    ok_st = (outcome_state("MET 2026-12-02 close 68.45", "2026-12-03") == (2, "Met, under test since 2026-12-02")  # the met session, not the day written
             and outcome_state("FILLED 2026-12-04", "2026-12-04") == (3, "Filled (2026-12-04)") and outcome_state("CORRECTION (no outcome)", "x")[0] == 0
             and outcome_state("TESTED-BROKE", "2026-12-03") == (3, "Tested: broke (2026-12-03)"))
    mk = lambda i, lo, hi, kind="zone", ok="own": {"id": i, "lo": str(lo), "hi": str(hi), "kind": kind, "owner_kind": ok}
    al = [mk("a", 100, 101), mk("b", 101.4, 101.4, "low"), mk("c", 102.5, 103), mk("t", 101, 101, "trend line"), mk("o", 100.5, 100.5, "x", "other")]
    ok_ar = assign_areas(al) == "4 markings in 3 places" and al[0].get("area") == "100.00 to 101.40" and "area" not in al[2] and "area" not in al[3] and "area" not in al[4]
    idx = pd.to_datetime(["2026-11-%02d" % d for d in range(2, 27)])
    ok_ro = (rests_on("zone", [("2026-11-03", 1.0), ("2026-11-20", 1.0)], idx) == "2 turns, 1 provisional" and rests_on("gap", [("2026-11-03", 1.0)], idx) == "—"
             and rests_on("low", [("2026-11-03", 1.0)], idx) == "1 turn" and rests_on("trend line", [("2026-11-03", 1.0), ("2026-11-04", 1.0)], idx) == "2 points")
    own = lambda cell: bool(re.search(r"/\s*PROME\b", cell))
    ok_own = own("QUBE/PROME") and own("KREW and QUBE (owners) / PROME (wakes each)") and not own("KREW (owner) · REGINALD and TERRY informed · PROME reads the result") and not own("QUBE")
    pl = lambda label: page_line("DESK", f"# title\n\n{label} A *view* of `it`.\n")
    absent, unreadable = page_line("DESK", "# title\n\nno line here\n"), "has a page line in its own file, but its label could not be read"
    ok_pl = (pl("**Page line (UNSCORED, dated 2026-12-04):**") == "DESK's own view, UNSCORED, dated 2026-12-04: A view of it."
             and pl("**Page line (UNSCORED, dated 2026-12-04 21:2x ET):**") == "DESK's own view, UNSCORED, dated 2026-12-04: A view of it."
             and "has not written" in absent and unreadable not in absent
             and all(unreadable in pl(bad_label) and "has not written" not in pl(bad_label) for bad_label in (
                 "**Page line (UNSCORED):**", "**Page line (UNSCORED, dated 12/04/2026):**", "**Page line (dated 2026-12-04):**",
                 "**Page line (UNSCORED, dated 2026-12-0421:2x):**", "**Page line (UNSCORED, dated 2026-12-04 21:2x ET**")))
    two = [("2026-12-04", 652.06), ("2026-12-07", 648.66)]  # a price followed by sentence punctuation (ACCEPTANCE_levels_page_number_parse_2026-12-07.md)
    ok_np = (note_range("gap", "gap 648.66-652.06. Selection rule of 2026-12-02", []) == (648.66, 652.06)
             and note_range("gap", "gap 718.07-720.30", []) == (718.07, 720.30) and note_range("zone", "zone 70.71 - 70.35, weekly", []) == (70.35, 70.71)
             and note_range("gap", "(gap 648-652); filled when covered", []) == (648.0, 652.0) and note_range("gap", "gap 648.66-652.06)", []) == (648.66, 652.06)
             and note_range("gap", "no range written here.", two) == (648.66, 652.06) and note_range("zone", "", two) == (648.66, 652.06)
             and anchor_points("2026-12-04@652.06 (low); 2026-12-07@648.66.") == two and anchor_points("2026-10-06@759, then nothing") == [("2026-10-06", 759.0)]
             and anchor_points("") == [] and anchor_points(None) == [])
    fwd = base_state("OPEN (drawn the day it formed; not hindsight)", "2026-12-07")
    ok_bs = (fwd == "Open" and base_state("OPEN (hindsight: drawn 2026-12-02 on past anchors; untested until price meets it again)", "2026-12-02") == "Not yet tested (drawn 2026-12-02 on past prices)"
             and base_state("OPEN (tracked level)", "") == base_state("OPEN (tracked level, recomputed each session; not a fixed line)", "") == "Recomputed each session"
             and base_state("", "2026-12-07") == "" and base_state(None, "") == ""
             and track_line([lv(fwd), lv(base_state("OPEN (hindsight: drawn 2026-12-02)", "2026-12-02"))])
             == "Track record: 0 of 2 markings graded by the desk; 1 drawn on past prices and not yet tested; 1 open.")
    # 2026-12-20 repair (ACCEPTANCE_levels_page_render_repair_2026-12-20.md): odds state, short mark, distance, ex-dividend note
    day = dt.date(2026, 12, 21)
    od = lambda line: odds_state("DESK", f"# title\n\n**Page line (UNSCORED, dated 2026-12-18):** a view.\n\n{line}\n", day)
    na = lambda line: od(line)[0] == "UNAVAILABLE" and od(line)[1] == "" and "could not be read" in od(line)[2]
    L = "**Odds state (dated 2026-12-20):** "
    ok_od = (od(L + "OFF. One serious event is open; rule in `THESIS.md` § 3a.")
             == ("OFF", "2026-12-20", "DESK's own line, dated 2026-12-20: One serious event is open; rule in THESIS.md § 3a.")
             and od("**Odds state (dated 2026-12-21 16:40 ET):** ON") == ("ON", "2026-12-21", "DESK's own line, dated 2026-12-21.")
             and od("**Odds state (dated 2026-12-21):** **OFF** — waiting on a funding line")[:2] == ("OFF", "2026-12-21")
             and od(L + "ON.")[:2] == ("ON", "2026-12-20") and od(L + "ON: rule v1, nothing suspends it")[0] == "ON" and od(L + "OFF; see THESIS § 3a")[0] == "OFF"
             and od("")[0] == "UNAVAILABLE" and "has not written" in od("")[2] and "could not be read" not in od("")[2]
             and odds_state("DESK", "", day)[0] == "UNAVAILABLE"
             and all(na(bad_line) for bad_line in (
                 "**Odds state:** OFF", "**Odds state (dated 12/20/2026):** OFF", L + "ACTIVE", L + "OFFLINE", L.rstrip(), L + "maybe ON", L + "on",
                 "**Odds state (dated 2026-12-20)** OFF",
                 # the independent reader's counterexamples, 2026-12-20: a word joined to something else, or said twice, is not a state
                 L + "ON hold", L + "ON/OFF", L + "ON, suspended pending review", L + "ON not", L + "ON-hold", L + "ON — but OFF since the 19th",
                 L + "ON. But OFF since the 19th", L + "OFF. Back ON at Monday's close", L + "**ON hold**", L + "**ON", L + "ON OFF",
                 # a date that is not a date, or is after the build day
                 "**Odds state (dated 2026-99-99):** ON", "**Odds state (dated 2031-12-20):** ON", "**Odds state (dated 2026-12-22):** OFF",
                 # two lines: the script does not choose, whichever comes first, quoted, indented or fenced
                 "**Odds state (dated 2026-12-01):** ON\n\n" + L + "OFF", L + "OFF\n\n**Odds state (dated 2026-12-01):** ON",
                 "```\n**Odds state (dated 2026-12-01):** ON\n```\n\n" + L + "OFF", "> **Odds state (dated 2026-12-01):** ON\n\n" + L + "OFF",
                 "  " + L + "ON",
                 # the second reader's counterexamples, 2026-12-20: a second line in a form the first count did not see, either order
                 "**Odds state (dated 2026-12-01):** ON\n\n- " + L + "OFF", L + "ON\n\n- **Odds state (dated 2026-12-21):** OFF",
                 L + "ON\n\n| **Odds state (dated 2026-12-21):** OFF |", L + "ON\n\n## **Odds state (dated 2026-12-21):** OFF",
                 L + "ON\n\n**Odds State (dated 2026-12-21):** OFF", L + "ON\n\n**ODDS STATE (dated 2026-12-21):** OFF",
                 L + "ON\n\n**Odds  state (dated 2026-12-21):** OFF", L + "ON\n\n**Odds\u00a0state (dated 2026-12-21):** OFF",
                 L + "ON\n\n*Odds state (dated 2026-12-21):* OFF", L + "ON\n\n<!-- **Odds state (dated 2026-12-21):** OFF -->",
                 L + "ON\n\nWas: Odds state (dated 2026-12-19): OFF", L + "ON\n\nOdds-state, dated 2026-12-21: OFF",
                 L + "ON\n\n**O\u200bdds state (dated 2026-12-21):** OFF", L + "ON\n\n**odds state:** OFF", L + "ON\n\n**Odds state history:** see archive",
                 L + "ON\r\n\r\n- **Odds state (dated 2026-12-21):** OFF\r", L + "ON\rOdds state (dated 2026-12-21): OFF",
                 # a lone line that is an example or commented out, and a note in the date that takes the state back
                 "<!--\n" + L + "ON\n-->", "```\n" + L + "ON\n```", "~~~\n" + L + "ON\n~~~", "```\n" + L + "ON",
                 "**Odds state (dated 2026-12-20 superseded):** ON", "**Odds state (dated 2026-12-20 NOT IN FORCE; ignore):** ON",
                 "**Odds state (dated 2026-12-20 was OFF):** ON", "**Odds state (dated 2026-12-2٠):** ON"))
             and od(L + "ON\r\n")[0] == "ON" and od("**Odds state (dated 2026-12-21 9:05):** OFF")[0] == "OFF"
             # prose that names the odds state without the dated label is not a second line and not a state
             and od("**View dated 2026-12-18. Odds state rewritten 2026-12-20: OFF today.**\n\n" + L + "ON. Fixture.")[0] == "ON"
             # prose that says OFF elsewhere is not a state line: nothing is inferred from it
             and od("**View dated 2026-12-18. Odds state rewritten 2026-12-20: OFF today.**")[0] == "UNAVAILABLE"
             and "has not written" in od("The odds are OFF today.")[2])
    ok_cm = (call_mark("80% [2026-12-18 16:31 ET re-mark, THESIS v10] (was 70% [2026-12-17 16:33 ET re-mark])") == ("80%", "2026-12-18")
             and call_mark("2% [2026-12-18 16:32 ET re-mark, THESIS v17]") == ("2%", "2026-12-18") and call_mark("12.5%") == ("12.5%", "")
             and call_mark("about half (was 45% [2026-12-10])") == ("", "") and call_mark("") == ("", "") and call_mark(None) == ("", "")
             and call_mark("x" * 5000) == ("", ""))
    ok_di = (pct_text(0.0339) == "+0.03" and pct_text(-0.0339) == "-0.03" and pct_text(1.26) == "+1.3" and pct_text(-1.9) == "-1.9"
             and pct_text(0.049) == "+0.05" and pct_text(0.05) == "+0.1" and pct_text(0.0) == "+0.0" and pct_text(0.0001) == "+<0.01" and pct_text(-0.0001) == "-<0.01"
             and dist_abs(678.13, 678.13, 677.90) == "+0.23" and dist_abs(661.73, 670.01, 677.90) == "-7.89" and dist_abs(600.0, 700.0, 677.90) == ""
             and state_note({"owner_kind": "other", "owner": "REGINALD", "status": "x"}) == "graded only by REGINALD"
             and state_note({"owner_kind": "own", "owner": "QUBE", "status": "Filled (2026-12-09)"}) == "Filled (2026-12-09)"
             and state_note({"owner_kind": "own", "owner": "QUBE", "status": ""}) == "no state written")
    view = ("**Page line (UNSCORED, dated 2026-12-18):** a view.\n\n**Ex-dividend Mon 12/21** (about $0.41, not declared). Closes are unadjusted. "
            "If the close plus the dividend is above $60.00, a close at or under $60 is the dividend alone and changes nothing here.\n")
    xn, xa = exdiv_note("DESK", view)
    ok_xd = (xa == {0.41, 60.0} and xn.startswith("DESK's note, from its view dated 2026-12-18: Ex-dividend Mon 12/21 (about $0.41, not declared). Closes are unadjusted.")
             and xn.endswith("a close at or under $60 is the dividend alone and changes nothing here.")
             and exdiv_note("DESK", "**Page line (UNSCORED, dated 2026-12-18):** a view.\n") == ("", set())
             and exdiv_note("DESK", "The fund goes ex-dividend at $60 soon.\n") == ("", set()) and page_line_date("DESK", view) == "2026-12-18" and page_line_date("DESK", "") == "")
    print(f"selftest: evening guard {len(cases) - len(bad)}/{len(cases)}; track line {'ok' if ok_tl else 'FAIL: ' + tl}; owner rule {'ok' if ok_own else 'FAIL'}; "
          f"states {'ok' if ok_st else 'FAIL'}; areas {'ok' if ok_ar else 'FAIL'}; rests-on {'ok' if ok_ro else 'FAIL'}; page line {'ok' if ok_pl else 'FAIL'}; "
          f"number parse {'ok' if ok_np else 'FAIL'}; open state {'ok' if ok_bs else 'FAIL'}; odds state {'ok' if ok_od else 'FAIL'}; call mark {'ok' if ok_cm else 'FAIL'}; "
          f"distance {'ok' if ok_di else 'FAIL'}; ex-dividend note {'ok' if ok_xd else 'FAIL'}")
    sys.exit(0 if not bad and ok_tl and ok_own and ok_st and ok_ar and ok_ro and ok_pl and ok_np and ok_bs and ok_od and ok_cm and ok_di and ok_xd else 1)


def write(name, rows, cols):
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    print(f"  {name}: {len(rows)} rows")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--offline", action="store_true"); ap.add_argument("--allow-evening", action="store_true")
    ap.add_argument("--selftest", action="store_true"); ap.add_argument("--out"); a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.out:
        global OUT
        OUT = pathlib.Path(a.out).resolve()
    now = dt.datetime.now(ET); cut = settled_cut(now); today = now.date()
    msg = evening_refusal(now, a.offline, a.allow_evening)
    if msg:
        print(msg); sys.exit(2)
    events, cal_said, cal_dates = build_events(today)
    summary, notes = [], {}
    LCOLS = ["id", "ticker", "owner", "owner_kind", "kind", "level", "lo", "hi", "position", "dist_pct", "why", "updates", "status", "touches",
             "area", "area_n", "fold", "drawn", "anchors", "desk_note", "line_x1", "line_y1", "dist_abs", "state_note", "caveat"]
    loaded, refused, files = {}, [], []  # both funds are loaded and checked, then everything is built, before the first file is written
    for t in DESKS:
        try:
            loaded[t] = load_prices(t, a.offline, cut)
        except Refused as e:
            refused.append(str(e))
    if refused:
        print("levels_page: REFUSED. No file was written, for either fund.\n  " + "\n  ".join(refused)); sys.exit(2)
    for t in DESKS:
        px, src, source_note = loaded[t]
        rel_note = add_relative(t, px, a.offline)
        levels, last_close, last_date, others_note, areas = build_levels(t, px)
        desk = DESKS[t]["desk"]
        notes[t] = exdiv_note(desk)
        for l in levels:  # the desk's ex-dividend note stands beside each single-price level the note itself names
            l["state_note"] = state_note(l)
            l["caveat"] = notes[t][0] if l["lo"] == l["hi"] and round(float(l["lo"]), 2) in notes[t][1] else ""
        o_state, o_dated, o_note = odds_state(desk)
        prev = float(px["Close"].iloc[-2])
        above = [l for l in levels if l["position"] == "above price"]; below = [l for l in levels if l["position"] == "below price"]
        inside = [l for l in levels if l["position"] == "inside"]
        na, nb = (above[-1] if above else None), (below[0] if below else None)
        name = lambda l: l["id"] if l["owner_kind"] == "own" else f"{l['kind']}, {l['id']}"
        far = lambda l: f"{l['level']} ({name(l)}, {l['dist_abs']}, {l['dist_pct']}%; {l['state_note']})"
        summary.append({"ticker": t, "desk": DESKS[t]["desk"], "last_date": last_date.date().isoformat(), "last_close": f"{last_close:.2f}",
                        "chg_pct": f"{(last_close / prev - 1) * 100:+.2f}", "levels": str(len(levels)),
                        "inside": "; ".join(f"{l['level']} ({name(l)}; {l['state_note']})" for l in inside) or "none",
                        "next_above": far(na) if na else "none",
                        "next_below": far(nb) if nb else "none",
                        "track": track_line(levels), "areas": areas, "view": page_line(DESKS[t]["desk"]), "others": others_note,
                        "cal": cal_said.get(t, ""), "rel_name": DESKS[t]["rel_name"], "rel_note": rel_note,
                        "price_source": src, "built": now.strftime("%Y-%m-%d %H:%M ET"),
                        "view_dated": page_line_date(desk), "odds_state": o_state, "odds_dated": o_dated, "odds_note": o_note,
                        "exdiv_note": notes[t][0], "cal_updated": cal_dates.get(t, ""), "source_note": source_note})
        prows = [{"date": d.date().isoformat(), "close": f"{r.Close:.2f}",
                  "sma20": "" if pd.isna(r.sma20) else f"{r.sma20:.2f}", "sma50": "" if pd.isna(r.sma50) else f"{r.sma50:.2f}",
                  "sma200": "" if pd.isna(r.sma200) else f"{r.sma200:.2f}", "rel": "" if pd.isna(r.rel) else f"{r.rel:.5f}"} for d, r in px.iterrows()]
        files.append((f"prices_{t.lower()}.csv", prows, ["date", "close", "sma20", "sma50", "sma200", "rel"]))
        files.append((f"levels_{t.lower()}.csv", levels, LCOLS))
        print(f"  {t}: closes through {last_date.date()} ({src}); last close {last_close:.2f}; {areas}; {sum(1 for l in levels if l['owner_kind'] == 'other')} other-desk lines; "
              f"odds state {o_state}{' dated ' + o_dated if o_dated else ''}; ex-dividend note on {sum(1 for l in levels if l['caveat'])} level(s)")
    files.append(("summary.csv", summary, list(summary[0].keys())))
    files.append(("calls.csv", build_calls(today, notes), ["id", "ticker", "desk", "registered", "resolve_by", "confidence", "level", "side", "status", "call",
                                                          "mark", "mark_date", "caveat"]))
    files.append(("events.csv", events, ["key", "date", "ticker", "desk", "what", "docket_line", "kind", "effect", "source"]))
    for f in files:
        write(*f)

if __name__ == "__main__":
    main()
