"""Second basis: what each spread, bought at the 12/24 natural cost and held to expiry, would have paid from past start days since 2016.
all = every start day; matched = days whose trailing 21-session realized vol was within 25% of today's. Same % moves applied to today's price.
sep = separate non-overlapping windows. Price-only closes. Descriptive; past windows are not odds."""
import yfinance as yf, numpy as np
C=[('QQQ 660/640P','QQQ','P',660,640,257,14),('QQQ 650/630P','QQQ','P',650,630,168,14),('QQQ 630/610P Feb','QQQ','P',630,610,208,38),('CRWV 50/40P','CRWV','P',50,40,279,38),
('ORCL 115/105P','ORCL','P',115,105,361,38),('HYG 75/65P','HYG','P',75,65,23,38),('FXI 30P','FXI','P',30,None,36,38),('VST 155/165C','VST','C',155,165,341,38),('DIS 120/110P','DIS','P',120,110,266,183)]
px=yf.download(sorted({c[1] for c in C}),start='2016-01-01',end='2026-12-25',auto_adjust=False,progress=False,threads=4)['Close']
for nm,t,cp,L,S,cost,h in C:
    p=px[t].dropna(); r=np.log(p).diff(); rv=r.rolling(21).std()*252**.5; s0=p.iloc[-1]; now=rv.iloc[-1]
    x=(p.shift(-h)/p).dropna()*s0; w=abs(L-S) if S else 1e9
    pay=np.clip((L-x) if cp=='P' else (x-L),0,w)*100; m=((rv/now).between(.75,1.25)).reindex(pay.index)
    y=pay[m]; idx=np.where(m.values)[0]; k=0; last=-10**9
    for i in idx:
        if i-last>=h: k+=1; last=i
    half=[pay[pay.index<'2021-07-01'].mean(),pay[pay.index>='2021-07-01'].mean()]
    print(f'{nm:17s} cost {cost:4d} rv21 {now:4.0%} | all n{len(pay):5d} sep{len(pay)//h:4d} avg {pay.mean():5.0f} ({pay.mean()/cost:.2f}x) paid>cost {(pay>cost).mean():.2f} | matched n{len(y):5d} sep{k:3d} avg {y.mean():5.0f} ({y.mean()/cost:.2f}x) paid>cost {(y>cost).mean():.2f} | halves {half[0]:.0f}/{half[1]:.0f}')
