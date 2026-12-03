#!/usr/bin/env python3
"""KREW 2026-12-02 refresh: KRE share-count windows from the saved State Street workbook (offline).
Usage (repo root): .venv/bin/python -I AGENTS/KREW/collection/refresh_2026-12-02/flows.py"""
import sys, pathlib, pandas as pd
f = pathlib.Path(__file__).resolve().parent / "source" / "kre_navhist.xlsx"
df = pd.read_excel(f, header=3)
df["Date"] = pd.to_datetime(df["Date"], format="%d-%b-%Y", errors="coerce")
df = df.dropna(subset=["Date"]).sort_values("Date").set_index("Date")[["NAV", "Shares Outstanding", "Total Net Assets"]]
s, n, t = df["Shares Outstanding"], df["NAV"], df["Total Net Assets"]
print("rows", len(df), "first", df.index[0].date(), "last", df.index[-1].date())
for a, b in [("2026-10-30", "2026-12-01"), ("2026-11-02", "2026-12-01"), ("2026-11-13", "2026-11-20"),
             ("2026-11-20", "2026-11-24"), ("2025-12-31", "2026-12-01"), ("2024-12-31", "2026-12-01")]:
    print(f"{a} -> {b}: shares {s[b]-s[a]:+,.0f} ({(s[b]/s[a]-1)*100:+.2f}%), NAV {(n[b]/n[a]-1)*100:+.2f}%, TNA {(t[b]/t[a]-1)*100:+.2f}%")
r5 = s.pct_change(5) * 100
print("5-session share change to 2026-11-20: %.2f%%" % r5["2026-11-20"])
print("most negative 5-session changes since 2015:", {d.date().isoformat(): round(v, 2) for d, v in r5.loc["2015":].nsmallest(5).items()})
out = pd.DataFrame({"shares": s, "d_shares": s.diff(), "pct": (s.pct_change() * 100).round(2), "NAV": n, "TNA": t}).loc["2026-10-30":]
out.to_csv(pathlib.Path(__file__).resolve().parent / "kre_shares_2026-10-30_to_2026-12-01.csv")
print(out.to_string())
