"""WQ-939 item 2 (Will 2026-12-17): expected value of the five 12/17 put spreads
computed from the probability of EACH payoff, not from the break-even probability.

Inputs: the saved 12/17 15:34 ET vendor quotes (FRESH_chains_1535ET.tsv) and the
locked odds CAL-0025, CAL-0027 to CAL-0030 (unchanged; each is the probability of a
close at or below the break-even on the expiry date). No new market data.

Method A (market): the options' own distribution, P(close <= K) from the slope of
put mids between neighbouring strikes. Undiscounted (rate effect under 1%).
Method B (my odds): a lognormal close on the expiry date whose spread is set by a
volatility and whose centre is set so that P(close <= break-even) equals my locked
odds. It answers: if my one locked number is right and the shape is lognormal,
what is the spread worth? Run at the options' implied volatility and at the recent
realized volatility, because the shape is an assumption, not a measurement.
"""
import csv, math, os
from statistics import NormalDist
N = NormalDist()
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, 'FRESH_chains_1535ET.tsv')), delimiter='\t'))

def mid(t, e, k):
    for r in rows:
        if r['t'] == t and r['exp'] == e and r['type'] == 'put' and float(r['strike']) == k:
            return (float(r['bid']) + float(r['ask'])) / 2
    return None

def cdf_market(t, e, k):
    ks = sorted({float(r['strike']) for r in rows if r['t'] == t and r['exp'] == e and r['type'] == 'put'})
    i = ks.index(k); lo, hi = ks[i-1], ks[i+1]
    return (mid(t, e, hi) - mid(t, e, lo)) / (hi - lo)

def lognorm_put(K, m, s):
    d = (math.log(K) - m) / s
    return K * N.cdf(d) - math.exp(m + s*s/2) * N.cdf(d - s)

def lognorm_cdf(x, m, s):
    return N.cdf((math.log(x) - m) / s)

# name, expiry, K high, K low, break-even of the locked event, locked p, cost paid with fees ($),
# days from 12/17 to expiry, implied vol, realized vol (both from the 12/17 screen output), spot
IDEAS = [
    ('QQQ',  '2027-01-15', 650, 630, 645.22, 0.28, 464, 29, 0.26, 0.41, 665.53, 'CAL-0027'),
    ('SMH',  '2027-01-15', 440, 425, 435.10, 0.25, 491, 29, 0.50, 0.85, 464.61, 'CAL-0028'),
    ('ORCL', '2027-02-19', 115, 105, 111.30, 0.33, 371, 64, 0.58, 0.82, 120.02, 'CAL-0029'),
    ('HYG',  '2027-02-19',  75,  65,  74.60, 0.13,  41, 64, 0.08, 0.03,  76.25, 'CAL-0030'),
]
print('Saved quotes 12/17 15:34 ET; locked odds unchanged. $ per 1 spread (x100).')
for t, e, kh, kl, be, p, cost, days, iv, rv, S, cal in IDEAS:
    W = (kh - kl) * 100
    m_mid = (mid(t, e, kh) - mid(t, e, kl)) * 100
    print(f'\n{t} {e} {kh}/{kl}P  width ${W:.0f}  cost paid ${cost}  ({cal}: P(close <= {be}) = {p:.2f})')
    print(f'  wrong form: locked p x max payout = {p:.2f} x {W:.0f} = ${p*W:.0f}; '
          f'binary hurdle cost/max = {cost}/{W:.0f} = {cost/W:.1%}')
    try:
        ph, pl = cdf_market(t, e, kh), cdf_market(t, e, kl)
        print(f'  market: P(<= {kl}) {pl:.2f} | P({kl} to {kh}) {ph-pl:.2f} | P(> {kh}) {1-ph:.2f} | '
              f'worth (mid) ${m_mid:.0f}')
    except Exception as ex:
        print('  market slope unavailable:', ex)
    T = days / 365
    for label, vol in (('implied', iv), ('realized', rv)):
        s = vol * math.sqrt(T)
        mu = math.log(be) - s * N.inv_cdf(p)
        pl, ph = lognorm_cdf(kl, mu, s), lognorm_cdf(kh, mu, s)
        partial = (lognorm_put(kh, mu, s) - lognorm_put(kl, mu, s)) * 100 - pl * W
        ev = (lognorm_put(kh, mu, s) - lognorm_put(kl, mu, s)) * 100
        print(f'  my odds, {label} vol {vol:.0%}: P(<= {kl}) {pl:.2f} -> ${pl*W:.0f} | '
              f'P({kl} to {kh}) {ph-pl:.2f} -> ${partial:.0f} partial | P(> {kh}) {1-ph:.2f} -> $0 | '
              f'worth ${ev:.0f} gross, ${ev-cost:+.0f} after the ${cost} paid')

# QQQ entry condition in shorts-wider-search memo: "needs about a one-in-three chance of
# ending under $650 to pay for itself" at the $4.95 limit (about $496 with fees).
# Solve for P(QQQ close < 650 on 1/15) at which the lognormal worth equals $496.
print('\nQQQ Jan-15 650/630 entry condition check (limit $4.95, about $496 with fees)')
for vol in (0.26, 0.41):
    s = vol * math.sqrt(29 / 365); lo, hi = 0.05, 0.6
    for _ in range(60):
        q = (lo + hi) / 2; mu = math.log(650) - s * N.inv_cdf(q)
        ev = (lognorm_put(650, mu, s) - lognorm_put(630, mu, s)) * 100
        lo, hi = (q, hi) if ev < 496 else (lo, q)
    print(f'  vol {vol:.0%}: worth $496 when P(close < 650 on 1/15) = {q:.2f}')
