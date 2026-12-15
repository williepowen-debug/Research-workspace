"""WQ-451 L2 formal count (letter gold/research/2026-10-23_WQ451-decomposition-letter.md section 4): stress = S&P <= -1.0% or
VIX >= +2.0 pts, closes after 2026-10-22, through 2026-12-14. MIRROR vendor closes. Run from the repo root."""
import sys; sys.path.insert(0, "FORGE/tools/market-data"); import fetch
h = fetch.price_history(["^GSPC", "^VIX", "GLD"], days=90)
d = {t: {r["date"][:10]: r["close"] for r in h[t]["history"]} for t in h}
ds = sorted(set(d["^GSPC"]) & set(d["^VIX"]) & set(d["GLD"])); n = u = 0
for a, b in zip(ds, ds[1:]):
    if "2026-10-22" < b < "2026-12-15":
        s = (d["^GSPC"][b]/d["^GSPC"][a]-1)*100; v = d["^VIX"][b]-d["^VIX"][a]; g = (d["GLD"][b]/d["GLD"][a]-1)*100
        if s <= -1.0 or v >= 2.0: n += 1; u += g > 0; print(n, b, f"S&P {s:+.2f}% VIX {v:+.2f} GLD {g:+.2f}%")
print("stress days", n, "GLD up", u, "-> falsified if up >= 6 of 10:", u >= 6)
