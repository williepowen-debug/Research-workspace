#!/usr/bin/env python3
"""KREW per-session routine (charter § THE PROGRAM). Re-runnable: holds no typed date, price or as-of constant.

Run from the repository root:
  .venv/bin/python -I AGENTS/KREW/collection/scripts/routine.py                 # update prices, read, print marking states, draw charts
  .venv/bin/python -I AGENTS/KREW/collection/scripts/routine.py --append        # the same, then append relationship rows to workbook/RELATIONSHIPS.tsv
  .venv/bin/python -I AGENTS/KREW/collection/scripts/routine.py --append-only   # append the readings an already completed run saved (a second attempt shows the refusal)
  .venv/bin/python -I AGENTS/KREW/collection/scripts/routine.py --selftest      # marking test and duplicate refusal on fixed cases with known answers
Options: --asof YYYY-MM-DD (default: the last date on which every price input has a settled close) · --refresh-members (pull constituent closes
sequentially into the run folder for the participation rows) · --no-fetch (use the running price files as they are) ·
--seed <multi-ticker snapshot csv> (one time: create collection/prices/ from a saved snapshot, then exit).

Writes only: collection/routine/<asof>/ (refuses if it holds a completed run), collection/prices/<TICKER>.csv (appends bars newer than the last row),
and with --append, workbook/RELATIONSHIPS.tsv (refuses rows whose Relationship, Measure and As_Of are already present, and names them;
moves line 1's "Last real data refresh" to the newest As_Of in the ledger; new IDs continue from the highest existing REL-KRW number).
Re-pull check (2026-12-10, DAEDALUS's packet items 1-2): every run re-pulls the last 10 stored sessions per ticker and prints each stored
Close, High, Low or Dividends cell that differs from the vendor's (DIFF lines; "RE-PULL clean" when none). Close, High and Low are never
rewritten: a difference is printed for the owner to judge. ONE exception, decided 2026-12-10 before the first December ex-date: a
Dividends cell stored as 0 where the vendor now shows a dividend IS patched in place and printed as DIVIDEND PATCHED, because a missing
dividend makes every total-return reading treat the ex-date price drop as a loss. A stored non-zero dividend is never changed.
Never writes workbook/CHART_MARKS.tsv: outcome rows are written by hand from the printed states. Never writes a dated snapshot folder.
Returns: total return per day = (close + dividend paid on that ex-date) / previous close - 1, from unadjusted closes; an ex-date price drop is not a return.
"""
import sys, re, json, hashlib, pathlib, datetime as dt, tempfile, time, urllib.request, urllib.parse
import numpy as np, pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / ".git").exists())
KREW = ROOT / "AGENTS/KREW"; C = KREW / "collection"; PRICES = C / "prices"; RUNS = C / "routine"
MARKS = KREW / "workbook/CHART_MARKS.tsv"; RELWB = KREW / "workbook/RELATIONSHIPS.tsv"; OWNER = HERE / "owner_levels.tsv"
TICKERS = ["KRE", "KBWB", "KBE", "XLF", "IWM", "SPY"]
REL_HEADER = ("# LIVE — Last real data refresh: {d} | one dated row per reading; never edit a past row. Script: collection/scripts/routine.py "
              "(from 2026-12-03 on). Readings are descriptive: never a gate, trigger or rule. Other desks' figures are quoted with owner, never restated as KREW's.\n"
              "ID\tDate_Read\tRelationship\tMeasure\tValue\tAs_Of\tContext\tSource\tBasis\tNotes\n")
argv = sys.argv[1:]
arg = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
sha = lambda p: hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
now_et = lambda: pd.Timestamp.now(tz="America/New_York")

# ---------------------------------------------------------------- marking test
def marking_params(header_text):
    """Numbers come from the ledger header's marking test line; stop if it is missing."""
    line = next((l for l in header_text.splitlines() if l.startswith("# Marking test")), None)
    if line is None: sys.exit("STOP: workbook/CHART_MARKS.tsv has no '# Marking test' header line; the routine grades nothing without a written test.")
    met = float(re.search(r"within ([\d.]+)% of a level", line).group(1)) / 100
    brk = float(re.search(r"more than ([\d.]+)% beyond", line).group(1)) / 100
    hold = int(re.search(r"in the next (\d+) sessions", line).group(1))
    return met, brk, hold, line

def parse_anchors(s):
    return [(pd.Timestamp(a.split("@")[0]), float(a.split("@")[1])) for a in s.split("; ")]

def mark_value(kind, anchors, px, day):
    """(lo, hi) of the marking on `day`; a trend line is extended by session count on the price file's own dates."""
    if kind == "trend line":
        (t0, p0), (t1, p1) = anchors[0], anchors[-1]; idx = px.index
        i0, i1, i = idx.get_loc(t0), idx.get_loc(t1), idx.get_loc(day)
        v = p0 + (p1 - p0) / (i1 - i0) * (i - i0); return v, v
    ps = [p for _, p in anchors]; return min(ps), max(ps)

def evaluate(kind, anchors, drawn, px, met_tol, brk_tol, hold_n):
    """State of one marking against the closes AFTER the day it was drawn. px: DataFrame with Close (and High, Low for gaps), date index."""
    after = px[px.index > drawn]
    if after.empty: return "NOT MET", f"0 closes since {drawn.date()}", 0
    if kind == "gap":
        lo, hi = mark_value(kind, anchors, px, after.index[0])
        hit = after[(after.Low <= lo) & (after.High >= hi)]
        if len(hit): return "FILLED", f"{hit.index[0].date()} (range {hit.Low.iloc[0]:.2f}-{hit.High.iloc[0]:.2f} covers {lo:g}-{hi:g})", len(after)
        return "NOT FILLED", f"{len(after)} sessions since {drawn.date()}", len(after)
    def band(day):
        lo, hi = mark_value(kind, anchors, px, day)
        return (lo, hi) if hi > lo else (lo * (1 - met_tol), hi * (1 + met_tol))
    def outside(day, c):
        lo, hi = band(day); return "above" if c > hi else "below" if c < lo else None
    # side of approach: the last close outside the band before the first close tested, walking back from it
    side = None
    for day in reversed(px.index[px.index <= after.index[0]]):
        s = outside(day, px.Close[day])
        if s: side = s; break
    if side is None: side = "above"
    met_day = None
    for k, (day, c) in enumerate(after.Close.items()):
        lo, hi = mark_value(kind, anchors, px, day)
        far = lo * (1 - brk_tol) if side == "above" else hi * (1 + brk_tol)
        if (side == "above" and c < far) or (side == "below" and c > far):
            return "BROKE", f"{day.date()} close {c:.2f} (more than {brk_tol*100:g}% beyond, approached from {side})", len(after)
        if met_day is None and outside(day, c) is None:
            met_day, met_k = day, k
        if met_day is not None and k - met_k >= hold_n:
            return "HELD", f"MET {met_day.date()}, no break in the next {hold_n} sessions; outcome row due {day.date()}", len(after)
    if met_day is not None:
        return "MET", f"first MET {met_day.date()}, {len(after) - 1 - met_k} sessions elapsed of {hold_n}", len(after)
    return "NOT MET", f"{len(after)} closes since {drawn.date()}, approached from {side}", len(after)

def marking_states(px):
    text = MARKS.read_text(); met, brk, hold, line = marking_params(text)
    mk = pd.read_csv(MARKS, sep="\t", comment="#", dtype=str)
    oc = mk[mk.Kind.str.strip().str.lower() == "outcome"]
    oc = oc[~oc.Status.fillna("").str.match(r"\s*(MET|FILLED)\b")]  # a MET or FILLED row records a state, not an outcome: the marking stays under test (fix 2026-12-03, after the routine skipped CM-KRW-002 on its first out-of-sample close)
    resolved = set(oc.Cites.dropna().str.findall(r"CM-KRW-\d+").sum() or [])
    rows = mk[mk.ID.str.startswith("CM-") & mk.Status.str.startswith("OPEN") & (mk.Kind.str.lower() != "outcome")]
    out = [f"marking test (from the ledger header): MET within {met*100:g}% of a level or inside a zone; BROKE more than {brk*100:g}% beyond; HELD after {hold} sessions"]
    states = []
    for r in rows.itertuples():
        if r.ID in resolved: out.append(f"{r.ID}: has an outcome row; not re-tested"); continue
        st, why, n = evaluate(r.Kind, parse_anchors(r.Anchors), pd.Timestamp(r.Date_Drawn), px, met, brk, hold)
        states.append((r.ID, st, why, n)); out.append(f"{r.ID} {r.Kind}: {st} — {why}")
    moved = [s for s in states if s[1] not in ("NOT MET", "NOT FILLED")]
    ncl = max([s[3] for s in states], default=0)
    out.append(f"{len(moved)} OPEN markings MET, HELD, BROKE or FILLED: {len(states)} markings tested against up to {ncl} closes after their drawing dates"
               + ("" if moved else " (nothing to write in the ledger this session)"))
    return out

# ---------------------------------------------------------------- running price files
def load_px(t):
    return pd.read_csv(PRICES / f"{t}.csv", index_col=0, parse_dates=True)

def seed(snapshot):
    import yfinance as yf
    raw = pd.read_csv(snapshot, header=[0, 1], index_col=0, parse_dates=True); PRICES.mkdir(parents=True, exist_ok=True)
    for t in TICKERS:
        f = PRICES / f"{t}.csv"
        if f.exists(): print(f"{t}: running file exists, not re-seeded"); continue
        df = pd.DataFrame({k: raw[k][t] for k in ("Close", "High", "Low", "Volume")}).dropna(subset=["Close"])
        dv = yf.Ticker(t).dividends; dv.index = dv.index.tz_localize(None).normalize()
        df["Dividends"] = dv.groupby(level=0).sum().reindex(df.index).fillna(0.0)
        df.index.name = "Date"; df.to_csv(f); print(f"{t}: seeded {len(df)} bars {df.index[0].date()} to {df.index[-1].date()} from {pathlib.Path(snapshot).resolve().relative_to(ROOT)}; {int((df.Dividends > 0).sum())} dividends")
        time.sleep(0.4)

def settled_cut():
    n = now_et(); return n.normalize().tz_localize(None) if n.hour * 60 + n.minute < 16 * 60 + 30 else n.normalize().tz_localize(None) + pd.Timedelta(days=1)

def update_prices():
    import yfinance as yf
    cut = settled_cut(); log = []
    for t in TICKERS:
        old = load_px(t); start = old.index[-1] + pd.Timedelta(days=1)
        if start >= cut: log.append(f"{t}: up to date at {old.index[-1].date()}"); continue
        df = yf.download(t, start=start.strftime("%Y-%m-%d"), end=cut.strftime("%Y-%m-%d"), auto_adjust=False, actions=True, progress=False)
        if df is None or df.empty: log.append(f"{t}: no new bars after {old.index[-1].date()} (vendor returned none)"); continue
        if isinstance(df.columns, pd.MultiIndex): df.columns = df.columns.get_level_values(0)
        if "Stock Splits" in df and (df["Stock Splits"].fillna(0) != 0).any(): log.append(f"{t}: STOP-WORTHY: a split in the new bars; not appended"); continue
        new = pd.DataFrame({"Close": df.Close, "High": df.High, "Low": df.Low, "Volume": df.Volume,
                            "Dividends": df["Dividends"] if "Dividends" in df else 0.0}).dropna(subset=["Close"])
        new = new[(new.index > old.index[-1]) & (new.index < cut)]
        if new.empty: log.append(f"{t}: no settled bars after {old.index[-1].date()}"); continue
        new.index.name = "Date"; new.round(6).to_csv(PRICES / f"{t}.csv", mode="a", header=False)
        log.append(f"{t}: appended {len(new)} bars {new.index[0].date()} to {new.index[-1].date()}" + (f"; dividend {new.Dividends[new.Dividends > 0].to_dict()}" if (new.Dividends > 0).any() else ""))
        time.sleep(0.4)
    return log

REPULL_N = 10

def repull_diffs(old, fresh, n=REPULL_N, tol=0.0051):
    """Compare the last n stored sessions with a fresh vendor pull. Returns (diff lines, dividend patches {date: value}).
    tol is half a cent plus float slack: a difference must reach a full cent to print."""
    lines, patch = [], {}
    for d in old.index[-n:]:
        if d not in fresh.index: lines.append(f"DIFF {d.date()} stored bar not in the vendor's re-pull"); continue
        for col in ("Close", "High", "Low", "Dividends"):
            a = float(old.at[d, col]) if col in old else 0.0
            b = float(fresh.at[d, col]) if col in fresh and pd.notna(fresh.at[d, col]) else 0.0
            if abs(a - b) > tol:
                if col == "Dividends" and a == 0.0 and b > 0: patch[d] = b; lines.append(f"DIVIDEND PATCHED {d.date()} stored 0 -> vendor {b:g}")
                else: lines.append(f"DIFF {d.date()} {col}: stored {a:g}, vendor {b:g}")
    return lines, patch

def repull_check():
    import yfinance as yf
    out = []
    for t in TICKERS:
        old = load_px(t); start = old.index[-REPULL_N]
        try:
            df = yf.download(t, start=start.strftime("%Y-%m-%d"), end=(old.index[-1] + pd.Timedelta(days=1)).strftime("%Y-%m-%d"),
                             auto_adjust=False, actions=True, progress=False)
        except Exception as e: out.append(f"{t}: RE-PULL FAILED ({str(e)[:60]}): stored cells NOT checked"); continue
        if df is None or df.empty: out.append(f"{t}: RE-PULL returned nothing: stored cells NOT checked"); continue
        if isinstance(df.columns, pd.MultiIndex): df.columns = df.columns.get_level_values(0)
        if "Dividends" not in df: df["Dividends"] = 0.0
        lines, patch = repull_diffs(old, df)
        if patch:
            for d, v in patch.items(): old.at[d, "Dividends"] = v
            old.round(6).to_csv(PRICES / f"{t}.csv")
        out.append(f"{t}: RE-PULL clean, last {REPULL_N} sessions ({old.index[-REPULL_N].date()} to {old.index[-1].date()})" if not lines
                   else f"{t}: " + "; ".join(lines))
        time.sleep(0.4)
    return out

def tr_returns(px):
    return (px.Close + px.Dividends) / px.Close.shift(1) - 1

# ---------------------------------------------------------------- other inputs
def fetch_fred(sid, run):
    key = next(l.split("=", 1)[1].strip() for l in open(ROOT / "FORGE/tools/market-data/.env") if l.startswith("FRED_API_KEY="))
    u = "https://api.stlouisfed.org/fred/series/observations?" + urllib.parse.urlencode({"series_id": sid, "api_key": key, "file_type": "json", "observation_start": "1990-01-01"})
    obs = json.load(urllib.request.urlopen(u, timeout=60))["observations"]
    s = pd.Series({pd.Timestamp(o["date"]): float(o["value"]) for o in obs if o["value"] != "."}, name=sid)
    s.to_csv(run / "source" / f"fred_{sid}.csv", header=[sid]); return s

def newest(pattern):
    hits = sorted(C.glob(pattern)); return hits[-1] if hits else None

def navhist(run):
    f = run / "source" / "kre_navhist.xlsx"
    try:
        urllib.request.urlretrieve("https://www.ssga.com/library-content/products/fund-data/etfs/us/navhist-us-en-kre.xlsx", f); src = f"downloaded {now_et():%Y-%m-%d %H:%M} ET"
    except Exception as e:
        held = sorted(list(C.glob("refresh_*/source/kre_navhist.xlsx")) + list(RUNS.glob("*/source/kre_navhist.xlsx")))
        if not held: return None, f"State Street workbook: download failed ({str(e)[:60]}) and no copy held"
        f = held[-1]; src = f"download failed ({str(e)[:60]}); used held copy {f.relative_to(ROOT)}"
    nav = pd.read_excel(f, header=3); nav["Date"] = pd.to_datetime(nav["Date"], format="%d-%b-%Y", errors="coerce")
    nav = nav.dropna(subset=["Date"]).set_index("Date").sort_index(); nav = nav[nav["Shares Outstanding"] > 0]
    return nav, f"State Street workbook {src}; last date {nav.index[-1].date()}"

# ---------------------------------------------------------------- readings
def pct(series, v, since="2012-01-01"):
    s = series.loc[since:].dropna(); return f"percentile {(s < v).mean()*100:.0f} of {len(s)} readings since {s.index[0].date()} (overlapping)"

def readings(asof, run, refresh_members, notes):
    px = {t: load_px(t).loc[:asof] for t in TICKERS}
    r = pd.DataFrame({t: tr_returns(px[t]) for t in TICKERS}).loc[:asof]
    tri = (1 + r.fillna(0)).cumprod()
    rows = []; A = "Yahoo daily closes plus dividends (collection/prices/)"; R1 = "REPRODUCED (one vendor)"
    add = lambda *x: rows.append(x)
    c21 = r.KRE.rolling(21).corr(r.KBWB).dropna(); add("KRE vs KBWB (the decoupling)", "21-session correlation of daily adj returns", f"{c21.iloc[-1]:.3f}", c21.index[-1], pct(c21, c21.iloc[-1]), A, R1, "total return from closes plus dividends")
    for n in (21, 63):
        g = (tri.KRE / tri.KBWB).pct_change(n).dropna() * 100
        add("KRE vs KBWB (the decoupling)", f"KRE/KBWB adj ratio, {n}-session % change", f"{g.iloc[-1]:+.2f}%", g.index[-1], pct(g, g.iloc[-1]), A, R1, "")
    for b in ("SPY", "IWM"):
        g = (tri.KRE / tri[b]).pct_change(63).dropna() * 100
        add(f"KRE vs {b} (bank-specific or small-cap)", f"KRE/{b} adj ratio, 63-session % change", f"{g.iloc[-1]:+.2f}%", g.index[-1], pct(g, g.iloc[-1]), A, R1, "")
        cc = r.KRE.rolling(63).corr(r[b]).dropna(); add(f"KRE vs {b} (bank-specific or small-cap)", "63-session correlation of daily adj returns", f"{cc.iloc[-1]:.3f}", cc.index[-1], pct(cc, cc.iloc[-1]), A, R1, "")
    try:
        d10, d2 = fetch_fred("DGS10", run)[:asof], fetch_fred("DGS2", run)[:asof]
        j = pd.concat([r.KRE * 100, d10.diff() * 100], axis=1, keys=["kre", "dy"], join="inner").dropna()
        beta = j.kre.rolling(63).cov(j.dy) / j.dy.rolling(63).var()
        add("KRE on 10-year moves", "63-session beta of KRE daily % return to daily DGS10 change (%/bp)", f"{beta.iloc[-1]:+.3f}", beta.index[-1], pct(beta.dropna(), beta.iloc[-1]),
            "FRED DGS10 (observation dates) + Yahoo", "REPRODUCED (FRED + one vendor)", "raw beta, no market control; REGINALD's relative-to-SPY re-run is REGINALD's")
        up = j.loc[j.index[-21]:]
        add("KRE on 10-year moves", "last 21 sessions: KRE mean % on DGS10-up days vs down days", f"up {up[up.dy>0].kre.mean():+.2f}% (n={int((up.dy>0).sum())}); down {up[up.dy<0].kre.mean():+.2f}% (n={int((up.dy<0).sum())})",
            j.index[-1], "", "FRED DGS10 + Yahoo", "REPRODUCED (FRED + one vendor)", "small sample")
        cv = (d10 - d2).dropna()
        add("Yield curve", "DGS10 minus DGS2 (percentage points)", f"{cv.iloc[-1]:+.2f}", cv.index[-1], pct(cv, cv.iloc[-1], "1990-01-01") + f"; 63-session change {cv.iloc[-1]-cv.iloc[-64]:+.2f}",
            "FRED DGS10, DGS2", "REPRODUCED (FRED)", "level of the curve; what moves it is BOND's")
        notes.append(f"FRED DGS10 last observation {d10.index[-1].date()}, DGS2 {d2.index[-1].date()}")
    except Exception as e:
        notes.append(f"SKIPPED rate rows: FRED call failed ({str(e)[:80]}); looked for DGS10 and DGS2 to {asof}")
    nav, src = navhist(run); notes.append(src)
    if nav is not None:
        nav = nav.loc[:asof]; s21 = nav["Shares Outstanding"].pct_change(21) * 100; n21 = nav.NAV.pct_change(21) * 100
        state = "ALIGNED DOWN" if s21.iloc[-1] < 0 and n21.iloc[-1] < 0 else "ALIGNED UP" if s21.iloc[-1] > 0 and n21.iloc[-1] > 0 else "DIVERGENT"
        add("Shares outstanding vs NAV", "21-session % change: shares; NAV", f"shares {s21.iloc[-1]:+.2f}%; NAV {n21.iloc[-1]:+.2f}% ({state})", nav.index[-1],
            "shares " + pct(s21.dropna(), s21.iloc[-1]), "State Street navhist workbook", "REPRODUCED (official, one source)", "")
    f = newest("*_short-interest/short_interest_vs_shares.csv")
    if f is not None:
        si = pd.read_csv(f, index_col=0, parse_dates=True).si_pct_of_shares.loc[:asof]
        add("Short interest", "FINRA short interest as % of shares outstanding", f"{si.iloc[-1]:.1f}%", si.index[-1], pct(si, si.iloc[-1], "2017-01-01"),
            "FINRA consolidated short interest; State Street shares", "REPRODUCED (FINRA + official)", f"settlement date; read from {f.parent.name} (not refreshed by the routine)")
        notes.append(f"short interest: newest held {f.parent.name}, settlement {si.index[-1].date()} (refresh with that folder's build.py)")
    else: notes.append("SKIPPED short interest: no *_short-interest folder held")
    # options open interest (fixed 2026-12-05): OCC's file of known vintage from options/history/oi_vintage.tsv, newest on or
    # before asof; before, this read the 12/01-close Yahoo snapshot of tranche A6 every session
    vl = C / "options" / "history" / "oi_vintage.tsv"; occ_done = False
    if vl.exists():
        import importlib.util
        spec = importlib.util.spec_from_file_location("kre_options_build", C / "options" / "build.py"); ob = importlib.util.module_from_spec(spec); spec.loader.exec_module(ob)
        v = pd.read_csv(vl, sep="\t", dtype=str); v = v[v.vintage <= str(pd.Timestamp(asof).date())].sort_values("vintage")
        for _, r in v[::-1].iterrows():
            p = C / "options" / r.folder / "source" / "occ_series_search_KRE.txt"
            if p.exists() and sha(p) == r.occ_sha256:
                o = ob.read_occ_series(p); o = o[(o.occ_symbol == "KRE") & (o.expiry > r.vintage)]
                put, call = o[o.side == "put"].occ_oi.sum(), o[o.side == "call"].occ_oi.sum()
                add("Options open interest", "put/call open-interest ratio, all expiries (plain counts)", f"{put / call:.2f}", pd.Timestamp(r.vintage),
                    f"puts {put:,}, calls {call:,}; expiries after {r.vintage}", "OCC series search, symbol KRE (2KRE kept apart)", "REPRODUCED (OCC, primary)",
                    f"from options/{r.folder} (vintage by data test, oi_vintage.tsv); not refreshed by the routine: run options/build.py --fetch; dealer positioning HENRY's, implied vol VIOLET's")
                notes.append(f"options open interest: OCC {r.vintage} close from options/{r.folder}" + ("" if r.vintage == str(pd.Timestamp(asof).date()) else f" (OLDER than {pd.Timestamp(asof).date()}: fetch the newer file)"))
                occ_done = True; break
    f = None if occ_done else newest("*_options-oi/oi_by_expiry.csv")
    if occ_done: pass
    elif f is not None:
        oi = pd.read_csv(f); read_day = pd.Timestamp(f.parent.name[:10]); oi_asof = read_day - pd.offsets.BDay(1)
        add("Options open interest", "put/call open-interest ratio, all expiries (plain counts)", f"{oi.put.sum() / oi.call.sum():.2f}", oi_asof, "", f"Yahoo option chain read {read_day.date()}",
            "REPORTED-ONLY (one vendor)", f"from {f.parent.name} (not refreshed by the routine); dealer positioning HENRY's, implied vol VIOLET's")
        notes.append(f"options open interest: newest held {f.parent.name} (as of the prior OCC report, {oi_asof.date()})")
    else: notes.append("SKIPPED options: no *_options-oi folder held")
    if refresh_members: rows += participation(asof, run, notes)
    else: notes.append("SKIPPED participation rows: constituent closes are refreshed only with --refresh-members (sequential pull of about 170 tickers); run with it to add them")
    return [(a, b, c, str(pd.Timestamp(d).date()), e, f_, g, h) for a, b, c, d, e, f_, g, h in rows]

def participation(asof, run, notes):
    import yfinance as yf
    hx = run / "source" / "holdings-daily-us-en-kre.xlsx"
    try:
        urllib.request.urlretrieve("https://www.ssga.com/library-content/products/fund-data/etfs/us/holdings-daily-us-en-kre.xlsx", hx)
        hasof = str(pd.read_excel(hx, header=None).iloc[2, 1]); h = pd.read_excel(hx, header=4, dtype=str)
    except Exception as e:
        f = newest("*_holdings/holdings_*.csv")
        if f is None: notes.append(f"SKIPPED participation: holdings download failed ({str(e)[:60]}) and none held"); return []
        h = pd.read_csv(f, dtype=str); hasof = f.stem.split("_")[-1]; notes.append(f"holdings download failed; used {f.relative_to(ROOT)}")
    tick = sorted({t.strip() for t in h.Ticker.dropna() if t.strip() not in ("-", "") and t.strip().isascii() and len(t.strip()) <= 6})
    out = run / "constituents"; out.mkdir(exist_ok=True); start = (pd.Timestamp(asof) - pd.Timedelta(days=420)).strftime("%Y-%m-%d")
    end = (pd.Timestamp(asof) + pd.Timedelta(days=1)).strftime("%Y-%m-%d"); a50 = a200 = n = 0; empty = []
    for t in tick:
        df = yf.download(t.replace(".", "-"), start=start, end=end, auto_adjust=False, progress=False)
        if df is None or df.empty: empty.append(t); continue
        s = (df["Close"].iloc[:, 0] if isinstance(df["Close"], pd.DataFrame) else df["Close"]).dropna(); s.to_frame("Close").to_csv(out / f"{t}.csv"); del df
        if len(s) >= 200 and s.index[-1] == pd.Timestamp(asof):
            n += 1; a50 += s.iloc[-1] > s.iloc[-50:].mean(); a200 += s.iloc[-1] > s.iloc[-200:].mean()
        time.sleep(0.4)
    notes.append(f"participation: {len(tick)} members (holdings {hasof}), {n} with a close on {asof} and 200+ sessions; empty: {', '.join(empty) or 'none'}")
    if n == 0: notes.append("SKIPPED participation row: no member had a close on the as-of date"); return []
    return [("Participation across holdings", "share of members above own 50-day / 200-day simple average of unadjusted closes (latest State Street holdings)",
             f"50-day {a50}/{n} ({a50/n*100:.0f}%); 200-day {a200}/{n} ({a200/n*100:.0f}%)", asof, f"{len(tick)} listed members (holdings {hasof}), {n} with a close that day and 200+ sessions",
             "Yahoo constituent closes; State Street membership", "REPRODUCED (one vendor)", "unweighted count; REGINALD's 10/12 basis")]

# ---------------------------------------------------------------- append with refusal
def append_rows(rows, ledger, date_read):
    if not ledger.exists(): ledger.write_text(REL_HEADER.format(d=date_read))
    ex = pd.read_csv(ledger, sep="\t", comment="#", dtype=str)
    have = {(r, m, a): i for i, r, m, a in zip(ex.ID, ex.Relationship, ex.Measure, ex.As_Of)}
    nums = ex.ID[ex.ID.str.startswith("REL-KRW-")].str.extract(r"REL-KRW-(\d+)$")[0].dropna().astype(int)
    k = int(nums.max()) if len(nums) else 0; add, refused = [], []
    for row in rows:
        key = (row[0], row[1], row[3])
        if key in have: refused.append(f"{have[key]} ({row[0]} | {row[1][:60]}, As_Of {row[3]})")
        else: k += 1; add.append("\t".join([f"REL-KRW-{k:03d}", date_read] + [str(x) for x in row])); have[key] = f"REL-KRW-{k:03d}"
    if add:
        with open(ledger, "a") as f: f.write("\n".join(add) + "\n")
    newest = max(list(ex.As_Of.dropna()) + [a.split(chr(9))[5] for a in add], default=date_read)
    lines = ledger.read_text().split("\n"); lines[0] = REL_HEADER.format(d=newest).split("\n")[0]; ledger.write_text("\n".join(lines))
    msgs = []
    if refused: msgs.append(f"REFUSED {len(refused)} rows already in the ledger with the same Relationship, Measure and As_Of: " + "; ".join(refused))
    msgs.append(f"APPENDED {len(add)} rows" + (f" ({add[0].split(chr(9))[0]} to {add[-1].split(chr(9))[0]})" if add else ": nothing new to append"))
    return msgs, len(add), len(refused)

# ---------------------------------------------------------------- charts
def charts(kre, run, owner_rows):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    q = kre[["Close", "Volume"]].copy()
    for n in (20, 50, 200): q[f"sma{n}"] = q.Close.rolling(n).mean()
    mk = pd.read_csv(MARKS, sep="\t", comment="#", dtype=str); mk = mk[mk.ID.str.startswith("CM-") & mk.Status.str.startswith("OPEN") & (mk.Kind.str.lower() != "outcome")]
    def place(labels, minsep):
        out = []; last = -1e9
        for y, txt, col in sorted(labels, key=lambda t: t[0]): yy = max(y, last + minsep); out.append((yy, y, txt, col)); last = yy
        return out
    def draw(df, fname, title, weekly):
        fig, (a, b) = plt.subplots(2, 1, figsize=(14, 8.5), sharex=True, gridspec_kw={"height_ratios": [4, 1]})
        a.plot(df.index, df.Close, color="black", lw=1.1, label="KRE close (unadjusted)")
        for n, col in ((20, "tab:blue"), (50, "tab:orange"), (200, "tab:red")): a.plot(df.index, df[f"sma{n}"], color=col, lw=0.9, label=f"{n}-day average")
        x0 = df.index[0]; ylo, yhi = df.Close.min() * 0.95, df.Close.max() * 1.04; labels = []
        for r in mk.itertuples():
            ps = parse_anchors(r.Anchors); col = {"high": "green", "low": "purple", "zone": "gray", "trend line": "teal", "gap": "orange"}.get(r.Kind, "gold")
            if r.Kind == "trend line":
                (t0, p0), (t1, p1) = ps[0], ps[-1]; idx = q.index; i0, i1 = idx.get_loc(t0), idx.get_loc(t1)
                xs = idx[i0:]; ys = p0 + (p1 - p0) / (i1 - i0) * np.arange(len(xs)); m = xs >= x0
                if m.any(): a.plot(xs[m], ys[m], color=col, lw=1, ls="-."); labels.append((ys[-1], f"{r.ID} trend {ys[-1]:.2f} on {xs[-1].date()}", col))
                continue
            lo, hi = min(p for _, p in ps), max(p for _, p in ps)
            if hi < ylo or lo > yhi: continue
            if hi - lo < 0.02: a.axhline(lo, color=col, lw=0.9, ls="--")
            else: a.axhspan(lo, hi, color=col, alpha=0.22)
            labels.append(((lo + hi) / 2, f"{r.ID} {r.Kind} {lo:g}" + (f"-{hi:g}" if hi - lo >= 0.02 else ""), col))
        for o in owner_rows:
            lvl = float(o["Level"])
            if ylo <= lvl <= yhi: a.axhline(lvl, color="firebrick", lw=0.7, ls=":"); labels.append((lvl, f"{o['Label']} ({o['Owner']}, checked {o['Checked']})", "firebrick"))
        a.set_ylim(ylo, yhi)
        for yy, y, txt, col in place(labels, (yhi - ylo) * 0.03):
            a.annotate(txt, xy=(1.0, y), xycoords=("axes fraction", "data"), xytext=(1.015, yy), textcoords=("axes fraction", "data"), fontsize=7, va="center", ha="left", color=col,
                       annotation_clip=False, arrowprops=dict(arrowstyle="-", color=col, lw=0.5) if abs(yy - y) > 1e-9 else None)
        a.set_title(title, fontsize=11); a.legend(loc="upper left", fontsize=8); a.grid(alpha=0.25)
        b.bar(df.index, df.Volume / 1e6, color="steelblue", width=4 if weekly else 0.8); b.set_ylabel("weekly volume (M)" if weekly else "volume (M)"); b.grid(alpha=0.25)
        fig.text(0.01, 0.005, f"Source: Yahoo daily bars (unadjusted), collection/prices/KRE.csv. Markings: workbook/CHART_MARKS.tsv OPEN rows; dotted red = other desks' levels with the date KREW last checked them.\n"
                 f"Last close {df.Close.iloc[-1]:.2f} on {df.index[-1].date()}.", fontsize=7)
        fig.tight_layout(rect=(0, 0.035, 0.78, 1)); fig.savefig(run / fname, dpi=110); plt.close(fig)
    daily = q.iloc[-260:]; draw(daily, "kre_daily_1y.png", f"KRE daily, about 1 year to {daily.index[-1].date()}", False)
    w = q.resample("W-FRI").agg({"Close": "last", "Volume": "sum", "sma20": "last", "sma50": "last", "sma200": "last"}).dropna(subset=["Close"])
    wk = w[w.index >= w.index[-1] - pd.DateOffset(years=5)].copy()
    partial = wk.index[-1] > q.index[-1]
    if partial: wk.index = wk.index[:-1].append(pd.DatetimeIndex([q.index[-1]]))
    draw(wk, "kre_weekly_5y.png", f"KRE weekly closes, 5 years to {wk.index[-1].date()}" + (" (last week partial)" if partial else "") + " (averages are the DAILY 20/50/200-day, sampled weekly)", True)
    return {n: round(float(q[f'sma{n}'].iloc[-1]), 2) for n in (20, 50, 200)}

# ---------------------------------------------------------------- self-test
def selftest():
    ok = True
    def check(name, got, want):
        nonlocal ok; good = got == want; ok &= good; print(f"{'PASS' if good else 'FAIL'} {name}: got {got}, want {want}")
    met, brk, hold, _ = marking_params(MARKS.read_text())
    days = pd.bdate_range("2030-01-01", periods=12)
    def fx(closes, highs=None, lows=None):
        n = len(closes); return pd.DataFrame({"Close": closes, "High": highs or closes, "Low": lows or closes}, index=days[:n])
    D0 = days[0]
    px = fx([60, 60, 61, 62, 61, 60, 61]); check("NOT MET (level 50, never near)", evaluate("low", [(D0, 50.0)], D0, px, met, brk, hold)[0], "NOT MET")
    px = fx([62, 61, 60.5, 59.3, 59.8, 60, 60.2, 60.4, 60.6])
    st = evaluate("zone", [(D0, 59.0), (D0, 59.5)], D0, px, met, brk, hold); check("HELD (zone 59-59.5, MET then 5 sessions without a break)", st[0], "HELD")
    check("HELD resolves on the 5th session after MET", st[1].split("due ")[-1], str(days[8].date()))
    px = fx([58, 57, 55.2, 54.6, 54.3, 55])
    st = evaluate("low", [(D0, 55.0)], D0, px, met, brk, hold); check("BROKE (level 55, close 54.30 is more than 1% beyond)", (st[0], st[1][:10]), ("BROKE", str(days[4].date())))
    px = fx([55, 54, 54.2, 53.6], highs=[55, 54.5, 54.6, 53.9], lows=[54.5, 53.5, 53.2, 51.8])
    st = evaluate("gap", [(D0, 52.0), (D0, 53.0)], D0, px, met, brk, hold); check("FILLED (gap 52-53, one session's range 51.8-53.9 covers it)", (st[0], st[1][:10]), ("FILLED", str(days[3].date())))
    px = fx([70, 69, 68, 67, 66, 70, 64.2, 66, 66.5])
    st = evaluate("trend line", [(days[0], 70.0), (days[4], 66.0)], days[5], px, met, brk, hold); check("MET (trend line value 64.00 on day 7, close 64.20)", (st[0], st[1][:20]), ("MET", f"first MET {days[6].date()}"))
    with tempfile.TemporaryDirectory() as td:
        L = pathlib.Path(td) / "rel.tsv"; L.write_text(REL_HEADER.format(d="2030-01-01") + "REL-KRW-001\t2030-01-01\tR\tM1\t1\t2030-01-01\t\t\t\t\n")
        msgs, n_add, n_ref = append_rows([("R", "M1", "1", "2030-01-01", "", "", "", ""), ("R", "M2", "2", "2030-01-01", "", "", "", "")], L, "2030-01-02")
        check("duplicate refusal names the existing row", (n_add, n_ref, "REL-KRW-001" in msgs[0]), (1, 1, True))
        msgs, n_add, n_ref = append_rows([("R", "M1", "1", "2030-01-01", "", "", "", ""), ("R", "M2", "2", "2030-01-01", "", "", "", "")], L, "2030-01-02")
        check("second identical append refuses both", (n_add, n_ref), (0, 2))
        msgs, n_add, n_ref = append_rows([("R2", "M1", "1", "2030-01-01", "", "", "", "")], L, "2030-01-02")
        check("same Measure under a different Relationship is not a duplicate", (n_add, n_ref), (1, 0))
        check("line 1 carries the newest As_Of and the routine's name", (L.read_text().split(chr(10))[0].split("refresh: ")[1][:10], "scripts/routine.py" in L.read_text().split(chr(10))[0]), ("2030-01-01", True))
        L.write_text(L.read_text() + "REL-KRW-007\t2030-01-03\tR3\tM1\t1\t2030-01-03\t\t\t\t\n")
        msgs, n_add, n_ref = append_rows([("R4", "M1", "1", "2030-01-04", "", "", "", "")], L, "2030-01-04")
        check("next ID continues from the highest existing number, not the row count", msgs[-1].split("(")[1][:11], "REL-KRW-008")
        check("line 1 moves to the newest As_Of after an append", L.read_text().split(chr(10))[0].split("refresh: ")[1][:10], "2030-01-04")
    d3 = pd.bdate_range("2030-01-01", periods=3)
    old = pd.DataFrame({"Close": [10.0, 11.0, 12.0], "High": [10.5, 11.5, 12.5], "Low": [9.5, 10.5, 11.5], "Dividends": [0.0, 0.0, 0.3]}, index=d3)
    new = old.copy(); new.at[d3[1], "Dividends"] = 0.25; new.at[d3[0], "High"] = 10.6; new.at[d3[2], "Dividends"] = 0.31; new.at[d3[2], "Close"] = 12.004
    lines, patch = repull_diffs(old, new)
    check("re-pull: a dividend on a stored 0 is patched", patch, {d3[1]: 0.25})
    check("re-pull: High difference printed, stored non-zero dividend printed not patched, sub-cent Close ignored",
          sorted(l.split()[0] + " " + l.split()[2] for l in lines), ["DIFF Dividends:", "DIFF High:", "DIVIDEND 2030-01-02"])
    check("re-pull: exactly three lines (High, the patched dividend, the changed non-zero dividend)", len(lines), 3)
    check("re-pull: identical data is clean", repull_diffs(old, old.copy()), ([], {}))
    print("SELFTEST", "PASS" if ok else "FAIL"); return ok

# ---------------------------------------------------------------- main
def main():
    if "--selftest" in argv: sys.exit(0 if selftest() else 1)
    if "--seed" in argv: seed(arg("--seed")); return
    if not PRICES.exists(): sys.exit("STOP: collection/prices/ does not exist; seed it once with --seed <snapshot csv>")
    log = [] if "--no-fetch" in argv else repull_check() + update_prices()
    last = {t: load_px(t).index[-1] for t in TICKERS}; common = min(last.values())
    asof = pd.Timestamp(arg("--asof", str(common.date())))
    print(f"AS-OF {asof.date()} (last date with a settled close in every price input: {common.date()}; per ticker: {', '.join(f'{t} {d.date()}' for t, d in last.items())})")
    if asof > common: sys.exit(f"STOP: --asof {asof.date()} is after the last common settled close {common.date()}")
    for l in log: print("  prices:", l)
    run = RUNS / str(asof.date()); done = run / "DONE"; date_read = str(now_et().date())
    if "--append-only" in argv:
        if not done.exists(): sys.exit(f"STOP: no completed run in {run.relative_to(ROOT)} to append from")
        rows = [tuple(r) for r in pd.read_csv(run / "readings.tsv", sep="\t", dtype=str, keep_default_na=False).itertuples(index=False)]
        msgs, _, _ = append_rows(rows, RELWB, date_read); [print(m) for m in msgs]; return
    if done.exists(): sys.exit(f"STOP: {run.relative_to(ROOT)} already holds a completed run ({done.read_text().strip()}); nothing rewritten. To append its readings use --append-only.")
    (run / "source").mkdir(parents=True, exist_ok=True); notes = []
    kre = load_px("KRE").loc[:asof]
    print("MARKINGS"); states = marking_states(kre); [print("  " + s) for s in states]
    rows = readings(asof, run, "--refresh-members" in argv, notes)
    cols = ["Relationship", "Measure", "Value", "As_Of", "Context", "Source", "Basis", "Notes"]
    pd.DataFrame(rows, columns=cols).to_csv(run / "readings.tsv", sep="\t", index=False)
    print("READINGS"); [print(f"  {r[0]} | {r[1]}: {r[2]} (as of {r[3]})") for r in rows]; [print("  note: " + n) for n in notes]
    owner = pd.read_csv(OWNER, sep="\t", comment="#", dtype=str).to_dict("records") if OWNER.exists() else []
    if not owner: print("  note: no owner_levels.tsv; other desks' levels not drawn")
    sma = charts(kre, run, owner); print(f"CHARTS kre_daily_1y.png, kre_weekly_5y.png; averages on {kre.index[-1].date()}: {sma}; last close {kre.Close.iloc[-1]:.2f}")
    ins = [PRICES / f"{t}.csv" for t in TICKERS] + [MARKS] + ([OWNER] if OWNER.exists() else []) + sorted((run / "source").glob("*")) + [run / "readings.tsv"]
    outs = [run / "kre_daily_1y.png", run / "kre_weekly_5y.png"]
    (run / "inputs.txt").write_text("".join(f"{p.relative_to(ROOT)}\t{sha(p)}\n" for p in ins + outs))
    (run / "states.txt").write_text("\n".join(states + notes) + "\n")
    if "--append" in argv:
        msgs, _, _ = append_rows(rows, RELWB, date_read); [print(m) for m in msgs]
    done.write_text(f"completed {now_et():%Y-%m-%d %H:%M} ET; append {'yes' if '--append' in argv else 'no'}\n")

if __name__ == "__main__":
    main()
