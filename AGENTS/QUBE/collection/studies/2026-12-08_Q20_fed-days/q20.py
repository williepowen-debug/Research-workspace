# Q20 as defined in AGENTS/QUBE/collection/QUESTIONS.md (commit 4b054bef4c, before any outcome). Descriptive tape study; the Fed read is HENRY's.
import yfinance as yf, pandas as pd, numpy as np, os
from scipy.stats import binomtest
H=os.path.dirname(os.path.abspath(__file__))
dates=[l.strip() for l in open(os.path.join(H,'FOMC_DATES.txt')) if l[:2]=='20']
dates=[pd.Timestamp(d) for d in dates if d<='2026-12-07']
q=yf.Ticker('QQQ').history(start='2003-12-01',end='2026-12-08',auto_adjust=True); q.index=q.index.tz_localize(None).normalize()
q['cc']=q.Close.pct_change(); q['oc']=q.Close/q.Open-1
idx=list(q.index); rows=[]
for d in dates:
    if d not in q.index: print('MISSING session',d.date()); continue
    i=idx.index(d)
    nb=list(range(i-5,i))+list(range(i+2,i+7))
    if i+6>=len(idx): nb=[j for j in nb if j<len(idx)]
    r=dict(d=d,cc=q.cc.iloc[i],oc=q.oc.iloc[i],nx=q.cc.iloc[i+1] if i+1<len(idx) else np.nan)
    r['ncc']=q.cc.iloc[nb].abs().median(); r['noc']=q.oc.iloc[nb].abs().median()
    rows.append(r)
t=pd.DataFrame(rows).set_index('d'); print(f"meetings in sample: {len(t)} ({t.index[0].date()} to {t.index[-1].date()})\n")
def size(x,name):
    out=[]
    for m,nm in [('cc','close-to-close'),('oc','open-to-close')]:
        ratio=(x[m].abs()/x['n'+m]); share=(x[m].abs()>x['n'+m]).mean(); k=(x[m].abs()>x['n'+m]).sum()
        lab='BIGGER' if ratio.median()>=1.25 and share>=0.60 else 'SMALLER' if ratio.median()<=0.80 and share<=0.40 else 'ORDINARY'
        out.append(f"{nm}: median ratio {ratio.median():.2f}, beats neighbours {k}/{len(x)} ({share*100:.0f}%, p {binomtest(k,len(x),.5).pvalue:.3f}), median |move| {x[m].abs().median()*100:.2f}% vs neighbours {x['n'+m].median()*100:.2f}% -> {lab}")
    print(f"Q20.1 SIZE [{name}, n={len(x)}]\n   "+"\n   ".join(out))
size(t,'all'); size(t.loc['2004':'2012'],'2004-2012'); size(t.loc['2013':'2019'],'2013-2019'); size(t.loc['2020':'2026'],'2020-2026'); size(t.tail(16),'last 16')
# Q20.2
tt=t.dropna(subset=['nx']); rev=(np.sign(tt.cc)!=np.sign(tt.nx)); k=rev.sum()
qq=q.loc[tt.index[0]:tt.index[-1]].cc.dropna(); base=(np.sign(qq.values[1:])!=np.sign(qq.values[:-1])).mean()
gap=(rev.mean()-base)*100; lab='REVERSES MORE' if gap>=10 else 'CONTINUES MORE' if gap<=-10 else 'NO DIFFERENCE'
print(f"\nQ20.2 NEXT DAY: reversal {k}/{len(tt)} ({rev.mean()*100:.0f}%) vs all consecutive days {base*100:.0f}% (gap {gap:+.1f} pts, binomial p {binomtest(k,len(tt),base).pvalue:.2f}) -> {lab}")
b=tt[tt.cc.abs()>=0.01]; rb=(np.sign(b.cc)!=np.sign(b.nx))
print(f"   descriptive: decision days moving 1%+ (n={len(b)}): reversal {rb.mean()*100:.0f}%; up days {((b.cc>0)).sum()} reversed {rb[b.cc>0].mean()*100:.0f}%, down days {(b.cc<0).sum()} reversed {rb[b.cc<0].mean()*100:.0f}%")
print(f"   descriptive: next-day median move after decision days {tt.nx.median()*100:+.2f}%, up {(tt.nx>0).mean()*100:.0f}% (all days up {(qq>0).mean()*100:.0f}%)")
# Q20.3 hourly
h=yf.Ticker('QQQ').history(period='730d',interval='1h'); h.index=h.index.tz_convert('America/New_York')
h=h[(h.index.time>=pd.Timestamp('09:30').time())&(h.index.time<pd.Timestamp('16:00').time())]
days={}
for day,g in h.groupby(h.index.date):
    g=g.sort_index()
    if g.index[-1].hour<15: continue
    s=g[g.index.time==pd.Timestamp('13:30').time()]
    m=g[g.index.time==pd.Timestamp('10:30').time()]
    if len(s)==0 or len(m)==0: continue
    days[pd.Timestamp(day)]=dict(late=g.Close.iloc[-1]/s.Open.iloc[0]-1,morn=m.Close.iloc[0]/g.Open.iloc[0]-1)
hd=pd.DataFrame(days).T.sort_index()
fd=[d for d in t.index if d in hd.index]
other=hd.drop(fd).late.abs().median()
L=hd.loc[fd].late; nxt=[hd.index[hd.index.get_loc(d)+1] for d in fd if hd.index.get_loc(d)+1<len(hd)]
rv=[np.sign(hd.loc[n].morn)!=np.sign(hd.loc[d].late) for d,n in zip(fd,nxt)]
print(f"\nQ20.3 LATE MOVE (hourly, {hd.index[0].date()} to {hd.index[-1].date()}, meetings n={len(fd)}): decision-day 13:30-16:00 median |move| {L.abs().median()*100:.2f}% vs other days {other*100:.2f}% (ratio {L.abs().median()/other:.2f}); bigger than other-day median {(L.abs()>other).sum()}/{len(L)}")
print(f"   next morning (open to 11:30) moved against the late move {sum(rv)}/{len(rv)} -> TOO FEW TO SAY (fixed in advance)")
print("   per meeting: "+", ".join(f"{d.date()} {L[d]*100:+.2f}%" for d in fd))
