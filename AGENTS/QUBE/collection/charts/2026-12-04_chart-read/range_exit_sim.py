"""Range-exit odds on daily closes for the 12/04 chart read, after PROME's review (2026-12-04 evening).
Zero-drift lognormal daily closes, 10 sessions (12/07-12/18), barriers on CLOSES: lower 633.93, upper 690.38.
Daily sd: 1.6% (20-day median abs move), 2.0% (60-day sd), 2.7% (20-day sd incl. 11/20 -5.67% and 11/23 +7.00%).
Not an edge: this is the baseline a lean or call must beat."""
import numpy as np
rng = np.random.default_rng(7)
def sim(S, U, L, sd, n=10, N=200000):
    r = rng.normal(-sd * sd / 2, sd, (N, n)); p = S * np.exp(np.cumsum(r, 1))
    up, dn = p >= U, p <= L
    fu = np.where(up.any(1), up.argmax(1), 99); fd = np.where(dn.any(1), dn.argmax(1), 99)
    hit = np.minimum(fu, fd) < 99
    return hit.mean(), (fd < fu).mean(), (fu < fd).mean(), np.median(np.minimum(fu, fd)[hit]) + 1
for S in (654.41, 675.47):
    for sd in (0.016, 0.020, 0.027):
        h, d, u, t = sim(S, 690.38, 633.93, sd)
        print(f"start {S} sd {sd:.3f}: exit by 12/18 {h:.2f} | shelf first {d:.2f} | wall first {u:.2f} | neither {1-h:.2f} | "
              f"shelf-first given exit {d/h:.2f} | median sessions to exit {t:.0f}")
print("continuous zero-drift first touch, lower line, from 654.41:", round(np.log(690.38/654.41)/np.log(690.38/633.93), 2))
