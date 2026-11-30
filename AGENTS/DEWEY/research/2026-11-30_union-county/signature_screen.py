"""United Fidelity step-0 signature screen at 9/30/2026 (DEWEY 2026-11-30).
Inputs: the 11/27 population files (../2026-11-27_second-bank-screen/fdic/fdic-YYYYMMDD.json.gz) and this
folder's fdic/pop-YYYYMMDD.json.gz (NIMY, guaranteed nonaccrual). Usage: python3 -I signature_screen.py <out.tsv>
Tells (thresholds set by DEWEY knowing United Fidelity's values; fitted to one case):
 S1 silent nonaccrual: nonaccrual >= 2% of loans, up >= 1.0 point of loans in Q3 2026, and the Q3 rise is at least
    4x the accruing loans 30+ days past due at 6/30 (so the new nonaccrual did not come mainly from loans already late).
    Note: Call Report nonaccrual (RC-N col C) is not split by days late; the tell is read against the PRIOR quarter's
    accruing past-dues, which is what 'almost nothing past due' meant at United Fidelity.
 S2 venture book: (RE ventures + unconsolidated subs) >= 25% of total capital
 S3 concentrated apartment/construction lending funded by brokered money: (multifamily + construction) >= 300%
    of total capital AND brokered >= 15% of deposits
Universe: insured banks, BKCLASS not OI/NC, loans >= 10% of assets (as on 11/27)."""
import gzip, json, sys, os
H = os.path.dirname(os.path.abspath(__file__))
def load(p):
    d = json.load(gzip.open(p)); return {r['data']['CERT']: r['data'] for r in d['data']}
base = os.path.join(H, '..', '2026-11-27_second-bank-screen', 'fdic')
q3, q2, q1 = (load(os.path.join(base, f'fdic-{r}.json.gz')) for r in ('20260930', '20260630', '20260331'))
p3, p2 = load(os.path.join(H, 'fdic', 'pop-20260930.json.gz')), load(os.path.join(H, 'fdic', 'pop-20260630.json.gz'))
f = lambda r, k: (r or {}).get(k) or 0
out = []
for c, r in q3.items():
    if r.get('BKCLASS') in ('OI', 'NC'): continue
    L, A = f(r, 'LNLSGR'), f(r, 'ASSET')
    if A <= 0 or L < 0.10 * A: continue
    cap = f(r, 'RBC') or (f(r, 'EQ'))
    na, pd = f(r, 'NALNLS'), f(r, 'P3ASSET') + f(r, 'P9ASSET')
    r2 = q2.get(c); L2 = f(r2, 'LNLSGR'); na2 = f(r2, 'NALNLS')
    r1 = q1.get(c); L1 = f(r1, 'LNLSGR'); na1 = f(r1, 'NALNLS')
    nap, nap2 = 100 * na / L if L else 0, (100 * na2 / L2 if L2 else 0)
    nap1 = 100 * na1 / L1 if L1 else 0
    pdp = 100 * pd / L if L else 0
    gty = f(p3.get(c), 'NAGTY') + f(p3.get(c), 'NAGTYPAR') + f(p3.get(c), 'NAGTYGNM')
    vent = f(r, 'INVSUORE') + f(r, 'INVSUB')
    mfc = f(r, 'LNREMULT') + f(r, 'LNRECONS')
    bro = 100 * f(r, 'BRO') / f(r, 'DEP') if f(r, 'DEP') else 0
    pd2 = f(r2, 'P3ASSET') + f(r2, 'P9ASSET')
    jump = na - na2
    S1 = nap >= 2 and nap - nap2 >= 1.0 and jump >= 4 * pd2
    S2 = cap > 0 and vent / cap >= 0.25
    S3 = cap > 0 and mfc / cap >= 3.0 and bro >= 15
    if not (S1 or S2 or S3): continue
    out.append(dict(cert=c, name=r['NAME'], st=r.get('STALP'), cls=r.get('BKCLASS'), assets_m=round(A/1e3, 1),
        tells=''.join(t for t, v in (('S1', S1), ('S2', S2), ('S3', S3)) if v), n=sum((S1, S2, S3)),
        na_pct_q1=round(nap1, 2), na_pct_q2=round(nap2, 2), na_pct_q3=round(nap, 2), na_m=round(na/1e3, 1),
        pd30_pct=round(pdp, 2), pd30_q2_m=round(pd2/1e3, 1), jump_m=round(jump/1e3, 1), na_gty_m=round(gty/1e3, 1),
        na_ex_gty_pct=round(100 * max(na - gty, 0) / L, 2) if L else 0,
        vent_pct_cap=round(100 * vent / cap, 1) if cap else None,
        mfcons_pct_cap=round(100 * mfc / cap) if cap else None, mf_pct_loans=round(100 * f(r, 'LNREMULT') / L, 1),
        cons_pct_loans=round(100 * f(r, 'LNRECONS') / L, 1), bro_pct=round(bro, 1),
        tot_cap_ratio=r.get('RBCRWAJ'), lev=r.get('RBC1AAJ'), nimy=f(p3.get(c), 'NIMY')))
out.sort(key=lambda x: (-x['n'], -x['na_ex_gty_pct'], -x['assets_m']))
cols = list(out[0].keys())
with open(sys.argv[1], 'w') as fh:
    fh.write('\t'.join(cols) + '\n')
    for x in out: fh.write('\t'.join(str(x[k]) for k in cols) + '\n')
print(len(out), 'banks with at least one tell')
