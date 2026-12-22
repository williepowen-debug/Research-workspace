"""NEXUS 2026-12-22 (DOCKET L554). Does the December yield rise move with oil or with stocks?
Inputs: FRED DGS2/DGS10/DFII10/T10YIE via FORGE fetch.py; Treasury par and real CSV for 12/21 (typed below);
BZG27 and S&P 500 vendor daily closes (yfinance). Descriptive, small sample, window chosen after seeing the bank fall.
Run: .venv/bin/python AGENTS/NEXUS/research/2026-12-22_L554/oil_yield_link.py  (repo root)"""
import re, subprocess, numpy as np, pandas as pd, yfinance as yf
def fred(s, n=80):
    t = subprocess.run(['python3', 'FORGE/tools/market-data/fetch.py', 'fred', s, '--periods', str(n)], capture_output=True, text=True).stdout
    return pd.Series({pd.Timestamp(d): float(v.replace(',', '')) for v, d in re.findall(r'([0-9,.]+) \((20[0-9-]+)\)', t)}).sort_index()
f = pd.DataFrame({s: fred(s) for s in ['DGS2', 'DGS10', 'DFII10', 'T10YIE']})
f.loc[pd.Timestamp('2026-12-21'), ['DGS2', 'DGS10', 'DFII10']] = [4.86, 5.02, 2.87]  # Treasury CSV, read 08:16 ET 12/22
f = f.loc[:'2026-12-21']
p = yf.download(['BZG27.NYM', '^GSPC'], start='2026-09-14', end='2026-12-22', progress=False, auto_adjust=False)['Close']
x = pd.DataFrame({k: f[k].diff() * 100 for k in ['DGS2', 'DGS10', 'DFII10']})
x['breakeven_residual'] = x.DGS10 - x.DFII10
x['brent'] = np.log(p['BZG27.NYM']).diff() * 100
x['spx'] = np.log(p['^GSPC']).diff() * 100
x = x.dropna()
ys = ['DGS2', 'DGS10', 'DFII10', 'breakeven_residual']
for a, b, drop in [('2026-09-16', '2026-10-31', []), ('2026-11-01', '2026-11-26', []), ('2026-11-27', '2026-12-21', []),
                   ('2026-11-27', '2026-12-21', ['2026-12-01', '2026-12-11', '2026-12-16', '2026-12-17'])]:
    q = x.loc[a:b].drop([pd.Timestamp(i) for i in drop])
    print(a, b, 'n', len(q), 'dropped', drop, 'corr with Brent', {k: round(q.brent.corr(q[k]), 2) for k in ys + ['spx']}, '| S&P with 10Y', round(q.spx.corr(q.DGS10), 2))
q = x.loc['2026-11-27':'2026-12-21']
for y in ys:
    X = np.column_stack([np.ones(len(q)), q.brent, q.spx]); b = np.linalg.lstsq(X, q[y], rcond=None)[0]; e = q[y] - X @ b
    se = np.sqrt(np.diag(e @ e / (len(q) - 3) * np.linalg.inv(X.T @ X)))
    print(y, 'bp per +1% Brent', round(b[1], 2), 't', round(b[1] / se[1], 1), '| bp per +1% S&P', round(b[2], 2), 't', round(b[2] / se[2], 1))
print(x.loc['2026-12-15':].round(2).to_string())
