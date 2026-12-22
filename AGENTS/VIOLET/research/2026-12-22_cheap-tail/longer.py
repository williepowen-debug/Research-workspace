"""Follow-up, added AFTER seeing out.txt (exploratory): the same trade on a longer contract (75 to 120 days, nearest 95), so
that the 60-session window fits inside its life. Vol multiplier 0.75 (long-dated VIX options carry less vol than VVIX) and 1.0."""
import warnings; warnings.filterwarnings("ignore")
import inspect, numpy as np, test as t
src = inspect.getsource(t.trade).replace("(g.dte >= 30) & (g.dte <= 60)", "(g.dte >= 75) & (g.dte <= 120)").replace("g.dte - 45", "g.dte - 95").replace("min(21, n-1)", "min(60, n-1)")
exec(src, t.__dict__)
for m in (.75, 1.0):
    M = t.table(m)
    for c in (["fut21"] if m == .75 else []) + ["spread_2x", "call_2x"]:
        for nm, E in (("all", t.first), ("2018-26", t.first[t.post[t.first]])):
            n, o, s = t.comp(E, M[c].values, np.mean); z = M[c].values[E]; z = z[~np.isnan(z)]
            print(f"{'future 60 sessions' if c == 'fut21' else c:18s} vol x{m} {nm:8s} n={n} signal {o:6.1f} (won {np.mean(z > 0):.0%}) | {s}")
