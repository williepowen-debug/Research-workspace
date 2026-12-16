"""Disney price tracker: Disney against the market, the travel group and old-media peers.

Usage (from anywhere):
  /home/willi/Research-workspace/.venv/bin/python price_tracker.py
Writes closes.csv and TRACKER.md beside this script.

Source: Yahoo Finance daily bars through the yfinance library, auto-adjusted
(splits and dividends included, so an ex-dividend day is not read as a loss).
Class: SECONDARY (one vendor). Only COMPLETED sessions are kept: a bar dated
today is dropped unless the run is after 16:15 New York time.

Baskets (equal weight, mean of members' daily simple returns):
  travel    = RCL CCL NCLH MAR HLT DAL UAL BKNG EXPE
              (CATO's nine, AGENTS/CATO/runs/2026-12-15_2140_disney-parks-review.md line 29)
  old media = CMCSA CHTR FOXA NWSA NXST SIRI AMCX TKO
              (basket B1, reports/2026-12-15_old-media-group-move/g_DEFINITIONS.md line 21)
A comparison is evidence, not a test: a day on which Disney moves with one
group does not establish why it moved.
"""
import os, datetime, zoneinfo
import pandas as pd, yfinance as yf

HERE = os.path.dirname(os.path.abspath(__file__))
TRAVEL = ["RCL", "CCL", "NCLH", "MAR", "HLT", "DAL", "UAL", "BKNG", "EXPE"]
MEDIA = ["CMCSA", "CHTR", "FOXA", "NWSA", "NXST", "SIRI", "AMCX", "TKO"]
OTHER = ["DIS", "SPY", "RSP", "XLK"]
START = "2026-09-25"
ANCHORS = [("2026-10-06", "since 10/06 (start of the rise)"), ("2026-12-14", "since 12/14 (the close before Disney first fell with the travel group)")]

ny = datetime.datetime.now(zoneinfo.ZoneInfo("America/New_York"))
closes, missing = {}, []
for t in OTHER + TRAVEL + MEDIA:
    try:
        h = yf.Ticker(t).history(start=START, auto_adjust=True)
        s = h["Close"]; s.index = s.index.tz_localize(None).normalize()
        if len(s): closes[t] = s
        else: missing.append(t)
    except Exception as e:
        missing.append(f"{t} ({type(e).__name__})")
df = pd.DataFrame(closes).sort_index(); df.index.name = "Date"
today = pd.Timestamp(ny.date())
dropped_today = False
if (ny.hour, ny.minute) < (16, 15) and len(df) and df.index[-1] >= today:
    df = df[df.index < today]; dropped_today = True
df.round(4).to_csv(os.path.join(HERE, "closes.csv"))

r = df.pct_change()
tm = [t for t in TRAVEL if t in r]; mm = [t for t in MEDIA if t in r]
out = pd.DataFrame({"DIS": r["DIS"], "SPY": r["SPY"], "travel": r[tm].mean(axis=1), "media": r[mm].mean(axis=1)}).dropna()
out["DIS-SPY"] = out["DIS"] - out["SPY"]
out["DIS-travel"] = out["DIS"] - out["travel"]
out["DIS-media"] = out["DIS"] - out["media"]

def pct(x): return f"{x*100:+.2f}%"
L = []
L.append("# Disney price tracker\n")
L.append(f"**Generated:** {ny.strftime('%Y-%m-%d %H:%M ET')} by `price_tracker.py` (do not edit by hand; re-run the script). "
         f"**Last completed session:** {df.index[-1].date()}." + (" Today's partial bar was dropped." if dropped_today else "") + "\n")
L.append("**Source and basis:** Yahoo Finance daily closes via yfinance, adjusted for dividends and splits; one vendor (SECONDARY). "
         "Travel = equal-weighted " + " ".join(tm) + ". Old media = equal-weighted " + " ".join(mm) + ". "
         "Raw closes: `closes.csv`. Not a live price: re-check before any fill. "
         "**Ex-dividend days:** the vendor can take a day or more to book a dividend; until it does, that day's move for the "
         "paying stock is the raw price move, dividend not added back. Disney's $1.00 (ex-date 2026-12-16 per press, SECONDARY) "
         "was not booked at the vendor on 2026-12-16 16:30 ET, so the 12/16 Disney row reads about 0.77 points too low until it is.\n")
if missing: L.append("**Vendor returned nothing for:** " + ", ".join(missing) + "\n")
L.append("## Cumulative return\n")
L.append("| From | Disney | S&P 500 fund (SPY) | Equal-weighted S&P (RSP) | Technology fund (XLK) | Travel group | Old media group | Disney minus SPY | Disney minus travel | Disney minus old media |")
L.append("|---|---|---|---|---|---|---|---|---|---|")
for a, label in ANCHORS:
    a = pd.Timestamp(a)
    if a not in df.index: continue
    sub = r[r.index > a]
    cum = lambda s: (1 + s).prod() - 1
    d, s_, rs, xk = (df[c].iloc[-1] / df[c].loc[a] - 1 for c in ["DIS", "SPY", "RSP", "XLK"])
    tv = cum(sub[tm].mean(axis=1)); md = cum(sub[mm].mean(axis=1))
    L.append(f"| {label}, close to close | {pct(d)} | {pct(s_)} | {pct(rs)} | {pct(xk)} | {pct(tv)} | {pct(md)} | {pct(d-s_)} | {pct(d-tv)} | {pct(d-md)} |")
L.append("\nGroup figures compound the daily equal-weighted mean (rebalanced daily).\n")
L.append("## Last 20 completed sessions, daily\n")
L.append("| Date | Disney close | Disney | SPY | Travel | Old media | Disney minus SPY | Disney minus travel | Disney minus old media |")
L.append("|---|---|---|---|---|---|---|---|---|")
for d, row in out.tail(20).iloc[::-1].iterrows():
    L.append(f"| {d.date()} | ${df['DIS'].loc[d]:.2f} | {pct(row['DIS'])} | {pct(row['SPY'])} | {pct(row['travel'])} | {pct(row['media'])} | {pct(row['DIS-SPY'])} | {pct(row['DIS-travel'])} | {pct(row['DIS-media'])} |")
L.append("\nDisney closes are dividend-adjusted, so they sit below the quoted close for dates before an ex-dividend day.\n")
w = out.tail(60)
L.append("## How Disney has moved with each group\n")
L.append("| Window | Correlation of Disney's daily return in excess of SPY with travel's | with old media's |")
L.append("|---|---|---|")
for n in (20, 40):
    x = out.tail(n); e = lambda c: x[c] - x["SPY"]
    L.append(f"| last {n} sessions | {e('DIS').corr(e('travel')):+.2f} | {e('DIS').corr(e('media')):+.2f} |")
L.append("\nA correlation over 20 or 40 sessions is noisy; read it as a description, not a cause.\n")
open(os.path.join(HERE, "TRACKER.md"), "w").write("\n".join(L) + "\n")
print("wrote", len(df), "sessions through", df.index[-1].date(), "| missing:", missing or "none", "| dropped today:", dropped_today)
