#!/usr/bin/env python3
"""levels_page.py — build the data files behind the QQQ and KRE levels page (WILL_QUEUE 827 A, Will 2026-12-03).

The page is a DRAWING of records the desks already keep; this script adds no level of its own.
  levels  <- AGENTS/QUBE/workbook/CHART_MARKS.tsv and AGENTS/KREW/workbook/CHART_MARKS.tsv (append-only ledgers)
  calls   <- AGENTS/{QUBE,KREW}/workbook/PREDICTIONS.tsv (scored calls)
  events  <- PROME/DOCKET.tsv (PENDING rows dated today or later whose owner cell names KREW or QUBE)
  prices  <- Yahoo daily bars, unadjusted closes (the basis the ledgers name), settled sessions only

Run from the repository root:  .venv/bin/python -I PROME/tools/levels_page.py [--offline]
  --offline  use the desks' saved price files instead of a fresh pull (they may end a session or two earlier)
Writes CSV files to PROME/state/levels_page/ and prints one line per file. It publishes nothing. To republish,
PROME uploads the seven CSV files to the artifact as assets and points each dataset at its new file address
(the page itself, PROME/state/levels_page/index.html, changes only when the drawing changes). Prices are as of the last settled close in the file, never live
(root rule #4 governs any fill). One vendor.
"""
import argparse, csv, datetime as dt, pathlib, re, sys
import pandas as pd

ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / ".git").exists())
OUT = ROOT / "PROME/state/levels_page"
DESKS = {
    "QQQ": {"desk": "QUBE", "saved": "AGENTS/QUBE/collection/2026-12-02_A1_price-history/sources/yahoo_QQQ.csv"},
    "KRE": {"desk": "KREW", "saved": "AGENTS/KREW/collection/volatility/source/KRE_ohlc.csv"},
}
DRAWABLE = {"high", "low", "zone", "gap", "average", "trend line"}
ET = dt.timezone(dt.timedelta(hours=-5))  # EST; the settled-bar cut below only needs the hour


EVENING_FROM = dt.date(2026, 12, 7)  # NYSE Arca trades these funds nearly round the clock from Sun 2026-12-06 21:00 ET (QUBE OBS-QUB-034)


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
                df = h[["Close"]].copy(); df.index = pd.to_datetime(df.index.date); src = "Yahoo daily bars, fresh pull"
        except Exception as e:  # fall back, and say so
            print(f"  ! {ticker}: fresh pull failed ({type(e).__name__}); using the saved desk file", file=sys.stderr)
    if df is None:
        s = pd.read_csv(ROOT / DESKS[ticker]["saved"], index_col=0, parse_dates=True)
        df = s[["Close"]].copy(); df.index = pd.to_datetime(pd.to_datetime(df.index, utc=True).date)
    df = df.dropna()
    df = df[df.index.date <= cut]
    for w in (20, 50, 200):
        df[f"sma{w}"] = df["Close"].rolling(w).mean()
    return df.tail(505), src


def read_tsv(path):
    rows = [l for l in open(path, encoding="utf-8").read().split("\n") if l and not l.startswith("#")]
    return list(csv.DictReader(rows, delimiter="\t"))


def short_status(s):
    s = (s or "").strip()
    for k in ("TESTED-HELD", "TESTED-BROKE", "RETIRED"):
        if s.startswith(k):
            return k.replace("TESTED-", "Tested: ").replace("HELD", "held").replace("BROKE", "broke").replace("RETIRED", "Retired")
    if "hindsight" in s:
        return "Open, untested (drawn on past prices)"
    if "tracked level" in s:
        return "Open (recomputed each session)"
    return "Open" if s.startswith("OPEN") else s[:40]


def build_levels(ticker, px):
    desk = DESKS[ticker]["desk"]
    rows = read_tsv(ROOT / f"AGENTS/{desk}/workbook/CHART_MARKS.tsv")
    last_close = float(px["Close"].iloc[-1]); last_date = px.index[-1]
    out, notes = {}, []
    for r in rows:
        kind = (r.get("Kind") or "").strip().lower()
        anchors = r.get("Anchors") or ""; note = r.get("Notes") or ""
        cites = (r.get("Cites") or "").strip() or (re.search(r"cites\s+(CM-[A-Z]+-\d+)", anchors) or [None, ""])[1]
        if kind not in DRAWABLE:
            notes.append((cites, kind, r)); continue
        pts = [(d, float(p)) for d, p in re.findall(r"(\d{4}-\d{2}-\d{2})@([\d.]+)", anchors)]
        lo = hi = None; label = kind; x1 = y1 = ""
        if kind in ("zone", "gap"):
            m = re.search(rf"{kind}\s+([\d.]+)\s*-\s*([\d.]+)", note)
            a, b = (float(m[1]), float(m[2])) if m else (min(p for _, p in pts), max(p for _, p in pts))
            lo, hi = min(a, b), max(a, b)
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
        if lo <= last_close <= hi:
            pos, dist = "inside", 0.0
        elif last_close < lo:
            pos, dist = "above price", (lo / last_close - 1) * 100
        else:
            pos, dist = "below price", (hi / last_close - 1) * 100
        out[r["ID"]] = {
            "id": r["ID"], "ticker": ticker, "kind": label, "lo": f"{lo:.2f}", "hi": f"{hi:.2f}",
            "level": f"{lo:.2f}" if lo == hi else f"{lo:.2f} to {hi:.2f}",
            "position": pos, "dist_pct": f"{dist:+.1f}" if pos != "inside" else "0.0",
            "why": (r.get("Why_It_Matters") or "").strip(), "status": short_status(r.get("Status")),
            "drawn": r.get("Date_Drawn") or "", "anchors": anchors.strip(), "desk_note": note.strip(),
            "line_x1": x1, "line_y1": f"{y1:.2f}" if y1 != "" else "", "sort": f"{(lo + hi) / 2:.4f}",
        }
    for cites, kind, r in notes:  # outcome and correction rows never draw; they annotate the row they cite
        if cites in out:
            st = (r.get("Status") or "").strip()
            if st.startswith(("TESTED", "RETIRED")):
                out[cites]["status"] = short_status(st) + f" ({r.get('Date_Drawn', '')})"
            else:
                txt = (r.get("Why_It_Matters") or "").strip()
                out[cites]["desk_note"] = (out[cites]["desk_note"] + f" | {kind} {r['ID']} ({r.get('Date_Drawn', '')}): {txt}").strip(" |")
        else:
            print(f"  ! {ticker}: ledger row {r.get('ID')} ({kind}) cites nothing drawable; not shown", file=sys.stderr)
    return sorted(out.values(), key=lambda d: -float(d["sort"])), last_close, last_date


def track_line(levels):
    """One sentence on how much track record the drawn levels have; counts only, from the status cells."""
    n = len(levels)
    u = sum(1 for l in levels if l["status"].startswith("Open, untested"))
    r = sum(1 for l in levels if l["status"].startswith("Open (recomputed"))
    g = sum(1 for l in levels if l["status"].startswith(("Tested", "Retired")))
    drawn = sorted({l["drawn"] for l in levels if l["status"].startswith("Open, untested") and l["drawn"]})
    parts = [f"Track record: {g} of {n} levels graded by the desk"]
    if u:
        parts.append(f"{u} drawn on past prices" + (f" ({', '.join(drawn)})" if len(drawn) <= 2 else "") + ", no grade yet")
    if r:
        parts.append(f"{r} recomputed each session")
    if n - u - r - g:
        parts.append(f"{n - u - r - g} open")
    return "; ".join(parts) + "."


def build_calls(today):
    rows = []
    for t, c in DESKS.items():
        for r in read_tsv(ROOT / f"AGENTS/{c['desk']}/workbook/PREDICTIONS.tsv"):
            if not (r.get("ID") or "").strip():
                continue
            text = (r.get("Prediction") or "").strip()
            m = re.search(r"(AT OR ABOVE|AT OR BELOW|ABOVE|BELOW)\s+\$?(\d+(?:\.\d+)?)", text)
            rows.append({"id": r["ID"], "ticker": t, "desk": c["desk"], "registered": r.get("Date", ""),
                         "resolve_by": r.get("Resolve_By", ""), "confidence": r.get("Confidence", ""),
                         "level": m[2] if m else "", "side": m[1].lower() if m else "",
                         "status": (r.get("Status") or "").strip(), "call": text.split(". Series:")[0][:240]})
    return rows


def build_events(today):
    rows, horizon, left_off = [], today + dt.timedelta(days=75), []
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
                rows.append({"key": f"L{n}-{t}", "date": c[0], "ticker": t, "desk": k["desk"],
                             "what": title, "docket_line": str(n)})
    print(f"  events: {len(rows)} shown; left off as PROME co-owned (process work or a scored call's own date): {', '.join(left_off) or 'none'}")
    return sorted(rows, key=lambda r: (r["date"], r["ticker"]))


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
    lv = lambda s, d="2026-12-02": {"status": s, "drawn": d}
    tl = track_line([lv("Open, untested (drawn on past prices)"), lv("Open (recomputed each session)"), lv("Tested: held")])
    ok_tl = tl == "Track record: 1 of 3 levels graded by the desk; 1 drawn on past prices (2026-12-02), no grade yet; 1 recomputed each session."
    own = lambda cell: bool(re.search(r"/\s*PROME\b", cell))
    ok_own = own("QUBE/PROME") and own("KREW and QUBE (owners) / PROME (wakes each)") and not own("KREW (owner) · REGINALD and TERRY informed · PROME reads the result") and not own("QUBE")
    print(f"selftest: evening guard {len(cases) - len(bad)}/{len(cases)}; track line {'ok' if ok_tl else 'FAIL: ' + tl}; owner rule {'ok' if ok_own else 'FAIL'}")
    sys.exit(0 if not bad and ok_tl and ok_own else 1)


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
    summary = []
    for t in DESKS:
        px, src = load_prices(t, a.offline, cut)
        levels, last_close, last_date = build_levels(t, px)
        prev = float(px["Close"].iloc[-2])
        above = [l for l in levels if l["position"] == "above price"]; below = [l for l in levels if l["position"] == "below price"]
        inside = [l for l in levels if l["position"] == "inside"]
        na, nb = (above[-1] if above else None), (below[0] if below else None)
        summary.append({"ticker": t, "desk": DESKS[t]["desk"], "last_date": last_date.date().isoformat(), "last_close": f"{last_close:.2f}",
                        "chg_pct": f"{(last_close / prev - 1) * 100:+.2f}", "levels": str(len(levels)),
                        "inside": "; ".join(f"{l['level']} ({l['id']})" for l in inside) or "none",
                        "next_above": f"{na['level']} ({na['id']}, {na['dist_pct']}%)" if na else "none",
                        "next_below": f"{nb['level']} ({nb['id']}, {nb['dist_pct']}%)" if nb else "none",
                        "track": track_line(levels),
                        "price_source": src, "built": now.strftime("%Y-%m-%d %H:%M ET")})
        prows = [{"date": d.date().isoformat(), "close": f"{r.Close:.2f}",
                  "sma20": "" if pd.isna(r.sma20) else f"{r.sma20:.2f}", "sma50": "" if pd.isna(r.sma50) else f"{r.sma50:.2f}",
                  "sma200": "" if pd.isna(r.sma200) else f"{r.sma200:.2f}"} for d, r in px.iterrows()]
        write(f"prices_{t.lower()}.csv", prows, ["date", "close", "sma20", "sma50", "sma200"])
        write(f"levels_{t.lower()}.csv", levels, ["id", "ticker", "kind", "level", "lo", "hi", "position", "dist_pct", "why", "status", "drawn", "anchors", "desk_note", "line_x1", "line_y1"])
        print(f"  {t}: closes through {last_date.date()} ({src}); last close {last_close:.2f}")
    write("summary.csv", summary, list(summary[0].keys()))
    write("calls.csv", build_calls(today), ["id", "ticker", "desk", "registered", "resolve_by", "confidence", "level", "side", "status", "call"])
    write("events.csv", build_events(today), ["key", "date", "ticker", "desk", "what", "docket_line"])


if __name__ == "__main__":
    main()
