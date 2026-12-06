#!/usr/bin/env python3
"""Q30 (collection/QUESTIONS.md, defined 2026-12-04 17:36 ET, e527caa129): KRE put open interest, 12/03 close -> 12/04 close.
M1 all puts with expiry after 2026-12-04; M2 expiries 2026-12-11..2027-01-15, strikes 62..66 inclusive. OCC series search, symbol KRE only.
Run from the repository root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-05_Q30/q30.py
Vintages come from options/history/oi_vintage.tsv (data test), checked here by sha256."""
import pathlib, hashlib, importlib.util
import pandas as pd
ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / ".git").exists())
OPT = ROOT / "AGENTS/KREW/collection/options"
spec = importlib.util.spec_from_file_location("ob", OPT / "build.py"); ob = importlib.util.module_from_spec(spec); spec.loader.exec_module(ob)
V = pd.read_csv(OPT / "history/oi_vintage.tsv", sep="\t", dtype=str)

def load(vintage):
    r = V[V.vintage == vintage].iloc[-1]; p = OPT / r.folder / "source/occ_series_search_KRE.txt"
    assert hashlib.sha256(p.read_bytes()).hexdigest() == r.occ_sha256, f"sha mismatch {p}"
    o = ob.read_occ_series(p); return o[(o.occ_symbol == "KRE") & (o.side == "put")], r.folder

def change(v0, v1):
    a, fa = load(v0); b, fb = load(v1)
    m = b.merge(a, on=["expiry", "strike", "side"], how="outer", suffixes=("", "_0")).fillna({"occ_oi": 0, "occ_oi_0": 0})
    m = m[m.expiry > v1]; m["chg"] = m.occ_oi - m.occ_oi_0
    m2 = m[(m.expiry >= "2026-12-11") & (m.expiry <= "2027-01-15") & (m.strike >= 62) & (m.strike <= 66)]
    return m, m2, fa, fb

print("CHECK, the 12/03 reference in Q30's definition (M2 +30,259 to 341,821):")
m, m2, fa, fb = change("2026-12-02", "2026-12-03")
print(f"  12/02 -> 12/03 ({fa} -> {fb}): M1 {int(m.chg.sum()):+,}; M2 {int(m2.chg.sum()):+,} to {int(m2.occ_oi.sum()):,} open")
m, m2, fa, fb = change("2026-12-03", "2026-12-04")
M1, M2 = int(m.chg.sum()), int(m2.chg.sum())
state = "BUILD" if M1 >= 50_000 else "UNWIND" if M1 <= -50_000 else "FLAT"
sd = "SHORT-DATED BUILD" if M2 >= 15_000 else "no short-dated build"
print(f"Q30, 12/03 close -> 12/04 close ({fa} -> {fb}):")
print(f"  M1 all puts after 12/04: {M1:+,} ({int(m.occ_oi_0.sum()):,} -> {int(m.occ_oi.sum()):,})  -> {state}")
print(f"  M2 12/11..1/15, $62-66: {M2:+,} ({int(m2.occ_oi_0.sum()):,} -> {int(m2.occ_oi.sum()):,})  -> {sd}")
print(f"  informed-bet sign (BUILD and SHORT-DATED BUILD): {'SHOWS' if state == 'BUILD' and M2 >= 15_000 else 'does not show'}")
print("  by expiry (puts, net change):"); print(m.groupby("expiry").chg.sum().astype(int).to_string())
print("  M2 by expiry and strike:"); print(m2.pivot_table(index="expiry", columns="strike", values="chg", aggfunc="sum").fillna(0).astype(int).to_string())
print("  largest put changes:"); print(m.reindex(m.chg.abs().sort_values(ascending=False).index).head(10)[["expiry", "strike", "occ_oi_0", "occ_oi", "chg"]].to_string(index=False))
