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
  prices   <- Yahoo daily bars, unadjusted closes (the basis the ledgers name), settled sessions only
  relative <- KRE against KBWB and SMH against QQQ, on dividend-adjusted closes (a ratio of unadjusted closes
              jumps on ex-dividend dates); context only, no desk level depends on it
What the script computes itself, each from a desk's own written rule and labelled on the page: a level's distance
from the last close; which markings sit within 0.5% of each other (one area); how many dated turns a marking rests
on and which are provisional (fewer than 10 sessions since the turn: the ledgers' selection rule).

Run from the repository root:  .venv/bin/python -I PROME/tools/levels_page.py [--offline] [--allow-evening] [--selftest]
  --offline  use the desks' saved price files instead of a fresh pull (they may end a session or two earlier;
             the relative line is then left out)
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
    "QQQ": {"desk": "QUBE", "saved": "AGENTS/QUBE/collection/2026-12-02_A1_price-history/sources/yahoo_QQQ.csv",
            "peer": "SMH", "rel": "peer/fund", "rel_name": "Chips (SMH) against QQQ"},
    "KRE": {"desk": "KREW", "saved": "AGENTS/KREW/collection/volatility/source/KRE_ohlc.csv",
            "peer": "KBWB", "rel": "fund/peer", "rel_name": "KRE against the large banks (KBWB)"},
}
NEAR = 0.005        # markings within 0.5% of each other are one area: the ledgers' own "within 0.5% of a level" tolerance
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


def load_prices(ticker, offline, cut):
    src = "saved desk file"
    df = None
    if not offline:
        try:
            import yfinance as yf
            h = yf.Ticker(ticker).history(period="2y", auto_adjust=False)
            if len(h) > 250:
                df = h[["Close", "Adj Close"]].rename(columns={"Adj Close": "Adj"}).copy()
                df.index = pd.to_datetime(df.index.date); src = "Yahoo daily bars, fresh pull"
        except Exception as e:  # fall back, and say so
            print(f"  ! {ticker}: fresh pull failed ({type(e).__name__}); using the saved desk file", file=sys.stderr)
    if df is None:
        s = pd.read_csv(ROOT / DESKS[ticker]["saved"], index_col=0, parse_dates=True)
        df = s[["Close"]].copy(); df.index = pd.to_datetime(pd.to_datetime(df.index, utc=True).date)
    df = df.dropna(subset=["Close"])
    df = df[df.index.date <= cut]
    for w in (20, 50, 200):
        df[f"sma{w}"] = df["Close"].rolling(w).mean()
    return df.tail(505).copy(), src


def add_relative(ticker, df, offline):
    """Adds df['rel'], the fund against its peer on dividend-adjusted closes. Returns a note when it cannot."""
    k = DESKS[ticker]; df["rel"] = float("nan")
    if offline or "Adj" not in df:
        return "The relative line is left out of this build: it needs a fresh price pull."
    try:
        import yfinance as yf
        h = yf.Ticker(k["peer"]).history(period="2y", auto_adjust=False)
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


def other_lines(ticker, last_close):
    """Other desks' lines on this fund, read from a table the owner keeps. Returns (rows, sentence)."""
    if ticker != "KRE":
        return [], ""
    rows, said = [], []
    def add(owner, rid, op, val, basis, tail, as_of, date_label):
        v = float(val); pos, dist = position(v, v, last_close)
        rows.append({"id": rid, "ticker": ticker, "owner": owner, "owner_kind": "other", "kind": f"{owner}'s line",
                     "lo": f"{v:.2f}", "hi": f"{v:.2f}", "level": f"{v:.2f}", "position": pos,
                     "dist_pct": f"{dist:+.1f}" if pos != "inside" else "0.0",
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
            "position": pos, "dist_pct": f"{dist:+.1f}" if pos != "inside" else "0.0",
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


def build_calls(today):
    rows = []
    for t, c in DESKS.items():
        for r in read_tsv(ROOT / f"AGENTS/{c['desk']}/workbook/PREDICTIONS.tsv"):
            if not (r.get("ID") or "").strip():
                continue
            text = (r.get("Prediction") or "").strip()
            m = re.search(r"(AT OR ABOVE|AT OR BELOW|ABOVE|BELOW)\s+\$?(\d+(?:\.\d+)?)", text)
            rows.append({"id": r["ID"], "ticker": t, "desk": c["desk"], "registered": r.get("Date", ""),
                         "resolve_by": iso_head(r.get("Resolve_By", "")), "confidence": r.get("Confidence", ""),
                         "level": m[2] if m else "", "side": m[1].lower() if m else "",
                         "status": (r.get("Status") or "").strip(), "call": text.split(". Series:")[0][:240]})
    return rows


def build_events(today):
    rows, horizon, left_off, said = [], today + dt.timedelta(days=75), [], {}
    for n, line in enumerate(open(ROOT / "PROME/DOCKET.tsv", encoding="utf-8").read().split("\n"), start=1):
        c = line.split("\t")
        if len(c) < 4 or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", c[0]) or not c[3].lstrip().startswith("PENDING"):
            continue
        d = dt.date.fromisoformat(c[0])
        if not (today <= d <= horizon):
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
            continue
        n = 0
        for i, r in enumerate(read_tsv(p), start=1):
            ds = (r.get("Date") or "").strip()
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", ds) or not (today <= dt.date.fromisoformat(ds) <= horizon):
                continue
            rows.append({"key": f"CAL-{t}-{i}", "date": ds, "ticker": t, "desk": k["desk"], "what": (r.get("Event") or "").strip(), "docket_line": "",
                         "kind": "market date", "effect": (r.get("Measured_Effect") or "").strip() or "not tested",
                         "source": f"{k['desk']}: {(r.get('Source') or '').strip()}"}); n += 1
        said[t] = "" if n else f"{k['desk']}'s calendar file has no date in the next 75 days."
    print(f"  events: {len(rows)} shown; left off as PROME co-owned (process work or a scored call's own date): {', '.join(left_off) or 'none'}")
    return sorted(rows, key=lambda r: (r["date"], r["ticker"], r["kind"] != "market date")), said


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
    print(f"selftest: evening guard {len(cases) - len(bad)}/{len(cases)}; track line {'ok' if ok_tl else 'FAIL: ' + tl}; owner rule {'ok' if ok_own else 'FAIL'}; "
          f"states {'ok' if ok_st else 'FAIL'}; areas {'ok' if ok_ar else 'FAIL'}; rests-on {'ok' if ok_ro else 'FAIL'}; page line {'ok' if ok_pl else 'FAIL'}; "
          f"number parse {'ok' if ok_np else 'FAIL'}; open state {'ok' if ok_bs else 'FAIL'}")
    sys.exit(0 if not bad and ok_tl and ok_own and ok_st and ok_ar and ok_ro and ok_pl and ok_np and ok_bs else 1)


def write(name, rows, cols):
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    print(f"  {name}: {len(rows)} rows")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--offline", action="store_true"); ap.add_argument("--allow-evening", action="store_true")
    ap.add_argument("--selftest", action="store_true"); a = ap.parse_args()
    if a.selftest:
        return selftest()
    now = dt.datetime.now(ET); cut = settled_cut(now); today = now.date()
    msg = evening_refusal(now, a.offline, a.allow_evening)
    if msg:
        print(msg); sys.exit(2)
    events, cal_said = build_events(today)
    summary = []
    LCOLS = ["id", "ticker", "owner", "owner_kind", "kind", "level", "lo", "hi", "position", "dist_pct", "why", "updates", "status", "touches",
             "area", "area_n", "fold", "drawn", "anchors", "desk_note", "line_x1", "line_y1"]
    for t in DESKS:
        px, src = load_prices(t, a.offline, cut)
        rel_note = add_relative(t, px, a.offline)
        levels, last_close, last_date, others_note, areas = build_levels(t, px)
        prev = float(px["Close"].iloc[-2])
        above = [l for l in levels if l["position"] == "above price"]; below = [l for l in levels if l["position"] == "below price"]
        inside = [l for l in levels if l["position"] == "inside"]
        na, nb = (above[-1] if above else None), (below[0] if below else None)
        name = lambda l: l["id"] if l["owner_kind"] == "own" else f"{l['kind']}, {l['id']}"
        summary.append({"ticker": t, "desk": DESKS[t]["desk"], "last_date": last_date.date().isoformat(), "last_close": f"{last_close:.2f}",
                        "chg_pct": f"{(last_close / prev - 1) * 100:+.2f}", "levels": str(len(levels)),
                        "inside": "; ".join(f"{l['level']} ({name(l)})" for l in inside) or "none",
                        "next_above": f"{na['level']} ({name(na)}, {na['dist_pct']}%)" if na else "none",
                        "next_below": f"{nb['level']} ({name(nb)}, {nb['dist_pct']}%)" if nb else "none",
                        "track": track_line(levels), "areas": areas, "view": page_line(DESKS[t]["desk"]), "others": others_note,
                        "cal": cal_said.get(t, ""), "rel_name": DESKS[t]["rel_name"], "rel_note": rel_note,
                        "price_source": src, "built": now.strftime("%Y-%m-%d %H:%M ET")})
        prows = [{"date": d.date().isoformat(), "close": f"{r.Close:.2f}",
                  "sma20": "" if pd.isna(r.sma20) else f"{r.sma20:.2f}", "sma50": "" if pd.isna(r.sma50) else f"{r.sma50:.2f}",
                  "sma200": "" if pd.isna(r.sma200) else f"{r.sma200:.2f}", "rel": "" if pd.isna(r.rel) else f"{r.rel:.5f}"} for d, r in px.iterrows()]
        write(f"prices_{t.lower()}.csv", prows, ["date", "close", "sma20", "sma50", "sma200", "rel"])
        write(f"levels_{t.lower()}.csv", levels, LCOLS)
        print(f"  {t}: closes through {last_date.date()} ({src}); last close {last_close:.2f}; {areas}; {sum(1 for l in levels if l['owner_kind'] == 'other')} other-desk lines")
    write("summary.csv", summary, list(summary[0].keys()))
    write("calls.csv", build_calls(today), ["id", "ticker", "desk", "registered", "resolve_by", "confidence", "level", "side", "status", "call"])
    write("events.csv", events, ["key", "date", "ticker", "desk", "what", "docket_line", "kind", "effect", "source"])

if __name__ == "__main__":
    main()
