"""STRICT/DIET fires vs no-signal days: 60-session forward VIX closing peak. Cboe History, joint calendar."""
import pandas as pd, numpy as np
from pathlib import Path
P=Path(__file__).parent
def rd(n):
    d=pd.read_csv(P/f"{n}.csv"); d.columns=[c.strip().upper() for c in d.columns]
    c="CLOSE" if "CLOSE" in d else d.columns[-1]
    return pd.Series(pd.to_numeric(d[c],errors="coerce").values,index=pd.to_datetime(d[d.columns[0]]),name=n)
df=pd.concat([rd(n) for n in("VIX","VVIX","SKEW")],axis=1).dropna().loc["2007-01-01":]
for n in("VIX","VVIX","SKEW"): df["d"+n]=df[n]-df[n].shift(20)
s=(df.dSKEW>=10)&(df.dVIX<=-5)&(df.dVVIX<=-15)
di=(df.dSKEW>=10)&(df.dVIX<=-2)&(df.dVVIX<=-10)
fire=s|di
v=df.VIX.values;n=len(v)
pk=np.array([v[i+1:i+61].max()/v[i]-1 if i+60<n else np.nan for i in range(n)])
df["pk"]=pk*100
ps=df.VIX.shift(1).rolling(25).max()>=30
ok=df.pk.notna()&df.dSKEW.notna()
def eps(ix):
    e=[]
    for d in ix:
        if e and (d-e[-1][-1]).days<=21*1.5:e[-1].append(d)
        else:e.append([d])
    return e
def row(l,m):
    x=df[m&ok]; 
    if not len(x):print(l,"n=0");return
    first=x.loc[[e[0] for e in eps(x.index)]]
    print(f"{l:58s} n={len(x):5d} >=15 {100*(x.pk>=15).mean():5.1f}% >=30 {100*(x.pk>=30).mean():5.1f}% >=50 {100*(x.pk>=50).mean():5.1f}% med {x.pk.median():5.1f} | clusters {len(first):3d} first-day >=15 {100*(first.pk>=15).mean():4.0f}% >=50 {100*(first.pk>=50).mean():4.0f}%")
print("rows",n,df.index[0].date(),df.index[-1].date()); print("last:",df.iloc[-1].round(2).to_dict(),"STRICT",bool(s.iloc[-1]),"post-spike",bool(ps.iloc[-1]))
b=df.VIX.between(15,19)
row("FIRE all",fire);row("FIRE STRICT",s);row("FIRE slow build",fire&~ps);row("FIRE post-spike",fire&ps);row("FIRE STRICT post-spike",s&ps);row("FIRE post-spike, VIX 15-19",fire&ps&b)
row("NO SIGNAL all",~fire);row("NO SIGNAL VIX 16-18",~fire&df.VIX.between(16,18));row("NO SIGNAL slow (no post-spike)",~fire&~ps)
row("NO SIGNAL post-spike",~fire&ps);row("NO SIGNAL post-spike, VIX 15-19",~fire&ps&b)
legs=(df.dVIX<=-5)&(df.dVVIX<=-15)
row("VIX+VVIX legs met, SKEW leg NOT",legs&(df.dSKEW<10));row("  same, post-spike",legs&(df.dSKEW<10)&ps);row("  same, post-spike, VIX 15-19",legs&(df.dSKEW<10)&ps&b)
print("post-spike fire clusters:",[(str(e[0].date()),len(e),round(df.pk[e[0]],1)) for e in eps(df[fire&ps&ok].index)])
