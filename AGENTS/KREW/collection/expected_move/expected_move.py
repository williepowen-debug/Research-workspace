#!/usr/bin/env python3
"""KREW expected moves: write DAY/WEEK 1-sd bands for KRE after a settled close, grade them at their target close.

Rules: AGENTS/KREW/collection/expected_move/README.md (written 2026-12-08 19:4x ET, before any band).
Built on QUBE's expected_move.py (AGENTS/QUBE/collection/expected_move/, read 2026-12-08 19:40 ET); KRE differences:
weekly expiries only (sessions from NYSE_HOLIDAYS below; straddle scaled by sqrt(N_target/N_expiry)), no volatility index.
Run from the repo root, AFTER routine.py has appended the day's settled bar:
  .venv/bin/python -I AGENTS/KREW/collection/expected_move/expected_move.py              # print only, writes nothing
  .venv/bin/python -I AGENTS/KREW/collection/expected_move/expected_move.py --grade      # append GRADE rows
  .venv/bin/python -I AGENTS/KREW/collection/expected_move/expected_move.py --write      # append BAND rows (16:00-20:00 ET, base = today)
  .venv/bin/python -I AGENTS/KREW/collection/expected_move/expected_move.py --scorecard  # rebuild SCORECARD.md only
Descriptive only: a band is never a gate, trigger or rule.
"""
import argparse, datetime as dt, math, pathlib, sys
from zoneinfo import ZoneInfo
import numpy as np, pandas as pd, yfinance as yf
from scipy.stats import binom, binomtest, ttest_1samp, ttest_ind, wilcoxon

ROOT = pathlib.Path(__file__).resolve().parents[4]
KREW = ROOT / "AGENTS" / "KREW"
PRICES = KREW / "collection" / "prices" / "KRE.csv"
LEDGER = KREW / "workbook" / "EXPECTED_MOVES.tsv"
HERE = KREW / "collection" / "expected_move"
RUNS = HERE / "runs"
ET = ZoneInfo("America/New_York")
K_STRADDLE = 1 / math.sqrt(2 / math.pi)   # 1.2533: a fair ATM straddle ~ 0.7979 sd
# NYSE full-day closures (nyse.com holiday list); the script STOPS past the last year listed.
NYSE_HOLIDAYS = {pd.Timestamp(d) for d in (
    "2026-01-01", "2026-01-19", "2026-02-16", "2026-04-03", "2026-05-25", "2026-06-19", "2026-07-03", "2026-09-07", "2026-11-26", "2026-12-25",
    "2027-01-01", "2027-01-18", "2027-02-15", "2027-03-26", "2027-05-31", "2027-06-18", "2027-07-05", "2027-09-06", "2027-11-25", "2027-12-24")}
CAL_END = pd.Timestamp("2027-12-31")
COLS = ["ID", "Kind", "Ref", "Written_ET", "Horizon", "Source", "Base_Date", "Base_Close", "Target_Date", "Sessions", "Expiry", "N_Expiry",
        "Band_pct", "Band_Low", "Band_High", "Raw", "Basis", "Outcome", "Target_Close", "Move_pct", "Move_sd", "Notes"]

ap = argparse.ArgumentParser()
ap.add_argument("--write", action="store_true"); ap.add_argument("--grade", action="store_true")
ap.add_argument("--scorecard", action="store_true", help="rebuild SCORECARD.md from the ledger; writes no row")
args = ap.parse_args()
now = dt.datetime.now(ET)
out = []
def say(s=""):
    print(s); out.append(str(s))

def is_session(d):
    if d > CAL_END: sys.exit(f"STOP: {d.date()} is past NYSE_HOLIDAYS ({CAL_END.date()}); extend the list from nyse.com first")
    return d.weekday() < 5 and d not in NYSE_HOLIDAYS
def next_session(d):
    d = d + pd.Timedelta(days=1)
    while not is_session(d): d += pd.Timedelta(days=1)
    return d
def sessions(a, b):
    """Trading sessions in (a, b]."""
    n, d = 0, a
    while d < b:
        d = next_session(d)
        if d <= b: n += 1
    return n

def read_ledger():
    if not LEDGER.exists(): sys.exit(f"STOP: {LEDGER} missing")
    raw = LEDGER.read_bytes()
    if b"\r\n" in raw: sys.exit("STOP: ledger has CRLF line endings; refusing to append")
    lines = [l for l in raw.decode().split("\n") if l and not l.startswith("#")]
    hdr = lines[0].split("\t")
    if hdr != COLS: sys.exit(f"STOP: ledger header differs from the script's columns: {hdr}")
    return [dict(zip(hdr, l.split("\t"))) for l in lines[1:]]

def append(rows):
    with LEDGER.open("a", newline="") as f:
        for r in rows: f.write("\t".join(str(r.get(c, "")) for c in COLS) + "\n")

def next_id(rows, extra=0):
    n = max([int(r["ID"].split("-")[-1]) for r in rows] + [0]) + 1 + extra
    return f"EM-KRW-{n:04d}"

px = pd.read_csv(PRICES, index_col=0, parse_dates=True)
q = px["Close"].dropna(); divs = px["Dividends"].fillna(0) if "Dividends" in px else pd.Series(0, index=px.index)
rows = read_ledger()
say(f"KREW expected moves, run {now.isoformat(timespec='seconds')}; KRE.csv last bar {q.index[-1].date()} close {q.iloc[-1]:.2f}; ledger {len(rows)} rows")

# ---------------- grade ----------------
graded = {r["Ref"] for r in rows if r["Kind"] == "GRADE"}
new = []
for r in rows:
    if r["Kind"] != "BAND" or r["ID"] in graded or r["Basis"] == "UNAVAILABLE": continue
    td, bd = pd.Timestamp(r["Target_Date"]), pd.Timestamp(r["Base_Date"])
    if td not in q.index: continue
    tc, bc, band = float(q[td]), float(r["Base_Close"]), float(r["Band_pct"])
    mv = (tc / bc - 1) * 100
    oc = "INSIDE" if abs(mv) <= band else ("OUTSIDE-UP" if mv > 0 else "OUTSIDE-DOWN")
    dv = divs[(divs.index > bd) & (divs.index <= td)]; dv = dv[dv > 0]
    note = "Yahoo daily bar Close (collection/prices/KRE.csv)" + (f"; ex-dividend {dv.index[0].date()} ${float(dv.iloc[0]):.4f} inside the window, graded as is" if len(dv) else "")
    new.append({"ID": next_id(rows, len(new)), "Kind": "GRADE", "Ref": r["ID"], "Written_ET": now.strftime("%Y-%m-%d %H:%M"),
                "Horizon": r["Horizon"], "Source": r["Source"], "Base_Date": r["Base_Date"], "Base_Close": r["Base_Close"],
                "Target_Date": r["Target_Date"], "Sessions": r["Sessions"], "Expiry": r["Expiry"], "N_Expiry": r["N_Expiry"],
                "Band_pct": r["Band_pct"], "Outcome": oc, "Target_Close": f"{tc:.2f}",
                "Move_pct": f"{mv:+.2f}", "Move_sd": f"{mv/band:+.2f}", "Notes": note})
for g in new: say(f"  GRADE {g['Ref']} {g['Horizon']} {g['Source']:8s} base {g['Base_Date']} -> {g['Target_Date']}: move {g['Move_pct']}% vs band ±{float(g['Band_pct']):.2f}% = {g['Outcome']} ({g['Move_sd']} sd)")
if not new: say("  nothing to grade")
if args.grade and new: append(new); rows += new; say(f"  appended {len(new)} GRADE rows")

def power(n, p1, p0=0.683):
    """Chance an exact two-sided 5% binomial test at n rejects p0 when the true share is p1."""
    rej = [k for k in range(n + 1) if binomtest(k, n, p0).pvalue < 0.05]
    return float(sum(binom.pmf(k, n, p1) for k in rej))

SRC_WORDS = {"STRADDLE": "options market (at-the-money straddle)", "RV20": "KRE's last 20 days of moves", "RV252": "KRE's last year of moves"}
def iscore(g):
    bp = np.array([float(r["Band_pct"]) for r in g]); mp = np.array([float(r["Move_pct"]) for r in g])
    return float(np.mean(2 * bp + (2 / 0.317) * np.maximum(np.abs(mp) - bp, 0)))   # interval score, central 68.3% interval
def record(gr):
    """Per horizon and source: reading rule v2 figures. One function feeds the printout and SCORECARD.md."""
    res = []
    for h in ("DAY", "WEEK"):
        for s in ("STRADDLE", "RV20", "RV252"):
            g = [r for r in gr if r["Horizon"] == h and r["Source"] == s]
            if not g: continue
            k = sum(r["Outcome"] == "INSIDE" for r in g); need = 20 if h == "DAY" else 12; n = len(g)
            bt = binomtest(k, n, 0.683); ci = bt.proportion_ci(method="exact")
            ms = np.array([abs(float(r["Move_sd"])) for r in g])
            verdict = "TOO FEW TO SAY" if n < need else ("OUTSIDE the exact 95% region" if bt.pvalue < 0.05 else "NOT DISTINGUISHABLE from 68.3%")
            res.append(dict(h=h, s=s, k=k, n=n, need=need, p=bt.pvalue, lo=ci.low, hi=ci.high, d55=power(n, 0.55), d80=power(n, 0.80),
                            msd=ms.mean(), med=float(np.median(ms)), b2=np.mean(ms > 2) * 100, isc=iscore(g), verdict=verdict))
    return res
def day_scores(gr, h):
    """Interval score per source per target date, one horizon."""
    sc = {}
    for r in gr:
        if r["Horizon"] != h: continue
        bp, mp = float(r["Band_pct"]), abs(float(r["Move_pct"]))
        sc.setdefault(r["Source"], {})[r["Target_Date"]] = 2 * bp + (2 / 0.317) * max(mp - bp, 0)
    return sc
def head_to_head(gr):
    """Question (2), README § Comparing sources on the same days (v2, 2026-12-08 22:2x ET; QUBE's Score reading rule v1): gaps on common target dates."""
    res = []
    for h, floor in (("DAY", 40), ("WEEK", 20)):
        sc = day_scores(gr, h)
        srcs = [s for s in ("STRADDLE", "RV20", "RV252") if s in sc]
        rows_h = []
        for i, a in enumerate(srcs):
            for b in srcs[i + 1:]:
                days = sorted(set(sc[a]) & set(sc[b]))
                if not days: continue
                d = np.array([sc[a][x] - sc[b][x] for x in days])
                x = dict(h=h, a=a, b=b, n=len(d), floor=floor, mean=float(d.mean()), pt=None, pw=None, verdict=f"TOO FEW TO SAY ({len(d)} of {floor}); gap NOT READ")
                if len(d) >= floor:
                    x["pt"] = float(ttest_1samp(d, 0).pvalue) if d.std() > 0 else 1.0
                    x["pw"] = float(wilcoxon(d).pvalue) if np.any(d != 0) else 1.0
                rows_h.append(x)
        tested = sorted([x for x in rows_h if x["pt"] is not None], key=lambda x: x["pt"])
        m = len(tested); holm_ok = True
        for j, x in enumerate(tested):   # Holm step-down at 5%
            holm_ok = holm_ok and x["pt"] < 0.05 / (m - j)
            t_pass, w_pass = holm_ok, x["pw"] < 0.05
            better = x["a"] if x["mean"] < 0 else x["b"]
            x["verdict"] = (f"{better} SCORED BETTER over these {x['n']} dates" if t_pass and w_pass else
                            "NOT YET (the tests disagree)" if t_pass != w_pass else "NOT DISTINGUISHABLE")
        res += rows_h
    return res
def scaled_split(gr):
    """Question (3), README v2: straddle minus RV252 score on common dates, scaled dates against unscaled ones, per horizon."""
    res = []
    for h in ("DAY", "WEEK"):
        sc = day_scores(gr, h)
        if "STRADDLE" not in sc or "RV252" not in sc: continue
        nexp = {r["Target_Date"]: int(r["N_Expiry"] or 0) > int(r["Sessions"] or 0) for r in gr if r["Horizon"] == h and r["Source"] == "STRADDLE"}
        days = sorted(set(sc["STRADDLE"]) & set(sc["RV252"]))
        gs = [sc["STRADDLE"][d] - sc["RV252"][d] for d in days if nexp.get(d)]
        gu = [sc["STRADDLE"][d] - sc["RV252"][d] for d in days if not nexp.get(d)]
        verdict = "TOO FEW TO SAY (20 each)"
        if min(len(gs), len(gu)) >= 20:
            verdict = "DIFFERENT" if ttest_ind(gs, gu, equal_var=False).pvalue < 0.05 else "NOT DISTINGUISHABLE"
        res.append((h, len(gs), float(np.mean(gs)) if gs else None, len(gu), float(np.mean(gu)) if gu else None, verdict))
    return res

gr = [r for r in rows + ([] if args.grade else new) if r["Kind"] == "GRADE"]
if gr:
    say("\nRecord (reading rule v2: exact binomial vs 68.3%; DAY floor 20 grades, WEEK 12; continuous grades beside):")
    for x in record(gr):
        say(f"  {x['h']:4s} {x['s']:8s} {x['k']}/{x['n']} inside ({x['k']/x['n']*100:.0f}%), exact p {x['p']:.2f}, 95% CI {x['lo']*100:.0f}-{x['hi']*100:.0f}%, "
            f"detect 55%: {x['d55']:.0%}, 80%: {x['d80']:.0%} | mean |sd| {x['msd']:.2f} (0.80), median {x['med']:.2f} (0.67), "
            f"beyond 2 sd {x['b2']:.0f}% (4.6%), interval score {x['isc']:.2f} pts | {x['verdict']}" + ("" if x['n'] >= x['need'] else f" ({x['n']} of {x['need']})"))
    say("\nHead to head (README v2: interval-score gap A minus B on common dates; floor DAY 40, WEEK 20; paired t with Holm + Wilcoxon):")
    for x in head_to_head(gr):
        say(f"  {x['h']:4s} {x['a']} vs {x['b']}: {x['n']} common dates, mean gap {x['mean']:+.2f} pts" +
            (f", t p {x['pt']:.3f}, Wilcoxon p {x['pw']:.3f}" if x["pt"] is not None else "") + f" | {x['verdict']}")
    for h, ns, s1, nu, s2, v in scaled_split(gr):
        say(f"  {h} straddle minus RV252 on common dates: {ns} scaled (mean gap {s1 if s1 is None else round(s1,2)}), {nu} unscaled (mean gap {s2 if s2 is None else round(s2,2)}) | {v}")

def scorecard(rows):
    gr = [r for r in rows if r["Kind"] == "GRADE"]
    band = {r["ID"]: r for r in rows if r["Kind"] == "BAND"}
    L = ["# KRE expected moves: the scorecard", "",
         f"**Rebuilt {now:%Y-%m-%d %H:%M} ET from `workbook/EXPECTED_MOVES.tsv` by `expected_move.py`; never edited by hand. The ledger is the record; if the two differ, the ledger wins.** Rules: `collection/expected_move/README.md`.", "",
         "**How to read it.** Each evening, after the close, KREW writes a range for KRE's next close (and on the week's last session, for the next week's last close) from each source. Every range is one standard deviation wide, so an honest range holds the close about **2 times in 3 (68.3%)**. A source that holds far more often draws its ranges too wide; far less often, too narrow. **No source is judged before 20 graded days (12 weeks for weekly ranges)**, and even then only when its share is outside what chance allows. Under that it reads TOO FEW TO SAY. KRE lists options for Fridays only, so most daily options ranges are scaled down from the Friday straddle, which spreads an event day's risk over quiet days; those rows are scored apart. Descriptive only: a range is never a gate, a trigger or a trade instruction.", ""]
    L += ["## The record", ""]
    if gr:
        L += ["| Horizon | Source | Held / graded | Share | Typical move, in range widths (honest 0.80) | Score (lower is better) | Reading |", "|---|---|---|---|---|---|---|"]
        for x in record(gr):
            L.append(f"| {x['h']} | {SRC_WORDS[x['s']]} | {x['k']} of {x['n']} | {x['k']/x['n']*100:.0f}% | {x['msd']:.2f} | {x['isc']:.2f} | {x['verdict']}" + ("" if x['n'] >= x['need'] else f", {x['n']} of {x['need']}") + " |")
        L += ["", "Typical move: the average size of the actual move in the range's own half-widths (an honest range averages 0.80; well under means the range was wide, well over means narrow). Score: the range's width plus a penalty for each miss (interval score). **The Score column covers each source's own days, which differ (no options range on a day without a usable quote), so it ranks nothing; the ranking is the head-to-head below, on the same days.**", "",
              "### Head to head (same days only)", "", "Which source draws the better ranges, compared on the days both were graded. Gap = first source's score minus the second's: below zero, the first did better. **Not read before 40 common days (20 weeks)** (QUBE's floors, from QQQ's history: shorter stretches pointed the wrong way about a quarter of the time). Sources graded on the same day share one move.", "",
              "| Horizon | Pair | Common days | Mean gap (pts) | Reading |", "|---|---|---|---|---|"]
        for x in head_to_head(gr):
            L.append(f"| {x['h']} | {SRC_WORDS[x['a']]} vs {SRC_WORDS[x['b']]} | {x['n']} | {x['mean']:+.2f} | {x['verdict']} |")
        L.append("")
        for h, ns, s1, nu, s2, v in scaled_split(gr):
            L.append(f"Options range, {h}, against KRE's last year of moves on the same days: {ns} days scaled from a later expiry (mean gap {'none' if s1 is None else f'{s1:+.2f}'}), {nu} from an expiry on the target date (mean gap {'none' if s2 is None else f'{s2:+.2f}'}); {v}.")
    else:
        L.append("No range graded yet.")
    L += ["", "## Day by day", "", "| Target close | Base close → close | Move | Source | Range | Result |", "|---|---|---|---|---|---|"]
    for g in sorted(gr, key=lambda r: (r["Target_Date"], r["Horizon"], r["Source"]), reverse=True):
        b = band.get(g["Ref"], {})
        L.append(f"| {g['Target_Date']} {g['Horizon']} | {g['Base_Close']} → {g['Target_Close']} | {g['Move_pct']}% ({g['Move_sd']} sd) | {SRC_WORDS[g['Source']]} | {b.get('Band_Low','')}–{b.get('Band_High','')} (±{float(g['Band_pct']):.2f}%) | {g['Outcome']} |")
    op = [r for r in rows if r["Kind"] == "BAND" and r["ID"] not in {g["Ref"] for g in gr} and r["Basis"] != "UNAVAILABLE"]
    L += ["", "## Ranges waiting for their close", ""]
    if op:
        L += ["| Target close | Horizon | Source | Range | Written |", "|---|---|---|---|---|"]
        for b in op:
            L.append(f"| {b['Target_Date']} | {b['Horizon']} | {SRC_WORDS[b['Source']]} | {b['Band_Low']}–{b['Band_High']} (±{float(b['Band_pct']):.2f}%) from {b['Base_Close']} | {b['Written_ET']} ET |")
    else:
        L.append("None.")
    un = [r for r in rows if r["Kind"] == "BAND" and r["Basis"] == "UNAVAILABLE"]
    if un:
        L += ["", f"Options ranges not written because no quote met the rules ({len(un)}): " + "; ".join(f"{b['ID']} {b['Horizon']} base {b['Base_Date']}" for b in un) + "."]
    (HERE / "SCORECARD.md").write_text("\n".join(L) + "\n")
    say("  scorecard rebuilt: collection/expected_move/SCORECARD.md")

# ---------------- bands ----------------
base = q.index[-1]; bc = float(q.iloc[-1])
if not is_session(base): sys.exit(f"STOP: base {base.date()} is not an NYSE session by NYSE_HOLIDAYS")
nd = next_session(base)
targets = [("DAY", nd)]
if nd.isocalendar()[:2] != base.isocalendar()[:2]:   # base is its week's last session (ISO year and week differ)
    d = nd
    while next_session(d).isocalendar()[:2] == nd.isocalendar()[:2]: d = next_session(d)
    targets.append(("WEEK", d))
t = yf.Ticker("KRE"); exps = sorted(pd.Timestamp(e) for e in t.options)
say(f"\nBands from base {base.date()} close {bc:.2f}; targets: " + ", ".join(f"{h} {d.date()}" for h, d in targets) + f"; listed expiries {', '.join(str(e.date()) for e in exps[:5])} ...")
if base.date() != now.date() or now.time() < dt.time(16, 0):
    say("  ⚠️ PRINT-ONLY CHECK: option quotes are not those of the base close, so STRADDLE rows below are not a band for this base")

r_all = np.log(q[:base]).diff().dropna()
bands = []
for h, td in targets:
    n = sessions(base, td)
    def add(src, pct, raw, basis, note="", ex="", nx=""):
        if pct is None:
            bands.append(dict(Horizon=h, Source=src, Target_Date=td.date(), Sessions=n, Expiry=ex, N_Expiry=nx, Band_pct="", Band_Low="", Band_High="", Raw=raw, Basis="UNAVAILABLE", Outcome="UNAVAILABLE", Notes=note)); return
        bands.append(dict(Horizon=h, Source=src, Target_Date=td.date(), Sessions=n, Expiry=ex, N_Expiry=nx, Band_pct=f"{pct:.3f}", Band_Low=f"{bc*(1-pct/100):.2f}",
                          Band_High=f"{bc*(1+pct/100):.2f}", Raw=raw, Basis=basis, Outcome="OPEN", Notes=note))
    ex = [e for e in exps if e >= td]
    if not ex:
        add("STRADDLE", None, f"no listed expiry on or after {td.date()}", "", "no expiry")
    else:
        e = ex[0]; nx = sessions(base, e)
        ch = t.option_chain(e.strftime("%Y-%m-%d"))
        strikes = sorted(set(ch.calls.strike) & set(ch.puts.strike))
        k = min(strikes, key=lambda s: (abs(s - bc), s))
        c = ch.calls[ch.calls.strike == k].iloc[0]; p = ch.puts[ch.puts.strike == k].iloc[0]
        def mid(x):
            b, a = float(x.bid or 0), float(x.ask or 0)
            if b > 0 and a > 0 and (a - b) / ((a + b) / 2) <= 0.25: return (a + b) / 2
            return None
        cm, pm = mid(c), mid(p)
        if cm is not None and pm is not None:
            st, basis, legs = cm + pm, "MID", f"call {c.bid}/{c.ask} put {p.bid}/{p.ask}"
        else:
            lt = [pd.Timestamp(x.lastTradeDate).tz_convert(ET) for x in (c, p)]
            cut = pd.Timestamp(dt.datetime.combine(base.date(), dt.time(15, 45)), tz=ET)
            if all(x >= cut and x.date() == base.date() for x in lt):
                st, basis = float(c.lastPrice) + float(p.lastPrice), "LAST"
                legs = f"call last {c.lastPrice} at {lt[0]:%H:%M}, put last {p.lastPrice} at {lt[1]:%H:%M} (bid/ask call {c.bid}/{c.ask} put {p.bid}/{p.ask})"
            else:
                st = None; legs = f"call {c.bid}/{c.ask} last {lt[0]:%m-%d %H:%M}; put {p.bid}/{p.ask} last {lt[1]:%m-%d %H:%M}"
        if st is None:
            add("STRADDLE", None, f"strike {k:g} exp {e.date()}: {legs}", "", "no valid quote under the rules (a leg's spread over 25% of mid or a zero side; last trades not both on the base date at or after 15:45 ET)", e.date(), nx)
        else:
            raw_pct = st / bc * 100
            add("STRADDLE", raw_pct * K_STRADDLE * math.sqrt(n / nx), f"straddle ${st:.2f} (raw ±{raw_pct:.2f}% over {nx} sessions) strike {k:g} exp {e.date()}; {legs}", basis,
                "the market's price, read by KREW; cheap or rich is VIOLET's. Quotes read after the close; strike off the close by " + f"{abs(k-bc):.2f}"
                + (f"; scaled by sqrt({n}/{nx}) (equal variance per session assumed)" if nx != n else "; unscaled (expiry = target)"), e.date(), nx)
    for src, w in (("RV20", 20), ("RV252", 252)):
        sd = float(r_all[-w:].std()) * 100
        add(src, sd * math.sqrt(n), f"daily sd {sd:.3f}% over {w} log returns to {base.date()} x sqrt({n})", "REALIZED")

for b in bands:
    say(f"  {b['Horizon']:4s} {b['Source']:8s} -> {b['Target_Date']} (N={b['Sessions']}): " +
        (f"±{float(b['Band_pct']):.2f}%  {b['Band_Low']} .. {b['Band_High']}  [{b['Basis']}]" if b["Band_pct"] else "UNAVAILABLE") + f"  | {b['Raw']}")

if args.write:
    if base.date() != now.date(): sys.exit(f"STOP: base {base.date()} is not today ({now.date()}); run routine.py first or log a GAP")
    if not (dt.time(16, 0) <= now.time() < dt.time(20, 0)): sys.exit("STOP: bands are written 16:00-20:00 ET only")
    done = {(r["Horizon"], r["Source"], r["Base_Date"]) for r in rows if r["Kind"] == "BAND"}
    fresh = [b for b in bands if (b["Horizon"], b["Source"], str(base.date())) not in done]
    rws = [{**b, "ID": next_id(rows, i), "Kind": "BAND", "Ref": "", "Written_ET": now.strftime("%Y-%m-%d %H:%M"),
            "Base_Date": base.date(), "Base_Close": f"{bc:.2f}"} for i, b in enumerate(fresh)]
    append(rws); say(f"\nappended {len(rws)} BAND rows ({len(bands)-len(fresh)} already present)")

if args.write or args.grade or args.scorecard: scorecard(read_ledger())
RUNS.mkdir(parents=True, exist_ok=True)
tag = "".join(t for t, on in (("_grade", args.grade), ("_write", args.write), ("_scorecard", args.scorecard)) if on) or "_dry"
f = RUNS / f"{now:%Y-%m-%d_%H%M%S}{tag}.txt"
f.write_text("\n".join(out) + "\n"); print(f"saved {f.relative_to(ROOT)}")
