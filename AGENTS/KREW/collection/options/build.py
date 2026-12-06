#!/usr/bin/env python3
"""KREW 2B: KRE listed options, VOLUME and OPEN INTEREST only, as a dated daily record.

Run from the repository root:
  .venv/bin/python -I AGENTS/KREW/collection/options/build.py            rebuild outputs from the latest saved dated folder + the history
  .venv/bin/python -I AGENTS/KREW/collection/options/build.py --fetch    pull Yahoo chain + OCC series OI into a NEW dated folder,
                                                                          update the OCC monthly volume files, then build
  .venv/bin/python -I AGENTS/KREW/collection/options/build.py --backfill fetch every OCC month the query allows (2 years) that is not held complete

Hard limits (KREW charter, PROME SET 2 packet 2B): volume and open interest only. No flow, no buyer/seller, no opening/closing
inference, no dealer positioning, gamma, max pain or implied volatility (HENRY / VIOLET own those).
Sources: Yahoo option chain via yfinance (one vendor; per-line volume and OI);
OCC series search (primary; per-line OI); OCC volume query (primary; daily cleared volume by symbol, counted on BOTH sides of
each trade, so contracts traded = quantity / 2: every one of 810 exchange x day x call/put groups in the November 2026 file is even).
"""
import sys, time, json, hashlib, pathlib, subprocess, datetime as dt, re
import pandas as pd

OPT = pathlib.Path(__file__).resolve().parent
COLL = OPT.parent
KREW = COLL.parent
A6_SRC = COLL / "2026-12-02_options-oi" / "source" / "yahoo_kre_option_chain.csv"   # read only
LEDGER = KREW / "workbook" / "CHART_MARKS.tsv"                                         # read only
PRICES = COLL / "prices" / "KRE.csv"                                                   # read only
HIST = OPT / "history"; HSRC = HIST / "source"
OCC_VQ = ("https://marketdata.theocc.com/volume-query?reportDate={d}&format=csv&volumeQueryType=O&symbolType=U&symbol=KRE"
          "&reportType={t}&accountType=ALL&productKind=ALL&porc=BOTH")
OCC_SS = "https://marketdata.theocc.com/series-search?symbolType=U&symbol=KRE"
LARGE = 10_000          # a "large" open-interest line, fixed before the marking proximity was read (2026-12-02)
NEAR = 0.01             # within 1% of a marking
PAUSE = 3.0             # seconds between OCC requests
ET = "America/New_York"


def stamp():
    """Wall-clock read time from `date` (never typed)."""
    return subprocess.run(["date", "+%Y-%m-%dT%H:%M:%S%z"], capture_output=True, text=True, check=True).stdout.strip()


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def manifest_add(mpath, rows):
    """rows: (file, source, read_time, sha256, bytes, note). Append-only."""
    mpath = pathlib.Path(mpath); new = not mpath.exists()
    with open(mpath, "a") as f:
        if new:
            f.write("file\tsource\tread_time\tsha256\tbytes\tnote\n")
        for r in rows:
            f.write("\t".join(str(x) for x in r) + "\n")


def manifest_set_outputs(mpath, rows):
    """Output rows are rewritten each build (source rows stay append-only)."""
    mpath = pathlib.Path(mpath)
    keep = [ln for ln in mpath.read_text().splitlines(keepends=True) if not ln.rstrip("\n").endswith("\toutput")] if mpath.exists() else []
    mpath.write_text("".join(keep)); manifest_add(mpath, rows)


def curl(url, dest):
    """Plain curl, default client string, no retries with other identities. Returns (http_code, blocked_reason or '')."""
    r = subprocess.run(["curl", "-sS", "-m", "60", "-o", str(dest), "-w", "%{http_code}", url], capture_output=True, text=True)
    code = r.stdout.strip()
    body = pathlib.Path(dest).read_bytes()[:4000].decode("latin-1", "replace").lower() if pathlib.Path(dest).exists() else ""
    blocked = ""
    if code in ("403", "429", "503") or any(s in body for s in ("captcha", "just a moment", "cf-challenge", "access denied", "<html")):
        blocked = f"HTTP {code}; body starts: {body[:120]!r}"
    return code, blocked


# ---------------------------------------------------------------- sessions
def sessions():
    p = pd.read_csv(PRICES, header=None, usecols=[0], names=["d"]) if PRICES.exists() else pd.DataFrame({"d": []})
    return sorted(x for x in p.d.astype(str) if re.match(r"\d{4}-\d{2}-\d{2}$", x))


def prev_session(d):
    s = [x for x in sessions() if x < d]
    if s:
        return s[-1]
    x = dt.date.fromisoformat(d) - dt.timedelta(days=1)
    while x.weekday() >= 5:
        x -= dt.timedelta(days=1)
    return x.isoformat()


# ---------------------------------------------------------------- readers
def read_yahoo(p):
    c = pd.read_csv(p)
    c["openInterest"] = c.openInterest.fillna(0).astype(int)
    c["ltd_et"] = pd.to_datetime(c.lastTradeDate, utc=True).dt.tz_convert(ET)
    c["last_trade_session"] = c.ltd_et.dt.date.astype(str)
    return c


def read_occ_series(p):
    rows = []
    for ln in open(p, encoding="latin-1"):
        f = [x.strip() for x in ln.rstrip("\r\n").split("\t") if x.strip() != ""]
        if len(f) == 10 and f[1].isdigit():
            exp = f"{f[1]}-{f[2]}-{f[3]}"; k = round(float(f[4]) + float("0." + f[5]), 3)
            rows.append((f[0], exp, k, "call", int(f[7]))); rows.append((f[0], exp, k, "put", int(f[8])))
    return pd.DataFrame(rows, columns=["occ_symbol", "expiry", "strike", "side", "occ_oi"])


def dated_folders():
    return sorted([d for d in OPT.iterdir() if d.is_dir() and re.match(r"\d{4}-\d{2}-\d{2}(_\d+)?$", d.name)],
                  key=lambda d: (d.name[:10], int(d.name[11:] or 1) if len(d.name) > 10 else 1))


def yahoo_reads():
    """Every saved Yahoo chain, with its read time (from the file). Includes tranche A6 (read only)."""
    out = []
    for p in [A6_SRC] + [d / "source" / "yahoo_kre_option_chain.csv" for d in dated_folders()]:
        if p.exists():
            out.append((pd.read_csv(p, usecols=["read_at"]).read_at.iloc[0], p))
    return sorted(out)


def occ_read_time(d):
    """OCC read time of a dated folder: read_times.json (script runs) or the folder MANIFEST row (hand reads, e.g. 2026-12-04)."""
    rt = d / "source" / "read_times.json"
    if rt.exists():
        return pd.Timestamp(json.loads(rt.read_text())["occ_series"]).tz_convert(ET)
    mf = d / "MANIFEST.tsv"
    if mf.exists():
        for ln in mf.read_text().splitlines():
            f = ln.split("\t")
            if f[0] == "source/occ_series_search_KRE.txt" and len(f) > 2:
                return pd.Timestamp(f[2].replace(" EST", "").replace(" EDT", "")).tz_localize(ET)
    return None


def occ_series_reads():
    """(read time ET, path, vintage or None) for every held OCC series file, oldest first."""
    vint = vintage_ledger(); out = []
    for d in dated_folders():
        p = d / "source" / "occ_series_search_KRE.txt"
        t = occ_read_time(d) if p.exists() else None
        if t is not None:
            out.append((t, p, vint.get(sha(p))))
    return sorted(out, key=lambda x: x[0])


# ---------------------------------------------------------------- open-interest vintage (fixed 2026-12-05)
# OCC does not date its series file, and it posts a session's open interest at no fixed hour: the 12/02 close was up by
# 22:50 ET on 12/02, the 12/03 close was NOT up at 20:44 ET on 12/03 and was up by 13:07 ET on 12/04. The old rule
# "a read after 20:00 ET is that day's close" mislabelled the 12/03 20:44 read. The as-of date now comes from the data:
# a file byte-identical to one of known vintage has that vintage; otherwise lines that traded in the session must have
# changed against the prior close's file. Every determination is appended to history/oi_vintage.tsv with its evidence.
VINT = HIST / "oi_vintage.tsv"
VINT_COLS = ["occ_sha256", "vintage", "folder", "occ_read_et", "method", "evidence", "written"]
MOVED, SAME = 0.5, 0.1      # share of traded lines that changed: at least MOVED = a new close; at most SAME = the same close
MIN_TRADED = 20             # fewer traded lines than this: no determination


def vintage_ledger():
    """occ_sha256 -> vintage (YYYY-MM-DD), from the append-only ledger."""
    if not VINT.exists():
        return {}
    v = pd.read_csv(VINT, sep="\t", dtype=str)
    return dict(zip(v.occ_sha256, v.vintage))


def vintage_append(row):
    new = not VINT.exists()
    with open(VINT, "a") as f:
        if new:
            f.write("\t".join(VINT_COLS) + "\n")
        f.write("\t".join(str(row[c]).replace("\t", " ") for c in VINT_COLS) + "\n")


def occ_vintage(folder, occ_path, o, traded, session):
    """Return (vintage or 'UNDETERMINED', sentence). traded: DataFrame of expiry/strike/side for lines that traded in `session`."""
    h = sha(occ_path); known = vintage_ledger()
    if h in known:
        return known[h], f"byte-identical to a file of known vintage in history/oi_vintage.tsv ({known[h]} close)"
    prev = prev_session(session)
    refs = [(t, p, v) for t, p, v in occ_series_reads() if v and p.resolve() != occ_path.resolve()]
    def frac(v):
        cand = [(t, p) for t, p, vv in refs if vv == v]
        if not cand:
            return None
        r = read_occ_series(cand[-1][1]); r = r[r.occ_symbol == "KRE"]
        m = o.merge(r, on=["expiry", "strike", "side"], suffixes=("", "_ref")).merge(traded, on=["expiry", "strike", "side"])
        m = m[m.expiry > session]
        return (int((m.occ_oi != m.occ_oi_ref).sum()), len(m), cand[-1][1].parent.parent.name)
    fp = frac(prev); verdict = "UNDETERMINED"
    if fp and fp[1] >= MIN_TRADED:
        share = fp[0] / fp[1]
        ev = f"{fp[0]} of {fp[1]} lines that traded {session} differ from the {prev}-close file ({fp[2]})"
        if share >= MOVED:
            verdict = session
        elif share <= SAME:
            verdict = prev
        txt = ev
    else:
        fs = frac(session)
        if fs and fs[1] >= MIN_TRADED and fs[0] / fs[1] <= SAME:
            verdict = session
            txt = f"{fs[0]} of {fs[1]} lines that traded {session} differ from the {session}-close file ({fs[2]})"
        else:
            txt = (f"no held file of known vintage {prev} or {session} with {MIN_TRADED}+ traded lines to compare "
                   f"(prev test {fp}, same test {fs}); label by hand in history/oi_vintage.tsv")
    if verdict != "UNDETERMINED":
        vintage_append(dict(occ_sha256=h, vintage=verdict, folder=folder.name, occ_read_et=f"{occ_read_time(folder):%Y-%m-%d %H:%M:%S}",
                            method="build.py data test (traded-line change vs known-vintage file)", evidence=txt, written=stamp()))
    return verdict, txt


def yahoo_vintage(y):
    """Which held OCC close Yahoo's open interest equals (at most 5% of its nonzero lines differ), else 'unknown'."""
    best = "unknown"
    for t, p, v in occ_series_reads():
        if not v:
            continue
        r = read_occ_series(p); r = r[r.occ_symbol == "KRE"]
        m = y[y.openInterest > 0].merge(r, on=["expiry", "strike", "side"])
        if len(m) >= 100 and (m.openInterest != m.occ_oi).mean() <= 0.05:
            best = f"{v} close ({int((m.openInterest != m.occ_oi).sum())} of {len(m)} nonzero lines differ from {p.parent.parent.name})"
    return best


# ---------------------------------------------------------------- fetch
def fetch_snapshot():
    import yfinance as yf
    t0 = stamp(); tk = yf.Ticker("KRE"); frames = []; errs = []
    for e in tk.options:
        try:
            ch = tk.option_chain(e)
            for side, f in (("call", ch.calls), ("put", ch.puts)):
                f = f[["contractSymbol", "strike", "openInterest", "volume", "lastTradeDate"]].copy(); f["expiry"] = e; f["side"] = side
                frames.append(f)
        except Exception as x:  # record, never hide
            errs.append(f"{e}: {x!r}")
        time.sleep(0.5)
    t1 = stamp()
    c = pd.concat(frames); c["read_at"] = t1[:16] + t1[19:22] + ":" + t1[22:]
    ltd = pd.to_datetime(c.lastTradeDate, utc=True).dt.tz_convert(ET)
    session = str(ltd.max().date())
    folder = OPT / session; n = 1
    while folder.exists():
        n += 1; folder = OPT / f"{session}_{n}"
    (folder / "source").mkdir(parents=True)
    yp = folder / "source" / "yahoo_kre_option_chain.csv"; c.to_csv(yp, index=False)
    time.sleep(1)
    t2 = stamp(); sp = folder / "source" / "occ_series_search_KRE.txt"
    code, blocked = curl(OCC_SS, sp)
    reads = {"yahoo_start": t0, "yahoo_end": t1, "occ_series": t2, "occ_series_http": code, "occ_series_blocked": blocked,
             "yahoo_errors": errs, "session": session}
    (folder / "source" / "read_times.json").write_text(json.dumps(reads, indent=1) + "\n")
    rows = [("source/yahoo_kre_option_chain.csv", "Yahoo option chain via yfinance " + getattr(yf, "__version__", "?"), t1, sha(yp), yp.stat().st_size,
             f"{c.expiry.nunique()} expiries, {len(c)} lines; per-expiry pulls {t0}..{t1}; errors {len(errs)}")]
    if sp.exists():
        rows.append(("source/occ_series_search_KRE.txt", OCC_SS, t2, sha(sp), sp.stat().st_size, f"HTTP {code}" + (f"; BLOCKED {blocked}" if blocked else "")))
    rows.append(("source/read_times.json", "this script", stamp(), sha(folder / "source" / "read_times.json"),
                 (folder / "source" / "read_times.json").stat().st_size, "read times from `date`"))
    manifest_add(folder / "MANIFEST.tsv", rows)
    if blocked:
        print("OCC series search looks BLOCKED:", blocked, "- stopping on that site; record it in README Blocked.")
    return folder


def occ_month_end(y, m):
    nxt = dt.date(y + (m == 12), m % 12 + 1, 1)
    return nxt - dt.timedelta(days=1)


def occ_span(p):
    d = pd.to_datetime(pd.read_csv(p, index_col=False).actdate, format="%m/%d/%Y")
    return f"{d.min():%Y-%m-%d}..{d.max():%Y-%m-%d} ({d.nunique()} sessions)" if len(d) else "none"


def held_months():
    """month -> latest read date (YYYYmmdd) of a held OCC monthly file."""
    h = {}
    for p in HSRC.glob("occ_volume_KRE_*_read*.csv"):
        m = re.match(r"occ_volume_KRE_(\d{4}-\d{2})_read(\d{8})T", p.name)
        if m:
            h[m.group(1)] = max(h.get(m.group(1), ""), m.group(2))
    return h


def fetch_occ_months(backfill):
    HSRC.mkdir(parents=True, exist_ok=True)
    today = dt.date.fromisoformat(stamp()[:10])
    months = []
    y, m = (today.year - 2, today.month) if backfill else (today.year, today.month)
    if not backfill:  # also the previous month, if it is not held complete
        py, pm = (today.year - (today.month == 1), (today.month - 2) % 12 + 1)
        months.append((py, pm))
    while (y, m) <= (today.year, today.month):
        months.append((y, m)); y, m = (y + (m == 12), m % 12 + 1)
    held = held_months(); log = []
    for (y, m) in months:
        key = f"{y}-{m:02d}"; end = occ_month_end(y, m)
        if key in held and held[key] > end.strftime("%Y%m%d"):
            continue  # held, read after the month ended: complete
        rd = min(end, today)
        for attempt in range(3):
            t = stamp(); tmp = HSRC / f".partial_{key}"
            code, blocked = curl(OCC_VQ.format(d=rd.strftime("%Y%m%d"), t="M"), tmp)
            body = tmp.read_text(errors="replace") if tmp.exists() else ""
            time.sleep(PAUSE)
            if blocked:
                log.append(f"{key}: BLOCKED {blocked}"); tmp.unlink(missing_ok=True); print("OCC BLOCKED, stopping:", blocked); return log
            mg = re.search(r"cannot be greater than (\d\d)/(\d\d)/(\d{4})", body)
            if mg:  # the query names its latest day: ask for that day instead
                rd = dt.date(int(mg.group(3)), int(mg.group(1)), int(mg.group(2))); tmp.unlink(missing_ok=True); continue
            if "cannot be prior" in body:
                log.append(f"{key}: OCC refuses (more than 2 years back): {body.strip()[:80]}"); tmp.unlink(missing_ok=True); break
            if not body.startswith("quantity,"):
                log.append(f"{key}: unexpected body HTTP {code}: {body[:80]!r}"); tmp.unlink(missing_ok=True); break
            name = f"occ_volume_KRE_{key}_read{t[:19].replace('-', '').replace(':', '')}.csv"
            dest = HSRC / name; tmp.rename(dest); span = occ_span(dest)
            manifest_add(HIST / "MANIFEST.tsv", [(f"source/{name}", OCC_VQ.format(d=rd.strftime("%Y%m%d"), t="M"), t, sha(dest),
                                                  dest.stat().st_size, f"HTTP {code}; reportDate {rd}; trade dates in file {span}")])
            log.append(f"{key}: saved {name} ({dest.stat().st_size} B, trade dates {span})")
            break
    return log


# ---------------------------------------------------------------- history
def build_history(snap_rows):
    """snap_rows: list of (session, call_vol, put_vol, folder name, basis) from Yahoo snapshots."""
    frames = []
    for p in sorted(HSRC.glob("occ_volume_KRE_*_read*.csv")):
        f = pd.read_csv(p, index_col=False, usecols=["quantity", "underlying", "symbol", "actype", "porc", "exchange", "actdate"])
        f["file"] = p.name; frames.append(f)
    occ = pd.DataFrame()
    if frames:
        a = pd.concat(frames)
        a["date"] = pd.to_datetime(a.actdate, format="%m/%d/%Y").dt.date.astype(str)
        a = a[a.underlying.str.strip() == "KRE"]
        # latest-read file wins per date
        latest = a.groupby("date").file.max().rename("keep"); a = a.join(latest, on="date"); a = a[a.file == a.keep]
        std = a[a.symbol.str.strip() == "KRE"]
        g = std.pivot_table(index="date", columns="porc", values="quantity", aggfunc="sum").fillna(0) / 2
        occ = pd.DataFrame({"date": g.index, "call_vol": g.get("C", 0).values, "put_vol": g.get("P", 0).values})
        occ["source"] = "OCC volume query (primary), symbol KRE, cleared quantity summed over exchanges and account types / 2 (both sides counted)"
        adj = a[a.symbol.str.strip() != "KRE"].groupby(["date", "symbol"]).quantity.sum() / 2
        adj.to_csv(HIST / "occ_adjusted_symbols_volume.csv", header=["contracts"])
    yah = pd.DataFrame(snap_rows, columns=["date", "call_vol", "put_vol", "folder", "basis"])
    if len(yah):
        yah = yah.sort_values(["date", "folder"]).drop_duplicates("date", keep="last")
        yah["source"] = "Yahoo chain via yfinance (one vendor): sum of volume on lines whose last trade was this session; " + yah.basis + "; folder " + yah.folder
    rows = occ.copy() if len(occ) else pd.DataFrame(columns=["date", "call_vol", "put_vol", "source"])
    extra = yah[~yah.date.isin(set(rows.date))] if len(yah) else yah
    rows = pd.concat([rows, extra[["date", "call_vol", "put_vol", "source"]]]) if len(extra) else rows
    rows["total"] = rows.call_vol + rows.put_vol
    rows["put_call_vol_ratio"] = (rows.put_vol / rows.call_vol.where(rows.call_vol > 0)).round(3)
    rows = rows.sort_values("date")[["date", "call_vol", "put_vol", "total", "put_call_vol_ratio", "source"]]
    for c in ("call_vol", "put_vol", "total"):
        rows[c] = rows[c].round(0).astype(int)
    rows.to_csv(HIST / "kre_options_volume_daily.csv", index=False)
    # cross-check: a session held from both OCC and Yahoo
    chk = []
    if len(occ) and len(yah):
        m = yah.merge(occ, on="date", suffixes=("_yahoo", "_occ"))
        for _, r in m.iterrows():
            chk.append(f"{r.date}: OCC total {r.call_vol_occ + r.put_vol_occ:,.0f} vs Yahoo {r.call_vol_yahoo + r.put_vol_yahoo:,.0f} "
                       f"(Yahoo/OCC {(r.call_vol_yahoo + r.put_vol_yahoo) / max(r.call_vol_occ + r.put_vol_occ, 1):.3f})")
    return rows, occ, chk


def nth(x):
    n = int(round(x)); return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def pct_rank(series, x):
    s = pd.Series(series).dropna()
    return 100.0 * (s <= x).sum() / len(s) if len(s) else float("nan")


# ---------------------------------------------------------------- markings
def markings(session):
    import io
    txt = "".join(ln for ln in open(LEDGER, encoding="utf-8") if not ln.startswith("#"))
    L = pd.read_csv(io.StringIO(txt), sep="\t", dtype=str).fillna("")
    sess = sessions()
    out = []
    for _, r in L.iterrows():
        if r.Cites.strip() or r.Kind.strip() not in ("zone", "low", "high", "level", "trend line"):
            continue
        anchors = [(a.split("@")[0].strip(), float(a.split("@")[1])) for a in r.Anchors.split(";") if "@" in a]
        # status from OUTCOME rows only: a correction row changes no state (fixed 2026-12-05; CM-KRW-003 showed "CORRECTION")
        later = L[L.Cites.str.contains(r.ID, regex=False) & (L.Kind.str.strip() == "outcome")]
        status = later.Status.iloc[-1] if len(later) else r.Status.split(" (")[0]
        if r.Kind.strip() == "trend line" and len(anchors) >= 2:
            (d1, p1), (d2, p2) = anchors[0], anchors[-1]
            n12 = len([s for s in sess if d1 < s <= d2]); slope = (p2 - p1) / n12
            n2s = len([s for s in sess if d2 < s <= session])
            if session not in sess and session > d2:
                n2s += 1  # session not yet in the price file
            v = p2 + slope * n2s; lo = hi = v
            desc = f"trend line value {v:.2f} on {session} ({slope:+.4f}/session from {d2}, sessions counted in prices/KRE.csv)"
        else:
            ps = [p for _, p in anchors]; lo, hi = min(ps), max(ps)
            desc = f"{r.Kind.strip()} {lo:.2f}" + (f"-{hi:.2f}" if hi != lo else "")
        out.append(dict(id=r.ID, kind=r.Kind.strip(), lo=lo, hi=hi, band_lo=lo * (1 - NEAR), band_hi=hi * (1 + NEAR), desc=desc, status=status))
    return out


# ---------------------------------------------------------------- build
def is_eod(reads):
    """True when the Yahoo read ended after 16:15 ET on the session day, or on a later day."""
    r = pd.Timestamp(reads["yahoo_end"]).tz_convert(ET)
    return (str(r.date()) > reads["session"]) or (r.hour * 60 + r.minute >= 16 * 60 + 15)


def build(folder):
    src = folder / "source"; reads = json.loads((src / "read_times.json").read_text())
    session = reads["session"]; prev = prev_session(session); built = stamp()
    yp = src / "yahoo_kre_option_chain.csv"; y = read_yahoo(yp); y_read = y.read_at.iloc[0]
    read_et = pd.Timestamp(reads["yahoo_end"]).tz_convert(ET); eod = is_eod(reads)
    vol_basis = (f"{session} regular session, read {read_et:%Y-%m-%d %H:%M} ET after the close" if eod
                 else f"{session} PARTIAL: intraday read {read_et:%H:%M} ET, session not finished")
    y["session_volume"] = y.volume.fillna(0).where(y.last_trade_session == session, 0).astype(int)
    occ_path = src / "occ_series_search_KRE.txt"
    occ_ok = occ_path.exists() and not reads.get("occ_series_blocked")
    o_all = read_occ_series(occ_path) if occ_ok else pd.DataFrame(columns=["occ_symbol", "expiry", "strike", "side", "occ_oi"])
    o = o_all[o_all.occ_symbol == "KRE"].drop(columns="occ_symbol")
    adj = o_all[o_all.occ_symbol != "KRE"]
    occ_asof = "n/a"; vint_txt = ""
    if occ_ok:
        traded = y[(y.last_trade_session == session) & (y.volume.fillna(0) > 0)][["expiry", "strike", "side"]]
        occ_asof, vint_txt = occ_vintage(folder, occ_path, o, traded, session)
    stale = occ_ok and occ_asof != "UNDETERMINED" and occ_asof < session
    y_vint = yahoo_vintage(y)
    out = []; W = out.append
    W(f"KRE LISTED OPTIONS: VOLUME AND OPEN INTEREST. Folder {folder.name}. Built {built} by options/build.py.")
    W("Volume and open interest only. Free data does not show who started a trade, whether it opened or closed, sweeps or blocks; "
      "nothing here says buyers or sellers. No dealer positioning, gamma, max pain or implied volatility (HENRY's and VIOLET's).")
    W("")
    W("== AS-OF DATES AND BASIS ==")
    W(f"Volume: Yahoo chain via yfinance (one vendor), read {reads['yahoo_start']}..{reads['yahoo_end']}; basis {vol_basis}. "
      f"Yahoo's per-line 'volume' is the volume of the line's LAST TRADING DAY, so only lines whose last trade fell on {session} "
      f"are counted (summing every line would add older days: {int(y.volume.fillna(0).sum()):,} vs {int(y.session_volume.sum()):,}).")
    W(f"Yahoo open interest: equals the OCC figure of the {y_vint} (data test against held OCC files; the vendor stamps nothing). "
      "Yahoo shows 0 on some lines where OCC shows thousands: a vendor gap.")
    if occ_ok:
        W(f"OCC open interest: OCC series search (primary), read {reads['occ_series']}; AS OF THE {occ_asof} CLOSE. "
          f"Evidence: {vint_txt}. (OCC does not stamp the file and posts at no fixed hour; the date comes from the data, "
          "recorded in history/oi_vintage.tsv.)")
        if stale:
            W(f"   STALE: OCC has not yet posted the {session} close. No change for {session} is readable from this file: re-pull later; "
              "never read it as a zero change.")
        if occ_asof == "UNDETERMINED":
            W("   UNDETERMINED: the change section below is NOT computed. Label the file by hand in history/oi_vintage.tsv, then rebuild.")
    else:
        W(f"OCC open interest: NOT AVAILABLE this run ({reads.get('occ_series_http')}; {reads.get('occ_series_blocked')}).")
    if occ_ok:
        ev = y.merge(o, on=["expiry", "strike", "side"])
        ev["differs"] = ev.occ_oi != ev.openInterest
        grp = lambda d: "before " + prev if d < prev else d
        e = ev.groupby(ev.last_trade_session.map(grp)).differs.agg(["sum", "count"])
        W("Vintage evidence (OCC vs Yahoo open interest, lines by Yahoo's last-trade day): " +
          "; ".join(f"last trade {k}: {int(r['sum'])} of {int(r['count'])} lines differ" for k, r in e.iterrows()) + ".")
        idle = ev[(ev.last_trade_session < prev) & ev.differs]
        W(f"   Of the {len(idle)} idle lines that differ: {int((idle.openInterest == 0).sum())} show 0 at Yahoo (vendor gap), "
          f"{int(((idle.openInterest > 0) & (idle.occ_oi < idle.openInterest)).sum())} are DROPS (exercise changes open interest without a trade, and "
          f"the largest drops are on deep in-the-money lines; a small one may be a trade Yahoo's last-trade stamp missed), {int(((idle.openInterest > 0) & (idle.occ_oi > idle.openInterest)).sum())} are rises. "
          "Descriptive only: the as-of dates are set by the tests above, not by this table.")
        only = o.merge(y[["expiry", "strike", "side"]], on=["expiry", "strike", "side"], how="left", indicator=True)
        only = only[only._merge == "left_only"]
        W(f"OCC lists {len(only)} standard lines Yahoo's chain omits; they hold {only.occ_oi.sum():,} contracts of open interest.")
    if reads.get("yahoo_errors"):
        W(f"Yahoo expiry pulls that failed: {reads['yahoo_errors']}")
    W(f"Yahoo: {y.expiry.nunique()} expiries {y.expiry.min()}..{y.expiry.max()}, {len(y)} lines. "
      + (f"OCC: {len(o)} standard KRE lines ({o.expiry.nunique()} expiries); adjusted/non-standard symbols {sorted(adj.occ_symbol.unique())} "
         f"hold {adj.occ_oi.sum():,} contracts, kept apart." if occ_ok else ""))

    # ---- (1) volume beside open interest
    lines = y[["expiry", "strike", "side", "contractSymbol", "session_volume", "openInterest", "last_trade_session"]].rename(
        columns={"openInterest": "yahoo_oi"})
    if occ_ok:
        lines = lines.merge(o, on=["expiry", "strike", "side"], how="outer")
        lines["session_volume"] = lines.session_volume.fillna(0).astype(int)
    else:
        lines["occ_oi"] = pd.NA
    lines = lines.sort_values(["expiry", "strike", "side"])
    lines.to_csv(folder / "lines_volume_oi.csv", index=False)
    oi_col = "occ_oi" if occ_ok else "yahoo_oi"; oi_lbl = f"OCC OI {occ_asof} close" if occ_ok else f"Yahoo OI ({y_vint})"

    def wide(keys):
        vals = ["session_volume", oi_col] + (["yahoo_oi"] if oi_col != "yahoo_oi" else [])
        p = lines.pivot_table(index=keys, columns="side", values=vals, aggfunc="sum").fillna(0)
        p.columns = [f"{s}_{'vol' if v == 'session_volume' else ('oi' if v == oi_col else 'oi_yahoo_prev')}" for v, s in p.columns]
        for c in ("call_vol", "put_vol", "call_oi", "put_oi", "call_oi_yahoo_prev", "put_oi_yahoo_prev"):
            if c not in p:
                p[c] = 0
        p = p[["call_vol", "put_vol", "call_oi", "put_oi", "call_oi_yahoo_prev", "put_oi_yahoo_prev"]].astype(int)
        p["put_call_vol_ratio"] = (p.put_vol / p.call_vol.where(p.call_vol > 0)).round(2)
        p["put_call_oi_ratio"] = (p.put_oi / p.call_oi.where(p.call_oi > 0)).round(2)
        return p
    be = wide(["expiry"]); be.to_csv(folder / "by_expiry.csv")
    bk = wide(["strike"]); bk.to_csv(folder / "by_strike.csv")
    bek = wide(["expiry", "strike"]); bek[(bek[["call_vol", "put_vol", "call_oi", "put_oi"]].sum(axis=1) > 0)].to_csv(folder / "by_expiry_strike.csv")
    cv, pv = int(lines[lines.side == "call"].session_volume.sum()), int(lines[lines.side == "put"].session_volume.sum())
    co, po = int(lines[lines.side == "call"][oi_col].fillna(0).sum()), int(lines[lines.side == "put"][oi_col].fillna(0).sum())
    cyo, pyo = int(y[y.side == "call"].openInterest.sum()), int(y[y.side == "put"].openInterest.sum())
    W(""); W("== (1) TOTALS ==")
    W(f"VOLUME, {vol_basis} (Yahoo): calls {cv:,}, puts {pv:,}, total {cv + pv:,}; put/call VOLUME ratio {pv / max(cv, 1):.2f}")
    W(f"OPEN INTEREST, {oi_lbl}: calls {co:,}, puts {po:,}, total {co + po:,}; put/call OPEN-INTEREST ratio {po / max(co, 1):.2f}")
    W(f"OPEN INTEREST, Yahoo ({y_vint}): calls {cyo:,}, puts {pyo:,}; put/call OI ratio {pyo / max(cyo, 1):.2f}")
    W("The volume ratio and the open-interest ratio measure different things (one day's trading vs contracts still open); they are not combined.")
    W(""); W(f"By expiry (volume {session}; OI = {oi_lbl}; Yahoo prior-close OI beside it). File by_expiry.csv:")
    W(be.to_string())
    top_vol = lines.sort_values("session_volume", ascending=False).head(10)[["expiry", "side", "strike", "session_volume", oi_col]]
    W(""); W(f"Ten largest VOLUME lines, {session} (Yahoo volume; {oi_lbl}). Volume says contracts changed hands, not in which direction:")
    W(top_vol.to_string(index=False))
    W("By strike, all expiries: by_strike.csv. By expiry and strike: by_expiry_strike.csv. Every line: lines_volume_oi.csv.")

    # ---- (2) open-interest change
    W(""); W("== (2) CHANGE IN OPEN INTEREST ==")
    prior = [(r, p) for r, p in yahoo_reads() if p.resolve() != yp.resolve() and r < y_read]
    chg_frames = []
    if prior:
        pr, pp = prior[-1]; yprev = read_yahoo(pp)
        m = y.merge(yprev[["expiry", "strike", "side", "openInterest"]], on=["expiry", "strike", "side"], how="outer", suffixes=("", "_prior"))
        d = (m.openInterest.fillna(0) - m.openInterest_prior.fillna(0))
        nchg = int((d != 0).sum())
        W(f"(a) Yahoo now (read {y_read}) vs Yahoo prior (read {pr}, {pp.relative_to(COLL)}): {nchg} of {len(m)} lines changed, net {int(d.sum()):+,}.")
        if nchg == 0:
            W(f"    UNCHANGED: Yahoo has not updated open interest since the earlier read; both carry OCC's {prev}-close figure. "
              "This is not a finding about KRE; it is the vendor's update clock.")
        base_lbl, base = f"Yahoo read {pr} (OI as of the {prev_session(pr[:10])} close)", yprev
    else:
        W("(a) No earlier Yahoo chain held."); base = None
    # OCC vs OCC: only a ONE-SESSION change, the file of the close before this file's vintage; expiries on or before the
    # vintage day are left out of both sides (fixed 2026-12-05; before, the newest earlier read was used whatever its date)
    held = occ_series_reads()
    dated = occ_ok and occ_asof not in ("UNDETERMINED", "n/a")
    oprior = [(r, p, v) for r, p, v in held if dated and v == prev_session(occ_asof) and p.resolve() != occ_path.resolve()]
    if dated and stale:
        W(f"(b) OCC: not computed. This file is the {occ_asof} close, the session {session} is not yet posted (see AS-OF).")
    elif dated and oprior:
        r0, p0, v0 = oprior[-1]; o0 = read_occ_series(p0); o0 = o0[o0.occ_symbol == "KRE"]
        m = o.merge(o0, on=["expiry", "strike", "side"], how="outer", suffixes=("", "_prior")).fillna(0)
        m = m[m.expiry > occ_asof]
        m["prior_oi"] = m.occ_oi_prior
        m["basis"] = f"OCC {occ_asof} close vs OCC {v0} close (primary both; prior file {p0.parent.parent.name}, read {r0:%Y-%m-%d %H:%M} ET; expiries after {occ_asof} only)"
        chg_frames.append(m)
    elif dated and any(v for _, _, v in held if v and v < occ_asof):
        W(f"(b) OCC: no held file of the {prev_session(occ_asof)} close, so no one-session change; a multi-session change is not computed.")
    elif dated and base is not None and not any(v for _, _, v in held if v and v != occ_asof):
        m = o.merge(base[["expiry", "strike", "side", "openInterest"]], on=["expiry", "strike", "side"], how="outer").fillna(0)
        m["prior_oi"] = m.openInterest; m["basis"] = f"OCC {occ_asof} close vs {base_lbl}: two vendors named"
        chg_frames.append(m)
    if chg_frames:
        m = chg_frames[0]
        m = m.merge(lines[["expiry", "strike", "side", "session_volume"]], on=["expiry", "strike", "side"], how="left").fillna({"session_volume": 0})
        m["change"] = (m.occ_oi - m.prior_oi).astype(int)
        # an increase larger than the day's volume cannot be one day of opening trades: a vendor gap on the prior figure
        m["class"] = "one-day change"
        m.loc[(m.change > 0) & (m.change > m.session_volume), "class"] = "NOT a one-day change: increase exceeds the day's volume (prior vendor gap)"
        m.loc[(m.change < 0) & (-m.change > m.session_volume), "class"] = "drop exceeds the day's volume (exercise or prior vendor gap)"
        m = m[m.change != 0].sort_values("change")
        m[["expiry", "side", "strike", "prior_oi", "occ_oi", "change", "session_volume", "class", "basis"]].to_csv(folder / "oi_change.csv", index=False)
        ok = m[m["class"] == "one-day change"]
        W(f"(b) {m.basis.iloc[0] if len(m) else ''}: {len(m)} lines changed. Net change on the lines that fit one day of trading: {int(ok.change.sum()):+,}.")
        W(f"    Excluded from the ranking: {int((m['class'].str.startswith('NOT')).sum())} increases larger than the day's volume "
          f"(sum {int(m[m['class'].str.startswith('NOT')].change.sum()):+,}; Yahoo showed 0 or too little on the prior read) and "
          f"{int((m['class'].str.startswith('drop')).sum())} drops larger than the day's volume (sum {int(m[m['class'].str.startswith('drop')].change.sum()):+,}; "
          "exercise of in-the-money lines can do this, or a vendor gap). Listed in oi_change.csv.")
        cols = ["expiry", "side", "strike", "prior_oi", "occ_oi", "change", "session_volume"]
        W("    Ten that GREW most (one-day changes):"); W(ok.sort_values("change", ascending=False).head(10)[cols].to_string(index=False))
        W("    Ten that SHRANK most (one-day changes):"); W(ok.sort_values("change").head(10)[cols].to_string(index=False))
        W("    A rise in open interest means more contracts are open than the day before; it does not say which side opened them.")
        sd = m[m["class"].str.startswith("drop")].sort_values("change").head(5)[cols]
        if len(sd):
            W("    Largest drops beyond the day's volume (not ranked above):"); W(sd.to_string(index=False))
    elif occ_ok and not stale and dated:
        W("(b) No earlier snapshot to compare with.")

    # ---- (3) open interest near the chart markings
    W(""); W(f"== (3) OPEN INTEREST WITHIN 1% OF EACH CHART MARKING ({oi_lbl}; descriptive only, never a gate or trigger) ==")
    W(f"A 'large' line is {LARGE:,} contracts or more of open interest on one expiry, strike and side (fixed before reading).")
    near_rows = []
    for mk in markings(session):
        w = lines[(lines.strike >= mk["band_lo"]) & (lines.strike <= mk["band_hi"])].copy(); w["oi"] = w[oi_col].fillna(0).astype(int)
        big = w[w.oi >= LARGE].sort_values("oi", ascending=False)
        W(f"{mk['id']} {mk['desc']} [{mk['status']}]; band {mk['band_lo']:.2f}-{mk['band_hi']:.2f}: "
          f"calls {int(w[w.side == 'call'].oi.sum()):,} / puts {int(w[w.side == 'put'].oi.sum()):,} open across {w[w.oi > 0].strike.nunique()} strikes; "
          f"large lines: {len(big)}" + ("" if len(big) else " (none)"))
        for _, b in big.iterrows():
            W(f"    {b.expiry} {b.side} {b.strike:g}: {b.oi:,}")
        for _, b in w[w.oi > 0].iterrows():
            near_rows.append(dict(marking=mk["id"], marking_desc=mk["desc"], band_lo=round(mk["band_lo"], 2), band_hi=round(mk["band_hi"], 2),
                                  expiry=b.expiry, side=b.side, strike=b.strike, open_interest=b.oi, large=b.oi >= LARGE, oi_basis=oi_lbl))
    pd.DataFrame(near_rows).to_csv(folder / "oi_near_markings.csv", index=False)
    W("Every line inside each band: oi_near_markings.csv. Where open interest sits says nothing about who holds it or what price will do.")

    # ---- (4) history
    snaps = []
    for d in dated_folders():
        f = d / "lines_volume_oi.csv"
        rt = d / "source" / "read_times.json"
        if d == folder:
            snaps.append((session, cv, pv, d.name, "end of day" if eod else "PARTIAL intraday"))
        elif f.exists() and rt.exists():
            rr = json.loads(rt.read_text()); ll = pd.read_csv(f)
            snaps.append((rr["session"], int(ll[ll.side == "call"].session_volume.sum()), int(ll[ll.side == "put"].session_volume.sum()), d.name,
                          "end of day" if is_eod(rr) else "PARTIAL intraday"))
    hist, occ, chk = build_history(snaps)
    W(""); W("== (4) HISTORY: TOTAL DAILY KRE OPTIONS VOLUME AND PUT/CALL VOLUME RATIO ==")
    if len(occ):
        oh = hist[hist.source.str.startswith("OCC")]
        last = oh.iloc[-1]
        W(f"OCC volume query (primary), {oh.date.iloc[0]}..{oh.date.iloc[-1]}, {len(oh)} sessions (OCC's free query reaches back 2 years only). "
          "Counted from OCC's cleared quantity / 2, symbol KRE only (adjusted symbols in occ_adjusted_symbols_volume.csv).")
        W(f"Latest OCC session {last.date}: calls {last.call_vol:,}, puts {last.put_vol:,}, total {last.total:,}, put/call volume ratio {last.put_call_vol_ratio:.2f}.")
        W(f"   percentile within the {len(oh)} OCC sessions held (share of days at or below): total {nth(pct_rank(oh.total, last.total))}; "
          f"ratio {nth(pct_rank(oh.put_call_vol_ratio, last.put_call_vol_ratio))}. "
          f"Median total {oh.total.median():,.0f}; median ratio {oh.put_call_vol_ratio.median():.2f}.")
        if session > last.date:
            W(f"{session} (not yet in OCC's query; OCC posts the prior day): Yahoo total {cv + pv:,}, ratio {pv / max(cv, 1):.2f}. Placed against the OCC "
              f"history it would sit at the {nth(pct_rank(oh.total, cv + pv))} percentile for total and {nth(pct_rank(oh.put_call_vol_ratio, pv / max(cv, 1)))} "
              "for the ratio: CROSS-VENDOR and indicative only, until OCC's figure for the day arrives.")
        for k in (20, 63, 252):
            t = oh.tail(k)
            W(f"   last {k} OCC sessions: median total {t.total.median():,.0f}, median ratio {t.put_call_vol_ratio.median():.2f}")
    else:
        W("No OCC history held; the file runs from the Yahoo snapshots forward, one row per run.")
    for c in chk:
        W("Cross-check, one session from both sources: " + c)
    W("File: history/kre_options_volume_daily.csv.")
    W(""); W("== LIMITS ==")
    W("One vendor per figure unless two are named. Yahoo's chain can omit lines OCC lists and shows 0 open interest on some live lines. "
      "OCC's open-interest file carries no date: its as-of day is set by the data test recorded in history/oi_vintage.tsv. "
      "Run 1 of the two hand runs PROME asked for before this goes into routine.py.")
    (folder / "SUMMARY.txt").write_text("\n".join(out) + "\n")
    (folder / "README.md").write_text(
        f"# KRE options, volume and open interest: {folder.name}\n\n"
        f"Session the volume belongs to: **{session}** ({'end of day' if eod else 'PARTIAL, intraday'}). "
        f"Yahoo open interest = {y_vint}; OCC open interest = {occ_asof} close (data test, `../history/oi_vintage.tsv`). "
        "Method, caveats and what free data cannot show: `../README.md`. Results: `SUMMARY.txt`.\n\n"
        "| File | What |\n|---|---|\n| source/ | raw Yahoo chain, raw OCC series search, read times from `date` |\n"
        "| lines_volume_oi.csv | every line: session volume (Yahoo), Yahoo OI, OCC OI |\n"
        "| by_expiry.csv, by_strike.csv, by_expiry_strike.csv | call/put volume beside call/put open interest; ratios kept separate |\n"
        "| oi_change.csv | every line whose open interest changed, classed |\n| oi_near_markings.csv | open interest within 1% of each chart marking |\n"
        "| SUMMARY.txt | all of the above in words and tables |\n| MANIFEST.tsv | file, source, read time, sha256 |\n")
    outs = ["lines_volume_oi.csv", "by_expiry.csv", "by_strike.csv", "by_expiry_strike.csv", "oi_change.csv", "oi_near_markings.csv", "SUMMARY.txt", "README.md"]
    manifest_set_outputs(folder / "MANIFEST.tsv", [(f, "built by options/build.py from source/", built, sha(folder / f), (folder / f).stat().st_size, "output")
                                           for f in outs if (folder / f).exists()])
    hb = [f for f in ("kre_options_volume_daily.csv", "occ_adjusted_symbols_volume.csv", "oi_vintage.tsv") if (HIST / f).exists()]
    manifest_set_outputs(HIST / "MANIFEST.tsv", [(f, "built by options/build.py from history/source/ + dated Yahoo folders", built, sha(HIST / f),
                                          (HIST / f).stat().st_size, "output") for f in hb])
    print("\n".join(out))


if __name__ == "__main__":
    HIST.mkdir(parents=True, exist_ok=True)
    if "--fetch" in sys.argv or "--backfill" in sys.argv:
        for line in fetch_occ_months(backfill="--backfill" in sys.argv):
            print(line)
    if "--fetch" in sys.argv:
        folder = fetch_snapshot()
    else:
        fs = [d for d in dated_folders() if (d / "source" / "read_times.json").exists()]  # hand-read folders (2026-12-04) have no chain
        if not fs:
            sys.exit("no dated folder held: run with --fetch")
        folder = fs[-1]
    build(folder)
