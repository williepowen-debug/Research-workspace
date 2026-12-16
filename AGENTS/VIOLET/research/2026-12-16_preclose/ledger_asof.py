"""Fill OVX.tsv and JPY_VOL.tsv for missed sessions with the tools' own code, every vendor series cut at the as-of date.
The FXY option leg has no history and is left blank. Usage: ledger_asof.py 2026-12-14 2026-12-15"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import yfinance as yf, ovx, jpy_vol
orig = yf.Ticker.history
for day in sys.argv[1:]:
    def cut(self, *a, _d=day, **k):
        h = orig(self, *a, **k); return h[[str(x.date()) <= _d for x in h.index]]
    yf.Ticker.history = cut
    d = ovx.pull(); st, ln = ovx.classify(d)
    assert d["asof"] == day, d["asof"]
    print(d["ovx"], d["vix"], ovx.append_log(d, st, "as-of refill 2026-12-16"))
    rv = jpy_vol.pull_realized(); assert rv["asof"] == day, rv["asof"]
    iv = {"ok": False, "err": "no historical chain (as-of refill 2026-12-16)"}
    st, _ = jpy_vol.classify(rv, iv)
    print(rv["jpy_close"], rv["rv10"], st, jpy_vol.append_log(rv, iv, st))
