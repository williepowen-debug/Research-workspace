#!/usr/bin/env python3
"""A4 check: do the N-PORT monthly flows reconcile with the fund's own net-asset change and QQQ's price move?
implied net flow = NA_end - NA_start * (1 + QQQ price return over the quarter). Dividends ignored (small).
Rebuild (repo root): .venv/bin/python -I AGENTS/QUBE/collection/2026-12-02_A4-check_july-2026-flow/check.py
"""
import pathlib, re, pandas as pd
H = pathlib.Path(__file__).resolve().parent; C = H.parent; A4 = C / "2026-12-02_A4_flows"
q = pd.read_csv(C / "2026-12-02_A1_price-history/sources/yahoo_QQQ.csv", index_col=0, parse_dates=True)["Close"].dropna()
na = pd.read_csv(A4 / "net_assets_nport.csv"); na.columns = ["period", "filed", "na"]; na["period"] = pd.to_datetime(na.period)
f = pd.read_csv(A4 / "monthly_flows_nport.csv"); f["m"] = pd.to_datetime(f.iloc[:, 0] + "-01"); net = f.columns[4]
px = lambda d: q[:d].iloc[-1]; out = []
for i in range(1, len(na)):
    a, b = na.iloc[i - 1], na.iloc[i]; r = px(b.period) / px(a.period) - 1
    rep = f[(f.m > a.period) & (f.m <= b.period)][net].sum() / 1e9; imp = (b.na - a.na * (1 + r)) / 1e9
    out.append(f"{b.period.date()}  NA {a.na/1e9:6.1f} -> {b.na/1e9:6.1f}B  QQQ {r*100:+6.1f}%  implied {imp:+7.1f}B  reported {rep:+7.1f}B  gap {rep-imp:+7.1f}B")
x = (A4 / "sources/nport_0001067839-26-000035.xml").read_text()
out.append("\nRaw fields, accession 0001067839-26-000035 (period 2026-09-30, filed 2026-11-30; no amendment, no explanatory notes):")
out += re.findall(r"<mon[123]Flow[^>]*>", x)
(H / "result.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
