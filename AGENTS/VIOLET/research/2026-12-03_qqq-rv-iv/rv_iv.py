"""VIOLET 2026-12-03: QQQ realized vs implied (VXN), like-for-like, base rates since 2010, payroll day.
Inputs: qqq.csv (yfinance auto_adjust), VXN_History.csv (Cboe daily prices), QUBE event_dates.tsv.
Last complete session = 2026-12-02 (12/03 bar is intraday and is excluded from every graded figure)."""
import sys, numpy as np, pandas as pd
D = sys.argv[1]; EV = sys.argv[2]; ASOF = pd.Timestamp("2026-12-02")
q = pd.read_csv(f"{D}/qqq.csv", index_col=0, parse_dates=True)
q = q[q.index <= ASOF]
v = pd.read_csv(f"{D}/VXN_History.csv"); v.index = pd.to_datetime(v.DATE, format="%m/%d/%Y"); vxn = v.CLOSE.astype(float)
O, H, L, C = q.Open, q.High, q.Low, q.Close
r = np.log(C / C.shift(1)); on = np.log(O / C.shift(1)); intra = np.log(C / O)
A = 252
def sd(x, n): return x.rolling(n).std() * np.sqrt(A) * 100
def rms(x, n): return np.sqrt((x ** 2).rolling(n).mean() * A) * 100
park = (np.log(H / L) ** 2) / (4 * np.log(2))
gk = 0.5 * np.log(H / L) ** 2 - (2 * np.log(2) - 1) * np.log(C / O) ** 2
def rng(x, n): return np.sqrt(x.rolling(n).mean() * A) * 100
gk_on = gk + on ** 2  # Garman-Klass with the overnight gap added (Yang-Zhang-style close-to-close coverage)

print("=== (a) LIKE FOR LIKE, as of 2026-12-02 close (last complete session) ===")
t = ASOF
rows = {
 "close-to-close 21d, demeaned (QUBE's method)": sd(r, 21)[t],
 "close-to-close 21d, zero-mean RMS (variance-swap convention)": rms(r, 21)[t],
 "close-to-close 10d RMS": rms(r, 10)[t],
 "close-to-close 5d RMS": rms(r, 5)[t],
 "close-to-close 63d RMS": rms(r, 63)[t],
 "intraday range, Parkinson 21d (no overnight)": rng(park, 21)[t],
 "Garman-Klass 21d (no overnight)": rng(gk, 21)[t],
 "Garman-Klass + overnight gap 21d": rng(gk_on, 21)[t],
 "session only, open-to-close 21d RMS": rms(intra, 21)[t],
 "overnight only, close-to-open 21d RMS": rms(on, 21)[t],
}
for k, x in rows.items(): print(f"  {k:62s} {x:6.1f}")
w = r.loc[:t].tail(21)
print(f"  overnight share of 21d variance: {(on.loc[:t].tail(21)**2).sum()/(w**2).sum()*100:.0f}%")
print(f"  21d RMS without the single largest day: {np.sqrt((w.drop(w.abs().idxmax())**2).mean()*A)*100:.1f}  (largest {w.abs().idxmax().date()} {w[w.abs().idxmax()]*100:+.2f}%)")
print(f"  21d RMS without the 3 largest days: {np.sqrt((w.drop(w.abs().nlargest(3).index)**2).mean()*A)*100:.1f}")
print("  last 21 sessions, log return %:", " ".join(f"{d:%m/%d}:{x*100:+.2f}" for d, x in w.items()))
print(f"  VXN close 12/02: {vxn[t]:.2f}; 12/01 {vxn[pd.Timestamp('2026-12-01')]:.2f}; 21 sessions earlier ({w.index[0].date()} minus 1) {vxn[r.loc[:t].index[-22]]:.2f}")
print(f"  ex-post: VXN at start of the 21d window {vxn[r.loc[:t].index[-22]]:.2f} vs realized RMS over it {rms(r,21)[t]:.1f}")

print("\n=== (b) BASE RATE since 2010: RV21 (RMS cc) vs VXN, same day ===")
df = pd.DataFrame({"rv": rms(r, 21), "vxn": vxn}).dropna()
df = df[df.index >= "2010-01-01"]
df["gap"] = df.rv - df.vxn; df["ratio"] = df.rv / df.vxn
idx = df.index
fwd_rv = rms(r, 21).shift(-21).reindex(idx)  # realized over the NEXT 21 sessions
df["rv_f"] = fwd_rv; df["vxn_f"] = df.vxn.shift(-21); df["rv21_later"] = df.rv.shift(-21)
now = df.loc[t]; print(f"  today: RV {now.rv:.1f}, VXN {now.vxn:.2f}, gap {now.gap:+.1f} pts, ratio {now.ratio:.2f}")
print(f"  share of days since 2010 with RV21 > VXN: {(df.gap>0).mean()*100:.1f}%; gap >= +15 pts: {(df.gap>=15).mean()*100:.2f}% ; ratio >= 1.6: {(df.ratio>=1.6).mean()*100:.2f}%")
print(f"  today's gap percentile: {(df.gap<now.gap).mean()*100:.1f}; ratio percentile: {(df.ratio<now.ratio).mean()*100:.1f}")
for name, cond in [("gap >= +15 pts", df.gap >= 15), ("ratio >= 1.6", df.ratio >= 1.6)]:
    hit = df[cond]; ep = []; last = None
    for d in hit.index:
        if last is None or idx.get_loc(d) - idx.get_loc(last) > 21: ep.append(d)
        last = d
    print(f"\n  {name}: {cond.sum()} days, {len(ep)} episodes (new episode after >21 sessions quiet); first day of each:")
    out = []
    for d in ep:
        e = df.loc[d]
        if d >= t or np.isnan(e.rv_f): print(f"    {d.date()} RV {e.rv:5.1f} VXN {e.vxn:5.2f}  (open: no 21-session outcome)"); continue
        drv = e.rv21_later - e.rv; dvx = e.vxn_f - e.vxn; g0 = e.gap; g1 = e.rv21_later - e.vxn_f
        out.append((d, e.rv, e.vxn, e.rv_f, e.vxn_f, drv, dvx, g0, g1))
        print(f"    {d.date()} RV {e.rv:5.1f} VXN {e.vxn:5.2f} | +21s: RV {e.rv21_later:5.1f} VXN {e.vxn_f:5.2f} | gap {g0:+5.1f} -> {g1:+5.1f} | RV chg {drv:+6.1f} VXN chg {dvx:+6.1f} | fwd realized {e.rv_f:5.1f} vs VXN at signal {e.vxn:5.2f}")
    if out:
        o = pd.DataFrame(out, columns="d rv vxn rvf vxnf drv dvx g0 g1".split())
        closed = (o.g1 < o.g0 / 2).sum()
        rv_led = (o.drv.abs() > o.dvx.abs()).sum()
        print(f"    n={len(o)}: gap at least halved in {closed}; closed mostly by realized falling (|RV chg|>|VXN chg| and RV down) {((o.drv<0)&(o.drv.abs()>o.dvx.abs())).sum()}; by implied rising {((o.dvx>0)&(o.dvx.abs()>=o.drv.abs())).sum()}")
        print(f"    forward realized above VXN-at-signal in {(o.rvf>o.vxn).sum()} of {len(o)} (median fwd RV {o.rvf.median():.1f} vs median VXN {o.vxn.median():.1f}); VXN higher 21s later in {(o.dvx>0).sum()} of {len(o)}")
# unconditional: forward realized vs VXN
u = df.dropna(subset=["rv_f"]); print(f"\n  all days since 2010: fwd 21s realized above VXN in {(u.rv_f>u.vxn).mean()*100:.1f}% (median VXN - fwd RV {np.median(u.vxn-u.rv_f):+.1f} pts)")

print("\n=== (c) PAYROLL DAY, QQQ close-to-close |move| ===")
ev = pd.read_csv(EV, sep="\t", dtype=str); pdts = pd.to_datetime(ev[ev["class"] == "payrolls"].reaction_session)
ab = r.abs() * 100; pay = ab[ab.index.isin(pdts)]; pay = pay[pay.index >= "2015-01-01"]
evall = pd.to_datetime(ev.reaction_session); nonev = ab[(~ab.index.isin(evall)) & (ab.index >= "2015-01-01")]
print(f"  payroll days n={len(pay)}: median {pay.median():.2f}%, mean {pay.mean():.2f}%, share >1% {(pay>1).mean()*100:.0f}%, >1.25% {(pay>1.25).mean()*100:.0f}%, >2% {(pay>2).mean()*100:.0f}%")
print(f"  no-event days: median {nonev.median():.2f}%, mean {nonev.mean():.2f}%")
m21 = ab.rolling(21).mean().shift(1)
sc = (pay / m21.reindex(pay.index)).dropna()
print(f"  payroll |move| / prior-21-session mean |move|: median {sc.median():.2f}, mean {sc.mean():.2f}")
cur = ab.loc[:t].tail(21).mean(); print(f"  current 21-session mean |move| {cur:.2f}% -> scaled payroll expectation: median-ratio {cur*sc.median():.2f}%, mean-ratio {cur*sc.mean():.2f}%")
rec = pay[pay.index >= "2023-01-01"]; print(f"  payroll 2023+: n={len(rec)} median {rec.median():.2f}% mean {rec.mean():.2f}%")
print(f"  last 6 payroll days: " + " ".join(f"{d:%y-%m-%d}:{x:.2f}" for d, x in pay.tail(6).items()))
# implied one-day move from VXN: daily sd = VXN/sqrt(252); expected |move| = 0.798*sd
sdv = vxn[t] / np.sqrt(252); print(f"  VXN {vxn[t]:.2f} -> average day sd {sdv:.2f}%, expected |move| {0.798*sdv:.2f}% (no event weighting)")
