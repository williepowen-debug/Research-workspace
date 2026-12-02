# BRENT 2026-12-02: vendor one-minute bars (yfinance, about 10 min behind; NOT settles) around the WPSR release.
# Usage (repo root): .venv/bin/python3 -I AGENTS/BRENT/research/2026-12-02_eia-wk1127/prices.py <tag>
import json, sys, os, datetime as dt
import yfinance as yf
OUT = os.path.dirname(os.path.abspath(__file__))
tag = sys.argv[1] if len(sys.argv) > 1 else 'p1'
syms = ['BZG27.NYM', 'BZH27.NYM', 'BZJ27.NYM', 'CLF27.NYM', 'CLG27.NYM', 'HOF27.NYM', 'RBF27.NYM', 'BZ=F', 'CL=F']
res = {'pulled_at': dt.datetime.now().astimezone().isoformat(), 'rows': {}}
for s in syms:
    try:
        t = yf.Ticker(s)
        h = t.history(period='1d', interval='1m', prepost=True)
        h.index = h.index.tz_convert('America/New_York')
        d = t.history(period='5d', interval='1d')
        bars = {i.strftime('%H:%M'): [round(float(r.Close), 4), int(r.Volume)] for i, r in h.iterrows() if '10:20' <= i.strftime('%H:%M') <= '10:59'}
        res['rows'][s] = {'last_bar': h.index[-1].strftime('%Y-%m-%d %H:%M') if len(h) else None,
                          'last': round(float(h.Close.iloc[-1]), 4) if len(h) else None,
                          'daily': [[str(i.date()), round(float(r.Close), 4)] for i, r in d.iterrows()][-3:],
                          'bars_1020_1059': bars}
    except Exception as e:
        res['rows'][s] = {'error': repr(e)}
json.dump(res, open(os.path.join(OUT, f'prices_{tag}.json'), 'w'), indent=1)
for s, r in res['rows'].items():
    b = r.get('bars_1020_1059', {})
    pick = {k: b[k][0] for k in ('10:25', '10:29', '10:30', '10:31', '10:35', '10:40') if k in b}
    print(s, 'last', r.get('last_bar'), r.get('last'), 'daily', r.get('daily'), pick)
