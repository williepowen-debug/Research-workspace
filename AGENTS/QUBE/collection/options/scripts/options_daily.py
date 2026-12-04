#!/usr/bin/env python3
"""QUBE SET 2B: QQQ listed options, VOLUME beside OPEN INTEREST, one dated snapshot per run.

Run (repo root):  .venv/bin/python -I AGENTS/QUBE/collection/options/scripts/options_daily.py [--prior <snapshot dir or A6 dir>]
Writes a NEW folder AGENTS/QUBE/collection/options/<run date>_<HHMM>/ ; never overwrites an earlier one.

What it is (definitions written 2026-12-02 22:42 ET, BEFORE the first run read any output):
  * Source: the Yahoo option chain (yfinance), every listed expiry. One vendor. Cboe is not tried: it has blocked
    this machine since 2026-11-20 (AGENTS/HENRY/STATUS.md; root Data Hygiene, Blocked sites).
  * VOLUME = contracts traded in the session the vendor's chain carries (read after the close = that day's session).
    OPEN INTEREST = OCC's end-of-day figure for the PRIOR session (OCC posts before the open). The two are dated
    separately in every output and never combined into one ratio.
  * Put/call VOLUME ratio and put/call OPEN-INTEREST ratio are reported separately.
  * OI change: against the prior snapshot, matched by contractSymbol; the ten lines that grew most and the ten that
    shrank most. If the prior snapshot carries the SAME OI vintage, the change is zero by construction and the
    script says so instead of ranking noise.
  * "Large line" (for the chart-marking check): a strike whose open interest, summed over the first 21 expiries,
    ranks in the top 10 of its side (calls or puts) in this snapshot. A marking "has a large line within 1%" when
    such a strike lies within 1.0% of the marking's level (a zone or gap: within 1.0% of either edge or inside it).
    Marking levels come from workbook/CHART_MARKS.tsv as drawn (averages at their drawn value). Descriptive only.
  * NOT computed, by rule: who initiated a trade, opening vs closing, sweeps or blocks (sold data, not in free
    feeds); buyer or seller inferred from volume (never); dealer positioning/gamma (QUBE's separate positioning read,
    charter § Options positioning); implied volatility (VIOLET's; no IV column is saved).
"""
import argparse, datetime as dt, pathlib, re, time, sys
import pandas as pd, yfinance as yf

ROOT = pathlib.Path(__file__).resolve().parents[5]
QUBE = ROOT / "AGENTS" / "QUBE"
BASE = QUBE / "collection" / "options"
A6 = QUBE / "collection" / "2026-12-02_A6_options-oi" / "sources" / "qqq_chain_oi_vendor.csv"

ap = argparse.ArgumentParser()
ap.add_argument("--prior", help="prior snapshot dir (default: latest under options/, else tranche A6)")
args = ap.parse_args()

now = dt.datetime.now()
OUT = BASE / now.strftime("%Y-%m-%d_%H%M")
if OUT.exists():
    sys.exit(f"STOP: {OUT} exists; a snapshot is never overwritten")
OUT.mkdir(parents=True)
lines = []
def say(s=""):
    print(s); lines.append(str(s))

t = yf.Ticker("QQQ"); exps = list(t.options)
say(f"QUBE options snapshot, run {now.isoformat(timespec='seconds')} local (ET box); {len(exps)} expiries {exps[0]} .. {exps[-1]}")
rows = []
for e in exps:
    ch = t.option_chain(e)
    for side, df in (("call", ch.calls), ("put", ch.puts)):
        d = df[["contractSymbol", "strike", "openInterest", "volume", "lastTradeDate"]].copy()
        d["expiry"] = e; d["side"] = side; rows.append(d)
    time.sleep(0.15)
c = pd.concat(rows)
c["openInterest"] = c.openInterest.fillna(0).astype(int)
c["volume"] = c.volume.fillna(0).astype(int)
(OUT / "sources").mkdir()
c.to_csv(OUT / "sources" / "qqq_chain_vendor.csv", index=False)
ltd = pd.to_datetime(c.lastTradeDate, utc=True)
sess = ltd.max().tz_convert("America/New_York").date()
say(f"Latest trade in chain: {ltd.max()} -> VOLUME session {sess}; OPEN INTEREST = OCC end-of-day of the session before the vendor's last OCC post (most likely the prior session)")

# 1. totals, separately
v = c.groupby("side").volume.sum(); o = c.groupby("side").openInterest.sum()
say(f"\nVOLUME   [{sess} session]: calls {v['call']:,}  puts {v['put']:,}  total {v.sum():,}  put/call {v['put']/v['call']:.2f}")
say(f"OPEN INT [prior-session OCC]: calls {o['call']:,}  puts {o['put']:,}  total {o.sum():,}  put/call {o['put']/o['call']:.2f}")
say(f"Volume / open interest (turnover), total: {v.sum()/o.sum():.3f}")

by = c.pivot_table(index="expiry", columns="side", values=["volume", "openInterest"], aggfunc="sum").fillna(0).astype(int)
by.columns = [f"{a}_{b}" for a, b in by.columns]
by.to_csv(OUT / "by_expiry.csv")
say("\nBy expiry, largest 10 by volume:")
by["volume_total"] = by.volume_call + by.volume_put
say(by.sort_values("volume_total", ascending=False).head(10).to_string())

last21 = sorted(exps)[min(len(exps) - 1, 20)]
near = c[c.expiry <= last21]
k = near.pivot_table(index="strike", columns="side", values=["volume", "openInterest"], aggfunc="sum").fillna(0).astype(int)
k.columns = [f"{a}_{b}" for a, b in k.columns]
k.to_csv(OUT / "by_strike_first21expiries.csv")
for side in ("put", "call"):
    say(f"\nTop {side} strikes, first 21 expiries (to {last21}):")
    say("  by VOLUME:   " + ", ".join(f"{s:g} {x:,}" for s, x in k[f'volume_{side}'].sort_values(ascending=False).head(8).items()))
    say("  by OPEN INT: " + ", ".join(f"{s:g} {x:,}" for s, x in k[f'openInterest_{side}'].sort_values(ascending=False).head(8).items()))

# 2. OI change vs prior snapshot
if args.prior:
    pp = pathlib.Path(args.prior).resolve()   # fix 2026-12-04: a relative --prior broke relative_to(ROOT)
    pf = pp / "sources" / ("qqq_chain_vendor.csv" if (pp / "sources" / "qqq_chain_vendor.csv").exists() else "qqq_chain_oi_vendor.csv")
else:
    snaps = sorted(p for p in BASE.glob("20*_*") if p != OUT and (p / "sources" / "qqq_chain_vendor.csv").exists())
    pf = snaps[-1] / "sources" / "qqq_chain_vendor.csv" if snaps else A6
say(f"\nOI change against prior snapshot: {pf.relative_to(ROOT)}")
p = pd.read_csv(pf)[["contractSymbol", "openInterest"]].rename(columns={"openInterest": "oi_prior"})
m = c.merge(p, on="contractSymbol", how="outer")
m["oi_prior"] = m.oi_prior.fillna(0).astype(int); m["openInterest"] = m.openInterest.fillna(0).astype(int)
m["d_oi"] = m.openInterest - m.oi_prior
changed = int((m.d_oi != 0).sum())
say(f"  contracts matched {len(m):,}; lines with any OI change: {changed:,}; net change {int(m.d_oi.sum()):+,}")
if changed == 0:
    say("  SAME OI VINTAGE as the prior snapshot: no change to rank (OCC has not posted a newer day between the two reads).")
else:
    m.sort_values("d_oi").to_csv(OUT / "oi_change.csv", index=False)
    cols = ["contractSymbol", "oi_prior", "openInterest", "d_oi"]
    say("  Ten that GREW most:"); say(m.sort_values("d_oi", ascending=False).head(10)[cols].to_string(index=False))
    say("  Ten that SHRANK most:"); say(m.sort_values("d_oi").head(10)[cols].to_string(index=False))

# 4. large lines vs chart markings
large = {s: set(k[f"openInterest_{s}"].sort_values(ascending=False).head(10).index) for s in ("call", "put")}
say("\nChart markings with a LARGE open-interest line (top-10 strike by side, first 21 expiries) within 1.0% (descriptive only):")
cm = pd.read_csv(QUBE / "workbook" / "CHART_MARKS.tsv", sep="\t", comment="#", dtype=str)
cm = cm[cm.ID.str.startswith("CM-QUB-") & cm.Status.fillna("").str.startswith("OPEN")].drop_duplicates("ID")
for _, r in cm.iterrows():
    if r.Kind == "average":
        lv = [float(re.search(r";\s*([\d.]+) on", r.Anchors).group(1))]
    else:
        lv = [float(x) for x in re.findall(r"@([\d.]+)", r.Anchors)]
    lo, hi = min(lv) * 0.99, max(lv) * 1.01
    hits = [f"{s} {x:g}" for s in ("put", "call") for x in sorted(large[s]) if lo <= x <= hi]
    say(f"  {r.ID} {r.Kind} {min(lv):g}-{max(lv):g}: " + (", ".join(hits) if hits else "none"))

say("\n⛔ Volume and open interest only. Not flow: no initiator, no opening/closing, no sweeps or blocks; no buyer or seller inferred.")
(OUT / "summary.txt").write_text("\n".join(lines) + "\n")
print(f"\nwrote {OUT.relative_to(ROOT)}")
