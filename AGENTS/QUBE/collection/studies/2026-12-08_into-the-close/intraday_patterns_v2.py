# Will 13:45 ET: "Do you see any other patterns or inferences we can make? Any other stones left unturned?"
# Five descriptive looks at the last 42 sessions (vendor 5-minute bars), each with a long-history check on daily bars where the daily bar can answer it.
# Exploratory: five looks at once, so one will look striking by chance. Nothing here is a test.
# v2 2026-12-08 14:3x ET: CORRECTS v1, which reset prev_close on a short session (11/27 half day) and so dropped 11/27 and 11/30 from look 1
# (PROME check PROME/reports/2026-12-08_qube-patterns-check/). Look 1 now uses daily bars over every session; short sessions now carry their close forward.
# Look 4 now prints the chance baseline (driftless walk with the per-30-minute volatility shape of output_2m.txt).
import yfinance as yf, pandas as pd, numpy as np
d=yf.Ticker('QQQ').history(period='60d',interval='5m'); d.index=d.index.tz_convert('America/New_York')
rows=[]; prev_close=None
for day,g in d.groupby(d.index.date):
    if g.index[-1].hour<15: prev_close=g.Close.iloc[-1]; continue
    if str(day)>='2026-12-08': break
    b=g.index[0].normalize(); o=g.Open.iloc[0]; c=g.Close.iloc[-1]
    f30=g[g.index<b+pd.Timedelta('10:00:00')]; m=g[g.index<b+pd.Timedelta('11:30:00')]
    r=dict(day=str(day),o=o,c=c,hi=g.High.max(),lo=g.Low.min(),t_hi=g.High.idxmax().strftime('%H:%M'),t_lo=g.Low.idxmin().strftime('%H:%M'),
           or_hi=f30.High.max(),or_lo=f30.Low.min(),f30=(f30.Close.iloc[-1]/o-1)*100,rest=(c/f30.Close.iloc[-1]-1)*100,
           morn=(m.Close.iloc[-1]/o-1)*100,aft=(c/m.Close.iloc[-1]-1)*100,pc=prev_close)
    rows.append(r); prev_close=c
t=pd.DataFrame(rows).set_index('day').tail(42)
t=t[t.pc.notna()]
n=len(t); print(f"window {t.index[0]} to {t.index[-1]}, n={n} (sessions with a prior session in the window)\n")
# 1 overnight vs regular session
t['on']=(t.o/t.pc-1)*100; t['rs']=(t.c/t.o-1)*100
qd=yf.Ticker('QQQ').history(start='2026-09-01',end='2026-12-08',auto_adjust=False); qd['pc']=qd.Close.shift(); w=qd.loc[t.index[0]:t.index[-1]]
won=(w.Open/w.pc-1); wrs=(w.Close/w.Open-1)
print(f"1. OVERNIGHT vs REGULAR SESSION (daily bars, every session {w.index[0].date()} to {w.index[-1].date()}, n={len(w)}): overnight compounded {(np.prod(1+won)-1)*100:+.1f}% (simple sum {won.sum()*100:+.1f}%, up {(won>0).mean()*100:.0f}%), regular session compounded {(np.prod(1+wrs)-1)*100:+.1f}% (sum {wrs.sum()*100:+.1f}%, up {(wrs>0).mean()*100:.0f}%); close-to-close {((w.Close.iloc[-1]/w.pc.iloc[0])-1)*100:+.1f}%")
# 2 gap fill
g=t[t.on.abs()>=0.25]; up=g[g.on>0]; dn=g[g.on<0]
fill_up=(up.lo<=up.pc).mean()*100; fill_dn=(dn.hi>=dn.pc).mean()*100
print(f"2. GAP FILL (|gap| >= 0.25%): gap-ups {len(up)} filled same day {fill_up:.0f}%; gap-downs {len(dn)} filled {fill_dn:.0f}%; day closed in the gap's direction (close vs open): ups {(up.rs>0).mean()*100:.0f}%, downs {(dn.rs<0).mean()*100:.0f}%")
# 3 first 30 minutes vs rest
print(f"3. FIRST 30 MINUTES vs REST OF DAY: same sign {(np.sign(t.f30)==np.sign(t.rest)).mean()*100:.0f}%; correlation {t.f30.corr(t.rest):+.2f}")
br_up=(t.c>t.or_hi).mean()*100; br_dn=(t.c<t.or_lo).mean()*100
print(f"   close above the first-30-minute high {br_up:.0f}%, below its low {br_dn:.0f}%, inside {100-br_up-br_dn:.0f}%")
# 4 timing of the day's high and low
def bucket(s):
    h=int(s[:2]); mi=int(s[3:])
    m=h*60+mi
    return '09:30-10:00' if m<600 else '10:00-11:30' if m<690 else '11:30-14:30' if m<870 else '14:30-15:30' if m<930 else '15:30-16:00'
print("4. WHEN THE DAY'S HIGH AND LOW ARE SET (share of days):")
for k in ['09:30-10:00','10:00-11:30','11:30-14:30','14:30-15:30','15:30-16:00']:
    print(f"   {k}: high {(t.t_hi.map(bucket)==k).mean()*100:3.0f}%  low {(t.t_lo.map(bucket)==k).mean()*100:3.0f}%")
print(f"   either extreme in the first 30 minutes: {((t.t_hi.map(bucket)=='09:30-10:00')|(t.t_lo.map(bucket)=='09:30-10:00')).mean()*100:.0f}%")
rng=np.random.default_rng(1); seg=[0.29,0.29,0.27,0.27,0.16,0.16,0.13,0.13,0.11,0.11,0.12,0.14,0.12]
x=np.cumsum(rng.standard_normal((200000,78))*np.repeat(seg,6)/np.sqrt(6),axis=1); x=np.concatenate([np.zeros((200000,1)),x],axis=1)
hi,lo=x.argmax(1),x.argmin(1)
print(f"   CHANCE baseline (driftless walk, this window's volatility shape): high first 30m {(hi<=6).mean()*100:.0f}%, low {(lo<=6).mean()*100:.0f}%, either {((hi<=6)|(lo<=6)).mean()*100:.0f}%, high before 11:30 {(hi<=24).mean()*100:.0f}%")
# 5 morning vs afternoon
print(f"5. MORNING (open-11:30) vs AFTERNOON (11:30-close): same sign {(np.sign(t.morn)==np.sign(t.aft)).mean()*100:.0f}%; correlation {t.morn.corr(t.aft):+.2f}; big mornings (|morn| >= 1%) n={(t.morn.abs()>=1).sum()}, afternoon reversed {(np.sign(t.morn[t.morn.abs()>=1])!=np.sign(t.aft[t.morn.abs()>=1])).mean()*100:.0f}%")
# long-history checks on daily bars (QQQ since 2004, unadjusted OHLC)
q=yf.Ticker('QQQ').history(start='2004-01-01',end='2026-12-08',auto_adjust=False)
q['pc']=q.Close.shift(); q=q.dropna()
q['on']=np.log(q.Open/q.pc); q['rs']=np.log(q.Close/q.Open)
print("\nLONG-HISTORY CHECKS, QQQ daily bars 2004-01-01 to 2026-12-07 (vendor; dividends make the overnight leg slightly negative on ex-dates):")
for a,b in [('2004','2012'),('2013','2019'),('2020','2026')]:
    s=q.loc[a:b]; print(f"   {a}-{b}: overnight total {np.expm1(s.on.sum())*100:+.0f}%, regular-session total {np.expm1(s.rs.sum())*100:+.0f}% (n={len(s)})")
gq=q[(q.on.abs()>=np.log(1.0025))]; u=gq[gq.on>0]; dd=gq[gq.on<0]
print(f"   gap fill same day (|gap| >= 0.25%): ups {(u.Low<=u.pc).mean()*100:.0f}% of {len(u)}, downs {(dd.High>=dd.pc).mean()*100:.0f}% of {len(dd)}")
r=q.loc['2025-10-01':]; gr=r[(r.on.abs()>=np.log(1.0025))]; u2=gr[gr.on>0]; d2=gr[gr.on<0]
print(f"   (same measure on daily bars since 2025-10-01: ups {(u2.Low<=u2.pc).mean()*100:.0f}% of {len(u2)}, downs {(d2.High>=d2.pc).mean()*100:.0f}% of {len(d2)})")
