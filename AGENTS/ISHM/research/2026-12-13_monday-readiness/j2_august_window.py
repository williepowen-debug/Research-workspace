"""J2 base-rate sample: fill the August 2026 forward window (2026-12-13).
Reads the 2026-11-16 sample unchanged; fills hy_forward_3m_bp for 2026-08 from the
FRED ICE BofA US High Yield OAS (BAMLH0A0HYM2, latest-revised, FRED API via
FORGE/tools/market-data/fetch.py, pulled 2026-12-13; November 2026 complete, 21 obs).
No Cass month is added: November Cass publishes Monday 2026-12-14 (page 404 tonight).
Also checks that the API's monthly means reproduce the sample's hy_oas_pct column."""
from pathlib import Path
import pandas as pd, json
H=Path(__file__).resolve().parent
old=pd.read_csv(H.parent/'2026-11-16_due-rows/J2_monthly_sample_2026-11-16.csv',index_col=0,parse_dates=True)
r=json.load(open(H/'sources/BAMLH0A0HYM2_api.json'))
s=pd.Series({pd.Timestamp(o['date']):float(o['value']) for o in r}).sort_index()
m=s.resample('MS').mean()
chk={str(d.date()):round(abs(m[d]-old.at[d,'hy_oas_pct'])*100,6) for d in old.index if d in m.index and d>=pd.Timestamp('2026-04-01')}
new=old.copy(); filled=[]
last_complete=pd.Timestamp('2026-11-01')
for d in new.index:
    tgt=d+pd.DateOffset(months=3)
    if pd.isna(new.at[d,'hy_forward_3m_bp']) and tgt<=last_complete:
        new.at[d,'hy_forward_3m_bp']=(m[tgt]-new.at[d,'hy_oas_pct'])*100; filled.append(str(d.date()))
new.to_csv(H/'J2_monthly_sample_2026-12-13.csv',float_format='%.9f')
res=[]
for w in ['hy_change_3m_bp','hy_forward_3m_bp']:
  for f in ['freight_down','three_down']:
    q=new[new[f].astype(str)=='True'].dropna(subset=[w])
    for bar in [0,25,50]:
      res.append({'window':w,'freight':f,'cut_bp':bar,'count':int((q[w]<=bar).sum()),'den':len(q)})
out={'filled_forward_windows':filled,'aug_2026_forward_3m_bp':float(new.at[pd.Timestamp('2026-08-01'),'hy_forward_3m_bp']),
     'aug_freight_down':bool(str(new.at[pd.Timestamp('2026-08-01'),'freight_down'])=='True'),
     'nov_2026_hy_mean_pct':float(m[last_complete]),'nov_obs':int(s['2026-11'].count()),
     'dec_2026_to_date_mean_pct':float(m[pd.Timestamp('2026-12-01')]),'dec_obs':int(s['2026-12'].count()),'last_obs':[str(s.index[-1].date()),float(s.iloc[-1])],
     'reconcile_api_vs_sample_bp_absdiff_apr_oct':chk,'results':res}
(H/'J2_BASE_RATES_2026-12-13.json').write_text(json.dumps(out,indent=2,default=str)); print(json.dumps(out,indent=1,default=str))
