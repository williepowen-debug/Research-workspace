"""Analysis for DESIGN_DRAFT.md v2 (fixed on Will's word 2026-12-02 00:45 ET).

Usage: python3 analyze.py EXTRACT_DIR OUT_JSON [--issuers Exeter,Santander,Bridgecrest,GM]
Reads the per-file extracts written by fetch_extract.py. Prints and writes every
pre-registered number: Gate G1, the graded contrast with its 95% interval, the
verdict, and the reported (ungraded) lines.
"""
import sys, gzip, csv, json, statistics, pathlib
from collections import defaultdict

ISSUER = {"EART": "Exeter", "SDART": "Santander", "BLAST": "Bridgecrest", "AMCAR": "GM"}
BORDER = {"TX", "CA", "AZ", "NM"}
SEED, NBOOT = 20261202, 2000


def ym(s):
    """'10-31-2026' or '10/2026' or '03/2022' -> months since year 0."""
    s = s.replace("/", "-").split("-")
    if len(s) == 3:
        m, y = int(s[0]), int(s[2])
    else:
        m, y = int(s[0]), int(s[1])
    return y * 12 + (m - 1)


def lab(k):
    return f"{k // 12}-{k % 12 + 1:02d}"


def f(x):
    try:
        return float(x)
    except Exception:
        return 0.0


def score_band(s):
    v = f(s)
    if v <= 0:
        return "na"
    return "<550" if v < 550 else "550-599" if v < 600 else "600-649" if v < 650 else ">=650"


def load_trust(d):
    """One file per reporting month (latest filing wins). Returns events, flags-by-month, first30."""
    files = {}
    for p in sorted(d.glob("*.tsv.gz")):
        with gzip.open(p, "rt") as fh:
            first = fh.readline(); second = fh.readline()
        if not second:
            continue
        end = second.split("\t")[2]
        files[ym(end)] = p  # sorted by filing date, so a later filing for the same month wins
    events, flags, first30, present = {}, defaultdict(dict), {}, defaultdict(set)
    for m in sorted(files):
        with gzip.open(files[m], "rt") as fh:
            for r in csv.DictReader(fh, delimiter="\t"):
                a = r["assetNumber"]
                present[m].add(a)
                if f(r["currentDelinquencyStatus"]) >= 30 and a not in first30:
                    first30[a] = m
                if r["zeroBalanceCode"] == "4":
                    # The charged-off amount is reported only in the charge-off month (0 afterwards),
                    # so the follow-up lookup keys on the zero-balance code alone (fix, 2026-12-02 01:15 ET).
                    flags[m][a] = r["repossessedIndicator"]
                    zb = r["zeroBalanceEffectiveDate"]
                    if zb and ym(zb) == m and f(r["chargedoffPrincipalAmount"]) > 0 and a not in events:
                        events[a] = dict(month=m, state=r["obligorGeographicLocation"],
                                         score=score_band(r["obligorCreditScore"]),
                                         mob=(m - ym(r["originationDate"])) // 12 if r["originationDate"] else -1,
                                         amt=f(r["chargedoffPrincipalAmount"]), flag0=r["repossessedIndicator"])
    return events, flags, first30, present, sorted(files)


def main():
    src, out = pathlib.Path(sys.argv[1]), sys.argv[2]
    keep = None
    if "--issuers" in sys.argv:
        keep = set(sys.argv[sys.argv.index("--issuers") + 1].split(","))
    res = {"gate_G1": {}, "coverage": {}, "missing_at_follow_up": {}}
    loans = []  # graded population rows
    b12 = []
    for d in sorted(p for p in src.iterdir() if p.is_dir()):
        tag = d.name
        iss = ISSUER[tag.split("20")[0]]
        if keep and iss not in keep:
            continue
        ev, fl, first30, present, months = load_trust(d)
        res["coverage"][tag] = dict(files=len(months), first=lab(months[0]) if months else None,
                                    last=lab(months[-1]) if months else None, chargeoffs=len(ev))
        # Gate G1: April 2026 charge-offs, flag in April file vs October file
        apr, octo = ym("04/2026"), ym("10/2026")
        g = dict(n=0, f_to_t=0, t_to_f=0, same=0, missing=0)
        for a, e in ev.items():
            if e["month"] != apr:
                continue
            g["n"] += 1
            later = fl.get(octo, {}).get(a)
            if later is None:
                g["missing"] += 1
            elif e["flag0"] == "false" and later == "true":
                g["f_to_t"] += 1
            elif e["flag0"] == "true" and later == "false":
                g["t_to_f"] += 1
            else:
                g["same"] += 1
        res["gate_G1"][tag] = g
        miss = 0
        for a, e in ev.items():
            fu = e["month"] + 6
            if fu not in present:
                continue  # no follow-up file yet
            flag6 = fl.get(fu, {}).get(a)
            if flag6 is None:
                miss += 1
                continue
            row = dict(e, tag=tag, issuer=iss, asset=a, norepo6=(flag6 == "false"),
                       first30=first30.get(a))
            loans.append(row)
            fu12 = e["month"] + 12
            if iss == "Bridgecrest" and fu12 in present:
                f12 = fl.get(fu12, {}).get(a)
                if f12 is not None:
                    b12.append((e["month"], flag6 == "false", f12 == "false"))
        res["missing_at_follow_up"][tag] = miss

    B0, B1 = (ym("07/2023"), ym("12/2024")), (ym("07/2025"), ym("04/2026"))
    CAL0 = set(range(ym("07/2023"), ym("12/2023") + 1)) | set(range(ym("01/2024"), ym("04/2024") + 1))

    def period(m, matched=False):
        if matched:
            return "before" if m in CAL0 else ("after" if B1[0] <= m <= B1[1] else None)
        return "before" if B0[0] <= m <= B0[1] else ("after" if B1[0] <= m <= B1[1] else None)

    def cell(r):
        return (r["score"], r["mob"], (r["month"] % 12) // 3)

    def counts(rows):
        """(issuer, grp, per, cell) -> [loans, not-repossessed at 6 months]."""
        c = defaultdict(lambda: [0, 0])
        for r in rows:
            k = (r["issuer"], r["grp"], r["per"], cell(r))
            c[k][0] += 1; c[k][1] += int(r["norepo6"])
        return c

    def shares(rows=None, cnt=None):
        """Per issuer: reweighted not-repo shares by group and period; returns contrast and parts."""
        cnt = cnt if cnt is not None else counts(rows)
        by = defaultdict(dict)
        for (iss, grp, per, cl), v in cnt.items():
            by[(iss, grp, per)][cl] = v
        out, wsum, tot = {}, 0.0, 0.0
        for iss in sorted({k[0] for k in cnt}):
            part = {}
            for grp in ("border", "other"):
                b, a = by.get((iss, grp, "before"), {}), by.get((iss, grp, "after"), {})
                common = [c for c in b if c in a and b[c][0] > 0 and a[c][0] > 0]
                if not common:
                    part = None; break
                nb = sum(b[c][0] for c in common); na = sum(a[c][0] for c in common)
                sb = sum(b[c][1] for c in common) / nb
                sa = sum((b[c][0] / nb) * (a[c][1] / a[c][0]) for c in common)
                part[grp] = dict(before=sb, after_rw=sa, n_before=sum(v[0] for v in b.values()),
                                 n_after=sum(v[0] for v in a.values()),
                                 off_support=sum(v[0] for v in b.values()) - nb + sum(v[0] for v in a.values()) - na)
            if part is None:
                continue
            c = (part["border"]["after_rw"] - part["border"]["before"]) - (part["other"]["after_rw"] - part["other"]["before"])
            w = sum(part[g]["n_before"] + part[g]["n_after"] for g in part)
            out[iss] = dict(contrast_pp=100 * c, weight=w, parts=part)
            wsum += w * c; tot += w
        return (100 * wsum / tot if tot else None), out

    def prep(rows, matched=False, grpfn=None):
        o = []
        for r in rows:
            p = period(r["month"], matched)
            if p is None:
                continue
            o.append(dict(r, per=p, grp=(grpfn or (lambda s: "border" if s in BORDER else "other"))(r["state"])))
        return o

    pop = prep(loans)
    point, per_iss = shares(pop)
    cells = defaultdict(int)
    for r in pop:
        cells[(r["grp"], r["per"])] += 1
    import numpy as np
    rng = np.random.default_rng(SEED)
    strata = defaultdict(lambda: defaultdict(int))
    for r in pop:
        strata[(r["tag"], r["issuer"], r["grp"], r["per"])][(cell(r), int(r["norepo6"]))] += 1
    strata = {k: (list(v.keys()), np.array(list(v.values()), dtype=float)) for k, v in strata.items()}
    boots = []
    for _ in range(NBOOT):
        cnt = defaultdict(lambda: [0, 0])
        for (tag, iss, grp, per), (cats, w) in strata.items():
            draw = rng.multinomial(int(w.sum()), w / w.sum())
            for (cl, nr), k in zip(cats, draw):
                if k:
                    e = cnt[(iss, grp, per, cl)]; e[0] += int(k); e[1] += int(k) * nr
        boots.append(shares(cnt=cnt)[0])
    nfail = sum(x is None for x in boots)
    boots = sorted(x for x in boots if x is not None)
    lo, hi = (boots[int(0.025 * len(boots))], boots[int(0.975 * len(boots)) - 1]) if boots else (None, None)
    if point is None or not boots:
        verdict = "NO VERDICT (no common support)"
    elif min(cells.values()) < 300 or len(cells) < 4:
        verdict = "NO VERDICT (cell under 300)"
    elif point >= 3.0 and lo > 0:
        verdict = "CONSISTENT"
    elif point <= 1.0 or hi < 3.0:
        verdict = "INCONSISTENT"
    else:
        verdict = "NO VERDICT"
    res["graded"] = dict(contrast_pp=point, ci95=[lo, hi], verdict=verdict, boot_failed=nfail,
                         cells={f"{g}|{p}": n for (g, p), n in cells.items()}, per_issuer=per_iss)

    # Reported, ungraded lines
    res["calendar_matched"] = dict(zip(("contrast_pp", "per_issuer"), shares(prep(loans, matched=True))))
    res["trusts_2022_2023_only"] = dict(zip(("contrast_pp", "per_issuer"),
                                            shares([r for r in pop if not r["tag"].endswith("2024-1")])))

    def raw(rows, sel):
        s = [r for r in rows if sel(r)]
        if not s:
            return None
        return dict(n=len(s), norepo_share_loans=sum(r["norepo6"] for r in s) / len(s),
                    norepo_share_dollars=sum(r["amt"] for r in s if r["norepo6"]) / sum(r["amt"] for r in s))

    desc = {}
    for iss in sorted({r["issuer"] for r in pop}):
        for grp in ("border", "other", "FL", "all"):
            for p in ("before", "after"):
                sel = (lambda r, i=iss, g=grp, pp=p: r["issuer"] == i and r["per"] == pp and
                       (g == "all" or (g == "FL" and r["state"] == "FL") or (g in ("border", "other") and r["grp"] == g)))
                desc[f"{iss}|{grp}|{p}"] = raw(pop, sel)
    res["descriptive_shares_unweighted"] = desc
    flrows = [r for r in prep(loans, grpfn=lambda s: "border" if s == "FL" else ("x" if s in BORDER else "other")) if r["grp"] != "x"]
    res["florida_vs_other_contrast"] = dict(zip(("contrast_pp", "per_issuer"), shares(flrows)))
    spd = defaultdict(list)
    for r in pop:
        if r["first30"] is not None and r["first30"] <= r["month"]:
            spd[f"{r['issuer']}|{r['grp']}|{r['per']}"].append(r["month"] - r["first30"])
    res["months_first30_to_chargeoff_median"] = {k: dict(n=len(v), median=statistics.median(v)) for k, v in sorted(spd.items())}
    if b12:
        bb = [x for x in b12 if B0[0] <= x[0] <= B0[1]]
        if bb:
            res["bridgecrest_6_vs_12_before"] = dict(n=len(bb), norepo6=sum(x[1] for x in bb) / len(bb),
                                                     norepo12=sum(x[2] for x in bb) / len(bb))
    json.dump(res, open(out, "w"), indent=1, default=str)
    print(json.dumps({k: res[k] for k in ("gate_G1", "coverage", "missing_at_follow_up")}, indent=1))
    print("GRADED:", json.dumps({k: res["graded"][k] for k in ("contrast_pp", "ci95", "verdict", "cells")}))


if __name__ == "__main__":
    main()
