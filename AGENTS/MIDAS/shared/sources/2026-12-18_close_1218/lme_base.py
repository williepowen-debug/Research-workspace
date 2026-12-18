"""How often does LME copper stock rise 9,050 t or more in one session? Westmetall MIRROR table via metals_watch. MIDAS-22 context only, not a grade."""
import sys; sys.path.insert(0, "AGENTS/MIDAS")
import metals_watch as m
rows = m.read_lme_copper_stocks()[0]                      # newest first
v = [float(r[-1]) if not isinstance(r[1], (int, float)) else float(r[1]) for r in rows]
print("rows", len(rows), "newest", rows[:6]); d = [a - b for a, b in zip(v, v[1:])]
print("one-session rises >= 9,050 t:", sum(x >= 9050 for x in d), "of", len(d), "| largest", max(d))
