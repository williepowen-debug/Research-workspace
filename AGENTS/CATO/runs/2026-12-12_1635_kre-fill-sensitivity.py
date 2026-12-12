"""Reproduce the owner's final fill comparison; vary one bound, not a new forecast.

Source: AGENTS/TERRY/research/2026-12-12_row900-alternatives/alternatives.py
at 776434efe7, inspected at shared HEAD 0091e1d2d1c.
Uses the same seeds/paths and vectorized equivalent Black-Scholes arithmetic.
Leaves all other assumptions intact, including the synthetic intraday-high quote.
"""
import numpy as np
from scipy.special import ndtr

rng = np.random.default_rng(21)
N, nd, D, S0 = 4000, 13, 252, 62.54
for label, mu in [("zero drift", 0.0), ("KREW-consistent", -0.016)]:
    z = rng.standard_normal((N, nd))
    paths = S0 * np.exp(np.cumsum(
        (mu - 0.5 * 0.2**2) / D + 0.2 * np.sqrt(1 / D) * z, axis=1))
    prev = np.concatenate([np.full((N, 1), S0), paths[:, :-1]], axis=1)
    green = paths > prev
    broke = np.maximum.accumulate(paths < 61.99, axis=1)
    bb = np.concatenate([np.zeros((N, 1), bool), broke[:, :-1]], axis=1)
    t = (23 - np.arange(1, nd + 1)) / D
    hi = paths * 1.006

    def put(s, k, vol):
        d1 = (np.log(s / k) + 0.5 * vol * vol * t) / (vol * np.sqrt(t))
        d2 = d1 - vol * np.sqrt(t)
        return k * ndtr(-d2) - s * ndtr(-d1)

    mid = put(hi, 62, .3958) - put(hi, 58, .4351)
    card = (green & (mid + .10 <= 1.05) & (paths >= 61) & (paths <= 64.5)).any(axis=1)
    print(label, "order 1", round(card.mean(), 5))
    for name, upper in [("owner-mask", paths < 61.99 * 1.01),
                        ("only-tighten-close-bound", paths <= 61.99)]:
        eligible = bb & green & (mid + .10 <= 1.45) & (paths >= 60) & upper
        brk = eligible.any(axis=1)
        print(name, "order 2", round(brk.mean(), 5),
              "either", round((card | brk).mean(), 5))
