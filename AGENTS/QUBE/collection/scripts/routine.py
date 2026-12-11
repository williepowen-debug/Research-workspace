#!/usr/bin/env python3
"""QUBE's per-session routine (charter § THE PROGRAM), re-runnable. Built 2026-12-02 on DAEDALUS's packet ed4ececa7f
(Will's word in DAEDALUS's window 22:18 ET). Descriptive tooling only: no gate, trigger, rule or trade idea.

Run from the repository root:
  .venv/bin/python -I AGENTS/QUBE/collection/scripts/routine.py              # update prices, test markings, readings, charts
  .venv/bin/python -I AGENTS/QUBE/collection/scripts/routine.py --append     # same, then append readings to workbook/RELATIONSHIPS.tsv
  ... --asof YYYY-MM-DD        use an earlier as-of date (default: the last date every price input has a settled close)
  ... --refresh-members        also pull today's Nasdaq-100 members' closes (sequential) for the participation rows
  ... --selftest               known-answer tests of the marking test and the append guard; touches no real file

What it writes, and nothing else:
  collection/prices/<T>.csv            running price files: appends only settled bars newer than the last row
  collection/routine/<asof>/           this run's outputs; a folder holding inputs.txt is a completed run and is not rewritten
  workbook/RELATIONSHIPS.tsv           with --append only: new rows; a row whose (As_Of, Measure) pair is already present is refused
                                       on its own and the rest are appended (per-row refusal; selftest leg "mixed append");
                                       the header's "Last real data refresh" date is set to the newest As_Of appended
It never writes workbook/CHART_MARKS.tsv (outcome rows are written by hand from the printed states) and never writes
into a dated snapshot folder.
"""
import sys, re, json, hashlib, pathlib, tempfile, datetime as dt, urllib.request, urllib.parse
import numpy as np, pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / ".git").exists())
QUBE = ROOT / "AGENTS/QUBE"; COLL = QUBE / "collection"; PRICES = COLL / "prices"; RUNS = COLL / "routine"
MARKS = QUBE / "workbook/CHART_MARKS.tsv"; RELS = QUBE / "workbook/RELATIONSHIPS.tsv"
SEED = COLL / "2026-12-02_A1_price-history/sources"; SEED_VXN = COLL / "relationships/2026-12-02/sources/yahoo_VXN.csv"
MEMBERS = COLL / "2026-12-02_A2_holdings/constituents_nasdaq.csv"
TICKERS = {"QQQ": "QQQ", "NDX": "^NDX", "SPY": "SPY", "RSP": "RSP", "SMH": "SMH", "IWM": "IWM", "QQEW": "QQEW", "VXN": "^VXN", "NDXE": "^NDXE"}
# NDXE added 2026-12-08: QQEW changed its index on 2025-12-22 to the Nasdaq-100 Select Equal Weight Index (50 names,
# First Trust page read 2026-12-08); the equal-weight reading now uses the indexes ^NDXE/^NDX. QQEW stays as a price file only.
# NDXE.csv was seeded by hand on 2026-12-08 (collection/studies/2026-12-08_qqew-vs-qqqe/README.md), so the seed branch never runs for it.
COLS = ["Open", "High", "Low", "Close", "Volume"]
MET_TOL, BREAK_TOL, HOLD_SESSIONS = 0.005, 0.010, 5   # mirror the marking test in CHART_MARKS.tsv header line 3 (2026-12-02)
# 2026-12-10 (DAEDALUS packet, caution Q2): the three numbers above are checked against the ledger header at every run;
# a header that names different numbers, or cannot be read, STOPS the run (rc 2) instead of grading by stale numbers.
HEADER_TEST = {"MET_TOL": (r"within ([\d.]+)% of a level", lambda x: float(x) / 100),
               "BREAK_TOL": (r"more than ([\d.]+)% beyond", lambda x: float(x) / 100),
               "HOLD_SESSIONS": (r"in the next (\d+) sessions", int)}

def header_test_numbers(text):
    """Read the marking-test numbers from the CHART_MARKS.tsv header line that starts '# Marking test'.
    Returns (dict or None, message). None = the line or a number could not be read."""
    line = next((l for l in text.split("\n") if l.startswith("# Marking test")), None)
    if line is None: return None, "no '# Marking test' header line"
    got = {}
    for k, (pat, conv) in HEADER_TEST.items():
        m = re.findall(pat, line)
        if len(m) != 1: return None, f"{k}: pattern {pat!r} found {len(m)} times in the header (need exactly 1)"
        got[k] = conv(m[0])
    return got, "read"

def check_header(text, typed=None):
    """(True, msg) when the header's numbers equal the typed ones; (False, msg) otherwise."""
    typed = typed or dict(MET_TOL=MET_TOL, BREAK_TOL=BREAK_TOL, HOLD_SESSIONS=HOLD_SESSIONS)
    got, why = header_test_numbers(text)
    if got is None: return False, f"STOP: marking-test header unreadable ({why})"
    diff = [f"{k} header {got[k]} vs script {typed[k]}" for k in typed if abs(got[k] - typed[k]) > 1e-12]
    if diff: return False, "STOP: marking-test header and script disagree: " + "; ".join(diff)
    return True, f"marking-test numbers match the header (met {got['MET_TOL']:.1%}, break {got['BREAK_TOL']:.1%}, hold {got['HOLD_SESSIONS']} sessions)"
LEDGER_COLS = ["ID", "Date_Read", "Relationship", "Measure", "Value", "As_Of", "Context", "Source", "Basis", "Notes"]
arg = lambda k: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else None
ordn = lambda x: f"{int(round(x))}{'th' if 10 <= int(round(x)) % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(int(round(x)) % 10, 'th')}"
sha = lambda p: hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

# ---------------------------------------------------------------- marking test (pure functions; selftest covers them)
def parse_marks(df):
    """OPEN markings not yet resolved by a later outcome row (TESTED-*, RETIRED or FILLED citing the ID).
    A 'MET <date> close <x>' row (Kind outcome, WILL_QUEUE 828 A form) does not resolve a marking.
    The marking an outcome row resolves is the one its Anchors names ('cites CM-QUB-NNN'); Cites may also list
    context IDs (CM-QUB-020 cites 005 as MET only). Fix 2026-12-11: Cites alone dropped CM-QUB-005 from the 12/11 run."""
    df = df.fillna("")
    done = set()
    for _, r in df.iterrows():
        if re.match(r"(TESTED|RETIRED|FILLED)", r.Status):
            done |= set(re.findall(r"CM-QUB-\d+", r.Anchors if r.Anchors.startswith("cites ") else r.Cites))
    out = []
    for _, r in df.iterrows():
        if not (r.ID.startswith("CM-") and r.Status.startswith("OPEN")) or r.ID in done: continue
        m = dict(id=r.ID, kind=r.Kind, drawn=pd.Timestamp(r.Date_Drawn))
        if r.Kind == "average":
            m["n"] = int(re.search(r"(\d+)-day", r.Anchors).group(1))
        else:
            ps = [float(x) for x in re.findall(r"@([\d.]+)", r.Anchors)]; m["lo"], m["hi"] = min(ps), max(ps)
        out.append(m)
    return out

def eval_mark(m, px):
    """State of one marking against bars after its Date_Drawn. Returns (state, detail).
    Prices are compared at the cent, as the ledger writes them: the vendor's 670.010009 is the close 670.01 (fix 2026-12-03)."""
    px = px.assign(**{k: px[k].round(2) for k in ("High", "Low", "Close")})
    after = px[px.index > m["drawn"]]
    if after.empty: return "NOT MET", f"0 sessions after {m['drawn'].date()} to test"
    if m["kind"] == "gap":
        f = after[(after.Low <= m["lo"]) & (after.High >= m["hi"])]
        if len(f): d = f.index[0]; return "FILLED", f"{d.date()} (range {f.Low.iloc[0]:.2f}-{f.High.iloc[0]:.2f} covers {m['lo']:g}-{m['hi']:g})"
        return "NOT FILLED", f"{len(after)} sessions tested; highest high {after.High.max():.2f}, lowest low {after.Low.min():.2f} vs gap {m['lo']:g}-{m['hi']:g}"
    if m["kind"] == "average":
        lvl = px.Close.rolling(m["n"]).mean(); lo = hi = lvl
    else:
        lo = pd.Series(m["lo"], index=px.index); hi = pd.Series(m["hi"], index=px.index)
    level = (m["kind"] != "zone")
    def met(t, c): return abs(c / lo[t] - 1) <= MET_TOL if level else lo[t] <= c <= hi[t]
    side = 0   # +1 approached from above (far side below), -1 from below
    for t in px.index[px.index <= m["drawn"]][::-1]:
        c = px.Close[t]
        if pd.isna(lo[t]): continue
        if c > hi[t]: side = 1; break
        if c < lo[t]: side = -1; break
    if side == 0: return "NOT MET", "no close outside the marking before it was drawn: approach side undefined"
    first = None
    for i, t in enumerate(after.index):
        c = after.Close[t]
        if (side == 1 and c < lo[t] * (1 - BREAK_TOL)) or (side == -1 and c > hi[t] * (1 + BREAK_TOL)):
            return "BROKE", f"{t.date()} close {c:.2f} ({'below' if side == 1 else 'above'} {lo[t] if side == 1 else hi[t]:.2f} by more than {BREAK_TOL:.1%})" + ("" if first is not None else "; never MET first (gapped through)")
        if first is None and met(t, c): first = i
        if first is not None and i - first >= HOLD_SESSIONS:
            return "HELD", f"{t.date()} close {c:.2f}; first MET {after.index[first].date()}, no break in {HOLD_SESSIONS} sessions"
    if first is not None:
        return "MET", f"first MET {after.index[first].date()} (close {after.Close.iloc[first]:.2f}); {len(after) - 1 - first} of {HOLD_SESSIONS} sessions elapsed"
    ref = lo.iloc[-1] if side == 1 else hi.iloc[-1]
    return "NOT MET", f"{len(after)} sessions tested; last close {after.Close.iloc[-1]:.2f}, {abs(after.Close.iloc[-1] / ref - 1):.1%} from {ref:.2f}, approached from {'above' if side == 1 else 'below'}"

# ---------------------------------------------------------------- relationship ledger append (guarded)
def append_rows(ledger, rows, today):
    """Append rows (dicts without ID/Date_Read). A row whose (As_Of, Measure) is already in the ledger is refused and named;
    the others are appended. Returns (appended_any, message)."""
    lines = ledger.read_text().split("\n")
    head = [l for l in lines if l.startswith("#")]
    cur = pd.read_csv(ledger, sep="\t", comment="#", dtype=str).fillna("")
    have = {(r.As_Of, r.Measure): r.ID for _, r in cur.iterrows()}
    dup = [(have[(x["As_Of"], x["Measure"])], x) for x in rows if (x["As_Of"], x["Measure"]) in have]
    refused = (f"REFUSED {len(dup)} row(s) already in the ledger for the same as-of date and measure: " + ", ".join(f"{i} ({x['As_Of']}, {x['Measure'][:40]})" for i, x in dup)) if dup else ""
    rows = [x for x in rows if (x["As_Of"], x["Measure"]) not in have]
    if not rows:
        return False, refused + ". Nothing appended."
    nums = [int(x.split("-")[-1]) for x in cur.ID if re.match(r"REL-QUB-\d+$", x)]
    n = max(nums) if nums else 0
    new = []
    for x in rows:
        n += 1; r = dict(x, ID=f"REL-QUB-{n:03d}", Date_Read=today)
        new.append("\t".join(str(r.get(c, "")).replace("\t", " ") for c in LEDGER_COLS))
    newest = max(x["As_Of"] for x in rows)
    body = ledger.read_text()
    if not body.endswith("\n"): body += "\n"
    body = re.sub(r"Last real data refresh: \d{4}-\d{2}-\d{2}", lambda mm: f"Last real data refresh: {max(newest, re.search(r'\d{4}-\d{2}-\d{2}', mm.group(0)).group(0))}", body, count=1)
    ledger.write_text(body + "\n".join(new) + "\n")
    return True, f"APPENDED {len(new)} rows REL-QUB-{n - len(new) + 1:03d}..REL-QUB-{n:03d} (As_Of {', '.join(sorted({x['As_Of'] for x in rows}))}, Date_Read {today})" + (f"; {refused}" if refused else "; 0 duplicates found")

# ---------------------------------------------------------------- self-test
def selftest():
    idx = pd.bdate_range("2026-01-05", periods=30)
    def series(closes, highs=None, lows=None):
        c = pd.Series(closes, index=idx[:len(closes)], dtype=float)
        return pd.DataFrame({"Open": c, "High": highs if highs is not None else c + 0.2, "Low": lows if lows is not None else c - 0.2, "Close": c, "Volume": 1})
    d0 = idx[2]; ok = True
    def check(name, got, want):
        nonlocal ok; good = got[0] == want; ok &= good
        print(f"  {'PASS' if good else 'FAIL'} {name}: {got[0]} ({got[1]}); expected {want}")
    # 1 NOT MET: level 100 approached from above, closes stay > 100.5
    px = series([110, 108, 106, 104, 103, 102, 101.5, 101.2])
    check("level never reached", eval_mark(dict(id="T1", kind="low", drawn=d0, lo=100, hi=100), px), "NOT MET")
    # 2 HELD: zone 100-101 from above, close 100.5 on session 2 after drawing, then 5 closes no lower than 99.5
    px = series([110, 106, 104, 102, 100.5, 101.5, 100.2, 99.6, 100.8, 101])   # ends exactly on the 5th session after first MET
    check("zone held", eval_mark(dict(id="T2", kind="zone", drawn=d0, lo=100, hi=101), px), "HELD")
    # 3 BROKE: level 100 from above, MET at 100.3, then close 98.5 (< 99.0)
    px = series([110, 106, 104, 100.3, 99.5, 98.5])   # 98.5 is 1.5% under: breaks at 1.0%, not at 2.0%
    check("level broke", eval_mark(dict(id="T3", kind="low", drawn=d0, lo=100, hi=100), px), "BROKE")
    # 4 FILLED gap 105-107: one session's range 104.8-107.3 covers it
    c = [100, 101, 102, 104, 106, 103]; h = [x + 0.5 for x in c]; l = [x - 0.5 for x in c]; h[4], l[4] = 107.3, 104.8
    px = series(c, pd.Series(h, index=idx[:6]), pd.Series(l, index=idx[:6]))
    check("gap filled", eval_mark(dict(id="T4", kind="gap", drawn=d0, lo=105, hi=107), px), "FILLED")
    h[4] = 106.5; px = series(c, pd.Series(h, index=idx[:6]), pd.Series(l, index=idx[:6]))   # enters the gap, does not cover it
    check("gap partly entered, not filled", eval_mark(dict(id="T4b", kind="gap", drawn=d0, lo=105, hi=107), px), "NOT FILLED")
    # 4c float edge: a pre-drawing close of 101.000009 is the zone's top edge (101.00), so the approach is from below
    px = series([99, 100.5, 101.000009, 102.5])   # 102.5 is more than 1.0% above 101: BROKE; misread from above it was NOT MET
    check("vendor float at a zone edge", eval_mark(dict(id="T4c", kind="zone", drawn=d0, lo=100, hi=101), px), "BROKE")
    # 5 duplicate-append refusal and a clean append, on a temporary ledger
    with tempfile.TemporaryDirectory() as td:
        p = pathlib.Path(td) / "R.tsv"
        p.write_text("# LIVE — Last real data refresh: 2026-01-01 | test\n" + "\t".join(LEDGER_COLS) + "\n" +
                     "\t".join(["REL-QUB-007", "2026-01-02", "r", "M1", "1", "2026-01-01", "", "", "", ""]) + "\n")
        row = dict(Relationship="r", Measure="M1", Value="2", As_Of="2026-01-01", Context="", Source="", Basis="", Notes="")
        g, msg = append_rows(p, [row], "2026-01-03"); good = (not g) and "REL-QUB-007" in msg; ok &= good
        print(f"  {'PASS' if good else 'FAIL'} duplicate append refused: {msg}")
        g, msg = append_rows(p, [dict(row, As_Of="2026-01-02")], "2026-01-03")
        t = p.read_text(); good = g and "REL-QUB-008\t2026-01-03" in t and "refresh: 2026-01-02" in t; ok &= good
        print(f"  {'PASS' if good else 'FAIL'} clean append: {msg}; header refresh date moved to 2026-01-02: {'refresh: 2026-01-02' in t}")
        g, msg = append_rows(p, [dict(row, As_Of="2026-01-02"), dict(row, Measure="M2", As_Of="2026-01-02")], "2026-01-04")
        t = p.read_text(); good = g and "REL-QUB-009\t2026-01-04\tr\tM2" in t and "REL-QUB-008 (2026-01-02" in msg and t.count("\tM1\t") == 2; ok &= good
        print(f"  {'PASS' if good else 'FAIL'} mixed append (one duplicate, one new): {msg}")
    # 6 header check (2026-12-10): the live header agrees; a changed number and a missing line both stop
    live = MARKS.read_text(); g, msg = check_header(live); ok &= g
    print(f"  {'PASS' if g else 'FAIL'} live header agrees with the script: {msg}")
    g, msg = check_header(live.replace("within 0.5% of a level", "within 0.7% of a level")); good = (not g) and "MET_TOL" in msg; ok &= good
    print(f"  {'PASS' if good else 'FAIL'} changed header number stops: {msg}")
    g, msg = check_header("\n".join(l for l in live.split("\n") if not l.startswith("# Marking test"))); good = (not g) and "unreadable" in msg; ok &= good
    print(f"  {'PASS' if good else 'FAIL'} missing header line stops: {msg}")
    print(f"SELFTEST {'PASS' if ok else 'FAIL'} (12 checks)")
    return 0 if ok else 1

# ---------------------------------------------------------------- prices
def now_et():
    return pd.Timestamp.now(tz="America/New_York")

def update_prices():
    import yfinance as yf
    PRICES.mkdir(parents=True, exist_ok=True); out = {}
    today = now_et(); settled_today = today.hour * 60 + today.minute >= 16 * 60 + 30
    for name, t in TICKERS.items():
        f = PRICES / f"{name}.csv"
        if not f.exists():   # seed once from the 12/02 snapshot (settled bars only)
            src = SEED / f"yahoo_{name}.csv"
            if name == "VXN":
                s = pd.read_csv(SEED_VXN, index_col=0, parse_dates=True); d = pd.DataFrame({c: np.nan for c in COLS}, index=s.index); d["Close"] = s.VXN
            else:
                d = pd.read_csv(src, index_col=0, parse_dates=True)[COLS]
            d = d.dropna(subset=["Close"]); d.index.name = "Date"; d.to_csv(f)
            print(f"  seeded {f.relative_to(ROOT)} from {(SEED_VXN if name == 'VXN' else src).relative_to(ROOT)}: {len(d)} bars to {d.index[-1].date()}")
        cur = pd.read_csv(f, index_col=0, parse_dates=True); last = cur.index[-1]
        h = yf.Ticker(t).history(start=(last - pd.Timedelta(days=10)).strftime("%Y-%m-%d"), interval="1d", auto_adjust=False, prepost=False)
        if len(h):
            h.index = h.index.tz_localize(None).normalize(); h = h[COLS].dropna(subset=["Close"])
            h = h[(h.index.date < today.date()) | ((h.index.date == today.date()) & settled_today)]
            ov = h[h.index.isin(cur.index)]
            for d_, r in ov.iterrows():
                old = cur.Close[d_]
                if abs(r.Close / old - 1) > 0.0005: print(f"  ⚠️ {name} {d_.date()}: vendor close now {r.Close:.4f}, running file {old:.4f} (kept; past rows are not rewritten)")
            new = h[h.index > last]
            if len(new): new.to_csv(f, mode="a", header=False)
            print(f"  {name}: {len(new)} new settled bar(s) appended" + (f" ({new.index[0].date()}..{new.index[-1].date()})" if len(new) else f" (last bar {last.date()}; vendor had nothing newer that is settled)"))
        else:
            print(f"  {name}: vendor returned no bars since {(last - pd.Timedelta(days=10)).date()}; file unchanged at {last.date()}")
        out[name] = pd.read_csv(f, index_col=0, parse_dates=True)
    return out

# ---------------------------------------------------------------- relationships
def fred(sid, folder):
    key = next(l.split("=", 1)[1].strip() for l in open(ROOT / "FORGE/tools/market-data/.env") if l.startswith("FRED_API_KEY="))
    u = "https://api.stlouisfed.org/fred/series/observations?" + urllib.parse.urlencode({"series_id": sid, "api_key": key, "file_type": "json", "observation_start": "2003-01-01"})
    obs = json.load(urllib.request.urlopen(u, timeout=60))["observations"]
    s = pd.Series({pd.Timestamp(o["date"]): float(o["value"]) for o in obs if o["value"] != "."}).sort_index()
    p = folder / f"fred_{sid}.csv"; s.to_csv(p, header=[sid]); return s, p

def readings(px, asof, folder, refresh_members):
    rows, lines = [], []
    def row(rel, measure, value, obs, context, source, basis, notes=""):
        rows.append(dict(Relationship=rel, Measure=measure, Value=value, As_Of=str(obs.date()), Context=context, Source=source, Basis=basis, Notes=notes))
    cl = lambda n: px[n].Close.dropna()[:asof]
    Q, S, E, N, M = cl("QQQ"), cl("SPY"), cl("NDXE"), cl("NDX"), cl("SMH")
    for num, den, name, lbl in ((Q, S, "QQQ vs SPY (leading or lagging the broad market)", "QQQ/SPY"),
                                (E, N, "Equal-weight Nasdaq-100 vs cap-weight, indexes (is leadership broadening)", "NDXE/NDX"),
                                (M, Q, "SMH vs QQQ (are chips confirming)", "SMH/QQQ")):
        r = (num / den).dropna(); r = r[r.index >= "2004-01-01"]
        for n in (20, 63):
            ch = (r / r.shift(n) - 1) * 100; v = ch.iloc[-1]; pct = (ch.dropna() < v).mean() * 100
            row(name, f"{lbl} ratio, {n}-session % change", f"{v:+.2f}%", r.index[-1], f"{ordn(pct)} pctile of all {n}-session changes since {r.index[0].date()} (n={ch.notna().sum()} overlapping)",
                "Yahoo daily closes (running file collection/prices/)", "REPRODUCED (one vendor); PRICE-ONLY ratio (closes, no dividends: an ex-date drop shows as a step)")
            lines.append(f"  {lbl} {n}-session {v:+.2f}% ({ordn(pct)} pctile) as of {r.index[-1].date()}")
    y, _ = fred("DGS10", folder); y = y[:asof]
    j = pd.concat([Q.pct_change(fill_method=None) * 100, y.diff() * 100], axis=1, keys=["q", "dy"], sort=True).dropna(); j = j[j.index >= "2004-01-01"]
    b = j.q.rolling(63).cov(j.dy) / j.dy.rolling(63).var(); c = j.q.rolling(63).corr(j.dy); bv, cv = b.iloc[-1], c.iloc[-1]
    row("QQQ sensitivity to the 10-year yield", "63-session rolling beta: QQQ daily % return on daily change in DGS10 (bp)", f"{bv:+.3f}% per bp (correlation {cv:+.2f})", b.index[-1],
        f"beta {ordn((b.dropna() < bv).mean()*100)} pctile since 2004 (more negative = more rate-sensitive); 1-year-ago beta {b.iloc[-253]:+.3f}; 10Y {y.iloc[-1]:.2f}% on {y.index[-1].date()}",
        "Yahoo QQQ closes (running file); FRED DGS10 by observation date", "REPRODUCED (two sources, one each)", "days where either series has no print are dropped")
    lines.append(f"  rate beta {bv:+.3f}%/bp (corr {cv:+.2f}) as of {b.index[-1].date()}; 10Y {y.iloc[-1]:.2f} on {y.index[-1].date()}")
    if refresh_members:
        import yfinance as yf
        syms = pd.read_csv(MEMBERS).symbol.tolist()
        d = yf.download([s.replace(".", "-") for s in syms], period="3y", interval="1d", auto_adjust=False, progress=False, threads=False)["Close"]
        d.index = pd.to_datetime(d.index).tz_localize(None); d.to_csv(folder / "members_close.csv")
        mc = d[:asof]
        if "GOOG" in mc and "GOOGL" in mc: mc = mc.drop(columns=["GOOG"])
        for n in (50, 200):
            sma = mc.rolling(n).mean(); valid = sma.notna() & mc.notna()
            above = ((mc > sma) & valid).sum(axis=1); den = valid.sum(axis=1); share = 100 * above / den; hist = share[den >= 80].iloc[-252:]
            row("Participation: Nasdaq-100 members above their averages", f"% of members with close > {n}-day simple average (full window required)", f"{share.iloc[-1]:.1f}% ({int(above.iloc[-1])} of {int(den.iloc[-1])})", share.index[-1],
                f"1-year range {hist.min():.0f}%-{hist.max():.0f}%; 20 sessions earlier {share.iloc[-21]:.1f}%", f"Yahoo daily closes of the 2026-12-02 member list (pulled this run, {folder.name}/members_close.csv)", "REPRODUCED (one vendor)",
                "SURVIVORSHIP: today's members applied backwards; GOOG dropped (one company); HENRY's basis, different universe")
            lines.append(f"  participation {n}d {share.iloc[-1]:.1f}% of {int(den.iloc[-1])} as of {share.index[-1].date()}")
    else:
        snaps = sorted(COLL.glob("relationships/*/sources/members_close.csv"))
        last = pd.read_csv(snaps[-1], index_col=0, usecols=[0]).index[-1] if snaps else "none saved"
        why = (f"the newest saved member closes are a dated snapshot (last row {last}) that does not reach {asof.date()}" if str(last) < str(asof.date())
               else f"the routine reads member closes only from a pull made in this run (the newest saved snapshot, last row {last}, was pulled for another study and may hold bars that were not yet settled)")
        lines.append(f"  participation rows SKIPPED: --refresh-members not given; {why}. Pass --refresh-members to pull {len(pd.read_csv(MEMBERS))} members sequentially.")
    vx = px["VXN"].Close.dropna()[:asof]; vf, _ = fred("VXNCLS", folder); vf = vf[:asof]
    row("Nasdaq-100 volatility index, plain level", "^VXN close", f"{vx.iloc[-1]:.2f}", vx.index[-1], f"FRED VXNCLS {vf.iloc[-1]:.2f} on {vf.index[-1].date()}; 1-year pctile {(vx.iloc[-252:] < vx.iloc[-1]).mean()*100:.0f}",
        "Yahoo ^VXN (running file); FRED VXNCLS", "REPORTED-ONLY", "what it implies for option prices is VIOLET's, by ASK")
    lines.append(f"  VXN {vx.iloc[-1]:.2f} ({vx.index[-1].date()}); FRED VXNCLS {vf.iloc[-1]:.2f} ({vf.index[-1].date()})")
    return rows, lines

# ---------------------------------------------------------------- charts
def charts(q, marks, folder, asof):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    q = q[:asof].dropna(subset=["Close"]).copy()
    for n in (20, 50, 200): q[f"sma{n}"] = q.Close.rolling(n).mean()
    bands = [m for m in marks if m["kind"] != "average"]
    def draw(df, fname, title, daily):
        fig, (a, b) = plt.subplots(2, 1, figsize=(14, 8.5), sharex=True, gridspec_kw={"height_ratios": [4, 1]})
        a.plot(df.index, df.Close, color="black", lw=1.1, label="QQQ close (unadjusted)")
        for n, col in ((20, "tab:blue"), (50, "tab:orange"), (200, "tab:red")): a.plot(df.index, df[f"sma{n}"], color=col, lw=0.9, label=f"{n}-day average")
        ylo, yhi = df.Close.min() * 0.97, df.Close.max() * 1.03; a.set_ylim(ylo, yhi)
        labels = []
        for m in bands:
            col = {"high": "green", "low": "purple", "zone": "gray", "gap": "gold"}.get(m["kind"], "gray")
            if m["hi"] - m["lo"] < 0.01: a.axhline(m["lo"], color=col, lw=0.9, ls="--")
            else: a.axhspan(m["lo"], m["hi"], color=col, alpha=0.18 if m["kind"] == "zone" else 0.35)
            mid = (m["lo"] + m["hi"]) / 2
            if ylo <= mid <= yhi: labels.append([mid, f" {m['id']} {m['kind']} {m['lo']:g}" + (f"-{m['hi']:g}" if m["hi"] - m["lo"] >= 0.01 else ""), col])
        labels.sort(); gap = (yhi - ylo) * 0.028   # spread labels so overlapping markings stay legible
        for i in range(1, len(labels)): labels[i][0] = max(labels[i][0], labels[i - 1][0] + gap)
        for y_, txt, col in labels: a.text(df.index[-1], y_, txt, fontsize=7, va="center", ha="left", color=col)
        a.set_title(title, fontsize=11); a.legend(loc="upper left", fontsize=8); a.grid(alpha=0.25)
        b.bar(df.index, df.Volume / 1e6, color="steelblue", width=0.8 if daily else 4); b.set_ylabel("volume (M)" if daily else "weekly volume (M)"); b.grid(alpha=0.25)
        fig.text(0.01, 0.005, f"Source: Yahoo daily bars (unadjusted), collection/prices/QQQ.csv; markings: workbook/CHART_MARKS.tsv OPEN rows (hindsight until tested). Last close {df.Close.iloc[-1]:.2f} on {df.index[-1].date()}.", fontsize=7)
        fig.tight_layout(rect=(0, 0.02, 0.88, 1)); fig.savefig(folder / fname, dpi=110); plt.close(fig)
    d = q.iloc[-260:]; draw(d, "qqq_daily_1y.png", f"QQQ daily, about 1 year to {d.index[-1].date()}", True)
    w = q.resample("W-FRI").agg({"Close": "last", "Volume": "sum", "sma20": "last", "sma50": "last", "sma200": "last"}).dropna(subset=["Close"])
    w = w[w.index >= w.index[-1] - pd.DateOffset(years=5)]
    draw(w, "qqq_weekly_5y.png", f"QQQ weekly closes, 5 years to week of {w.index[-1].date()} (averages are the DAILY 20/50/200-day, sampled weekly)", False)
    return ["qqq_daily_1y.png", "qqq_weekly_5y.png"]

# ---------------------------------------------------------------- main
def main():
    if "--selftest" in sys.argv: return selftest()
    today = now_et().date().isoformat()
    asof_arg = arg("--asof")
    if asof_arg:   # an explicit as-of whose run is complete needs no price pull
        f0 = RUNS / asof_arg
        if (f0 / "inputs.txt").exists(): return finish_existing(f0, asof_arg, today)
    print("Updating running price files (settled bars only, sequential):")
    px = update_prices()
    last_common = min(d.Close.dropna().index[-1] for d in px.values())
    asof = pd.Timestamp(asof_arg) if asof_arg else last_common
    if asof > last_common: print(f"STOP: --asof {asof.date()} is after the last date every price input has a settled close ({last_common.date()})."); return 2
    print(f"AS-OF {asof.date()} ({'given' if asof_arg else 'default: the last date every price input has a settled close'}; per-input last bars: " + ", ".join(f"{k} {v.Close.dropna().index[-1].date()}" for k, v in px.items()) + ")")
    folder = RUNS / str(asof.date())
    if (folder / "inputs.txt").exists(): return finish_existing(folder, str(asof.date()), today)
    folder.mkdir(parents=True, exist_ok=True)
    out = [f"routine run {dt.datetime.now().isoformat(timespec='seconds')} ET box; as-of {asof.date()}"]
    def say(s): print(s); out.append(s)
    # markings (the header's test numbers are checked first; a disagreement stops the run before anything is graded)
    hok, hmsg = check_header(MARKS.read_text()); say(f"\n{hmsg}")
    if not hok:
        (folder / "summary.txt").write_text("\n".join(out) + "\n"); print("Run NOT complete (no inputs.txt): fix the header or the script, then re-run."); return 2
    marks = parse_marks(pd.read_csv(MARKS, sep="\t", comment="#", dtype=str))
    q = px["QQQ"][:asof].dropna(subset=["Close"])
    say(f"\nMARKINGS ({len(marks)} OPEN in workbook/CHART_MARKS.tsv; test = header line 3; tested against closes after each Date_Drawn, to {asof.date()}):")
    states = []
    for m in marks:
        st, det = eval_mark(m, q); states.append(st); say(f"  {m['id']} {m['kind']:7s} {st}: {det}")
    since = min((m["drawn"] for m in marks), default=asof); n_closes = int((q.index > since).sum())
    moved = [s for s in states if s not in ("NOT MET", "NOT FILLED")]
    say(f"  => {len(moved)} of {len(marks)} OPEN markings MET, HELD, BROKE or FILLED: {len(marks)} markings tested against {n_closes} close(s) after {since.date()}." +
        (" Outcome rows (HELD, BROKE, FILLED) are written by hand in workbook/CHART_MARKS.tsv as NEW rows citing the ID." if moved else ""))
    # readings
    say("\nRELATIONSHIPS:")
    rows, lines = readings(px, asof, folder, "--refresh-members" in sys.argv)
    for l in lines: say(l)
    pd.DataFrame(rows).to_csv(folder / "readings.csv", index=False)
    # charts
    pngs = charts(px["QQQ"], marks, folder, asof)
    say(f"\nCHARTS: {', '.join(pngs)} in {folder.relative_to(ROOT)}")
    (folder / "summary.txt").write_text("\n".join(out) + "\n")
    ins = [PRICES / f"{k}.csv" for k in TICKERS] + [MARKS, RELS] + sorted(folder.glob("fred_*.csv")) + sorted(folder.glob("members_close.csv"))
    outs = [folder / p for p in pngs] + [folder / "readings.csv", folder / "summary.txt"]
    (folder / "inputs.txt").write_text("".join(f"input {p.relative_to(ROOT)} sha256 {sha(p)}\n" for p in ins) + "".join(f"output {p.relative_to(ROOT)} sha256 {sha(p)}\n" for p in outs)
                                        + "note: price files are running files; their sha256 here is their state at this run\n")
    print(f"Run complete: {folder.relative_to(ROOT)}/inputs.txt written (marks the run complete).")
    if "--append" in sys.argv: return do_append(folder, today)
    print("Ledger not touched: pass --append to add these readings to workbook/RELATIONSHIPS.tsv.")
    return 0

def finish_existing(folder, asof, today):
    print(f"STOP: {folder.relative_to(ROOT)} already holds a completed run for as-of {asof} (inputs.txt present); not recomputing or redrawing.")
    if "--append" in sys.argv: return do_append(folder, today)
    return 0

def do_append(folder, today):
    rows = pd.read_csv(folder / "readings.csv", dtype=str).fillna("").to_dict("records")
    ok, msg = append_rows(RELS, rows, today); print(f"LEDGER {msg}")
    return 0 if ok else 3

if __name__ == "__main__":
    sys.exit(main())
