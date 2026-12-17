"""put_spread_screen.py: price put debit spreads across many names and rank them by cost against payoff. Read-only, $0, no order.
Usage (repo root):
  .venv/bin/python AGENTS/TERRY/scripts/put_spread_screen.py QQQ,SPY,NVDA --expiries 2027-01-15,2027-02-19 [--cap 500] [--min-width 3] [--max-width 15] [--otm 8] [--out all.tsv]
Each spread: long strike 0 to --otm % under spot, width --min-width to --max-width % of spot, natural (ask long minus bid short) x100 + $1.30 <= --cap,
each leg two-sided, open interest >= 100, quote width <= 15% of mid or <= $0.10.
val = average expiry payoff on the name's own history / cost. History: same number of sessions ahead, closes since 2004 (or listing),
21-session volatility within 25% of now if 250 or more windows, else all days. Over 1.00 = returned more than it cost. Windows overlap.
jn / ja = share finishing at or under break-even after a day up >= 0.875 x today's move; jn: since 2004 and prior close >= 8% under its 60-day high; ja: all since 1999. Blank when today's move is under +2%.
LIMITS: vendor screening quotes (Yahoo), the broker chain decides; the best of many is flattered by selection; puts only; held to expiry; no news or desk-view check; unadjusted closes.
A name with no eligible spread is printed, never dropped. Origin: research/2026-12-17_shorts-off-the-jump/ (frozen copy and first output)."""
import argparse, warnings, datetime as dt
import numpy as np, pandas as pd, yfinance as yf
from concurrent.futures import ThreadPoolExecutor
warnings.filterwarnings('ignore')
from zoneinfo import ZoneInfo
from pandas.tseries.holiday import AbstractHolidayCalendar, Holiday, nearest_workday, GoodFriday, USMartinLutherKingJr, USPresidentsDay, USMemorialDay, USLaborDay, USThanksgivingDay
class NYSE(AbstractHolidayCalendar):
    rules=[Holiday('NY',month=1,day=1,observance=lambda d: d+pd.Timedelta(days=1) if d.weekday()==6 else d),USMartinLutherKingJr,USPresidentsDay,GoodFriday,USMemorialDay,
           Holiday('J',month=6,day=19,observance=nearest_workday),Holiday('I',month=7,day=4,observance=nearest_workday),USLaborDay,USThanksgivingDay,Holiday('X',month=12,day=25,observance=nearest_workday)]
P=argparse.ArgumentParser(description='Rank put debit spreads across names'); P.add_argument('names'); P.add_argument('--expiries',required=True)
for f,v in (('cap',500),('min-width',3),('max-width',15),('otm',8)): P.add_argument('--'+f,type=float,default=v)
P.add_argument('--out'); A=P.parse_args()
TODAY=pd.Timestamp(dt.datetime.now(ZoneInfo('America/New_York')).date())
def sessions(e): return int(np.busday_count(TODAY.date(),pd.Timestamp(e).date(),holidays=NYSE().holidays(TODAY,pd.Timestamp(e)).values.astype('datetime64[D]')))
EXP={e:sessions(e) for e in A.expiries.split(',')}
if min(EXP.values())<1: raise SystemExit('an expiry is not after today')
NAMES=[x.strip().upper() for x in A.names.split(',') if x.strip()]
def one(t):
    try:
        k=yf.Ticker(t); h=k.history(start='1999-03-01',auto_adjust=False)['Close'].dropna()
        h.index=h.index.tz_localize(None).normalize(); h=h[h.index<TODAY]; c=h.values; prev=c[-1]
        S=float(k.fast_info.last_price); mv=S/prev-1
        lr=np.log(h).diff(); rv=(lr.rolling(21).std()*252**.5).values; now=rv[-1]
        d=h.pct_change().values; dd=(h/h.rolling(60).max()-1).shift(1).values; s4=h.index>='2004-01-01'
        th=.875*mv; jall=np.where(d>=th)[0] if mv>=.02 else np.array([],int)
        jn=np.where((d>=th)&(dd<=-.08)&s4)[0] if mv>=.02 else np.array([],int)
        hist={}
        for e,n in EXP.items():
            if len(c)<=n+60: continue
            g=c[n:]/c[:-n]-1; b=s4[:-n]; v=b&(abs(rv[:-n]/now-1)<=.25); use=v if v.sum()>=250 else b
            hist[e]=(g[b],g[use],'vol-matched' if v.sum()>=250 else 'all days',
                     np.array([c[j+n]/c[j]-1 for j in jn if j+n<len(c)]),np.array([c[j+n]/c[j]-1 for j in jall if j+n<len(c)]))
        try: ed=[str(x.date()) for x in k.get_earnings_dates(limit=8).index if x.tz_localize(None)>=TODAY]
        except Exception: ed=[]
        rows=[];cnt=0; opts=k.options
        for e,n in EXP.items():
            if e not in opts or e not in hist: continue
            p=k.option_chain(e).puts; stamp=dt.datetime.now().strftime('%H:%M:%S')
            p=p[(p.bid>0)&(p.ask>p.bid)&(p.openInterest.fillna(0)>=100)].copy(); p['mid']=(p.bid+p.ask)/2
            p=p[((p.ask-p.bid)/p.mid<=.15)|((p.ask-p.bid)<=.101)]
            allp=p.sort_values('strike'); gb,gu,lab,gn,ga=hist[e]
            for _,L in p[(p.strike<=S)&(p.strike>=S*(1-A.otm/100))].iterrows():
                for _,Q in p[(p.strike<=L.strike-A.min_width/100*S)&(p.strike>=L.strike-A.max_width/100*S)].iterrows():
                    cost=L.ask-Q.bid
                    if cost<=0.1 or cost*100+1.30>A.cap: continue
                    cnt+=1; w=L.strike-Q.strike; be=L.strike-cost; x=be/S-1
                    pay=lambda g: np.clip(L.strike-S*(1+g),0,w).mean() if len(g) else np.nan
                    # implied P(finish<=BE): put-price slope across strikes around BE
                    ks=allp.strike.values; ms=allp.mid.values; lo=ks[ks<=be]; hi=ks[ks>be]
                    ip=(ms[ks==hi[0]][0]-ms[ks==lo[-1]][0])/(hi[0]-lo[-1]) if len(lo) and len(hi) else np.nan
                    f=lambda g: float(np.mean(g<=x)) if len(g) else np.nan
                    rows.append(dict(t=t,S=round(S,2),mv=round(mv*100,1),exp=e,L=L.strike,K=Q.strike,Lb=L.bid,La=L.ask,Qb=Q.bid,Qa=Q.ask,time=stamp,
                      cost=round(cost*100+1.30,0),mid=round((L.mid-Q.mid)*100,0),gain=round(w*100-cost*100-1.30,0),ratio=round((w*100-cost*100-1.3)/(cost*100+1.3),2),be=round(be,2),bepct=round(x*100,1),
                      imp=round(ip*100,0) if ip==ip else None,hall=round(f(gb)*100),hvm=round(f(gu)*100),basis=lab,n=len(gu),jn=round(f(gn)*100) if len(gn) else None,nn=len(gn),ja=round(f(ga)*100) if len(ga) else None,na=len(ga),
                      val=round(pay(gu)*100/(cost*100+1.3),2),val_all=round(pay(gb)*100/(cost*100+1.3),2),val_ja=round(pay(ga)*100/(cost*100+1.3),2) if len(ga) else None,val_jn=round(pay(gn)*100/(cost*100+1.3),2) if len(gn) else None,earn=ed[-1:] if ed else []))
        return t,S,mv,now,cnt,ed,rows
    except Exception as ex: return t,None,None,None,0,[],str(ex)[:150]
with ThreadPoolExecutor(6) as ex: R=list(ex.map(one,NAMES))
best=[]
print('run',dt.datetime.now().isoformat(timespec='seconds'))
for t,S,mv,now,cnt,ed,rows in R:
    if S is None or not rows: print(t,'NO ELIGIBLE SPREAD' if S else 'ERROR',S,None if mv is None else round(mv*100,1),rows if isinstance(rows,str) else ''); continue
    b=max(rows,key=lambda r:r['val']); b['cands']=cnt; best.append(b)
allr=[r for x in R if not isinstance(x[6],str) for r in x[6]]
if A.out: pd.DataFrame(allr).drop(columns='earn',errors='ignore').to_csv(A.out,sep='\t',index=False)
print('sessions to expiry',EXP)
if not best: raise SystemExit('no eligible spread on any name')
B=pd.DataFrame(best).sort_values('val',ascending=False); pd.set_option('display.width',330,'display.max_columns',60,'display.max_rows',99)
print(B.drop(columns=['mid','val_all','Qa','Lb']).to_string(index=False)); print('spreads tested',int(B.cands.sum()))
