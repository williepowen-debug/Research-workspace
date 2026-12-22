"""Why 12/02's 24-day 67%/38% differs from 12/22's 27-day 81.5%/25.9%."""
import io,contextlib,warnings; warnings.filterwarnings("ignore")
from pathlib import Path; import pandas as pd
P=Path(__file__).resolve().parent
g={"__file__":str(P/"base_rate.py")}
with contextlib.redirect_stdout(io.StringIO()): exec((P/"base_rate.py").read_text(),g)
df,fire,ps=g["df"],g["fire"],g["ps"]
o=pd.read_csv(P.parent.parent/"workbook/DIET_COILED_SPRING.csv",parse_dates=["date"]).set_index("date")
print("stored fires",len(o),"with NaN peak pct",o.fwd60_vix_peak_pct.isna().sum(),"| Cboe fires",int(fire.sum()))
v=g["rd"]("VIX"); v=v[v.index>="2006-06-01"]
def spike(d,k,inc):
    x=v[v.index<=d] if inc else v[v.index<d]
    return x.iloc[-k:].max()>=30
for inc in(0,1):
    for k in(20,25):
        m=pd.Series([spike(d,k,inc) for d in o.index],index=o.index)
        a=o.fwd60_vix_peak_pct[m]; b=o.fwd60_vix_peak_pct[~m]
        print("stored CSV, incl day",inc,"k",k,"post n",len(a),"nan",a.isna().sum(),">=15 %.0f >=50 %.0f med %.1f"%(100*(a>=15).mean(),100*(a>=50).mean(),a.median()),"| slow n",len(b),">=15 %.0f >=50 %.0f med %.1f"%(100*(b>=15).mean(),100*(b>=50).mean(),b.median()))
c=df[fire]
print("only stored:",[str(d.date()) for d in o.index.difference(c.index)]);print("only Cboe:",[str(d.date()) for d in c.index.difference(o.index)])
j=o.join(df[["pk"]],how="inner"); j["ps"]=ps.reindex(j.index); j["diff"]=(j.pk-j.fwd60_vix_peak_pct)
print(j[j.ps][["fwd60_vix_peak_pct","pk"]].round(1).to_string()); print("max |diff|",j["diff"].abs().max())
