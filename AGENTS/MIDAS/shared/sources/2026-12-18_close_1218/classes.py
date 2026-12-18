"""WQ-451 daily classes 11/27 -> 12/17, copied from ../2026-12-15_close_1215/classes.py. Rule, beta and thresholds copied unchanged from
gold/sources/2026-11-27_backstop/grade.py. GLD close and tonnes PRIMARY issuer archive; real 10Y PRIMARY Treasury; S&P, VIX, DXY MIRROR (Yahoo).
Also: GLD trust lines, real and DXY outlook lines, PBoC November ounces. Run from the repo root."""
import sys, pathlib, pandas as pd
sys.path.insert(0, "FORGE/tools/market-data"); import fetch
P = pathlib.Path(__file__).resolve().parent; B, SD = -0.1526, 1.402
iss = pd.read_excel(P/'GLD_issuer_archive.xlsx', sheet_name='US GLD Historical Archive'); iss.columns = [str(c).strip() for c in iss.columns]
iss['Date'] = pd.to_datetime(iss['Date'], format='%d-%b-%Y', errors='coerce'); iss = iss.dropna(subset=['Date']).set_index('Date').sort_index()
px = pd.to_numeric(iss['Closing Price'], errors='coerce').dropna(); t = pd.to_numeric(iss['Tonnes of Gold'], errors='coerce')[px.index]
real = pd.concat([pd.read_csv(P/f, parse_dates=['Date']).set_index('Date')['10 YR'] for f in ('par_real_2026_archive.csv', 'par_real_current_month.csv')]).sort_index()
real = real[~real.index.duplicated(keep='last')]
h = fetch.price_history(['^GSPC', '^VIX', 'DX-Y.NYB'], days=90)
s = {k: pd.Series({pd.Timestamp(r['date'][:10]): r['close'] for r in h[k]['history']}) for k in h}
idx = list(px['2026-11-25':].index); rows = []
for a, b in zip(idx, idx[1:]):
    gl = 100*(px[b]/px[a]-1); dr = round(100*(real[b]-real[a])); e = gl-B*dr; dt = round(t[b]-t[a], 2)
    sp = 100*(s['^GSPC'][b]/s['^GSPC'][a]-1); dv = s['^VIX'][b]-s['^VIX'][a]; dx = 100*(s['DX-Y.NYB'][b]/s['DX-Y.NYB'][a]-1); st = bool(sp <= -1 or dv >= 2)
    if abs(e) <= SD: k = 'RATE'
    elif e < -SD and st and dt < 0: k = 'LIQUIDATION'
    elif e > SD and st and dx > -0.20: k = 'HAVEN' + ('' if dt > 0 else ' (tonnes not up)')
    elif e > SD and not st and dx <= -0.20: k = 'DE-DOLLAR proxy'
    else: k = 'UNEXPLAINED-' + ('DOWN' if e < 0 else 'UP')
    rows.append(dict(date=str(b.date()), gld=px[b], gld_pct=round(gl, 2), tonnes=t[b], d_t=dt, real=real[b], d_bp=dr, e=round(e, 2), spx=round(sp, 2), dvix=round(dv, 2), dxy_pct=round(dx, 2), stress=st, cls=k))
df = pd.DataFrame(rows); df.to_csv(P/'classes.csv', index=False); print(df.to_string(index=False))
print('trust last', t.index[-1].date(), t.iloc[-1], '| vs 1,035.70 line', round(t.iloc[-1]-1035.70, 2), '| vs MIDAS-18 line 1,045.64', round(t.iloc[-1]-1045.64, 2), '| max since 11/20', t['2026-11-20':].max())
r = real['2026-11-27':]; print('real 10Y prints >= 3.00 since 11/27', int((r >= 3).sum()), 'max', r.max(), r.idxmax().date(), '| last', r.index[-1].date(), r.iloc[-1])
d = s['DX-Y.NYB']['2026-11-27':]; print('DXY max since 11/27', round(d.max(), 2), '| last', d.index[-1].date(), round(d.iloc[-1], 2))
print('PBoC Nov 78.94 vs Oct 78.30 Moz (SAFE table): +', round(0.64*31.1034768, 2), 't')
