#!/usr/bin/env python3
"""Q-streak history (frame OBS-KRW-151, commit 0a597fe6ca, written before this). Source: AGENTS/KREW/collection/prices/KRE.csv
(Yahoo unadjusted Close + Dividends by ex-date). Primary basis: down if Close_t + Div_t < Close_{t-1}."""
import pathlib, pandas as pd, numpy as np
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists())
k = pd.read_csv(ROOT / "AGENTS/KREW/collection/prices/KRE.csv", index_col=0)
k = k[~k.index.duplicated(keep="last")].sort_index()
c = k.Close.values; dv = k.Dividends.fillna(0).values; dates = list(k.index); N = len(c)
tr = np.r_[np.nan, (c[1:] + dv[1:]) / c[:-1] - 1]          # daily total-return change
raw = np.r_[np.nan, c[1:] / c[:-1] - 1]
idx = np.r_[1.0, np.cumprod(1 + tr[1:])]                     # total-return index
def runs(chg, minlen=8):
    out = []; i = 1
    while i < N:
        if chg[i] < 0:
            j = i
            while j + 1 < N and chg[j + 1] < 0: j += 1
            if j - i + 1 >= minlen: out.append((i, j))
            i = j + 1
        else: i += 1
    return out
def fwd(j, h): return idx[j + h] / idx[j] - 1 if j + h < N else np.nan
rows = []
for basis, chg in (("TR", tr), ("RAW", raw)):
    for i, j in runs(chg):
        s = i - 1; start_lvl = idx[s]; L = j - i + 1
        exin = [dates[t] for t in range(i, j + 2) if t < N and dv[t] > 0]   # inside or on next-day edge
        exedge = [dates[s]] if dv[s] > 0 else []
        # further fall before recovery on TR index
        rec = None
        for t in range(j + 1, N):
            if idx[t] >= start_lvl: rec = t; break
        end = rec if rec is not None else N
        seg = idx[j + 1:end] if end > j + 1 else np.array([idx[j]])
        ff = min(seg.min() / idx[j] - 1, 0.0) if len(seg) else 0.0
        rows.append(dict(basis=basis, start_close_date=dates[s], first_down=dates[i], last_down=dates[j], length=L,
            depth=idx[j] / start_lvl - 1, next_up=(None if j + 1 >= N else bool(tr[j + 1] > 0)),
            r1=fwd(j, 1), r5=fwd(j, 5), r10=fwd(j, 10), r20=fwd(j, 20), further_fall=ff,
            sessions_to_recover=(rec - j if rec is not None else None), recovered_by=(dates[rec] if rec is not None else "not by 2026-12-14"),
            exdates_in_or_edge=";".join(exedge + exin)))
R = pd.DataFrame(rows); R.to_csv(D / "streak_runs.csv", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
fmt = R.copy()
for col in ("depth", "r1", "r5", "r10", "r20", "further_fall"): fmt[col] = (fmt[col] * 100).round(2)
out = [f"KRE {dates[0]} .. {dates[-1]}, {N} sessions; runs of 8+ down closes", fmt.to_string(index=False)]
for basis, chg in (("TR", tr), ("RAW", raw)):
    # longest runs overall
    ls = []; i = 1
    while i < N:
        if chg[i] < 0:
            j = i
            while j + 1 < N and chg[j + 1] < 0: j += 1
            ls.append((j - i + 1, dates[i], dates[j])); i = j + 1
        else: i += 1
    ls.sort(reverse=True); out.append(f"{basis} longest runs: {ls[:6]}")
    from collections import Counter; cnt = Counter(l for l, _, _ in ls); out.append(f"{basis} run-length counts >=7: { {l: cnt[l] for l in sorted(cnt) if l >= 7} }")
# drift: all sessions
for h in (1, 5, 10, 20):
    f = np.array([idx[t + h] / idx[t] - 1 for t in range(1, N - h)])
    out.append(f"drift h={h}: mean {f.mean()*100:+.2f}%  median {np.median(f)*100:+.2f}%  share up {(f>0).mean():.1%}  (n={len(f)})")
# conditioned on the 8+ run end, excluding the open one; also after any 7th down day (larger n, overlapping)
done = R[(R.basis == "TR") & R.r1.notna()]
for col in ("r1", "r5", "r10", "r20"):
    v = done[col].dropna(); out.append(f"TR 8+ runs {col}: n {len(v)}  mean {v.mean()*100:+.2f}%  median {v.median()*100:+.2f}%  up {(v>0).sum()} of {len(v)}")
# larger sample: every session that is the 8th or later consecutive down close (overlapping)
cons = np.zeros(N, int)
for t in range(1, N): cons[t] = cons[t - 1] + 1 if tr[t] < 0 else 0
for thr in (6, 7, 8):
    ends = [t for t in range(1, N) if cons[t] == thr]   # the session the run REACHES thr (first time)
    for h in (1, 5, 20):
        v = np.array([fwd(t, h) for t in ends if t + h < N])
        out.append(f"on reaching {thr} down closes (n {len(ends)} episodes): h={h} n {len(v)} mean {v.mean()*100:+.2f}% median {np.median(v)*100:+.2f}% up {(v>0).sum()}")
txt = "\n".join(out); print(txt); (D / "OUTPUT_streaks.txt").write_text(txt + "\n")
