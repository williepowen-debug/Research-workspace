#!/usr/bin/env python3
"""A3 — Nasdaq-100 index mechanics: the December 2026 calendar DERIVED from the methodology's own rules, and today's
distance to the special-rebalance triggers using A2's drift-estimated weights.
Rebuild (repo root): .venv/bin/python -I AGENTS/QUBE/collection/<folder>/scripts/build.py
Sources: sources/methodology_NDX.pdf (indexes.nasdaqomx.com/docs/methodology_NDX.pdf, PDF CreationDate 2026-04-30),
text in sources/methodology_NDX.txt. The dates below are COMPUTED from the calendar rules (methodology § Index Calendar);
Nasdaq's own 2026 announcement is the reconstitution announcement itself and was not yet published on 2026-12-02.
"""
import pathlib, datetime as dt, pandas as pd
HERE = pathlib.Path(__file__).resolve().parents[1]
A2 = HERE.parent / "2026-12-02_A2_holdings" / "holdings_nport.csv"
HOL = {dt.date(2026, 11, 26), dt.date(2026, 12, 25), dt.date(2027, 1, 1)}  # NYSE/Nasdaq full closures near the window (Thanksgiving, Christmas, New Year)
def tdays(a, b): return [a + dt.timedelta(d) for d in range((b - a).days + 1) if (a + dt.timedelta(d)).weekday() < 5 and a + dt.timedelta(d) not in HOL]
out = []
def say(s): print(s); out.append(s)
nov = tdays(dt.date(2026, 11, 1), dt.date(2026, 11, 30)); ref = nov[-1]
fridays = [d for d in tdays(dt.date(2026, 12, 1), dt.date(2026, 12, 31)) if d.weekday() == 4]; third_fri = fridays[2]
eff = [d for d in tdays(third_fri + dt.timedelta(1), dt.date(2026, 12, 31))][0]
before = [d for d in tdays(dt.date(2026, 12, 1), eff - dt.timedelta(1))]; ann = before[-6]
say("December 2026 annual reconstitution, DERIVED from methodology § Index Calendar:")
say(f"  reference date (last trading day of November): {ref} ({ref:%a})")
say(f"  announcement (after the close, 6th trading day before effective): {ann} ({ann:%a})")
say(f"  effective (market open, first trading day after the third Friday {third_fri}): {eff} ({eff:%a})")
say("  the December quarterly rebalance shares these dates (reference: last trading day of November).")
h = pd.read_csv(A2); eq = h[h.w_est_now_pct.notna()].copy()
eq["company"] = eq.symbol.replace({"GOOG": "Alphabet", "GOOGL": "Alphabet"})
co = eq.groupby("company").w_est_now_pct.sum().sort_values(ascending=False)
big = co[co > 4.5]
say("\nSpecial-rebalance triggers (methodology § Special Rebalance Schedule; EOD weights), vs A2 drift-estimated weights:")
say(f"  largest company {co.index[0]} {co.iloc[0]:.2f}% vs 24% cap: {24 - co.iloc[0]:.2f}pp of room")
say(f"  companies over 4.5%: {', '.join(f'{k} {v:.2f}%' for k, v in big.items())}; sum {big.sum():.2f}% vs 48%: {48 - big.sum():.2f}pp of room")
nq = h.drop_duplicates("symbol").dropna(subset=["cap_share_pct"]).copy()
nq["company"] = nq.symbol.replace({"GOOG": "Alphabet", "GOOGL": "Alphabet"})
# GOOG/GOOGL each carry Alphabet's whole cap: take one (max)
cs = nq.groupby("company").cap_share_pct.max().sort_values(ascending=False); cb = cs[cs > 4.5]
say(f"\nUncapped arithmetic (INTERPRETIVE): Nasdaq full-market-cap shares of the 100 members, companies over 4.5%: "
    f"{', '.join(f'{k} {v:.2f}%' for k, v in cb.items())}; sum {cb.sum():.2f}% (48% is the Stage 2 line; the index uses MODIFIED market cap, so this is an indication, not the index's input)")
(HERE / "summary.txt").write_text("\n".join(out) + "\n")
