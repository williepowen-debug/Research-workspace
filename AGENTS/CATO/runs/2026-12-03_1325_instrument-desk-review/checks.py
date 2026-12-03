"""Bounded review calculations on saved inputs; no owner writes or live pulls.

Post-result diagnostics, not newly pre-registered trading tests.
Run from repo root with .venv/bin/python and capture stdout beside this file.
"""
from pathlib import Path
import hashlib
import json
import xml.etree.ElementTree as ET
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[4]
inputs = {}

def read(rel):
    path = ROOT / rel
    inputs[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
    return pd.read_csv(path, index_col=0, parse_dates=True)

qroot = 'AGENTS/QUBE/collection/2026-12-02_A1_price-history/sources/'
ndx = read(qroot + 'yahoo_NDX.csv')['Close'].dropna()
fred = read(qroot + 'fred_NASDAQ100.csv')['NASDAQ100'].dropna()
qqq = read(qroot + 'yahoo_QQQ.csv')['Adj Close'].dropna()
joined = pd.concat({'Yahoo_NDX': ndx, 'FRED_NDX': fred, 'QQQ_adj': qqq}, axis=1, sort=True).dropna()
rets = joined.pct_change(fill_method=None) * 100
print('QQQ / index discrepancies, saved data (percentage points of daily return):')
for era, start, end in [('1999–2003', '1999-01-01', '2003-12-31'), ('2004+', '2004-01-01', '2026-12-02')]:
    r = rets.loc[start:end]
    for index in ['Yahoo_NDX', 'FRED_NDX']:
        gap = (r[index] - r.QQQ_adj).abs()
        print(era, index, 'n', gap.count(), 'mean', round(gap.mean(), 4), 'max', round(gap.max(), 4), '>1pp', int((gap > 1).sum()))
early = rets.loc['1999':'2003'].copy()
early['gap'] = (early.Yahoo_NDX - early.QQQ_adj).abs()
print('Largest five Yahoo-index/ETF daily gaps:')
print(early.nlargest(5, 'gap').round(4).to_string())
# Independent published month ends: January 2004 QQQ prospectus, SEC 497,
# d13920.txt, lines 4089–4100. This validates only these twelve index levels.
official_2003 = [983.05, 1009.74, 1018.66, 1106.06, 1197.89, 1201.69,
                 1276.94, 1341.20, 1303.70, 1416.39, 1424.25, 1467.92]
print('2003 month-end checks vs contemporary SEC prospectus (percentage level error):')
for label, series in [('Yahoo', ndx), ('FRED', fred)]:
    month = series.loc['2003'].groupby(series.loc['2003'].index.month).last()
    error = (month.to_numpy() / official_2003 - 1) * 100
    print(label, 'max_abs', round(float(abs(error).max()), 6), 'errors', np.round(error, 4).tolist())

def episode_ids(ids, gap):
    result = []
    for i in ids:
        if not result or i - result[-1] > gap:
            result.append(i)
    return np.array(result, dtype=int)

print('Q8 reproduction / source and era diagnostics; horizon 30, threshold 650/666.26; NO forecast revision:')
for source, c in [('Yahoo', ndx), ('FRED', fred)]:
    values = c.to_numpy()
    dd = c / c.cummax() - 1
    eligible = (c.index >= '1987-01-01') & (np.arange(len(c)) + 63 < len(c))
    for era, mask in [('ex1999-2003', ~((c.index >= '1999-01-01') & (c.index <= '2003-12-31'))), ('all', np.ones(len(c), dtype=bool))]:
        ids = np.flatnonzero(eligible & mask & (dd > -.15) & (dd <= -.10))
        for sample, selected in [('days', ids), ('gap20', episode_ids(ids, 20)), ('gap63', episode_ids(ids, 63))]:
            won = values[selected + 30] / values[selected] >= 650 / 666.26
            print(source, era, sample, 'n', len(selected), 'successes', int(won.sum()), 'rate', round(100 * won.mean(), 2))

krel = 'AGENTS/KREW/collection/volatility/source/KRE_ohlc.csv'
p = read(krel)
r = ((p.Close + p.Dividends) / p.Close.shift(1) - 1).dropna()
rv = r.rolling(21).std() * np.sqrt(252) * 100
print('KRE RV21 latest:', rv.tail(2).to_dict(), 'shifted last value:', rv.shift(1).iloc[-1])
overnight = ((p.Open + p.Dividends) / p.Close.shift(1) - 1).dropna()
session = (p.Close / p.Open - 1).reindex(overnight.index)
print('KRE overnight/session reproduction, gross, no execution or financing assumptions:')
for label, start, end in [('ALL', '2006-01-01', '2026-12-02'), ('2006-2015', '2006-01-01', '2015-12-31'), ('2016-2026', '2016-01-01', '2026-12-02')]:
    a, b = overnight.loc[start:end], session.loc[start:end]
    print(label, 'n', len(a), 'overnight cumulative pct', 100*((1+a).prod()-1), 'session cumulative pct', 100*((1+b).prod()-1), 'overnight mean log bps/day', np.log1p(a).mean()*10000)
year_night = overnight.groupby(overnight.index.year).apply(lambda x: (1+x).prod()-1)
year_day = session.groupby(session.index.year).apply(lambda x: (1+x).prod()-1)
print('KRE calendar years overnight > session', int((year_night > year_day).sum()), 'of', len(year_night))
case_rel = 'AGENTS/KREW/collection/studies/2026-12-03_Q11/cases.csv'
case_path = ROOT / case_rel
inputs[case_rel] = hashlib.sha256(case_path.read_bytes()).hexdigest()
cases = pd.read_csv(case_path, parse_dates=['day'])
calm = cases[cases.arm == 'CALM-DOWN']
print('Q11 independently summarize saved cases:')
print('\n'.join(line.rstrip() for line in cases.groupby(['arm', 'period']).rv21.agg(['count', 'median']).to_string().splitlines()))
print('CALM-DOWN n', len(calm), 'complete', calm.rv21.count(), 'above34', int((calm.rv21 > 34).sum()), 'median', calm.rv21.median())
drift = cases[cases.arm == 'CALM-DRIFT'].sort_values('day')
locations = r.index.get_indexer(drift.day)
print('CALM-DRIFT adjacent anchors within 21 sessions:', int((np.diff(locations) <= 21).sum()), 'of', len(drift)-1)
recomputed = []
for row in cases.itertuples():
    loc = r.index.get_loc(row.day)
    future = r.iloc[loc+1:loc+22]
    recomputed.append(future.std()*np.sqrt(252)*100 if len(future)==21 else np.nan)
print('Max absolute Q11 saved-vs-recomputed forward RV error:', np.nanmax(np.abs(np.array(recomputed)-cases.rv21)))

print('KRE concentration independently extracted from saved SEC N-PORT XML:')
folder = ROOT / 'AGENTS/KREW/collection/rebalance/2026-12-18/source/nport'
for path in sorted(folder.glob('nport_*.xml')):
    if not any(d in path.name for d in ['2024-09-30', '2026-09-30']):
        continue
    inputs[str(path.relative_to(ROOT))] = hashlib.sha256(path.read_bytes()).hexdigest()
    tree = ET.fromstring(path.read_bytes())
    weights = []
    for element in tree.iter():
        if element.tag.split('}')[-1] == 'invstOrSec':
            fields = {e.tag.split('}')[-1]: e.text for e in element.iter()}
            if fields.get('assetCat') == 'EC':
                weights.append(float(fields['pctVal']))
    w = np.array(weights)
    print(path.name, 'equities',len(w),'sum_pct',w.sum(),'max_pct',w.max(),'top10_pct',sum(sorted(w)[-10:]),'effective_names',1 / sum((w/w.sum())**2))
print('INPUT_SHA256', json.dumps(inputs, sort_keys=True))
