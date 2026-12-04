"""Companion cuts for forecast report 2 (2026-12-04). Run from the repo root:
  python3 PROME/reports/2026-12-04_forecast-report-2.recon.py
Reuses PROME/tools/forecast_report.py's own readers, classes and seed; adds no rule. One author, not independently read."""
import sys, collections, random
sys.path.insert(0, 'PROME/tools')
import forecast_report as F
bucket = F.load_bucket(); rows, defects = F.read_all(bucket); rec = F.git_records(bucket)
dec = [r for r in rows if r["bucket"] in ("HIT", "MISS")]; sc = [r for r in dec if r["p"] is not None]
T = [(r, F.timing(rec.get((r["desk"], r["id"]), []), r["p"], r.get("resolved"), r["outcome"])) for r in sc]
hit = lambda r: r["bucket"] == "HIT"
print("scored", len(sc), "decided", len(dec))
print("class, whole population:", dict(collections.Counter(t["cls"] for r, t in T)))
isfwd = lambda t: t["known"] is None or t["known"] > F.REPORT1_CUT
print("class, known after the report-1 cut:", dict(collections.Counter(t["cls"] for r, t in T if isfwd(t))))
def boot(S, key):
    rng = random.Random(619); d = []
    for _ in range(2000):
        bs = [S[rng.randrange(len(S))] for _ in S]
        h = sum(hit(r) for r, t in bs) / len(bs)
        d.append(h * (1 - h) - sum((key(r, t) - hit(r)) ** 2 for r, t in bs) / len(bs))
    d.sort(); return d[50], d[1949]
def stats(S, label):
    n = len(S)
    if not n: print(label, "n=0"); return
    hr = sum(hit(r) for r, t in S) / n; ref = hr * (1 - hr)
    b = sum((r["p"] - hit(r)) ** 2 for r, t in S) / n
    lo, hi = boot(S, lambda r, t: r["p"])
    has0 = [(r, t) for r, t in S if t["p0"] is not None]
    b0 = sum((t["p0"] - hit(r)) ** 2 for r, t in has0) / len(has0) if has0 else float('nan')
    rev = sum(1 for r, t in has0 if abs(t["p0"] - r["p"]) > 1e-9)
    print(f"{label}: n={n} hit={hr:.3f} baseline={ref:.4f} brier={b:.4f} gain={ref-b:+.4f} boot95=({lo:+.3f},{hi:+.3f}) "
          f"first-logged brier={b0:.4f} first-gain={ref-b0:+.4f} revised={rev}")
stats(T, "ALL scored")
stats([(r, t) for r, t in T if t["cls"] == "BEFORE"], "BEFORE only (value in the commit record before the known date)")
stats([(r, t) for r, t in T if t["cls"] != "BEFORE"], "NOT BEFORE (same-day, after, born-decided, no record)")
stats([(r, t) for r, t in T if t["cls"] != "BORN-DECIDED"], "excluding BORN-DECIDED")
stats([(r, t) for r, t in T if isfwd(t)], "known after the report-1 cut (forward population)")
stats([(r, t) for r, t in T if isfwd(t) and t["cls"] == "BEFORE"], "forward population, BEFORE only")
stats([(r, t) for r, t in T if not isfwd(t)], "known on or before the report-1 cut")
stats([(r, t) for r, t in T if not (r["desk"] == "RED" and r["id"] == "RED-24")], "ALL without the one midpoint row RED-24")
stats([(r, t) for r, t in T if r["basis"] != "owner-convention"], "ALL without owner-clarified outcomes")
stats([(r, t) for r, t in T if r["basis"] == "owner-convention"], "owner-clarified outcomes only")
R = [(r, t) for r, t in T if t["p0"] is not None and abs(t["p0"] - r["p"]) > 1e-9]
stats(R, "REVISED calls only")
stats([(r, t) for r, t in T if t["p0"] is not None and abs(t["p0"] - r["p"]) <= 1e-9], "NEVER-REVISED calls only")
toward = sum(1 for r, t in R if abs(r["p"] - hit(r)) < abs(t["p0"] - hit(r)))
print(f"revised calls: {len(R)}; revision moved TOWARD the outcome in {toward}, away in {len(R)-toward}")
print("revised by class:", dict(collections.Counter(t["cls"] for r, t in R)))
print("revised by desk:", sorted(collections.Counter(r["desk"] for r, t in R).items(), key=lambda x: -x[1]))
def cal(S, label, key):
    print("calibration,", label)
    for lo, hi, name in ((0, .30, "under 30%"), (.30, .50, "30-49%"), (.50, .70, "50-69%"), (.70, .90, "70-89%"), (.90, 1.01, "90%+")):
        g = [(r, t) for r, t in S if lo <= key(r, t) < hi]
        if g: print(f"  {name}: n={len(g)} mean stated={sum(key(r,t) for r,t in g)/len(g):.0%} came true={sum(hit(r) for r,t in g)/len(g):.0%}")
cal(T, "all scored, scored probability", lambda r, t: r["p"])
cal([(r, t) for r, t in T if t["cls"] == "BEFORE"], "BEFORE only, scored probability", lambda r, t: r["p"])
cal([(r, t) for r, t in T if t["p0"] is not None], "all scored, FIRST-LOGGED probability", lambda r, t: t["p0"])
print("calls scored at 90% or more:")
for r, t in sorted(T, key=lambda x: (x[0]["desk"], x[0]["id"])):
    if r["p"] >= .90: print(f"  {r['desk']} {r['id']} p={r['p']:.2f} first={t['p0']} {r['bucket']} class={t['cls']} made={r['made'][:10]}")
print("no-verdict rate by desk (NO-VERDICT over all terminal rows), desks with any:")
term = collections.Counter(); nv = collections.Counter()
for r in rows:
    if r["bucket"] in F.DECIDED: term[r["desk"]] += 1
    if r["bucket"] == "NO-VERDICT": nv[r["desk"]] += 1
for d in sorted(nv): print(f"  {d}: {nv[d]} of {term[d]} = {nv[d]/term[d]:.0%}")
print(f"fleet: {sum(nv.values())} of {sum(term.values())} = {sum(nv.values())/sum(term.values()):.0%}")
byd = collections.defaultdict(list)
for r in sc: byd[r["desk"]].append(r)
desks = list(byd); rng = random.Random(619); d = []
for _ in range(2000):
    bs = [r for k in (desks[rng.randrange(len(desks))] for _ in desks) for r in byd[k]]
    h = sum(hit(r) for r in bs) / len(bs)
    d.append(h * (1 - h) - sum((r["p"] - hit(r)) ** 2 for r in bs) / len(bs))
d.sort(); print("scored gain, resampling whole desks (%d desks): %+.3f to %+.3f" % (len(desks), d[50], d[1949]))
print("largest desks by scored calls:", sorted(((len(v), k) for k, v in byd.items()), reverse=True)[:8])
