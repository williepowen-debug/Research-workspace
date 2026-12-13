"""PROME 12/12 fourth ask: 9/30/2026 uninsured-deposit share for the 26 banks of NDFI_COHORT.tsv, then the two sorts.
uninsured_pct = RC-O Memo 2 RCON5597 / RC 13.a RCON2200 (domestic offices, RC-O basis; same formula as wq318_funding_baseline.py).
One pass of FFIEC CDR RetrieveFacsimile requests (one per bank) on the existing token; stops at the FIRST failure, no retry."""
import sys, datetime as dt, numpy as np, pandas as pd, yfinance as yf
from scipy.stats import spearmanr
sys.path.insert(0, '/home/willi/Research-workspace/AGENTS/REGINALD/scripts')
import mi3_cohort_screen as m
OUT='/home/willi/Research-workspace/AGENTS/REGINALD/reports/2026-12-12_funding-trust-sort/'
print("start", dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
nd=pd.read_csv('/home/willi/Research-workspace/AGENTS/REGINALD/workbook/NDFI_COHORT.tsv',sep='\t',comment='#')
nd=nd[nd.Quarter=='9/30/2026'][['Ticker','RSSD']]
u,t=m.creds(); rows=[]
for tk,rssd in nd.itertuples(index=False):
    txt=m.facsimile(u,t,int(rssd),'9/30/2026')
    if not txt:
        print(f"FETCH FAILED {tk} RSSD {rssd}: stopping, no retry"); pd.DataFrame(rows).to_csv(OUT+'uninsured_2026Q3_partial.tsv',sep='\t',index=False); sys.exit(2)
    d=m.parse(txt); un=d.get('RCON5597'); dep=d.get('RCON2200')
    rows.append({'Ticker':tk,'RSSD':int(rssd),'RCON5597_K':un,'RCON2200_K':dep,'uninsured_pct':round(un/dep*100,2) if (un is not None and dep) else None})
df=pd.DataFrame(rows); df.to_csv(OUT+'uninsured_2026Q3.tsv',sep='\t',index=False)
print("pulled", len(df), "banks; end", dt.datetime.now().strftime("%H:%M:%S")); print(df.to_string(index=False))
x=df.dropna().set_index('Ticker')['uninsured_pct']
tick=list(x.index)+['KRE']
c=yf.download(tick,start='2026-08-01',end='2026-12-12',auto_adjust=False,progress=False)['Close']
lr=np.log(c).diff(); est=lr.loc['2026-08-04':'2026-11-30']; raw={}; res={}
rk=np.log(c.loc['2026-12-11','KRE']/c.loc['2026-11-27','KRE'])
for k in x.index:
    dd=est[[k,'KRE']].dropna(); b=np.polyfit(dd['KRE'],dd[k],1)[0]
    r=np.log(c.loc['2026-12-11',k]/c.loc['2026-11-27',k]); raw[k]=(np.exp(r)-1)*100; res[k]=(r-b*rk)*100
for lab,names in [('all',list(x.index)),('ex-HBAN',[k for k in x.index if k!='HBAN'])]:
    a=spearmanr([x[k] for k in names],[raw[k] for k in names]); b=spearmanr([x[k] for k in names],[res[k] for k in names])
    print(f"{lab}: n={len(names)} raw rho {a.statistic:+.2f} (p {a.pvalue:.2f}) | KRE-beta residual rho {b.statistic:+.2f} (p {b.pvalue:.2f})")
print(pd.DataFrame({'unins':x,'raw':pd.Series(raw),'res':pd.Series(res)}).sort_values('res').round(2).to_string())
