# Q21 as defined in AGENTS/QUBE/collection/QUESTIONS.md (commit 4b054bef4c, before any outcome).
import yfinance as yf, pandas as pd, numpy as np
q=yf.Ticker('QQQ').history(start='2003-01-01',end='2026-12-08',auto_adjust=True); q.index=q.index.tz_localize(None).normalize()
q['on']=np.log(q.Open/q.Close.shift()); q['rs']=np.log(q.Close/q.Open); q['cc']=np.log(q.Close/q.Close.shift())
q['hi252']=q.Close.rolling(252,min_periods=252).max()
s=q.loc['2004-01-01':].copy()
eps=[]; i=0; idx=s.index; C=s.Close.values
while i<len(s):
    if not np.isnan(s.hi252.iloc[i]) and C[i]<=0.90*s.hi252.iloc[i]:
        w=q.loc[:idx[i]].tail(252); peak_d=w.Close.idxmax(); peak=w.Close.max()
        j=i
        while j<len(s) and C[j]<peak: j+=1
        seg=s.loc[idx[i]:idx[min(j,len(s))-1]] if j>i else s.loc[idx[i]:idx[i]]
        trough_d=seg.Close.idxmin()
        if eps and peak_d<=eps[-1]['trough']:  # merge overlapping
            if s.Close[trough_d]<s.Close[eps[-1]['trough']]: eps[-1]['trough']=trough_d
        else: eps.append(dict(peak=peak_d,trough=trough_d))
        i=j+1 if j>i else i+1
    else: i+=1
rows=[]
for e in eps:
    w=q.loc[e['peak']:e['trough']].iloc[1:]
    if len(w)==0: continue
    fall=w.cc.sum(); rows.append(dict(peak=e['peak'].date(),trough=e['trough'].date(),sessions=len(w),fall_pct=(np.exp(fall)-1)*100,rs_share=w.rs.sum()/fall,on_share=w.on.sum()/fall))
t=pd.DataFrame(rows)
cur=t[t.peak.astype(str)>='2026-01-01']; past=t[t.peak.astype(str)<'2026-01-01']
pd.set_option('display.width',200); print(t.round(2).to_string()); print()
def share(a,b):
    w=q.loc[a:b].iloc[1:]; f=w.cc.sum(); return w.rs.sum()/f,(np.exp(f)-1)*100,len(w)
lo,hi=past.rs_share.quantile(.10),past.rs_share.quantile(.90)
print(f"past episodes (peak before 2026): n={len(past)}; regular-hours share of the fall median {past.rs_share.median()*100:.0f}%, 10th-90th pct {lo*100:.0f}% to {hi*100:.0f}%")
for b in ['2026-11-20','2026-12-07']:
    r,f,n=share('2026-10-06',b)
    lab='TOO FEW TO SAY' if len(past)<8 else ('UNUSUAL' if (r<lo or r>hi) else 'TYPICAL')
    pct=(past.rs_share<r).mean()*100
    print(f"current 2026-10-06 peak to {b}: fall {f:+.1f}% over {n} sessions, regular-hours share {r*100:.0f}% (overnight {100-r*100:.0f}%), percentile among past {pct:.0f} -> {lab}")
# 43-session windows
cc=q.cc.loc['2004':]; on=q.on.loc['2004':]; rs=q.rs.loc['2004':]
W=43; ccs=cc.rolling(W).sum(); ons=on.rolling(W).sum(); rss=rs.rolling(W).sum()
m=(np.exp(ccs)-1<=-0.10)&(ccs.index<'2026-10-07')
sh=(rss[m]/ccs[m])
r,f,n=share('2026-10-06','2026-12-07')
print(f"43-session windows since 2004 falling 10%+ (overlapping, n={m.sum()}): regular-hours share median {sh.median()*100:.0f}%, 10th-90th {sh.quantile(.1)*100:.0f}% to {sh.quantile(.9)*100:.0f}%; current 10/07-12/07 {r*100:.0f}% (percentile {(sh<r).mean()*100:.0f})")
