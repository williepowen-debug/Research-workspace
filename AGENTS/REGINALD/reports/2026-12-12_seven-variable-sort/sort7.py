"""Will's 23:14 ET 12/12 instruction via PROME, Part B. Seven sorting variables FIXED BY PROME before any result was seen;
definitions written here before the run (23:1x ET 12/12):
 Sample: the 26 banks of workbook/NDFI_COHORT.tsv (9/30/2026 RSSDs). Bank-level Call Report, 9/30/2026, FFIEC CDR
   RetrieveFacsimile SDF (cached from the 22:58 ET pull; any missing bank fetched once, no retry). Prefix rule: RCFD (031
   consolidated) when present, else RCON; capital RCFA3792 (031) else RCOA3792 (041).
 (1) NIB share = RCON6631 / RCON2200 (domestic offices).
 (2) CRE / total capital = (construction F158+F159 + multifamily 1460 + non-owner-occupied nonfarm nonresidential F161
     + loans to finance CRE not secured by real estate 2746) / total capital 3792 (owner-occupied F160 excluded, as in the 2006 guidance).
 (3) Securities / assets = (HTM JJ34 + AFS fair value 1773) / total assets 2170.
 (4) Consumer / loans = RC-C item 6 (credit cards B538 + other revolving B539 + auto K137 + other consumer K207) / total loans 2122.
     Residential mortgages NOT counted as consumer.
 (5) Year-to-date price change 12/31/2025 close -> 11/27/2026 close, Yahoo unadjusted close, dividends not added.
 (6) Short interest % float at the 11/30 settlement where REGINALD, OZK, WAL or FLG already hold it: n=1 (OZK 17.4%, KB-OZK-286);
     NOT TESTABLE, reported as such.
 (7) Southeast/Florida flag (REGINALD's rule, fixed before the sort): 1 if the holding company is headquartered in FL, GA, SC,
     NC, AL, TN or MS: SSB (Winter Haven FL), SBCF (Stuart FL), BKU (Miami Lakes FL), AMTB (Coral Gables FL), TFC (Charlotte NC),
     RF (Birmingham AL), FHN (Memphis TN); all others 0 (VLY's Florida book and OZK's Southeast book do not count under this rule).
 Outcome: 11/27 -> 12/11 raw change and residual to KRE beta (daily log returns 8/04-11/30), Spearman, with and without HBAN."""
import sys, datetime as dt, numpy as np, pandas as pd, yfinance as yf
from scipy.stats import spearmanr
sys.path.insert(0,'/home/willi/Research-workspace/AGENTS/REGINALD/scripts')
import mi3_cohort_screen as m
OUT='/home/willi/Research-workspace/AGENTS/REGINALD/reports/2026-12-12_seven-variable-sort/'
SE={'SSB','SBCF','BKU','AMTB','TFC','RF','FHN'}
print("start",dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
nd=pd.read_csv('/home/willi/Research-workspace/AGENTS/REGINALD/workbook/NDFI_COHORT.tsv',sep='\t',comment='#')
nd=nd[nd.Quarter=='9/30/2026'][['Ticker','RSSD']]
u,t=m.creds(); rows=[]
def g(d,k):
    for p in ('RCFD','RCON'):
        if p+k in d: return d[p+k]
    return None
for tk,rssd in nd.itertuples(index=False):
    txt=m.facsimile(u,t,int(rssd),'9/30/2026')
    if not txt: print("FETCH FAILED",tk,"stop, no retry"); sys.exit(2)
    d=m.parse(txt)
    cap=d.get('RCFA3792') or d.get('RCOA3792')
    cre=[g(d,k) for k in ('F158','F159','1460','F161','2746')]
    cons=[g(d,k) for k in ('B538','B539','K137','K207')]
    rows.append({'Ticker':tk,
     'nib_pct':round(d['RCON6631']/d['RCON2200']*100,2),
     'cre_cap_pct':round(sum(x or 0 for x in cre)/cap*100,1) if cap else None,
     'sec_assets_pct':round(((g(d,'JJ34') or 0)+(g(d,'1773') or 0))/g(d,'2170')*100,2),
     'cons_loans_pct':round(sum(x or 0 for x in cons)/g(d,'2122')*100,2),
     'se_fl':1 if tk in SE else 0,
     'missing':','.join(k for k,v in zip(('F158','F159','1460','F161','2746','B538','B539','K137','K207'),cre+cons) if v is None)})
df=pd.DataFrame(rows).set_index('Ticker')
tick=list(df.index)+['KRE']
c=yf.download(tick,start='2025-12-20',end='2026-12-12',auto_adjust=False,progress=False)['Close']
c2=yf.download(tick,start='2026-08-01',end='2026-12-12',auto_adjust=False,progress=False)['Close']
df['ytd_to_1127_pct']=((c.loc['2026-11-27']/c.loc['2025-12-31']-1)*100).round(2)
lr=np.log(c2).diff(); est=lr.loc['2026-08-04':'2026-11-30']
rk=np.log(c2.loc['2026-12-11','KRE']/c2.loc['2026-11-27','KRE'])
for k in df.index:
    dd=est[[k,'KRE']].dropna(); b=np.polyfit(dd['KRE'],dd[k],1)[0]
    r=np.log(c2.loc['2026-12-11',k]/c2.loc['2026-11-27',k]); df.loc[k,'raw']=round((np.exp(r)-1)*100,2); df.loc[k,'res']=round((r-b*rk)*100,2)
df.to_csv(OUT+'sort7_data.tsv',sep='\t')
print(df.drop(columns='missing').sort_values('res').to_string()); print("missing:",df['missing'].to_dict())
for v in ['nib_pct','cre_cap_pct','sec_assets_pct','cons_loans_pct','ytd_to_1127_pct','se_fl']:
    for lab,dd in [('all',df),('exHBAN',df.drop('HBAN'))]:
        a=spearmanr(dd[v],dd.raw); b=spearmanr(dd[v],dd.res)
        print(f"{v:16s} {lab:6s} n={len(dd)} raw {a.statistic:+.2f} (p {a.pvalue:.2f}) | res {b.statistic:+.2f} (p {b.pvalue:.2f})")
