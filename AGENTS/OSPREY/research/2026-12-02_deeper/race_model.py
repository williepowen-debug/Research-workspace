C=5.6  # pre-campaign runs, midpoint of 5.5-6.0 baseline (charter EXIT RULES 1), M bpd
def sim(off0,r,d,s,weeks=4.43,step=0.01):
    off=off0;t=0;acc=0;n=0
    while t<weeks-1e-9:
        off+= (-r*off + d*s)*step; off=min(max(off,0),C); t+=step; acc+=C-off; n+=1
    return acc/n, C-off
# calibration
r_lull=1-(0.6/1.6)**0.5           # mid-Oct lull: runs ~4.0 -> ~5.0 in ~2 wks, zero strikes
d_augsep=r_lull*1.8/4.2            # Aug-Sep steady state: offline ~1.8 at ~4.2 strikes/wk
ss_nov=d_augsep*4.5/r_lull
print(f"r_lull={r_lull:.2f}/wk d_augsep={d_augsep:.3f} Mbpd/strike; Nov steady state at Aug-Sep params: runs {C-ss_nov:.2f} (actual end-Nov ~2.7)")
print("fit Nov: d needed (r same) =", round(2.9*r_lull/4.5,3), " | r needed (d same) =", round(d_augsep*4.5/2.9,3))
# backtest Oct with pre-Oct info: Platts July 'at least two months' -> r ~ 0.10/wk
for r in (0.10,r_lull):
    a,e=sim(1.7,r,d_augsep,0,weeks=2.0); print(f"backtest r={r:.2f}: zero-strike 2 wks from runs 3.9 -> end {e:.2f}")
# December: start off 2.9 (runs 2.7)
params={"A unknown=still down (r 0.10)":(0.10,0.25),"Nov-fit (r 0.26, d .17)":(0.26,0.17),"B restarts on lull lag (r .39, d .25)":(r_lull,0.25),"B' lull lag, Aug-Sep damage (r .39,d .17)":(r_lull,0.17)}
for name,(r,d) in params.items():
    row=[]
    for s in (4.5,2.2,0.5):
        a,e=sim(2.9,r,d,s); row.append(f"s={s}: avg {a:.2f} end {e:.2f}")
    print(name," | ".join(row))
