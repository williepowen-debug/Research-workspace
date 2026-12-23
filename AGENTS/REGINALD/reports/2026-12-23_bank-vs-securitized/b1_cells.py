#!/usr/bin/env python3
"""Part B1/E1 of BOND's COMPARISON_SPEC.md (84ee0c3a80): bank cells from FFIEC CDR bulk Call Reports.
Usage: b1_cells.py <bulk_dir with 09302026 09302025 06302026 06302025 unzipped> <spec dir with roster.tsv> <out dir>
Units: $ thousands as filed, written in $ millions. RCFD first, else RCON. A blank is missing, never zero.
A bank missing any B1 or E1 item at either September date leaves that cell at both dates (spec section 6).
Variants named desk_* are NOT in the spec; see README.md.
"""
import collections, csv, glob, os, sys
csv.field_size_limit(10**9)
base, spec, out = sys.argv[1:4]
IT = {"MF": dict(bal="1460", na="3501", p90="3500", mod="K160", e1="3499", co="3588", rec="3589"),
      "NOO": dict(bal="F161", na="F183", p90="F181", mod="K162", e1="F179", co="C897", rec="C898")}
WANT = {v for t in IT.values() for v in t.values()} | {"2170"}
NOW, YR = "09302026", "09302025"

def load(q):
    with open(glob.glob(os.path.join(base, q, "*Bulk POR*"))[0], encoding="latin-1", newline="") as fh:
        r = csv.reader(fh, delimiter="\t"); next(r)
        por = {x[1].strip(): dict(rssd=x[0].strip(), name=x[5].strip(), form=x[10].strip(), upd=x[11].strip()) for x in r}
    D = collections.defaultdict(dict)
    for f in glob.glob(os.path.join(base, q, "*Schedule RC*")) + glob.glob(os.path.join(base, q, "*Schedule RI*")):
        with open(f, encoding="latin-1", newline="") as fh:
            r = csv.reader(fh, delimiter="\t"); h = next(r); next(r)
            ix = [(i, c) for i, c in enumerate(h) if c[4:] in WANT]
            for x in r if ix else ():
                for i, c in ix:
                    if i < len(x) and x[i].strip(): D[x[0].strip()].setdefault(c, float(x[i]))
    return por, D

Q = {q: load(q) for q in (NOW, YR, "06302026", "06302025")}
def val(q, cert, item):
    por, D = Q[q]
    if cert not in por: return None
    d = D[por[cert]["rssd"]]
    for p in (("RIAD",) if item in ("3588", "3589", "C897", "C898") else ("RCFD", "RCON")):
        if p + item in d: return d[p + item]
    return None
def rec(q, cert, t, mod_from=None):
    r = {k: val(q, cert, i) for k, i in IT[t].items()}
    if r["mod"] is None and mod_from: r["mod"] = val(mod_from, cert, IT[t]["mod"])
    return r

roster = list(csv.DictReader(open(os.path.join(spec, "roster.tsv")), delimiter="\t"))
FLG = "32541"; BANC = "24045"
name = {x["fdic_cert"]: x["bank"] for x in roster}; name[FLG] = Q[NOW][0][FLG]["name"]
for x in roster + [dict(fdic_cert=FLG)]:
    a = Q[NOW][0].get(x["fdic_cert"]); b = Q[YR][0].get(x["fdic_cert"])
    if a and b and a["rssd"] != b["rssd"]: print("RSSD changed", x, a, b)
print("FLG check:", Q[NOW][0][FLG])

rows, drops, banks, chg = [], [], [], []
CORE = ("bal", "na", "p90", "mod", "e1")
def agg(cell, t, certs, variant, nomod=False, june=False):
    res = {}
    for q, jq in ((YR, "06302025"), (NOW, "06302026")):
        R = [rec(q, c, t, jq if june else None) for c in certs]
        s = lambda k: sum(r[k] for r in R) / 1e3
        bal, na, p9, e1 = s("bal"), s("na"), s("p90"), s("e1"); mod = None if nomod else s("mod")
        nc = [r for r in R if r["co"] is None or r["rec"] is None]
        nco = "" if nc else f"{sum(r['co']-r['rec'] for r in R)/1e3:.1f}"
        b1 = na + p9 + (mod or 0); P = lambda x: 100 * x / bal if bal else float("nan")
        res[q] = dict(b1=P(b1), e1=P(e1), mod=None if nomod else P(mod), b1d=b1, e1d=e1, modd=mod, bal=bal)
        rows.append([cell, f"{q[4:]}-{q[:2]}-{q[2:4]}", len(certs), f"{bal:.1f}", f"{na:.1f}", f"{p9:.1f}", "" if nomod else f"{mod:.1f}", f"{P(b1):.3f}", f"{e1:.1f}", f"{P(e1):.3f}", nco, variant])
    a, b = res[YR], res[NOW]
    d = lambda k: b[k] - a[k] if b[k] is not None else None
    chg.append((cell, variant, len(certs), b["bal"], a["b1"], b["b1"], d("b1"), b["b1d"] - a["b1d"], a["mod"], b["mod"], d("mod"), None if nomod else b["modd"] - a["modd"], a["e1"], b["e1"], d("e1"), b["e1d"] - a["e1d"]))

for g in ("NYC", "FL", "CA", "TX", "DC"):
    L = [x["fdic_cert"] for x in roster if x["region"] == g and x["lender_class"] == "LOCAL"]
    N = [x["fdic_cert"] for x in roster if x["region"] == g and x["lender_class"] == "NATIONAL"]
    for t in ("MF", "NOO"):
        cell = f"{g}-{t}"; ok = {}
        for c in L + N + ([FLG] if g == "NYC" else []):
            m = [f"{q}:{IT[t][k]}" for q in (YR, NOW) for k in CORE if val(q, c, IT[t][k]) is None]
            ok[c] = not m
            f = Q[NOW][0].get(c, {}).get("form", "no filing")
            if m: drops.append([cell, c, name[c], "NATIONAL" if c in N else "LOCAL", f, Q[YR][0].get(c, {}).get("form", "no filing"), f"{(val(NOW,c,IT[t]['bal']) or 0)/1e3:.1f}", " ".join(m)])
            a, b = rec(YR, c, t), rec(NOW, c, t)
            if a["bal"] is not None and b["bal"] is not None:
                tot = lambda q: val(q, c, "1460") + val(q, c, "F161")
                gr = tot(NOW) / tot(YR) - 1 if tot(YR) else float("inf")
                banks.append([cell, c, name[c], "NATIONAL" if c in N else "FLAGSTAR" if c == FLG else "LOCAL", "yes" if ok[c] else "no", f"{100*gr:.1f}"] + [("" if r[k] is None else f"{r[k]/1e3:.2f}") for r in (a, b) for k in CORE])
        K = [c for c in L if ok[c]]
        big = max(K, key=lambda c: val(NOW, c, IT[t]["bal"]))
        gro = [c for c in K if (val(NOW, c, "1460") + val(NOW, c, "F161")) > 1.25 * (val(YR, c, "1460") + val(YR, c, "F161"))]
        print(f"{cell}: roster local {len(L)}, usable {len(K)}; largest {name[big]}; grew >25%: {[name[c] for c in gro]}")
        agg(cell, t, K, "primary")
        agg(cell, t, [c for c in K if c != big], "ex_largest")
        if gro: agg(cell, t, [c for c in K if c not in gro], "ex_growth_over_25pct")
        if g == "CA": agg(cell, t, [c for c in K if c != BANC], "ex_banc_of_california")
        agg(cell, t, K + [c for c in N if ok[c]], "plus_national")
        if g == "NYC":
            agg(cell, t, [FLG], "flagstar_only"); agg(cell, t, K + [FLG], "with_flagstar")
        for dc, dn, lab in (("CA", "33539", "desk_ex_preferred_bank"), ("TX", "5510", "desk_ex_frost")):
            if g == dc: agg(cell, t, [c for c in K if c != dn], lab)
        agg(cell, t, L, "desk_all_local_june_modified", june=True)
        agg(cell, t, L, "desk_all_local_b1_without_modified", nomod=True)

def w(fn, head, data):
    with open(os.path.join(out, fn), "w", newline="") as fh:
        z = csv.writer(fh, delimiter="\t", lineterminator="\n"); z.writerow(head.split()); z.writerows(data)
w("B.tsv", "cell date banks balance_musd nonaccrual_musd pd90_musd modified_musd b1_pct e1_musd e1_pct nco_ytd_musd variant", rows)
w("dropped_banks.tsv", "cell fdic_cert bank lender_class form_2026q3 form_2025q3 balance_musd_2026q3 blank_items", drops)
w("bank_detail.tsv", "cell fdic_cert bank group in_primary growth_mf_noo_pct bal_25 na_25 pd90_25 mod_25 e1_25 bal_26 na_26 pd90_26 mod_26 e1_26", banks)
f = lambda x, n=3: "" if x is None else f"{x:.{n}f}"
w("changes.tsv", "cell variant banks balance_musd_2026q3 b1_25 b1_26 b1_chg_pt b1_chg_musd mod_25 mod_26 mod_chg_pt mod_chg_musd e1_25 e1_26 e1_chg_pt e1_chg_musd",
  [[r[0], r[1], r[2], f(r[3], 1)] + [f(x, 1) if i in (3, 7, 11) else f(x) for i, x in enumerate(r[4:])] for r in chg])
upd = [(c, name[c], Q[YR][0][c]["upd"], Q[NOW][0][c]["upd"]) for c in name if c in Q[YR][0]]
w("submission_dates.tsv", "fdic_cert bank last_updated_2025q3 last_updated_2026q3", upd)
