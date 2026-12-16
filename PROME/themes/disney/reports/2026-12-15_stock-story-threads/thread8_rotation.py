#!/usr/bin/env python3
"""Thread 8: does Disney give back relative strength when technology rebounds?

Definitions are fixed in thread8_DEFINITIONS.md (written before the first run).
Run: /home/willi/Research-workspace/.venv/bin/python thread8_rotation.py <outdir>
Writes: thread8_prices.csv, thread8_events.csv, thread8_summary.txt, thread8_rolling.csv
"""
import sys
import os
import numpy as np
import pandas as pd
import yfinance as yf

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
TRAVEL = ["RCL", "CCL", "NCLH", "MAR", "HLT", "DAL", "UAL", "BKNG", "EXPE"]
MEDIA = ["CMCSA", "NFLX", "FOXA"]  # WBD, PSKY: one row only from vendor; PARA ticker reassigned
CORE = ["DIS", "SPY", "RSP", "XLK", "XLP"]
SYMS = CORE + MEDIA + TRAVEL
HORIZONS = [20, 60]


def load():
    d = yf.download(SYMS, start="2014-01-01", end="2026-12-16", auto_adjust=True,
                    progress=False)["Close"]
    d = d.dropna(subset=CORE, how="any")  # drops empty 2026-12-15 bar
    return d


def earnings_sessions(idx):
    e = yf.Ticker("DIS").get_earnings_dates(limit=60)
    out = set()
    for ts in e.index:
        ts = ts.tz_convert("America/New_York")
        day = pd.Timestamp(ts.date())
        if day < idx[0] or day > idx[-1]:
            continue
        before_open = (ts.hour, ts.minute) < (9, 30)
        pos = idx.searchsorted(day)
        if pos >= len(idx):
            continue
        if idx[pos] == day and before_open:
            out.add(idx[pos])
        else:
            nxt = pos + 1 if idx[pos] == day else pos
            if nxt < len(idx):
                out.add(idx[nxt])
    return sorted(out)


def find_events(x):
    """x: XLK close series. Returns list of dicts (peak, qual, trough, event) + current state."""
    events = []
    peak_i = 0
    qualified = False
    qual_i = trough_i = None
    vals = x.values
    for i in range(1, len(vals)):
        if not qualified:
            if vals[i] > vals[peak_i]:
                peak_i = i
            elif vals[i] <= 0.85 * vals[peak_i]:
                qualified = True
                qual_i = trough_i = i
        else:
            if vals[i] < vals[trough_i]:
                trough_i = i
            if vals[i] >= 1.10 * vals[trough_i]:
                events.append(dict(peak=peak_i, qual=qual_i, trough=trough_i, event=i))
                qualified = False
                peak_i = i
                qual_i = trough_i = None
    state = dict(peak=peak_i, qualified=qualified, qual=qual_i, trough=trough_i)
    return events, state


def ret(s, a, b):
    return s.iloc[b] / s.iloc[a] - 1


def main():
    px = load()
    px.to_csv(os.path.join(OUT, "thread8_prices.csv"), float_format="%.4f")
    idx = px.index
    r = px.pct_change()
    travel_r = r[TRAVEL].mean(axis=1, skipna=True)
    travel_idx = (1 + travel_r.fillna(0)).cumprod()
    media_r = r[MEDIA].mean(axis=1, skipna=True)
    media_idx = (1 + media_r.fillna(0)).cumprod()
    earn = earnings_sessions(idx)
    earn_pos = set(idx.get_indexer(earn))

    events, state = find_events(px["XLK"])
    ev_df = build_rows(events, px, idx, media_idx, travel_idx, earn_pos)
    ev_df.to_csv(os.path.join(OUT, "thread8_events.csv"), index=False)
    events_b = find_events_b(px["XLK"])
    ev_b = build_rows(events_b, px, idx, media_idx, travel_idx, earn_pos)
    ev_b.to_csv(os.path.join(OUT, "thread8_events_B.csv"), index=False)

    lines = []
    w = lines.append
    w(f"Data: {idx[0].date()} to {idx[-1].date()}, {len(idx)} sessions. Earnings reaction sessions found: {len(earn)}")
    w("=== Definition A (15% decline, 10% rebound) ===")
    summarize(ev_df, w)
    w("")
    w("=== Definition B (7% rebound within 10 sessions of a 20-session low; 60-session gap) ===")
    summarize(ev_b, w)
    tail_state(px, idx, state, travel_idx, media_idx, r, w)
    last = len(idx) - 1
    for name, evs in [("A", events), ("B", events_b)]:
        for ev in evs:
            e = ev["event"]
            if e + 20 > last:
                w(f"  Def {name} event {idx[e].date()}: {last - e} sessions so far; DIS {100*ret(px['DIS'],e,last):+.2f}%, "
                  f"DIS-SPY {100*(ret(px['DIS'],e,last)-ret(px['SPY'],e,last)):+.2f}, DIS-RSP {100*(ret(px['DIS'],e,last)-ret(px['RSP'],e,last)):+.2f}, "
                  f"XLK {100*ret(px['XLK'],e,last):+.2f}%")
    txt = "\n".join(lines)
    with open(os.path.join(OUT, "thread8_summary.txt"), "w") as f:
        f.write(txt + "\n")
    print(txt)


def find_events_b(x):
    """Definition B. Returns list of dicts (peak, trough, event)."""
    vals = x.values
    n = len(vals)
    is_low = np.zeros(n, dtype=bool)
    for s in range(19, n):
        is_low[s] = vals[s] <= vals[s - 19:s + 1].min()
    events = []
    blocked_until = -1
    for t in range(20, n):
        if t <= blocked_until:
            continue
        cands = [s for s in range(max(0, t - 10), t) if is_low[s] and vals[t] >= 1.07 * vals[s]]
        if not cands:
            continue
        s = min(cands, key=lambda j: vals[j])
        p0 = max(0, s - 60)
        p = p0 + int(np.argmax(vals[p0:s]))
        events.append(dict(peak=p, trough=s, event=t))
        blocked_until = t + 60
    return events


def build_rows(events, px, idx, media_idx, travel_idx, earn_pos):
    rows = []
    for k, ev in enumerate(events, 1):
        p, t, e = ev["peak"], ev["trough"], ev["event"]
        row = dict(
            n=k,
            xlk_peak_date=idx[p].date(), xlk_trough_date=idx[t].date(), event_date=idx[e].date(),
            xlk_decline_pct=round(100 * ret(px["XLK"], p, t), 2),
            dis_in_decline_pct=round(100 * ret(px["DIS"], p, t), 2),
            spy_in_decline_pct=round(100 * ret(px["SPY"], p, t), 2),
            dis_minus_spy_in_decline=round(100 * (ret(px["DIS"], p, t) - ret(px["SPY"], p, t)), 2),
        )
        row["dis_led_in_decline"] = row["dis_minus_spy_in_decline"] > 0
        for h in HORIZONS:
            end = e + h
            if end >= len(idx):
                row[f"complete_{h}"] = False
                continue
            row[f"complete_{h}"] = True
            row[f"end_{h}"] = idx[end].date()
            dis = ret(px["DIS"], e, end)
            row[f"dis_{h}"] = round(100 * dis, 2)
            row[f"dis_minus_spy_{h}"] = round(100 * (dis - ret(px["SPY"], e, end)), 2)
            row[f"dis_minus_rsp_{h}"] = round(100 * (dis - ret(px["RSP"], e, end)), 2)
            row[f"dis_minus_media_{h}"] = round(100 * (dis - ret(media_idx, e, end)), 2)
            row[f"dis_minus_travel_{h}"] = round(100 * (dis - ret(travel_idx, e, end)), 2)
            row[f"xlk_{h}"] = round(100 * ret(px["XLK"], e, end), 2)
            row[f"xlp_minus_spy_{h}"] = round(100 * (ret(px["XLP"], e, end) - ret(px["SPY"], e, end)), 2)
            row[f"earnings_in_{h}"] = any(e < j <= end for j in earn_pos)
        rows.append(row)
    return pd.DataFrame(rows)


def summarize(ev_df, w):
    w(f"Events found: {len(ev_df)}")
    for h in HORIZONS:
        c = ev_df[ev_df[f"complete_{h}"]]
        for label, sub in [("all", c), ("no earnings in window", c[~c[f"earnings_in_{h}"].astype(bool)]),
                           ("DIS led in decline", c[c.dis_led_in_decline]),
                           ("DIS lagged in decline", c[~c.dis_led_in_decline]),
                           ("DIS led, no earnings", c[c.dis_led_in_decline & ~c[f"earnings_in_{h}"].astype(bool)])]:
            if len(sub) == 0:
                w(f"h={h} {label}: 0 cases")
                continue
            parts = []
            for m in ["dis_minus_spy", "dis_minus_rsp", "dis_minus_media", "dis_minus_travel", "dis"]:
                col = f"{m}_{h}"
                parts.append(f"{m}: neg {int((sub[col] < 0).sum())}/{len(sub)} median {sub[col].median():+.2f}")
            w(f"h={h} {label} (n={len(sub)}): " + "; ".join(parts))


def tail_state(px, idx, state, travel_idx, media_idx, r, w):
    x = px["XLK"]
    p = state["peak"]
    w("")
    w(f"Current state (Definition A): running XLK peak {idx[p].date()} close {x.iloc[p]:.2f}; qualified={state['qualified']}")
    last = len(idx) - 1
    w(f"  XLK peak to last: {100*ret(x,p,last):+.2f}%; DIS {100*ret(px['DIS'],p,last):+.2f}%; SPY {100*ret(px['SPY'],p,last):+.2f}%; RSP {100*ret(px['RSP'],p,last):+.2f}%; travel {100*ret(travel_idx,p,last):+.2f}%; media {100*ret(media_idx,p,last):+.2f}%")
    if state["qualified"]:
        t = state["trough"]
        w(f"  qualified at {idx[state['qual']].date()}; trough {idx[t].date()} close {x.iloc[t]:.2f}; event fires at close >= {1.10*x.iloc[t]:.2f}")
    a = idx.searchsorted(pd.Timestamp("2026-10-06"))
    w(f"  From 2026-10-06 close ({idx[a].date()}): XLK {100*ret(x,a,last):+.2f}%, DIS {100*ret(px['DIS'],a,last):+.2f}%, SPY {100*ret(px['SPY'],a,last):+.2f}%, RSP {100*ret(px['RSP'],a,last):+.2f}%, XLP {100*ret(px['XLP'],a,last):+.2f}%, travel {100*ret(travel_idx,a,last):+.2f}%, media {100*ret(media_idx,a,last):+.2f}%")
    xmax = x.iloc[a - 30:].idxmax()
    w(f"  XLK highest close since late Aug 2026: {xmax.date()} {x.loc[xmax]:.2f}; min since then: {x.loc[xmax:].idxmin().date()} {x.loc[xmax:].min():.2f} ({100*(x.loc[xmax:].min()/x.loc[xmax]-1):+.2f}%)")
    ex_dis = r["DIS"] - r["SPY"]
    ex_xlk = r["XLK"] - r["SPY"]
    corr = ex_dis.rolling(60).corr(ex_xlk)
    beta = ex_dis.rolling(60).cov(ex_xlk) / ex_xlk.rolling(60).var()
    roll = pd.DataFrame({"corr60": corr, "beta60": beta,
                         "dis_ex_60d_cum": (1 + ex_dis).rolling(60).apply(np.prod, raw=True) - 1,
                         "xlk_ex_60d_cum": (1 + ex_xlk).rolling(60).apply(np.prod, raw=True) - 1})
    roll.loc["2025-01-01":].to_csv(os.path.join(OUT, "thread8_rolling.csv"), float_format="%.4f")
    full = corr.dropna()
    w("")
    w(f"Rolling 60d corr(DIS-SPY, XLK-SPY): full history 2014+: median {full.median():+.3f}, 10th pct {full.quantile(.1):+.3f}, 90th pct {full.quantile(.9):+.3f}, min {full.min():+.3f} on {full.idxmin().date()}")
    since = corr.loc["2025-01-01":].dropna()
    w(f"  Since 2025: median {since.median():+.3f}, min {since.min():+.3f} on {since.idxmin().date()}, max {since.max():+.3f} on {since.idxmax().date()}, latest {since.iloc[-1]:+.3f} on {since.index[-1].date()}")
    w(f"  Latest beta60 {beta.iloc[-1]:+.3f}; share of full-history days with corr below latest: {(full < since.iloc[-1]).mean():.1%}")
    for d in ["2025-03-31", "2025-06-30", "2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30", "2026-10-30", "2026-11-30"]:
        j = min(corr.index.searchsorted(pd.Timestamp(d)), len(corr) - 1)
        w(f"  {corr.index[j].date()}: corr {corr.iloc[j]:+.3f} beta {beta.iloc[j]:+.3f}")
    w(f"  Full-period daily corr 2014+: {ex_dis.corr(ex_xlk):+.3f}; 2025+: {ex_dis.loc['2025-01-01':].corr(ex_xlk.loc['2025-01-01':]):+.3f}; since 2026-10-06: {ex_dis.loc['2026-10-07':].corr(ex_xlk.loc['2026-10-07':]):+.3f}")
    # current-episode partial window from the latest Definition A event, if incomplete
    w("")
    w("Partial windows still open at the last close (not counted in any statistic):")


if __name__ == "__main__":
    main()
