# Descriptive: QQQ moves into the close, last ~month vs the prior ~40 sessions. Vendor yfinance 5-minute bars (60-day limit), regular session.
# Written 2026-12-08 13:4x ET on Will's ask ("lets look at movement in QQQ leading into the close over the past month"). No test, no rule.
import yfinance as yf, pandas as pd, numpy as np, sys
d=yf.Ticker('QQQ').history(period='60d',interval='5m'); d.index=d.index.tz_convert('America/New_York')
def px(g,t):  # close of the 5-minute bar that ENDS at t (bar labelled t-5min)
    b=g[g.index==g.index[0].normalize()+pd.Timedelta(t)-pd.Timedelta('5min')]
    return b.Close.iloc[0] if len(b) else np.nan
rows=[]
for day,g in d.groupby(d.index.date):
    if str(day)>='2026-12-08' or g.index[-1].hour<15: continue
    o=g.Open.iloc[0]; c=g.Close.iloc[-1]
    p1330,p1500,p1530=px(g,'13:30:00'),px(g,'15:00:00'),px(g,'15:30:00')
    lh=g.between_time('15:00','15:55')
    tp=(g.High+g.Low+g.Close)/3; vw=(tp*g.Volume).cumsum()/g.Volume.cumsum()
    v1500=vw[g.index<g.index[0].normalize()+pd.Timedelta('15:00:00')].iloc[-1]
    rows.append(dict(day=str(day),open_to_1500=(p1500/o-1)*100,r1330_1500=(p1500/p1330-1)*100,last_hour=(c/p1500-1)*100,
        r1500_1530=(p1530/p1500-1)*100,last30=(c/p1530-1)*100,lasthour_range=(lh.High.max()/lh.Low.min()-1)*100,
        above_vwap_1500=p1500>v1500,close=c))
t=pd.DataFrame(rows).set_index('day')
t['lh_continues']=np.sign(t.last_hour)==np.sign(t.open_to_1500)
recent=t.tail(21); prior=t.iloc[:-21]
pd.set_option('display.width',200)
print(recent.round(2).to_string())
def summ(x,name):
    print(f"\n{name}: n={len(x)}")
    print(f"  last hour: up {(x.last_hour>0).mean()*100:.0f}% | median {x.last_hour.median():+.2f}% | mean {x.last_hour.mean():+.2f}% | median abs {x.last_hour.abs().median():.2f}%")
    print(f"  last 30 min: up {(x.last30>0).mean()*100:.0f}% | median {x.last30.median():+.2f}% | median abs {x.last30.abs().median():.2f}%")
    print(f"  last-hour high-low range median {x.lasthour_range.median():.2f}%")
    print(f"  last hour CONTINUED the open-to-15:00 direction {x.lh_continues.mean()*100:.0f}% of days")
    a=x[x.above_vwap_1500]; b=x[~x.above_vwap_1500]
    print(f"  above VWAP at 15:00: n={len(a)}, last hour up {(a.last_hour>0).mean()*100 if len(a) else float('nan'):.0f}%, median {a.last_hour.median():+.2f}% | below: n={len(b)}, up {(b.last_hour>0).mean()*100 if len(b) else float('nan'):.0f}%, median {b.last_hour.median():+.2f}%")
    print(f"  up days (open->15:00 >0) n={(x.open_to_1500>0).sum()}: last hour median {x[x.open_to_1500>0].last_hour.median():+.2f}% | down days n={(x.open_to_1500<=0).sum()}: {x[x.open_to_1500<=0].last_hour.median():+.2f}%")
summ(recent,'LAST 21 SESSIONS'); summ(prior,'PRIOR SESSIONS IN THE 60-DAY WINDOW')
print(f"\nwindow {t.index[0]} to {t.index[-1]}")
