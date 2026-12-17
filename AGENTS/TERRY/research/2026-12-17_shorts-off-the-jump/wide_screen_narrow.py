"""SUPPLEMENT, run after the main screen: same rules, January only, NO minimum width (for names whose 3 percent width costs over $500, and for the approved QQQ spread). Wider short search, 2026-12-17. Rules fixed BEFORE the first run:
put debit spreads, Jan-15, Feb-19, Mar-19-2027; natural (ask long minus bid short) x100 + $1.30 fees <= $500;
long strike 0 to 8% under spot; width 3% to 15% of spot; each leg two-sided, OI >= 100, quote width <= 15% of mid or <= $0.10.
Per name keep the spread with the best (expected payoff at expiry on the name's own history) / cost.
History = same number of sessions ahead, closes since 2004 (or listing), 21-session volatility within 25% of now if n >= 250, else all.
Jump sets: day up >= 0.875 x today's move; NARROW = since 2004 and prior close >= 8% under 60-day high; ALL = since 1999.
Vendor screening marks (Yahoo); the best of many spreads is flattered by selection."""
import sys, json, warnings, datetime as dt
import numpy as np, pandas as pd, yfinance as yf
from concurrent.futures import ThreadPoolExecutor
warnings.filterwarnings('ignore')
EXP={'2027-01-15':19}
NAMES=sys.argv[1].split(',')
def one(t):
    try:
        k=yf.Ticker(t); h=k.history(start='1999-03-01',auto_adjust=False)['Close'].dropna()
        h.index=h.index.tz_localize(None).normalize(); h=h[h.index<'2026-12-17']; c=h.values; prev=c[-1]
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
        try: ed=[str(x.date()) for x in k.get_earnings_dates(limit=8).index if x.tz_localize(None)>=pd.Timestamp('2026-12-17')]
        except Exception: ed=[]
        rows=[];cnt=0; opts=k.options
        for e,n in EXP.items():
            if e not in opts or e not in hist: continue
            p=k.option_chain(e).puts; stamp=dt.datetime.now().strftime('%H:%M:%S')
            p=p[(p.bid>0)&(p.ask>p.bid)&(p.openInterest.fillna(0)>=100)].copy(); p['mid']=(p.bid+p.ask)/2
            p=p[((p.ask-p.bid)/p.mid<=.15)|((p.ask-p.bid)<=.101)]
            allp=p.sort_values('strike'); gb,gu,lab,gn,ga=hist[e]
            for _,L in p[(p.strike<=S)&(p.strike>=S*.92)].iterrows():
                for _,Q in p[(p.strike<L.strike)&(p.strike>=L.strike-.15*S)].iterrows():
                    cost=L.ask-Q.bid
                    if cost<=0.1 or cost*100+1.30>500: continue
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
json.dump([r for x in R if not isinstance(x[6],str) for r in x[6]],open(sys.argv[2],'w'),default=float)
B=pd.DataFrame(best).sort_values('val',ascending=False); pd.set_option('display.width',330,'display.max_columns',60,'display.max_rows',99)
print(B.drop(columns=['mid','val_all','Qa','Lb']).to_string(index=False)); print('spreads tested',int(B.cands.sum()))
