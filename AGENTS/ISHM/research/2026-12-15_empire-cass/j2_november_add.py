"""J2 base-rate sample: add the November 2026 Cass month (2026-12-15).
Reads the 2026-12-13 sample unchanged; appends November 2026 from the Cass publisher
XLSX (Last-Modified 2026-12-14 13:54 GMT) and the FRED HY OAS API pull of 2026-12-13
(November complete, 21 obs). No forward window matures (September needs December complete)."""
from pathlib import Path
import pandas as pd, openpyxl, json
H=Path(__file__).resolve().parent; P=H.parent/'2026-12-13_monday-readiness'
old=pd.read_csv(P/'J2_monthly_sample_2026-12-13.csv',index_col=0,parse_dates=True)
s=pd.Series({pd.Timestamp(o['date']):float(o['value']) for o in json.load(open(P/'sources/BAMLH0A0HYM2_api.json'))}).sort_index()
m=s.resample('MS').mean()
ws=openpyxl.load_workbook(H/'sources/cass_historical_1215.xlsx',data_only=True)['Freight Index-Shipments']
cass={pd.Timestamp(r[1]):r[2] for r in ws.iter_rows(values_only=True) if r[1] is not None and hasattr(r[1],'year')}
n=pd.Timestamp('2026-11-01'); ago=pd.DateOffset(years=1); c0=old.columns[0]
chk=[abs((cass[d]/cass[d-ago]-1)*100-old.at[d,c0]) for d in old.index if d in cass and d-ago in cass]
yoy=(cass[n]/cass[n-ago]-1)*100
new=old.copy(); row={c:float('nan') for c in old.columns}
row[c0]=yoy; row['hy_oas_pct']=m[n]; row['hy_change_3m_bp']=(m[n]-m[pd.Timestamp('2026-08-01')])*100
row['freight_down']=bool(yoy<0)
row['three_down']=all(v<0 for v in [old.at[pd.Timestamp(x),c0] for x in ['2026-09-01','2026-10-01']]+[yoy])
new=pd.concat([new.astype(object),pd.DataFrame([row],index=pd.DatetimeIndex([n],name=old.index.name),dtype=object)])
new.to_csv(H/'J2_monthly_sample_2026-12-15.csv',float_format='%.9f')
res=[]
for w in ['hy_change_3m_bp','hy_forward_3m_bp']:
  for f in ['freight_down','three_down']:
    q=new[new[f].astype(str)=='True'].dropna(subset=[w])
    for bar in [0,25,50]: res.append({'window':w,'freight':f,'cut_bp':bar,'count':int((q[w].astype(float)<=bar).sum()),'den':len(q)})
out={'added_month':'2026-11','cass_nov26':cass[n],'cass_nov25':cass[n-ago],'cass_yoy_pct':yoy,'hy_nov_mean_pct':float(m[n]),'hy_trailing_3m_bp':row['hy_change_3m_bp'],
 'cass_revision_check':{'months':len(chk),'max_abs_diff_pp':max(chk)},'results':res}
(H/'J2_BASE_RATES_2026-12-15.json').write_text(json.dumps(out,indent=2)); print(json.dumps(out))
