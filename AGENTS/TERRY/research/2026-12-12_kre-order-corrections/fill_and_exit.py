# Saved 2026-12-12 by TERRY (PROME prome-e5b ruling-packet wake) for PROME's packet
# inbox/processed/2026-12-12_from-PROME_cato-review-kre-fill-model.md, ACTION 1, 2, 6, 7.
# Replaces the fill figures of research/2026-12-12_row900-alternatives/alternatives.py
# (its lines 81 and 94 admitted order 2 under 61.99*1.01 and priced the option at
# close*1.006 while testing colour and range on the close: CATO MF1).
#
# WHAT CHANGED: every entry condition is tested at ONE simulated instant (13 instants
# per session, about every 30 minutes): colour (price above the prior regular-session
# close), the price range, and the net debit, all on the same price. No 1% allowance,
# no 0.6% price proxy. After a fill the path runs to the card's exits.
#
# TERMS ENCODED (card section 8e and sections 2, 4, 6, 7). See the terms table in
# the memo; the code line for each term is marked "TERM:" below.
#
# Inputs: KRE 62.54 (12/11 regular-session close, Yahoo). Option model: Black-Scholes,
# r=0, no dividends, screen implied vols 62P 39.58% / 58P 43.51% held fixed (12/11
# after-close vendor screen, no quote timestamp, screening marks: durable finding 5b).
# Broker net debit to BUY = model mid + $0.10; net bid to SELL = model mid - $0.10
# (assumption: about a $0.20-wide combo in session; the after-close screen was wider).
# Paths: lognormal KRE, fixed vol, drift as labelled. 23 sessions from 12/11 to the
# 1/15 expiry; the entry window is the first 13 (12/14 to 12/31).
# A named bank, credit or funding event (a card void) is NOT modelled.
import numpy as np
from scipy.special import ndtr

S0 = 62.54; D = 252; NS = 23; NWIN = 13; K = 13       # K instants per session
IV62, IV58 = 0.3958, 0.4351
COST = 0.10
TSTOP = (22 - 1, 11 - 1)                               # session 22 (1/14), instant 11 (~15:00 ET)

def spread_mid(S, T, dv=0.0):
    T = np.maximum(T, 1e-9)
    def put(k, v):
        v = v + dv
        d1 = (np.log(S / k) + 0.5 * v * v * T) / (v * np.sqrt(T)); d2 = d1 - v * np.sqrt(T)
        return k * ndtr(-d2) - S * ndtr(-d1)
    return put(62.0, IV62) - put(58.0, IV58)

def run(label, sig, mu, dv=0.0, N=20000, seed=31, cost=COST):
    rng = np.random.default_rng(seed)
    dt = 1.0 / (D * K)
    z = rng.standard_normal((N, NS * K))
    S = S0 * np.exp(np.cumsum((mu - 0.5 * sig * sig) * dt + sig * np.sqrt(dt) * z, axis=1)).reshape(N, NS, K)
    closes = S[:, :, -1]
    prevc = np.concatenate([np.full((N, 1), S0), closes[:, :-1]], axis=1)       # prior close per session
    # time to expiry at each instant, in years
    tl = np.array([[(NS - s - (j + 1) / K) for j in range(K)] for s in range(NS)]) / D
    if isinstance(dv, str):                              # spot-vol: +0.8 vol point per 1% KRE fall from 62.54
        dv = -0.8 * (S / S0 - 1.0)
    mid = spread_mid(S, tl[None, :, :], dv)
    debit = mid + cost; bid = mid - cost
    green = S > prevc[:, :, None]                                                 # TERM: colour at the order instant
    # TERM: before a fill, a KRE close >= 65.00 ends eligibility (card section 6 invalidation; 8e Do not trade)
    void_close = np.maximum.accumulate(closes >= 65.0, axis=1)
    void_before = np.concatenate([np.zeros((N, 1), bool), void_close[:, :-1]], axis=1)[:, :, None]
    win = np.zeros((NS, K), bool); win[:NWIN, :] = True                          # TERM: 12/14 to 12/31 16:00 ET
    e1 = win & ~void_before & green & (S >= 61.00) & (S <= 64.50) & (debit <= 1.05)   # TERM: order 1
    prior_under = (prevc < 61.99)[:, :, None]                                     # TERM: after a close under 61.99
    e2_any = win & ~void_before & green & prior_under & (S >= 60.00) & (S <= 61.99) & (debit <= 1.45)  # TERM: order 2
    # one-chance reading: only the first session, after the FIRST close under 61.99, that has a green instant
    first_under = np.where((closes < 61.99).any(axis=1), (closes < 61.99).argmax(axis=1), NS + 9)
    has_green = green.any(axis=2)
    sess = np.arange(NS)[None, :]
    cand = has_green & (sess > first_under[:, None])
    one_sess = np.where(cand.any(axis=1), cand.argmax(axis=1), NS + 9)
    e2_one = e2_any & (sess == one_sess[:, None])[:, :, None]

    def first_fill(e):
        flat = e.reshape(N, -1); ok = flat.any(axis=1); idx = flat.argmax(axis=1)
        return ok, idx

    def exits(ok, idx, cap):
        P = np.where(ok)[0]; i0 = idx[P][:, None]
        fb = bid.reshape(N, -1)[P]; fd = debit.reshape(N, -1)[P]
        fill = np.minimum(cap, fd[np.arange(len(P)), idx[P]])
        tstop = TSTOP[0] * K + TSTOP[1]
        ii = np.arange(NS * K)[None, :]
        live = (ii > i0) & (ii <= tstop)
        harv = live & (fb >= 2.50)                                                # TERM: harvest at a broker bid of $2.50
        # TERM: refuter: a KRE close >= 65.00 after the fill => sell at the bid at the next session's first instant
        cl = closes[P]
        ref_at = np.zeros_like(harv)
        for s in range(1, NS):
            ref_at[:, s * K] = (cl[:, s - 1] >= 65.0) & ((s - 1) * K + K - 1 > i0[:, 0])
        ref_at &= live
        BIG = 10**6
        ih = np.where(harv.any(axis=1), harv.argmax(axis=1), BIG)
        ir = np.where(ref_at.any(axis=1), ref_at.argmax(axis=1), BIG)
        r = np.arange(len(P))
        how = np.where((ih < BIG) & (ih <= ir), "harvest", np.where(ir < BIG, "refuter", "time stop"))
        sale = np.where(how == "harvest", np.maximum(2.50, fb[r, np.minimum(ih, NS * K - 1)]),
                        np.where(how == "refuter", fb[r, np.minimum(ir, NS * K - 1)], fb[r, tstop]))   # TERM: time stop 1/14 15:00 ET
        return list(zip(fill, np.maximum(sale, 0.0), how))

    out = {}
    for name, e, cap in (("order 1", e1, 1.05), ("order 2 any-session", e2_any, 1.45), ("order 2 one-chance", e2_one, 1.45)):
        ok, idx = first_fill(e)
        r = exits(ok, idx, cap)
        fills = np.array([x[0] for x in r]); sales = np.array([x[1] for x in r]); hows = np.array([x[2] for x in r])
        h = hows == "harvest"
        pnl = 100 * (sales - fills)
        out[name] = ok
        print(f"[{label}] {name}: P(fill by 12/31) {ok.mean():.3f} | filled n={ok.sum()} | avg fill ${fills.mean():.3f} | "
              f"P(reach $2.50 bid before time stop | filled) {h.mean():.3f} | refuter {np.mean(hows=='refuter'):.3f} | "
              f"time stop {np.mean(hows=='time stop'):.3f} | avg sale when no harvest ${sales[~h].mean():.3f} | "
              f"avg P/L per filled order ${pnl.mean():.0f} (before commissions)")
    print(f"[{label}] either (order 1 or order 2 any-session) {(out['order 1'] | out['order 2 any-session']).mean():.3f} | "
          f"either (order 1 or order 2 one-chance) {(out['order 1'] | out['order 2 one-chance']).mean():.3f} | "
          f"both (any-session) {(out['order 1'] & out['order 2 any-session']).mean():.3f}")

grid = np.linspace(55, 66, 11001)
for dvl, dvlab in ((0.0, "screen vols"), (-0.04, "vols 4 points lower")):
    print(f"Harvest level ({dvlab}): KRE at or under which the model bid (mid - 0.10) is $2.50 or more")
    for sessions_left, lab in ((20, "Wed 12/16"), (14, "Mon 12/28"), (10, "Mon 1/04"), (3, "Tue 1/13")):
        m = spread_mid(grid, sessions_left / D, dvl) - COST
        print(f"  {lab} close ({sessions_left} sessions to expiry): KRE about ${grid[m >= 2.50].max():.2f}")
    print(f"Order 1 cap ({dvlab}): KRE at or above which the model debit (mid + 0.10) is $1.05 or less; "
          f"order 2 cap: KRE at or above which it is $1.45 or less (order 2 range ends at $61.99)")
    for sessions_left, lab in ((22, "Mon 12/14"), (19, "Thu 12/17"), (15, "Wed 12/23"), (10, "Thu 12/31")):
        m = spread_mid(grid, sessions_left / D, dvl) + COST
        print(f"  {lab} ({sessions_left} sessions to expiry): order 1 KRE >= ${grid[m <= 1.05].min():.2f}; "
              f"order 2 KRE >= ${grid[m <= 1.45].min():.2f}")
for label, sig, mu, dv in (("zero drift 20%", 0.20, 0.0, 0.0),
                           ("KREW-consistent 20%", 0.20, -0.016, 0.0),
                           ("zero drift 20%, option vols 4 points lower", 0.20, 0.0, -0.04),
                           ("zero drift 20%, option vols up 0.8 point per 1% KRE fall", 0.20, 0.0, "spotvol"),
                           ("zero drift 37% (options' own pricing)", 0.37, 0.0, 0.0)):
    run(label, sig, mu, dv)
run("zero drift 20%, execution cost $0.05 each way (not $0.10)", 0.20, 0.0, 0.0, cost=0.05)
