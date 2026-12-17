# Static parcel model, Seminole countywide and Volusia general funds, Amendment 3 ($150k then $250k non-school exemption).
# Usage, from a folder holding nal/sem and nal/vol (DOR 2026 final NAL rolls): python -I <this file> 5.3751 3.2007. CORAL 2026-12-17; results in 2026-12-17_property-tax-squeeze-and-condo-insurance.md
import sys, numpy as np, pandas as pd
VAC={"000","010","040","070","080","090"}
def load(p):
    c=["DOR_UC","JV","AV_NSD","TV_NSD","TAX_AUTH_CD","EXMPT_01","EXMPT_02"]
    d=pd.read_csv(p,usecols=c,dtype={"TAX_AUTH_CD":str,"DOR_UC":str},low_memory=False)
    for x in ["JV","AV_NSD","TV_NSD","EXMPT_01","EXMPT_02"]: d[x]=pd.to_numeric(d[x],errors="coerce").fillna(0)
    d["hs"]=d.EXMPT_01>0
    o=(d.AV_NSD-d.TV_NSD-d.EXMPT_01-d.EXMPT_02).clip(lower=0)
    for X in (150000,250000): d[f"t{X}"]=np.where(d.hs,(d.AV_NSD-o-X).clip(lower=0),d.TV_NSD)
    u=d.DOR_UC.fillna("").str.zfill(3); d["vac"]=u.isin(VAC); d["uc"]=u
    return d
def run(d,n,m):
    b0,b1,b2=d.TV_NSD.sum(),d.t150000.sum(),d.t250000.sum(); h,x=d[d.hs],d[~d.hs]
    print(f"\n{n}: mill {m} parcels {len(d):,} hs {len(h):,} ({len(h)/len(d):.1%}) base {b0/1e9:.2f}B levy {b0*m/1e9:.1f}M")
    print(f"  loss 2027 step {(b0-b1)*m/1e9:.1f}M ({1-b1/b0:.1%}); full {(b0-b2)*m/1e9:.1f}M ({1-b2/b0:.1%})")
    print(f"  mill to hold: 2027 {m*b0/b1:.4f}; full {m*b0/b2:.4f} (+{b0/b2-1:.0%}); cap 10")
    print(f"  homesteads with zero non-school taxable at 250k {(h.t250000==0).mean():.1%}; nonhs share of new base {x.t250000.sum()/b2:.1%} (now {x.TV_NSD.sum()/b0:.1%})")
    pay=d[~((~d.hs)&(d.TV_NSD==0))&~d.vac]; fee=(b0-b2)*m/1000/len(pay)
    sav=(h.TV_NSD-h.t250000)*m/1000
    print(f"  flat fee ${fee:,.0f} on {len(pay):,}; homestead median saving ${sav.median():,.0f}; worse off {(sav<fee).mean():.0%}")
    c=x[(x.uc=='004')&(x.TV_NSD>0)]; s=x[(x.uc=='001')&(x.TV_NSD>0)]
    r=m*b0/b2-m
    print(f"  non-homestead condo n {len(c):,} median tv ${c.TV_NSD.median():,.0f} rise ${c.TV_NSD.median()*r/1000:,.0f}; SF n {len(s):,} median ${s.TV_NSD.median():,.0f} rise ${s.TV_NSD.median()*r/1000:,.0f}")
if __name__=="__main__":
    import glob
    for k,ms in (("sem",[("Seminole countywide general fund",float(sys.argv[1]))]),("vol",[("Volusia general fund",float(sys.argv[2]))])):
        d=load(glob.glob(f"nal/{k}/**/*.csv",recursive=True)[0])
        for n,m in ms: run(d,n,m)
