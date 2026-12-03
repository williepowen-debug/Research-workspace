import pandas as pd, numpy as np, sys
d=pd.read_csv(sys.argv[1]); d.columns=[c.strip().upper() for c in d.columns]
d['DATE']=pd.to_datetime(d['DATE']); v=d.set_index('DATE')['CLOSE']
v.loc[pd.Timestamp('2026-12-03')]=18.40  # vendor close TICK
print("last rows"); print(v.tail(12).round(2).to_string())
peak=v.loc['2026-11-20']; now=v.iloc[-1]
n=len(v.loc['2026-11-20':])-1
print(f"\npeak 11/20 {peak}, now {now}, sessions {n}, drop {now/peak-1:.1%}")
# 8-session % change distribution
ch=v/v.shift(8)-1
print("today 8-session change", round(ch.iloc[-1]*100,1), "pct rank", round((ch<ch.iloc[-1]).mean()*100,2))
# episodes: close >=35 then within 10 sessions falls >=45% (close-to-close from max close in window)
res=[]; i=0; vals=v.values; idx=v.index
last=None
for i in range(len(v)):
    if vals[i]>=35 and (last is None or i-last>40):
        # find peak within the next 10 sessions
        j=i+np.argmax(vals[i:i+10]); pk=vals[j]
        w=vals[j:j+9]
        if len(w)<9: continue
        mn=w.min(); k=j+np.argmin(w)
        res.append((idx[j].date(),pk,round(mn,2),round(mn/pk-1,3),k-j,
                    round(vals[k+21],2) if k+21<len(v) else None,
                    round(vals[k:k+63].max(),2) if k+63<len(v) else None))
        last=i
r=pd.DataFrame(res,columns=['peak_date','peak','min_next8','drop','sess','vix_+21','max_next63'])
print(r.to_string())
big=r[r['drop']<=-0.40]
print("\nspikes>=35 with >=40% fall inside 8 sessions:",len(big),"of",len(r))
print(big.to_string())
# historical: lowest close since peak; days under 20
