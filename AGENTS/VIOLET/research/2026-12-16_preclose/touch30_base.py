"""From a VIX close of 23-27: how often is there a VIX close >=30 within 21 sessions? Cboe VIX history in argv[1]."""
import sys, pandas as pd
v = pd.read_csv(sys.argv[1]); v.index = pd.to_datetime(v.DATE); v = v.CLOSE[:"2026-12-15"]
fm = pd.concat([v.shift(-k) for k in range(1, 22)], axis=1)
m = fm.max(axis=1)[fm.notna().all(axis=1)]; b = v.reindex(m.index).between(23, 27)
print("days", b.sum(), "P(close>=30 in 21s) %.1f%%" % ((m[b] >= 30).mean()*100))
idx = [i for i, x in enumerate(b) if x]; keep = []
for i in idx:
    if not keep or i - keep[-1] > 21: keep.append(i)
mm = m.iloc[keep]; print("non-overlapping starts", len(keep), "%.1f%%" % ((mm >= 30).mean()*100), "| min close <=20: %.1f%%" % ((fm.min(axis=1).iloc[keep] <= 20).mean()*100))
