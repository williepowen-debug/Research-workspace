#!/usr/bin/env python3
"""QUBE expected moves: write DAY/WEEK 1-sd bands after a settled close, grade them at their target close.

Rules: AGENTS/QUBE/collection/expected_move/README.md (written 2026-12-07 10:37 ET, before any band).
Run from the repo root, AFTER routine.py has appended the day's settled bar:
  .venv/bin/python -I AGENTS/QUBE/collection/expected_move/expected_move.py            # print only, writes nothing
  .venv/bin/python -I AGENTS/QUBE/collection/expected_move/expected_move.py --grade    # append GRADE rows
  .venv/bin/python -I AGENTS/QUBE/collection/expected_move/expected_move.py --write    # append BAND rows (16:00-20:00 ET, base = today)
Every run's output is saved to collection/expected_move/runs/<date>_<HHMMSS>_<mode>.txt (seconds and mode since 2026-12-08).
  ... --scorecard   # rebuild collection/expected_move/SCORECARD.md from the ledger only (also rebuilt by every --grade/--write run)
Descriptive only: a band is never a gate, trigger or rule.
"""
import argparse, csv, datetime as dt, math, pathlib, sys
from zoneinfo import ZoneInfo
import numpy as np, pandas as pd, yfinance as yf
from scipy.stats import binom, binomtest, ttest_1samp, wilcoxon

ROOT = pathlib.Path(__file__).resolve().parents[4]
QUBE = ROOT / "AGENTS" / "QUBE"
PRICES = QUBE / "collection" / "prices"
LEDGER = QUBE / "workbook" / "EXPECTED_MOVES.tsv"
RUNS = QUBE / "collection" / "expected_move" / "runs"
ET = ZoneInfo("America/New_York")
K_STRADDLE = 1 / math.sqrt(2 / math.pi)   # 1.2533: a fair ATM straddle ~ 0.7979 sd
COLS = ["ID", "Kind", "Ref", "Written_ET", "Horizon", "Source", "Base_Date", "Base_Close", "Target_Date", "Sessions",
        "Band_pct", "Band_Low", "Band_High", "Raw", "Basis", "Outcome", "Target_Close", "Move_pct", "Move_sd", "Notes"]

ap = argparse.ArgumentParser()
ap.add_argument("--write", action="store_true"); ap.add_argument("--grade", action="store_true")
ap.add_argument("--scorecard", action="store_true", help="rebuild SCORECARD.md from the ledger; writes no row")
args = ap.parse_args()
now = dt.datetime.now(ET)
out = []
def say(s=""):
    print(s); out.append(str(s))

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
    return f"EM-QUB-{n:04d}"

def closes(name):
    d = pd.read_csv(PRICES / f"{name}.csv", index_col=0, parse_dates=True)
    return d["Close"].dropna()

q = closes("QQQ"); vxn = closes("VXN")
rows = read_ledger()
say(f"QUBE expected moves, run {now.isoformat(timespec='seconds')}; QQQ.csv last bar {q.index[-1].date()} close {q.iloc[-1]:.2f}; ledger {len(rows)} rows")

# ---------------- grade ----------------
graded = {r["Ref"] for r in rows if r["Kind"] == "GRADE"}
new = []
for r in rows:
    if r["Kind"] != "BAND" or r["ID"] in graded or r["Basis"] == "UNAVAILABLE": continue
    td = pd.Timestamp(r["Target_Date"])
    if td not in q.index: continue
    tc, bc, band = float(q[td]), float(r["Base_Close"]), float(r["Band_pct"])
    mv = (tc / bc - 1) * 100
    oc = "INSIDE" if abs(mv) <= band else ("OUTSIDE-UP" if mv > 0 else "OUTSIDE-DOWN")
    new.append({"ID": next_id(rows, len(new)), "Kind": "GRADE", "Ref": r["ID"], "Written_ET": now.strftime("%Y-%m-%d %H:%M"),
                "Horizon": r["Horizon"], "Source": r["Source"], "Base_Date": r["Base_Date"], "Base_Close": r["Base_Close"],
                "Target_Date": r["Target_Date"], "Band_pct": r["Band_pct"], "Outcome": oc, "Target_Close": f"{tc:.2f}",
                "Move_pct": f"{mv:+.2f}", "Move_sd": f"{mv/band:+.2f}", "Notes": "Yahoo daily bar Close, unadjusted (collection/prices/QQQ.csv)"})
for g in new: say(f"  GRADE {g['Ref']} {g['Horizon']} {g['Source']:7s} base {g['Base_Date']} -> {g['Target_Date']}: move {g['Move_pct']}% vs band ±{float(g['Band_pct']):.2f}% = {g['Outcome']} ({g['Move_sd']} sd)")
if not new: say("  nothing to grade")
if args.grade and new: append(new); rows += new; say(f"  appended {len(new)} GRADE rows")

def power(n, p1, p0=0.683):
    """Chance an exact two-sided 5% binomial test at n rejects p0 when the true share is p1."""
    rej = [k for k in range(n + 1) if binomtest(k, n, p0).pvalue < 0.05]
    return float(sum(binom.pmf(k, n, p1) for k in rej))

# running record (reading rule v2, README 2026-12-07)
SRC_WORDS = {"STRADDLE": "options market (at-the-money straddle)", "VXN": "Nasdaq-100 volatility index (^VXN)",
             "RV20": "QQQ's last 20 days of moves", "RV252": "QQQ's last year of moves"}
def record(gr):
    """Per horizon and source: the reading-rule v2 figures. One function feeds the printout and SCORECARD.md."""
    res = []
    for h in ("DAY", "WEEK"):
        for s in ("STRADDLE", "VXN", "RV20", "RV252"):
            g = [r for r in gr if r["Horizon"] == h and r["Source"] == s]
            if not g: continue
            k = sum(r["Outcome"] == "INSIDE" for r in g); need = 20 if h == "DAY" else 12; n = len(g)
            bt = binomtest(k, n, 0.683); ci = bt.proportion_ci(method="exact")
            ms = np.array([abs(float(r["Move_sd"])) for r in g]); bp = np.array([float(r["Band_pct"]) for r in g]); mp = np.array([float(r["Move_pct"]) for r in g])
            isc = np.mean(2 * bp + (2 / 0.317) * np.maximum(np.abs(mp) - bp, 0))   # interval score, central 68.3% interval
            verdict = "TOO FEW TO SAY" if n < need else ("OUTSIDE the exact 95% region" if bt.pvalue < 0.05 else "NOT DISTINGUISHABLE from 68.3%")
            res.append(dict(h=h, s=s, k=k, n=n, need=need, p=bt.pvalue, lo=ci.low, hi=ci.high, d55=power(n, 0.55), d80=power(n, 0.80),
                            msd=ms.mean(), med=float(np.median(ms)), b2=np.mean(ms > 2) * 100, isc=isc, verdict=verdict))
    return res

def head_to_head(gr):
    """Score reading rule v1 (README, 2026-12-08 20:0x ET): pairwise interval-score gaps on common target dates."""
    res = []
    for h, floor in (("DAY", 40), ("WEEK", 20)):
        sc = {}
        for r in gr:
            if r["Horizon"] != h: continue
            bp, mp = float(r["Band_pct"]), abs(float(r["Move_pct"]))
            sc.setdefault(r["Source"], {})[r["Target_Date"]] = 2 * bp + (2 / 0.317) * max(mp - bp, 0)
        srcs = [s for s in ("STRADDLE", "VXN", "RV20", "RV252") if s in sc]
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

gr = [r for r in rows + ([] if args.grade else new) if r["Kind"] == "GRADE"]
if gr:
    say("\nHead to head (Score reading rule v1: interval-score gap A minus B on common dates; floor DAY 40, WEEK 20; paired t with Holm + Wilcoxon):")
    for x in head_to_head(gr):
        say(f"  {x['h']:4s} {x['a']} vs {x['b']}: {x['n']} common dates, mean gap {x['mean']:+.2f} pts" +
            (f", t p {x['pt']:.3f}, Wilcoxon p {x['pw']:.3f}" if x["pt"] is not None else "") + f" | {x['verdict']}")
if gr:
    say("\nRecord (reading rule v2: exact binomial vs 68.3%; DAY floor 20 grades, WEEK 12; continuous grades beside):")
    for x in record(gr):
        say(f"  {x['h']:4s} {x['s']:8s} {x['k']}/{x['n']} inside ({x['k']/x['n']*100:.0f}%), exact p {x['p']:.2f}, 95% CI {x['lo']*100:.0f}-{x['hi']*100:.0f}%, "
            f"detect 55%: {x['d55']:.0%}, 80%: {x['d80']:.0%} | mean |sd| {x['msd']:.2f} (0.80), median {x['med']:.2f} (0.67), "
            f"beyond 2 sd {x['b2']:.0f}% (4.6%), interval score {x['isc']:.2f} pts | {x['verdict']}" + ("" if x['n'] >= x['need'] else f" ({x['n']} of {x['need']})"))

def scorecard(rows):
    """SCORECARD.md: a readable view rebuilt from the ledger after every writing run. The ledger is the record; this file is never edited by hand."""
    gr = [r for r in rows if r["Kind"] == "GRADE"]
    band = {r["ID"]: r for r in rows if r["Kind"] == "BAND"}
    L = ["# QQQ expected moves: the scorecard", "",
         f"**Rebuilt {now:%Y-%m-%d %H:%M} ET from `workbook/EXPECTED_MOVES.tsv` by `expected_move.py`; never edited by hand. The ledger is the record; if the two differ, the ledger wins.** Rules: `collection/expected_move/README.md`.", "",
         "**How to read it.** Each evening, after the close, QUBE writes a range for the next close from each source. Every range is one standard deviation wide, so an honest range holds the next close about **2 days in 3 (68.3%)**. A source that holds far more often is drawing its ranges too wide; far less often, too narrow. **No source is judged before 20 graded days (12 weeks for weekly ranges)**, and even then only when its share is outside what chance allows. Under that, it reads TOO FEW TO SAY. **Expect TOO FEW TO SAY, or NOT DISTINGUISHABLE, for a long time, and do not read it as the ranges being fine:** at 20 days the test catches a range that is really too narrow (holds 55%) about 1 time in 4, and one really too wide (holds 80%) about 1 time in 14; at 60 days, under half. **The Score column compares the sources against each other** (narrow ranges rewarded, misses penalised), **but it is slow too**: on QQQ's own history it needs about 40 days before a gap points reliably one way (Score reading rule v1, head to head below). **Sources graded on the same day share one move:** three sources holding on one day is one day of evidence, not three. Descriptive only: a range is never a gate, a trigger or a trade instruction.", ""]
    L += ["## The record", ""]
    if gr:
        L += ["| Horizon | Source | Held / graded | Share | Typical move, in range widths (honest 0.80) | Score (lower is better) | Reading |", "|---|---|---|---|---|---|---|"]
        for x in record(gr):
            L.append(f"| {x['h']} | {SRC_WORDS[x['s']]} | {x['k']} of {x['n']} | {x['k']/x['n']*100:.0f}% | {x['msd']:.2f} | {x['isc']:.2f} | {x['verdict']}" + ("" if x['n'] >= x['need'] else f", {x['n']} of {x['need']}") + " |")
        L += ["", "### Head to head (Score reading rule v1)", "", "Which source draws the better ranges, compared on the same days. Gap = first source's score minus the second's: below zero, the first did better. **Not read before 40 common days (20 weeks)**: on QQQ's own history, shorter stretches point the wrong way about a quarter of the time, and the better source changes with the market.", "",
              "| Horizon | Pair | Common days | Mean gap (pts) | Reading |", "|---|---|---|---|---|"]
        for x in head_to_head(gr):
            L.append(f"| {x['h']} | {SRC_WORDS[x['a']]} vs {SRC_WORDS[x['b']]} | {x['n']} | {x['mean']:+.2f} | {x['verdict']} |")
        L += ["", "Typical move: the average size of the actual move, measured in the range's own half-widths (an honest range averages 0.80; well under means the range was wide, well over means narrow). Score: the range's width plus a penalty for each miss (interval score; ranks sources, coverage alone cannot)."]
    else:
        L.append("No range graded yet.")
    L += ["", "## Day by day", "", "| Target close | Base close → close | Move | Source | Range | Result |", "|---|---|---|---|---|---|"]
    for g in sorted(gr, key=lambda r: (r["Target_Date"], r["Horizon"], r["Source"]), reverse=True):
        b = band.get(g["Ref"], {})
        rng = f"{b.get('Band_Low','')}–{b.get('Band_High','')} (±{float(g['Band_pct']):.2f}%)"
        L.append(f"| {g['Target_Date']} {g['Horizon']} | {g['Base_Close']} → {g['Target_Close']} | {g['Move_pct']}% ({g['Move_sd']} sd) | {SRC_WORDS[g['Source']]} | {rng} | {g['Outcome']} |")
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
        L += ["", "Ranges not written because an input had not posted: " + "; ".join(f"{b['ID']} {b['Horizon']} {b['Source']} base {b['Base_Date']}" for b in un) + "."]
    (QUBE / "collection" / "expected_move" / "SCORECARD.md").write_text("\n".join(L) + "\n")
    say("  scorecard rebuilt: collection/expected_move/SCORECARD.md")

# ---------------- bands ----------------
base = q.index[-1]; bc = float(q.iloc[-1])
t = yf.Ticker("QQQ"); exps = sorted(pd.Timestamp(e) for e in t.options)
after = [e for e in exps if e > base]
targets = [("DAY", after[0])] if after else []
wk_end = base + pd.Timedelta(days=4 - base.weekday())           # Friday of the base's week
if not [e for e in exps if base < e <= wk_end]:                 # base is the week's last session
    nxt_mon = wk_end + pd.Timedelta(days=3)
    wk = [e for e in exps if nxt_mon <= e <= nxt_mon + pd.Timedelta(days=4)]
    if wk: targets.append(("WEEK", wk[-1]))
say(f"\nBands from base {base.date()} close {bc:.2f}; targets: " + ", ".join(f"{h} {d.date()}" for h, d in targets))
if base.date() != now.date() or now.time() < dt.time(16, 0):
    say("  ⚠️ PRINT-ONLY CHECK: option quotes are LIVE now, not at the base close, so the STRADDLE rows below are not a band for this base")

r_all = np.log(q[:base]).diff().dropna()
vx_ok = base in vxn.index
bands = []
for h, td in targets:
    n = sum(1 for e in exps if base < e <= td)
    def add(src, pct, raw, basis, note=""):
        if pct is None:
            bands.append(dict(Horizon=h, Source=src, Target_Date=td.date(), Sessions=n, Band_pct="", Band_Low="", Band_High="", Raw=raw, Basis="UNAVAILABLE", Outcome="UNAVAILABLE", Notes=note)); return
        bands.append(dict(Horizon=h, Source=src, Target_Date=td.date(), Sessions=n, Band_pct=f"{pct:.3f}", Band_Low=f"{bc*(1-pct/100):.2f}",
                          Band_High=f"{bc*(1+pct/100):.2f}", Raw=raw, Basis=basis, Outcome="OPEN", Notes=note))
    # straddle
    ch = t.option_chain(td.strftime("%Y-%m-%d"))
    strikes = sorted(set(ch.calls.strike) & set(ch.puts.strike))
    k = min(strikes, key=lambda s: (abs(s - bc), s))
    c = ch.calls[ch.calls.strike == k].iloc[0]; p = ch.puts[ch.puts.strike == k].iloc[0]
    def mid(x):
        b, a = float(x.bid or 0), float(x.ask or 0)
        if b > 0 and a > 0 and (a - b) / ((a + b) / 2) <= 0.25: return (a + b) / 2
        return None
    cm, pm = mid(c), mid(p)
    if cm is not None and pm is not None:
        st, basis = cm + pm, "MID"
        legs = f"call {c.bid}/{c.ask} put {p.bid}/{p.ask}"
    else:
        lt = [pd.Timestamp(x.lastTradeDate).tz_convert(ET) for x in (c, p)]
        cut = pd.Timestamp(dt.datetime.combine(base.date(), dt.time(15, 45)), tz=ET)
        if all(x >= cut and x.date() == base.date() for x in lt):
            st, basis = float(c.lastPrice) + float(p.lastPrice), "LAST"
            legs = f"call last {c.lastPrice} at {lt[0]:%H:%M}, put last {p.lastPrice} at {lt[1]:%H:%M}"
        else:
            st = None; legs = f"call {c.bid}/{c.ask} last {lt[0]:%m-%d %H:%M}; put {p.bid}/{p.ask} last {lt[1]:%m-%d %H:%M}"
    if st is None: add("STRADDLE", None, f"strike {k:g} exp {td.date()}: {legs}", "", "no valid quote under the rules (mid spread over 25% or a zero side; last trades not both at or after 15:45 ET)")
    else: add("STRADDLE", st / bc * 100 * K_STRADDLE, f"straddle ${st:.2f} (raw ±{st/bc*100:.2f}%) strike {k:g} exp {td.date()}; {legs}", basis,
              "the market's price, read by QUBE; cheap or rich is VIOLET's. Quotes read after the close; strike off the close by " + f"{abs(k-bc):.2f}")
    # VXN
    if vx_ok: add("VXN", float(vxn[base]) * math.sqrt(n / 252), f"^VXN {float(vxn[base]):.2f} on {base.date()} x sqrt({n}/252)", "INDEX", "30-day NDX index applied to QQQ")
    else: add("VXN", None, f"no ^VXN bar for {base.date()} (last {vxn.index[-1].date()})", "", "VXN bar not posted")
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
    if now.time() < dt.time(19, 45):   # README v2 addendum: a source whose input has not posted yet is held, not written UNAVAILABLE, until 19:45
        held = [b for b in fresh if b["Basis"] == "UNAVAILABLE" and b["Source"] == "VXN"]
        for b in held: say(f"  HELD (not written): {b['Horizon']} VXN, its base bar has not posted; re-run --write before 20:00, or after 19:45 it is written UNAVAILABLE")
        fresh = [b for b in fresh if b not in held]
    rws = []
    for i, b in enumerate(fresh):
        rws.append({**b, "ID": next_id(rows, i), "Kind": "BAND", "Ref": "", "Written_ET": now.strftime("%Y-%m-%d %H:%M"),
                    "Base_Date": base.date(), "Base_Close": f"{bc:.2f}"})
    append(rws); say(f"\nappended {len(rws)} BAND rows ({len(bands)-len(fresh)} already present)")

if args.write or args.grade or args.scorecard: scorecard(read_ledger())
RUNS.mkdir(parents=True, exist_ok=True)
tag = "".join(t for t, on in (("_grade", args.grade), ("_write", args.write), ("_scorecard", args.scorecard)) if on) or "_dry"
f = RUNS / f"{now:%Y-%m-%d_%H%M%S}{tag}.txt"   # seconds + mode (12/08 16:31 overwrite)
i = 1
while True:   # never overwrite a saved run: exclusive create, numbered suffix if the name is taken
    try:
        with f.open("x") as fh: fh.write("\n".join(out) + "\n")
        break
    except FileExistsError:
        i += 1; f = RUNS / f"{now:%Y-%m-%d_%H%M%S}{tag}_{i}.txt"
print(f"saved {f.relative_to(ROOT)}")
