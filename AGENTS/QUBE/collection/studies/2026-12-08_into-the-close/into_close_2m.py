# Extension (Will 13:42 ET: "Lets expand our search the past two months"; his experience: QQQ moves a lot into closes).
# Last 42 sessions vs the earlier sessions in the vendor's 60-day 5-minute window; and each hour of the day compared, to ask whether the close is BIG relative to the rest of the day.
import yfinance as yf, pandas as pd, numpy as np
d=yf.Ticker('QQQ').history(period='60d',interval='5m'); d.index=d.index.tz_convert('America/New_York')
H=[('09:30','10:30'),('10:30','11:30'),('11:30','12:30'),('12:30','13:30'),('13:30','14:30'),('14:30','15:00'),('15:00','15:30'),('15:30','16:00')]
rows=[]
for day,g in d.groupby(d.index.date):
    if str(day)>='2026-12-08' or g.index[-1].hour<15: continue
    base=g.index[0].normalize(); r=dict(day=str(day)); o=g.Open.iloc[0]
    for a,b in H:
        s=g[(g.index>=base+pd.Timedelta(a+':00'))&(g.index<base+pd.Timedelta(b+':00'))]
        st=s.Open.iloc[0]; en=s.Close.iloc[-1]
        r[f'{a}-{b}']=(en/st-1)*100; r[f'rng {a}-{b}']=(s.High.max()/s.Low.min()-1)*100
    lh=g[g.index>=base+pd.Timedelta('15:00:00')]
    r['day_rng']=(g.High.max()/g.Low.min()-1)*100; r['lh_rng']=(lh.High.max()/lh.Low.min()-1)*100
    r['day_move']=(g.Close.iloc[-1]/o-1)*100; r['lh_move']=(g.Close.iloc[-1]/lh.Open.iloc[0]-1)*100
    r['lh_new_extreme']=(lh.High.max()>=g.High.max()) or (lh.Low.min()<=g.Low.min())
    rows.append(r)
t=pd.DataFrame(rows).set_index('day')
def show(x,name):
    print(f"\n=== {name}: n={len(x)} ({x.index[0]} to {x.index[-1]})")
    print("  median absolute move by period, % (and per 30 minutes, to compare unequal lengths):")
    for a,b in H:
        k=f'{a}-{b}'; mins=(pd.Timedelta(b+':00')-pd.Timedelta(a+':00')).seconds/60
        m=x[k].abs().median(); print(f"    {k}: {m:.2f}%  | per 30 min {m/np.sqrt(mins/30):.2f}% | median range {x['rng '+k].median():.2f}% | up {(x[k]>0).mean()*100:.0f}%")
    print(f"  last hour (15:00-16:00): median |move| {x.lh_move.abs().median():.2f}%, up {(x.lh_move>0).mean()*100:.0f}%, median range {x.lh_rng.median():.2f}%")
    print(f"  last hour's range as a share of the whole day's range: median {(x.lh_rng/x.day_rng).median()*100:.0f}% (6.5 hours, 1 hour = 15% if even)")
    print(f"  day's high or low set in the last hour: {x.lh_new_extreme.mean()*100:.0f}% of days")
    big=x.lh_move.abs()>=0.5; print(f"  last hours moving 0.5% or more: {big.sum()} of {len(x)}: " + ', '.join(f"{i} {v:+.2f}%" for i,v in x.lh_move[big].items()))
    print(f"  last hour continued the day-to-15:00 direction: {(np.sign(x.lh_move)==np.sign(x.day_move-x.lh_move)).mean()*100:.0f}%")
show(t.tail(42),'LAST 42 SESSIONS (about two months)')
show(t.iloc[:-42],'EARLIER SESSIONS IN THE WINDOW')
show(t.tail(21),'LAST 21 SESSIONS (for comparison with the first run)')
