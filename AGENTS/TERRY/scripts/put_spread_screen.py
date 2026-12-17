"""put_spread_screen.py: price put debit spreads across many names and show what each would have returned, one history basis per table.
Read-only, $0, no order. It ranks PRICE against past moves. It holds no view, reads no news, and does not choose the names.

Live:    .venv/bin/python AGENTS/TERRY/scripts/put_spread_screen.py QQQ,SPY,NVDA --expiries 2027-01-15,2027-02-19 [--cap 500] [--out all.tsv]
Replay:  .venv/bin/python AGENTS/TERRY/scripts/put_spread_screen.py --replay saved.tsv --asof 2026-12-17     (saved quotes, no option fetch)

SPREAD RULES: long strike 0 to --otm % under spot; width --min-width to --max-width % of spot; natural (ask long minus bid short) x100 + $1.30 <= --cap;
each leg two-sided, open interest >= 100, quote width <= 15% of mid or <= $0.10.
PAYBACK = average payoff at expiry on the name's own past moves over the same number of sessions, divided by cost. Over 1.00 returned more than it cost.
  pay_vm   MATCHED DAYS: only past days when 21-session realized volatility was within 25% of today's. n_vm windows, ep_vm of them non-overlapping.
  pay_all  ALL DAYS since 2004 or listing (since = first year). n_all windows.
A name is ranked on matched days only where n_vm >= --min-n AND ep_vm >= --min-ep at that expiry (both judgment, untested). Otherwise it is listed NOT RANKED with its thin figure. There is no fallback.
vm_lo / vm_hi = 5% to 95% range of pay_vm from resampling whole separate periods. Ranks whose ranges overlap are not told apart.
CHECKS, not answers: pay_all; iv_rv = implied volatility of the long strike / realized 21-session volatility (over 1 = options price more movement than recent days showed);
  pb_* = share of past windows finishing at or under break-even; jn / ja = the same after a day up >= 0.875 x today's move
  (jn: since 2004 with the prior close >= 8% under its 60-day high; ja: all since 1999), blank when today's move is under +2%.
LIMITS: vendor screening quotes, the broker chain decides; the best of many is flattered by selection; puts only; held to expiry; unadjusted closes; windows overlap;
matched days lean on the past resembling today, all days on a calmer average. Neither is a forecast.
Acceptance conditions and the defect repaired 2026-12-17: research/2026-12-17_shorts-off-the-jump/REPAIR_ACCEPTANCE.md. Tests: test_put_spread_screen.py."""
import argparse, math, warnings, datetime as dt
import numpy as np, pandas as pd
from zoneinfo import ZoneInfo
from pandas.tseries.holiday import (AbstractHolidayCalendar, Holiday, nearest_workday, GoodFriday, USMartinLutherKingJr,
                                    USPresidentsDay, USMemorialDay, USLaborDay, USThanksgivingDay)
warnings.filterwarnings('ignore')
FEE, RATE, BAND = 1.30, 0.04, .25

class NYSE(AbstractHolidayCalendar):
    rules = [Holiday('NY', month=1, day=1, observance=lambda d: d + pd.Timedelta(days=1) if d.weekday() == 6 else d), USMartinLutherKingJr, USPresidentsDay,
             GoodFriday, USMemorialDay, Holiday('J', month=6, day=19, observance=nearest_workday), Holiday('I', month=7, day=4, observance=nearest_workday),
             USLaborDay, USThanksgivingDay, Holiday('X', month=12, day=25, observance=nearest_workday)]

def sessions(today, expiry):
    e = pd.Timestamp(expiry)
    return int(np.busday_count(today.date(), e.date(), holidays=NYSE().holidays(today, e).values.astype('datetime64[D]')))

def put_price(S, K, T, v, r=RATE):
    d1 = (math.log(S / K) + (r + v * v / 2) * T) / (v * math.sqrt(T)); d2 = d1 - v * math.sqrt(T)
    N = lambda x: .5 * (1 + math.erf(x / math.sqrt(2)))
    return K * math.exp(-r * T) * N(-d2) - S * N(-d1)

def put_iv(price, S, K, T):
    """Implied volatility, or nan when the price has no solution between 1% and 500%."""
    if not (price > 0 and T > 0) or price <= put_price(S, K, T, .01) or price >= put_price(S, K, T, 5): return np.nan
    lo, hi = .01, 5.
    for _ in range(60):
        m = (lo + hi) / 2
        if put_price(S, K, T, m) < price: lo = m
        else: hi = m
    return (lo + hi) / 2

def history(closes, n, mv):
    """Past n-session moves of ONE name, by basis. closes: settled daily closes before today."""
    c = closes.values
    if len(c) < n + 60: return None
    rv = (np.log(closes).diff().rolling(21).std() * 252 ** .5).values; now = rv[-1]
    g = c[n:] / c[:-n] - 1; s4 = closes.index >= '2004-01-01'; b = s4[:-n]
    v = b & (abs(rv[:-n] / now - 1) <= BAND)
    ep, last, grp = 0, -10 ** 9, []
    for i in np.where(v)[0]:
        if i - last >= n: ep += 1; last = i
        grp.append(ep - 1)
    d = closes.pct_change().values; dd = (closes / closes.rolling(60).max() - 1).shift(1).values; th = .875 * mv
    pick = lambda m: np.array([c[j + n] / c[j] - 1 for j in np.where(m)[0] if j + n < len(c)]) if mv >= .02 else np.array([])
    return dict(all=g[b], vm=g[v], grp=np.array(grp, int), ep=ep, rv=now, since=int(closes.index[s4][0].year), jn=pick((d >= th) & (dd <= -.08) & s4), ja=pick(d >= th))

def payback(moves, S, L, K, cost):
    return float(np.clip(L - S * (1 + moves), 0, L - K).mean() * 100 / cost) if len(moves) else np.nan

def spread_range(moves, grp, S, L, K, cost, draws=2000):
    """5% and 95% of the average payback when whole separate periods are resampled. nan with fewer than 2 periods."""
    if len(moves) == 0 or grp.max() < 1: return np.nan, np.nan
    v = np.clip(L - S * (1 + moves), 0, L - K) * 100 / cost; tot = np.bincount(grp, v); cnt = np.bincount(grp)
    pick = np.random.default_rng(0).integers(0, len(cnt), (draws, len(cnt)))
    return tuple(np.percentile(tot[pick].sum(1) / cnt[pick].sum(1), [5, 95]))

def score(row, h, T):
    """row: t S exp L K Lb La Qb Qa. Adds every history column under a name that states its basis."""
    S, L, K = row['S'], row['L'], row['K']; debit = row['La'] - row['Qb']; cost = debit * 100 + FEE; be = L - debit; x = be / S - 1
    f = lambda g: round(float(np.mean(g <= x)) * 100) if len(g) else np.nan
    lo, hi = spread_range(h['vm'], h['grp'], S, L, K, cost)
    iv = put_iv((row['Lb'] + row['La']) / 2, S, L, T)
    return dict(row, cost=round(cost), gain=round((L - K) * 100 - cost), be=round(be, 2), bepct=round(x * 100, 1),
                pay_vm=round(payback(h['vm'], S, L, K, cost), 2), vm_lo=round(lo, 2), vm_hi=round(hi, 2), n_vm=len(h['vm']), ep_vm=h['ep'], pay_all=round(payback(h['all'], S, L, K, cost), 2), n_all=len(h['all']), since=h['since'],
                iv=round(iv * 100) if iv == iv else np.nan, rv=round(h['rv'] * 100), iv_rv=round(iv / h['rv'], 2) if iv == iv else np.nan,
                pb_vm=f(h['vm']), pb_all=f(h['all']), jn=f(h['jn']), n_jn=len(h['jn']), ja=f(h['ja']), n_ja=len(h['ja']))

def tables(df, min_n, min_ep=20):
    """Per expiry: (ranked on matched days, not ranked, all-days check). A name+expiry is in exactly one of the first two."""
    out = {}
    for e, x in df.groupby('exp'):
        m = (x.n_vm >= min_n) & (x.ep_vm >= min_ep); ok = x[m]; thin = x[~m]
        best = lambda q, col: q.loc[q.groupby('t')[col].idxmax()] if len(q) else q
        out[e] = (best(ok, 'pay_vm').sort_values('pay_vm', ascending=False), best(thin, 'pay_all').sort_values('t'), best(x, 'pay_all').sort_values('pay_all', ascending=False))
    return out

def show(df, min_n, min_ep, names):
    pd.set_option('display.width', 300, 'display.max_columns', 60, 'display.max_rows', 200)
    A = ['t', 'S', 'L', 'K', 'La', 'Qb', 'cost', 'gain', 'bepct']; C = ['pay_vm', 'vm_lo', 'vm_hi', 'n_vm', 'ep_vm', 'pb_vm', 'pay_all', 'pb_all', 'n_all', 'since', 'iv', 'rv', 'iv_rv', 'jn', 'n_jn', 'ja', 'n_ja']
    for e, (r, thin, chk) in tables(df, min_n, min_ep).items():
        print(f'\n=== {e}: RANKED ON MATCHED DAYS ({min_n}+ windows and {min_ep}+ separate periods). Overlapping vm_lo to vm_hi ranges are not told apart. Not comparable with another expiry.'); print(r[A + C].to_string(index=False) if len(r) else '(none)')
        print(f'--- {e}: NOT RANKED, fewer than {min_n} matched windows or {min_ep} separate periods. pay_vm here is THIN. Alphabetical; the spread shown is the best on ALL DAYS.'); print(thin[A + C].to_string(index=False) if len(thin) else '(none)')
        print(f'--- {e}: CHECK, ALL DAYS basis only, every name'); print(chk[A + ['pay_all', 'pb_all', 'n_all', 'since', 'iv_rv']].to_string(index=False))
        gone = [t for t in names if t not in set(chk.t)]; print(f'--- {e}: NO ELIGIBLE SPREAD OR NO HISTORY AT THIS EXPIRY:', ', '.join(gone) if gone else '(none)')

def closes_for(t, today):
    import yfinance as yf
    h = yf.Ticker(t).history(start='1999-03-01', auto_adjust=False)['Close'].dropna()
    if h.empty: raise ValueError('no price history')
    h.index = h.index.tz_localize(None).normalize(); return h[h.index < today]

def live_rows(t, prev, exps, a):
    import yfinance as yf
    k = yf.Ticker(t); S = float(k.fast_info.last_price); rows = []; opts = k.options
    for e in exps:
        if e not in opts: continue
        p = k.option_chain(e).puts; stamp = dt.datetime.now(ZoneInfo('America/New_York')).strftime('%H:%M:%S')
        p = p[(p.bid > 0) & (p.ask > p.bid) & (p.openInterest.fillna(0) >= 100)].copy(); w = p.ask - p.bid
        p = p[(w / ((p.bid + p.ask) / 2) <= .15) | (w <= .101)]
        for _, L in p[(p.strike <= S) & (p.strike >= S * (1 - a.otm / 100))].iterrows():
            for _, Q in p[(p.strike <= L.strike - a.min_width / 100 * S) & (p.strike >= L.strike - a.max_width / 100 * S) & (p.strike < L.strike)].iterrows():
                if .1 < L.ask - Q.bid and (L.ask - Q.bid) * 100 + FEE <= a.cap:
                    rows.append(dict(t=t, S=round(S, 2), mv=round((S / prev - 1) * 100, 1), exp=e, L=L.strike, K=Q.strike, Lb=L.bid, La=L.ask, Qb=Q.bid, Qa=Q.ask, time=stamp))
    return rows

def main():
    P = argparse.ArgumentParser(description='Rank put debit spreads across names, one history basis per table'); P.add_argument('names', nargs='?'); P.add_argument('--expiries')
    for f, v in (('cap', 500), ('min-width', 3), ('max-width', 15), ('otm', 8)): P.add_argument('--' + f, type=float, default=v)
    P.add_argument('--min-n', type=int, default=250); P.add_argument('--min-ep', type=int, default=20); P.add_argument('--replay'); P.add_argument('--asof'); P.add_argument('--out'); a = P.parse_args()
    if min(a.min_n, a.min_ep) < 1: P.error('--min-n and --min-ep must be 1 or more')
    if a.replay and not a.asof: P.error('--replay needs --asof (the date of the saved quotes)')
    if not a.replay and not (a.names and a.expiries): P.error('give names and --expiries, or --replay and --asof')
    today = pd.Timestamp(a.asof or dt.datetime.now(ZoneInfo('America/New_York')).date()); saved = None
    if a.replay:
        saved = pd.read_csv(a.replay, sep='\t')[['t', 'S', 'mv', 'exp', 'L', 'K', 'Lb', 'La', 'Qb', 'Qa', 'time']]; saved['exp'] = saved.exp.astype(str).str[:10]
        names = [x.strip().upper() for x in a.names.split(',')] if a.names else list(dict.fromkeys(saved.t)); exps = sorted(saved.exp.unique())
    else:
        names = list(dict.fromkeys(x.strip().upper() for x in a.names.split(',') if x.strip())); exps = a.expiries.split(',')
    N = {e: sessions(today, e) for e in exps}
    if min(N.values()) < 1: raise SystemExit('an expiry is not after today')
    print('quotes:', f'SAVED {a.replay}' if a.replay else 'LIVE', '| run', dt.datetime.now(ZoneInfo('America/New_York')).strftime('%Y-%m-%d %H:%M:%S ET'), '| sessions to expiry', N); out = []
    for t in names:
        try:
            c = closes_for(t, today); rows = saved[saved.t == t].to_dict('records') if a.replay else live_rows(t, c.values[-1], exps, a); H = {}; got = 0
            for r in rows:
                e = r['exp']
                if e not in H: H[e] = history(c, N[e], r['mv'] / 100)
                if H[e] is None: continue
                out.append(score(r, H[e], (pd.Timestamp(e) - today).days / 365)); got += 1
            if not rows: print(t, 'NO ELIGIBLE SPREAD')
            elif not got: print(t, 'TOO LITTLE PRICE HISTORY for any expiry')
            else:
                short = [e for e in H if H[e] is None]
                if short: print(t, 'TOO LITTLE PRICE HISTORY for', short)
        except Exception as ex: print(t, 'ERROR', str(ex)[:150])
    if not out: raise SystemExit('no eligible spread on any name')
    df = pd.DataFrame(out); show(df, a.min_n, a.min_ep, names); print('\nspreads priced', len(df))
    if a.out: df.to_csv(a.out, sep='\t', index=False)
if __name__ == '__main__': main()
