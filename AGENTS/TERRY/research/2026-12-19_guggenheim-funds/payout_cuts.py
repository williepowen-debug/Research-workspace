import yfinance as yf, pandas as pd, numpy as np
T="GOF GUG GBAB PDI PTY PDO PCN PCM PHK PFL PFN PGP RCS PAXS DSL DBL ARDC HYT BIT BGT FRA BTZ EHI HIX HIO HYI WDI EVV ETG EFT EFR JFR JQC JPC NCV NCZ ZTR AWP AGD IGD IHD FAX FTF FCO FTHY FSD HFRO KIO TSI MCR MMT MIN CIF EDF EDD EMD MSD GHY ISD BGB BGX BSL VVR VLT OXLC ECC EIC CLM CRF GGN GAB GLU GUT RVT SRV FOF RNP RQI UTF NHS SPE TEAF THW ASGI ACP AOD AVK CHI CHY CHW CGO CSQ BRW SABA".split()
d=yf.download(T+["HYG"],start="2010-01-01",auto_adjust=False,actions=True,progress=False,threads=4)
C,V=d["Close"],d["Dividends"]; have=[t for t in T if C[t].notna().sum()>250]; print("funds with bars",len(have),"of",len(T),"missing",sorted(set(T)-set(have)))
E=[]
for t in have:
    v=V[t].fillna(0); v=v[v>0]; c=C[t].dropna()
    for i in range(4,len(v)-1):
        pr=v.iloc[i-4:i]; gap=(v.index[i]-v.index[i-1]).days
        if pr.max()/pr.min()>1.03 or gap>45 or (v.index[i-1]-v.index[i-4]).days>110: continue
        ch=v.iloc[i]/pr.iloc[-1]-1
        if ch<=-.15 and abs(v.iloc[i+1]/v.iloc[i]-1)<.05:
            k=c.index.searchsorted(v.index[i])
            if k<25 or k+126>=len(c): continue
            h=C["HYG"].reindex(c.index).ffill()
            tr=lambda a,b:(c.iloc[b]+v[(v.index>c.index[a])&(v.index<=c.index[b])].sum())/c.iloc[a]-1
            E.append((t,v.index[i].date(),round(ch*100),*(round(x*100,1) for x in(tr(k-20,k+5),tr(k+5,k+63),tr(k+5,k+126),h.iloc[k+126]/h.iloc[k+5]-1 if h.iloc[k+5]==h.iloc[k+5] else np.nan))))
E=pd.DataFrame(E,columns="fund ex cut% ann_20before_to_5after next_3m next_6m HYGpx_6m".split()); print(E.to_string())
E["q"]=pd.PeriodIndex(pd.to_datetime(E.ex),freq="Q")
print("n",len(E),"funds",E.fund.nunique(),"separate quarters",E.q.nunique()); n=E.select_dtypes("number"); print(n.describe().round(1).to_string()); print("share positive",(n>0).mean().round(2).to_dict()); print("cuts<=-30:\n",n[n["cut%"]<=-30].describe().round(1).to_string())
