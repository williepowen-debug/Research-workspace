#!/usr/bin/env python3
"""12/21 rows for IMPLIED_CORR, OVX, JPY_VOL. Cboe History files in argv[1] (read 16:10 ET 12/22). OVX percentiles come from
ovx.py's own code fed Cboe closes instead of the vendor's. JPY_VOL is the vendor daily bar cut at 12/21 (known: about a day off)."""
import csv, sys, datetime as d
from pathlib import Path
import pandas as pd, yfinance as yf
V = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(V / "scripts"))
import ovx, jpy_vol
S = Path(sys.argv[1]); D = "2026-12-21"; now = d.datetime.now(d.timezone.utc).isoformat(timespec="seconds")
def ser(s):
    x = pd.read_csv(S / f"{s}.csv"); x.columns = [c.strip().upper() for c in x.columns]
    x.index = pd.to_datetime(x["DATE"], format="%m/%d/%Y"); c = "CLOSE" if "CLOSE" in x else s
    x = x[c].astype(float); assert str(x.index[-1].date()) == D, (s, x.index[-1]); return x
c1, c3, c30, vx = (float(ser(s).iloc[-1]) for s in ("COR1M", "COR3M", "COR30D", "VIX"))
p = V / "workbook/IMPLIED_CORR.tsv"; t = p.read_text(); assert "\n" + D not in t and t.endswith("\n")
with open(p, "a") as f:
    f.write("\t".join(map(str, [D, round(c1, 2), round(c3, 2), round(c30, 2), vx, round(vx / (c1 / 100) ** .5, 1), "", "SETTLE", now,
        "Cboe History files; constituent_vol_est is DERIVED VIX/sqrt(rho), first-order, DIRECTION-ONLY"])) + "\n")
orig = yf.Ticker.history
def hist(self, *a, **k):
    s = self.ticker.lstrip("^")
    if s in ("OVX", "VIX"): return ser(s).rename("Close").to_frame().tz_localize("America/New_York")
    h = orig(self, *a, **k); return h[[str(x.date()) <= D for x in h.index]]
yf.Ticker.history = hist
o = ovx.pull(); assert o["asof"] == D; st, _ = ovx.classify(o)
print(o["ovx"], o["vix"], o["ratio"], st, ovx.append_log(o, st, "Cboe History closes, written 2026-12-22"))
rv = jpy_vol.pull_realized(); assert rv["asof"] == D, rv["asof"]
iv = {"ok": False, "note": "as-of fill 2026-12-22, no historical chain; vendor daily yen bar runs about a day off"}
st, _ = jpy_vol.classify(rv, iv); print(rv["jpy_close"], rv["rv10"], st, jpy_vol.append_log(rv, iv, st))
