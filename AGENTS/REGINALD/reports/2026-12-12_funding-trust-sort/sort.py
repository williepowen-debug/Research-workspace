"""PROME 12/12 third follow-up: does the 11/27-12/11 fall sort by uninsured-deposit share or by size?
Existing data only: uninsured share = workbook/FUNDING_COHORT_2026Q2.tsv (RC-O Memo 2 RCON5597 / RCON2200, 6/30/2026, 6 banks);
size (my 14) = workbook/AOCI_COHORT_2026Q2.tsv column ta (bank-level total assets, 6/30/2026, $K);
size (26) = workbook/NDFI_COHORT.tsv TotalLoans_K at 9/30/2026 (log loans as size proxy).
Residual = 11/27->12/11 log return minus beta * KRE log return, beta from daily log returns 8/04-11/30."""
import datetime as dt, numpy as np, pandas as pd, yfinance as yf
from scipy.stats import spearmanr
W='/home/willi/Research-workspace/AGENTS/REGINALD/workbook/'
print("pulled", dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
def rd(f): return pd.read_csv(W+f, sep='\t', comment='#')
fu=rd('FUNDING_COHORT_2026Q2.tsv'); fu=fu[fu.Quarter=='6/30/2026'].set_index('Ticker')['uninsured_pct'].astype(float)
ao=rd('AOCI_COHORT_2026Q2.tsv').set_index('tk')['ta'].astype(float)
nd=rd('NDFI_COHORT.tsv'); nd=nd[nd.Quarter=='9/30/2026'].set_index('Ticker')['TotalLoans_K'].astype(float)
tick=sorted(set(ao.index)|set(nd.index)|{'KRE'})
c=yf.download(tick,start='2026-08-01',end='2026-12-12',auto_adjust=False,progress=False)['Close']
lr=np.log(c).diff(); est=lr.loc['2026-08-04':'2026-11-30']
raw={};res={}
for t in tick:
    if t=='KRE' or c[t].isna().all(): continue
    d=est[[t,'KRE']].dropna(); b=np.polyfit(d['KRE'],d[t],1)[0]
    r=np.log(c.loc['2026-12-11',t]/c.loc['2026-11-27',t]); rk=np.log(c.loc['2026-12-11','KRE']/c.loc['2026-11-27','KRE'])
    raw[t]=(np.exp(r)-1)*100; res[t]=(r-b*rk)*100
def test(name,x):
    n=[k for k in x.index if k in raw]
    a=spearmanr([x[k] for k in n],[raw[k] for k in n]); b=spearmanr([x[k] for k in n],[res[k] for k in n])
    print(f"{name}: n={len(n)} raw rho {a.statistic:+.2f} (p {a.pvalue:.2f}) | KRE-beta residual rho {b.statistic:+.2f} (p {b.pvalue:.2f})")
    df=pd.DataFrame({'x':[x[k] for k in n],'raw':[raw[k] for k in n],'res':[res[k] for k in n]},index=n).sort_values('res')
    print(df.round(2).to_string())
test("uninsured % (6/30/26, 6 banks)", fu)
test("log total assets (my 14, 6/30/26)", np.log(ao))
test("log total loans (NDFI 26, 9/30/26)", np.log(nd))
