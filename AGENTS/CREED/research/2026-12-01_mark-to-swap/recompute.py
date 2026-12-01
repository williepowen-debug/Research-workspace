#!/usr/bin/env python3
"""CREED 2026-12-01: reproduce and stress the 'Mark to Swap' campus marks (SIG-W-20261201-009 table).

Essay model (its section VII and appendix): cap = T + k*s + 1.75, k = (1-0.5)/(1-0.4) = 0.8333,
s = payer 5Y CDS (decimal %). Value mark at swap, Treasury fixed: V1/V0 = cap0/cap1.
Per $1 of cost: V0 = YoC/cap0, loan L = LTC, equity E = V - L.
The signing ten-year T0 is not on the table, so it is backed out from the essay's own value mark;
the EQUITY column is then an independent reproduction test of the essay's arithmetic.
Author-tested only. Inputs: the card's transcription of the essay's appendix image.
"""
import math

K = 0.5 / 0.6
BP = 1.75
rows = [  # name, payer, s0, s1, yoc, ltc, value%, equity% (None = wiped), equity at 10Y 5.00 (None = wiped)
 ("Abilene", "ORCL", 50, 316, 7.5, .63, -26, -55, -71),
 ("Frontier", "ORCL", 76, 316, 8.0, .93, -24, -78, None),
 ("Lighthouse", "ORCL", 76, 316, 8.0, .98, -24, -84, None),
 ("The Barn", "ORCL", 76, 316, 8.75, .88, -24, -66, -88),
 ("Polaris Forge 2", "ORCL", 76, 316, 7.3, .66, -24, -57, -76),
 ("Jupiter", "ORCL", 144, 316, 7.25, .86, -17, -99, None),
 ("Core Scientific", "CRWV", 380, 1145, 10.3, .60, -42, -82, -88),
 ("Helios I", "CRWV", 380, 1145, 12.5, .80, -42, -89, -97),
 ("Helios II", "CRWV", 380, 1145, 12.5, .85, -42, None, None),
 ("Polaris Forge 1", "CRWV", 380, 1145, 9.2, .66, -42, None, None),
 ("Elk Grove", "CRWV", 650, 1145, 9.7, .77, -27, None, None),
 ("Digital Drive", "CRWV", 700, 1145, 10.2, .77, -24, None, None),
 ("Sullivan County", "GOOG", 48, 85, 10.0, .92, -5, -11, -33),
 ("River Bend", "GOOG", 40, 85, 10.8, .95, -6, -13, -39),
 ("Black Pearl", "AMZN", 38, 94, 12.5, .85, -7, -12, -32),
 ("Stingray", "AMZN", 54, 94, 12.3, .92, -5, -10, -26),
 ("El Paso", "META", 78, 112, 9.6, .90, -4, -9, -19),
 ("Hyperion", "META", 48, 112, 8.7, .92, -8, -18, -43),
 ("Sandersville", "META", 78, 112, 10.2, .95, -4, -11, -26),
 ("Beacon Point", "NVDA", 43, 129, 10.4, .85, -10, -21, -37),
 ("Storey County", "NVDA", 41, 129, 10.0, .86, -11, -23, -46),
]  # the four partial-Google rows (Lake Mariner, Barber Lake, Abernathy, Hawesville) are blended payers; left out

def back_t0(s0, s1, v, k=K):
    # v = cap0/(cap0 + k*ds) - 1  =>  cap0 = k*ds*(1+v)/(-v)
    ds = (s1 - s0) / 100
    cap0 = k * ds * (1 + v) / (-v)
    return cap0, cap0 - BP - k * s0 / 100

def marks(cap0, s0, s1, yoc, ltc, k=K, t_add=0.0):
    cap1 = cap0 + k * (s1 - s0) / 100 + t_add
    v0 = yoc / cap0
    v1 = yoc / cap1
    e0, e1 = v0 - ltc, v1 - ltc
    return v1 / v0 - 1, (e1 / e0 - 1) if e0 > 0 else float("nan"), e1 < 0

if __name__ == "__main__":
    print("REPRODUCTION (essay k=0.833). T0 backed out from the value mark +/-0.5pt rounding.")
    print(f"{'campus':16} {'T0 implied':>14} {'equity essay':>12} {'equity recomputed (range)':>26} {'@10Y 5.00 essay':>15} {'recomputed':>16}")
    for n, p, s0, s1, y, l, v, e, e5 in rows:
        out = []
        for vv in (v - 0.5, v, v + 0.5):
            cap0, t0 = back_t0(s0, s1, vv / 100)
            dv, de, wiped = marks(cap0, s0, s1, y, l)
            dv5, de5, w5 = marks(cap0, s0, s1, y, l, t_add=5.00 - t0)
            out.append((t0, de, wiped, de5, w5))
        t0s = f"{out[0][0]:.2f}-{out[2][0]:.2f}"
        def fmt(de, w): return "wiped" if w else f"{de*100:.0f}%"
        rng = fmt(out[0][1], out[0][2]) + " .. " + fmt(out[2][1], out[2][2])
        rng5 = fmt(out[0][3], out[0][4]) + " .. " + fmt(out[2][3], out[2][4])
        print(f"{n:16} {t0s:>14} {('wiped' if e is None else str(e)+'%'):>12} {rng:>26} {('wiped' if e5 is None else str(e5)+'%'):>15} {rng5:>16}")

# ---------------- stress scenarios ----------------
IG_INSIDE = {"GOOG", "AMZN", "META", "NVDA"}   # 5Y swap still inside the essay's own 134.6bp IG boundary at Nov 17-19

def value_finite(cap0, cap1, n):
    """Credit move hits only the n-year lease; the post-lease building is still valued at cap0.
    Continuous-time: V = (1-exp(-r1 n))/r1 + exp(-r0 n)/r0, per $1 NOI; at signing this is 1/r0."""
    r0, r1 = cap0 / 100, cap1 / 100
    return (1 - math.exp(-r1 * n)) / r1 + math.exp(-r0 * n) / r0

def scenario(row, k, n=None, ig_zero=False):
    name, p, s0, s1, y, l, v, e, e5 = row
    cap0, t0 = back_t0(s0, s1, v / 100)          # signing state exactly as the essay implies
    kk = 0.0 if (ig_zero and p in IG_INSIDE) else k
    cap1 = cap0 + kk * (s1 - s0) / 100
    v0 = y / cap0
    if n is None:
        v1 = y / cap1
    else:
        v1 = y * value_finite(cap0, cap1, n) / 100
    e0, e1 = v0 - l, v1 - l
    return v1 / v0 - 1, e0, e1

# Rough cost weights by payer group, $B (INFERRED from press-reported loan sizes / loan-to-cost; see memo).
# Used ONLY as ratios against the essay's own scenario, never as an absolute aggregate.
GROUP_COST = {"ORCL": 99, "CRWV": 25, "GOOG": 20, "AMZN": 6, "META": 46, "NVDA": 10}

def aggregate(k, n=None, ig_zero=False):
    vsum, e0sum, e1sum = 0, 0, 0
    for p, w in GROUP_COST.items():
        rs = [r for r in rows if r[1] == p]
        per = w / len(rs)
        for r in rs:
            dv, e0, e1 = scenario(r, k, n, ig_zero)
            vsum += per * dv
            e0sum += per * e0
            e1sum += per * max(e1, 0.0)   # equity floors at zero (wiped); the loss beyond falls on the loan
    tot = sum(GROUP_COST.values())
    return vsum / tot, e1sum / e0sum - 1

if __name__ == "__main__":
    print()
    print("SENSITIVITY, Abilene (Oracle 50->316, YoC 7.5, LTC 63%):")
    ab = rows[0]
    for lab, k, n in [("essay k=0.833 perpetuity", K, None), ("bldg recovery 55% k=0.750", 0.45/0.6, None),
                      ("bldg recovery 35% k=1.083", 0.65/0.6, None), ("k=0.833, 15-yr lease", K, 15),
                      ("k=0.833, 10-yr lease", K, 10), ("k=0.417 (half), 15-yr lease", K/2, 15)]:
        dv, e0, e1 = scenario(ab, k, n)
        print(f"  {lab:30} value {dv*100:6.1f}%  equity {((e1/e0)-1)*100:6.1f}%")
    print()
    base = aggregate(K)
    print(f"AGGREGATE with rough weights, essay model: value {base[0]*100:.1f}%  equity {base[1]*100:.1f}%  (essay prints -16% / -40%)")
    for lab, args in [("bldg recovery 55% (k=0.75)", dict(k=0.45/0.6)),
                      ("bldg recovery 35% (k=1.083)", dict(k=0.65/0.6)),
                      ("15-yr lease, k=0.833", dict(k=K, n=15)),
                      ("C: IG-inside payers priced at rating (0 pass), ORCL/CRWV k=0.833, 15-yr", dict(k=K, n=15, ig_zero=True)),
                      ("D: as C but ORCL/CRWV half pass-through", dict(k=K/2, n=15, ig_zero=True)),
                      ("E: IG-inside at 0, ORCL/CRWV full, perpetuity", dict(k=K, ig_zero=True))]:
        a = aggregate(**args)
        print(f"  {lab:72} value {a[0]*100:6.1f}%  equity {a[1]*100:6.1f}%   scaled to essay: value {(-16)*a[0]/base[0]:5.1f}%  equity {(-40)*a[1]/base[1]:5.1f}%")
