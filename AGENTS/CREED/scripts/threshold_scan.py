#!/usr/bin/env python3
"""
CREED BOOT-TIME THRESHOLD SCAN
==============================
Reads every CREED-T row in registry/THRESHOLDS.tsv, resolves its source_of_truth
vectors in workbook/VX.tsv, and compares the CURRENT VALUE against the FROZEN BAND
-- at boot, before the session does any work.

WHY THIS EXISTS
---------------
This is CREED-T-02's root cause. On 2026-08-13, mid-cycle, CREED wrote "66% of $6.0B"
into its own workbook -- the T-02 metric, against a frozen band of 50 -- and did not
grade it. The trigger had been fireable since the June print and was not noticed for
~6 weeks. No boot step read the registry, so nothing compared a value to its band
until a human happened to look.

The FORUM-5 K5 test falsified the obvious hypothesis: dark-cadence was NOT the defect.
CREED was awake, holding the number, with the band written down. Nothing connected them.

WHAT IT REFUSES TO DO
---------------------
*** IT NEVER PRINTS "ALL CLEAR". ***
Most registry rows do NOT carry both a numeric band and a metric vector, so a numeric
pass covers a minority of the registry and says NOTHING about the rest. The summary is
built so that a clean numeric pass cannot be misread as a clean registry. Every
unscannable row is ENUMERATED BY NAME and BY REASON on every run -- silence about them
is the failure mode, not brevity.
(No count is written in this docstring ON PURPOSE. The counts move whenever a vector or
a trigger is added, and a hardcoded one rots into a false claim -- the defect class this
desk keeps finding in others, and found in its own README on 2026-08-27, where a stale
"14 comment lines" sat inside the warning against hardcoding. The scan COMPUTES its
counts and prints them; derive them from a run, never quote them from here.)

*** IT NEVER SUPPRESSES A COMPARISON. ***
Rows whose comparison is not currently VALID (basis defect, undeclared basis) are
labelled BLOCKED -- but their raw arithmetic is still printed. A block downgrades a
verdict; it never hides a number. A hardcoded block that silently swallowed a real
crossing would reproduce the exact class this script exists to catch.

*** IT IS NOT AN ADJUDICATOR. ***
A TRIPPED line is an instruction to GO GRADE THE TRIGGER at primary, not a fire.
Adjudication is a CREED act performed against primary sources and recorded in
registry/CREED_T_FIRED_LOG.tsv. This script reads state; it never writes any.

Exit: 0 = nothing needs attention · 1 = something does (TRIPPED / NEAR / broken pointer).
Both exits still print the full unscannable register.
"""

import datetime
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))
THRESHOLDS = os.path.join(REPO, "AGENTS/CREED/registry/THRESHOLDS.tsv")
VX = os.path.join(REPO, "AGENTS/CREED/workbook/VX.tsv")
FIRED = os.path.join(REPO, "AGENTS/CREED/registry/CREED_T_FIRED_LOG.tsv")
# Obligation (D), Will-ruled 2026-08-27: band base-rating is keyed to n=12 observations and THIS script is the
# named COUNTER. It was not implemented until 2026-09-29 (CATO CW5). n = distinct CANONICAL numeric periods per
# vector in VX_HISTORY (Role column, CATO CW3), never physical rows. CREED_VX_HISTORY overrides the path for fixtures.
HISTORY = os.environ.get("CREED_VX_HISTORY") or os.path.join(REPO, "AGENTS/CREED/workbook/VX_HISTORY.tsv")
BASE_RATE_N = 12

# Distance from band, as a fraction of |band|, at which a row is called NEAR.
NEAR_FRAC = 0.05

# ---------------------------------------------------------------------------
# BASIS BLOCKS -- rows whose numeric comparison is NOT currently a valid verdict.
#
# ⚠️ EVERY ENTRY HERE IS A LIVE DEFECT WITH AN OPEN RULING, NOT A PERMANENT EXEMPTION.
#    Each MUST be deleted the moment Will rules the underlying item -- a stale entry
#    silently downgrades a real crossing, which is this script's own worst failure mode.
#    That is why each carries the obligation that clears it: grep the reason, not the id.
#
#    Blocked rows STILL PRINT their arithmetic. BLOCKED means "this comparison is not a
#    verdict", never "do not look".
# ---------------------------------------------------------------------------
BASIS_BLOCKS = {
    # CREED-T-03's basis block was CLEARED 2026-08-27 by Will's in-session ruling: the QBP
    # nonfarm-nonresidential COMBINED cell is now the DECLARED canonical basis, so band and
    # value are no longer on different bases. The row is NOT thereby "comparable", though --
    # its LEVEL LEG IS SUSPENDED with no replacement level (n=4 is too thin to set one), so it
    # has no numeric bar to scan against and is enumerated in the unscannable register instead.
    # Removing it from BASIS_BLOCKS without that suspension would have made a stale 3.40 read
    # as a live comparable bar -- the exact "cleared a block, created a worse state" move this
    # scan exists to prevent.
    # CREED-T-08a's basis block was CLEARED 2026-09-26: Will RULED the basis TOTAL-RETURN on
    # 2026-09-10 (WQ-215, prospective; re-anchor rider adopted), encoded at THRESHOLDS header (B)
    # on 2026-09-26. VX-7.01's value cell LEADS with the TR figure, so the first-number parse
    # reads the ruled basis. The row fired 2026-09-24 on that basis (CREED_T_FIRED_LOG.tsv).
    # The block sat 16 days past the ruling because CREED was dark -- the stale-entry failure
    # mode the header warns about, bounded here only by the desk being asleep too.
}


def rows(path, prefix):
    """Rows matching a prefix. Never tail -n +2: the comment block above the header
    grows whenever an obligation is logged, so any hardcoded offset is a future defect."""
    out = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith(prefix):
                out.append(line.rstrip("\n").split("\t"))
    return out


def first_number(text):
    """First signed decimal in a prose cell. Returns None when there is nothing to parse."""
    m = re.search(r"[-+]?\d+(?:\.\d+)?", text.replace(",", ""))
    return float(m.group()) if m else None


def parse_context(text, width=34):
    """The parsed number shown in its surrounding text, so a reader can eyeball whether
    first_number() grabbed the RIGHT number. These cells are prose: re-wording one can
    silently change what gets parsed, and a wrong-but-plausible parse is exactly the
    'real number carrying the wrong basis' failure this desk calls its dominant one.
    Print the provenance; never ask anyone to trust the extraction."""
    m = re.search(r"[-+]?\d+(?:\.\d+)?", text.replace(",", ""))
    if not m:
        return ""
    s = text.replace(",", "")
    lo, hi = max(0, m.start() - 4), min(len(s), m.end() + width)
    return ("…" if lo else "") + s[lo:hi].replace("\t", " ") + ("…" if hi < len(s) else "")


def all_numbers(text):
    return [float(x) for x in re.findall(r"[-+]?\d+(?:\.\d+)?", text.replace(",", ""))]


# Strict: exactly one dot, digits both sides. A looser [\d.]+ swallows the range
# shorthand "VX-CREED-10.01..10.05" whole and invents a vector that cannot exist —
# which this script's OWN FIRST RUN did, reporting a phantom pointer defect against
# CREED-T-08b whose five vectors are all present and fine.
# [[finding_test_the_guard_not_just_the_guarded]] — a guard's v1 fails on first RUN,
# and it failed here in the guard's single most load-bearing direction: FABRICATING a
# defect in the very check built to find real ones. Caught before commit by running it.
VEC_RE = re.compile(r"VX-CREED-\d+\.\d+")
RANGE_RE = re.compile(r"VX-CREED-(\d+)\.(\d+)\s*\.\.\s*(?:VX-CREED-)?(\d+)\.(\d+)")


def vectors_named(src):
    """Every vector a source_of_truth cell names, expanding '10.01..10.05' range shorthand.
    Returns (ids, note) — note is non-empty when shorthand was expanded, because a reader
    should see that the scan interpreted the cell rather than read it literally."""
    ids, note = [], ""
    for maj1, min1, maj2, min2 in RANGE_RE.findall(src):
        if maj1 == maj2 and int(min1) <= int(min2):
            span = [f"VX-CREED-{maj1}.{str(i).zfill(len(min1))}"
                    for i in range(int(min1), int(min2) + 1)]
            ids.extend(span)
            note = f"expanded range shorthand → {len(span)} vectors"
    src_wo_ranges = RANGE_RE.sub(" ", src)
    ids.extend(VEC_RE.findall(src_wo_ranges))
    seen, out = set(), []
    for v in ids:
        if v not in seen:
            seen.add(v)
            out.append(v)
    return out, note


def load_vectors():
    out = {}
    for r in rows(VX, "VX-CREED-"):
        if len(r) >= 10:
            out[r[0]] = {"value": r[3], "state": r[7], "updated": r[9],
                         "name": r[1], "text": " ".join(r[1:8])}
    return out


# --- "NO VECTOR CITED" is not the same claim as "no vector EXISTS" ------------
# Added 2026-08-27 (month-1 band revisit). This scan's FIRST run reported T-06 and
# T-06b as "NO METRIC VECTOR -- UNTRIPPABLE BY CONSTRUCTION". The registry fact was
# right and the WORLD fact was wrong: VX-CREED-5.01's value cell reads "CLUSTER of
# realized comps >30% below basis" -- T-06's metric verbatim -- and its RED band
# reads "fund gates", which is T-06b's whole trigger. Same for T-04 and VX-8.01.
# They were UNWIRED, not uninstrumented -- a strictly better state and a far cheaper
# fix (a pointer, not a build). The old wording pointed the reader at exactly the
# wrong remedy: build a duplicate, or downgrade a working bar to qualitative.
# So: before calling a row untrippable, LOOK for the instrument.
_STOP = {"of", "to", "the", "and", "or", "a", "an", "in", "on", "vs", "per", "rate",
         "cre", "cmbs", "us", "new", "total"}


def candidate_vectors(metric, vectors, min_hits=2):
    """Vectors whose text shares >=min_hits distinctive tokens with the metric name.
    Deliberately a LEAD, never a verdict -- the scan prints it for a human to confirm."""
    toks = {t for t in re.split(r"[^A-Za-z0-9]+", metric.lower())
            if len(t) > 2 and t not in _STOP}
    if not toks:
        return []
    scored = []
    for vid, v in vectors.items():
        text = v["text"].lower()
        hits = sum(1 for t in toks if t in text)
        if hits >= min_hits:
            scored.append((hits, vid, v["name"]))
    return [(vid, name, h) for h, vid, name in sorted(scored, reverse=True)[:3]]


HISTORY_ROLES = {"CANONICAL", "SUPERSEDED", "DUPLICATE", "PLACEHOLDER", "CONTEXT", "BASIS-MARKER"}
HISTORY_REQUIRED = ("Vector_ID", "Date", "Value", "Role", "Basis")


def period_cadence(p):
    """'monthly' / 'quarterly' / 'daily' for a REAL calendar period, else None. `2025-13` and `2026-02-30` are None."""
    m = re.fullmatch(r"(\d{4})-(\d{2})", p)
    if m:
        return "monthly" if 1 <= int(m.group(2)) <= 12 else None
    if re.fullmatch(r"\d{4}-Q[1-4]", p):
        return "quarterly"
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", p):
        try:
            datetime.date.fromisoformat(p)
            return "daily"
        except ValueError:
            return None
    return None


def validate_history(path):
    """Validate VX_HISTORY BEFORE counting (CATO CW5 residual, finished 2026-09-30).

    Returns (fatal, series, invalid):
      fatal   -- str when the file cannot support ANY count (missing, empty, a required header absent, no data
                 rows). Missing evidence is never reported as a valid zero.
      series  -- {vector: set(periods)} for vectors whose CANONICAL rows all pass.
      invalid -- {vector: [reasons]}: the vector is withheld from the count, never counted as n or DUE. One bad
                 series does not suppress the others.
    Per CANONICAL row: numeric Value, a real calendar period, a non-blank Basis. Per vector: one cadence, one
    Basis, one CANONICAL row per period (a conflicting duplicate is REJECTED here, not silently de-duplicated).
    Every row: Role in the vocabulary, a real calendar period (a mistyped Role could be a hidden CANONICAL).
    creed_selfcheck.py imports this function, so the boot counter and the closeout check cannot disagree."""
    if not os.path.exists(path):
        return f"{path} is missing", {}, {}
    hdr, data = None, []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            f = line.rstrip("\n").rstrip("\r").split("\t")
            if f[0] == "Vector_ID":
                hdr = f
            elif f[0].startswith("VX-CREED"):
                data.append(f)
    if hdr is None:
        return f"{path} has no header row (empty or unreadable)", {}, {}
    missing = [c for c in HISTORY_REQUIRED if c not in hdr]
    if missing:
        return f"{path} header lacks {missing}", {}, {}
    if not data:
        return f"{path} has a header but no VX-CREED data rows -- no evidence, not n=0", {}, {}

    invalid, canon = {}, {}
    for f in data:
        row = dict(zip(hdr, f))
        vid, per = row["Vector_ID"], row.get("Date", "")
        role, basis, val = row.get("Role", ""), row.get("Basis", "").strip(), row.get("Value", "")
        bad = invalid.setdefault(vid, [])
        if role not in HISTORY_ROLES:
            bad.append(f"{per}: Role {role!r} not in the vocabulary")
        if period_cadence(per) is None:
            bad.append(f"period {per!r} is not a real YYYY-MM / YYYY-Qn / YYYY-MM-DD")
        if role != "CANONICAL":
            continue
        if not re.fullmatch(r"-?\d+(\.\d+)?", val):
            bad.append(f"{per}: CANONICAL value {val!r} is not numeric")
        if not basis:
            bad.append(f"{per}: CANONICAL row has a blank Basis")
        canon.setdefault(vid, []).append((per, basis))

    series = {}
    for vid, recs in canon.items():
        bad = invalid[vid]
        cads = {period_cadence(p) for p, _ in recs} - {None}
        if len(cads) > 1:
            bad.append(f"mixed cadence {sorted(cads)} -- not one comparable series")
        bases = {b for _, b in recs if b}
        if len(bases) > 1:
            bad.append(f"{len(bases)} different Basis values -- not comparable observations: {sorted(bases)}")
        seen = {}
        for p, _ in recs:
            seen[p] = seen.get(p, 0) + 1
        for p, n in seen.items():
            if n > 1:
                bad.append(f"{p}: {n} CANONICAL rows for one period (conflict; exactly one is eligible)")
        if not bad:
            series[vid] = set(seen)
    return None, series, {v: r for v, r in invalid.items() if r}


def load_fired():
    return {r[0]: r[1] for r in rows(FIRED, "CREED-T") if len(r) >= 2}


# SUSTAIN LEGS (added 2026-10-30, DAEDALUS profile-refresh item 6). A trigger whose sustain is "N
# consecutive prints" passes its band on leg 1 without firing. Before this, the scan printed
# 🔴🔴 TRIPPED / "the K5 state" (rc 1) at EVERY boot for a leg already graded at primary, which
# trained the reader to override the scan's loudest line. Now a GRADED leg is recognised -- but ONLY
# when the registry row's CURRENT state cell says "STATE <date>: LEG k OF n -- <Period> ... <value> ["
# AND the live vector shows that SAME value AND that SAME period tag. A new print (another period,
# even at the same value) or a missing/unparseable state falls back to TRIPPED: fail closed.
LEG_RE = re.compile(r"^\W*STATE (\d{4}-\d\d-\d\d): LEG (\d+) OF (\d+) -- ([A-Z][a-z]{2})\b[^\[]*?(-?\d+(?:\.\d+)?)\s*\[")


def graded_leg(state_cell, cur, vec_value):
    m = LEG_RE.match(state_cell or "")
    if not m:
        return None
    date, k, n, period, val = m.groups()
    if int(k) >= int(n) or float(val) != cur:
        return None
    tags = re.findall(r"\[([^\]]*)\]", vec_value or "")
    if not any(re.search(r"\b" + period + r"\b", t) for t in tags):
        return None
    return {"date": date, "k": int(k), "n": int(n), "period": period}


def trips(op, value, band):
    if op == ">":
        return value > band
    if op == ">=":
        return value >= band
    if op == "<":
        return value < band
    if op == "<=":
        return value <= band
    return None


def main():
    for p in (THRESHOLDS, VX, FIRED):
        if not os.path.exists(p):
            print(f"THRESHOLD SCAN: FAIL-LOUD — missing {p}", file=sys.stderr)
            return 2

    registry = rows(THRESHOLDS, "CREED-T")
    # T-03: RE-POINTED 2026-11-29 (WQ-762 A, Will-ruled) to the FDIC charts-workbook non-owner >$250B
    # series, > 3.40 AND rising AND coverage falling. Its pointer VX-CREED-4.01 still carries the QBP
    # COMBINED cell (a different series), so a numeric pass would compare the wrong basis: it stays
    # unscannable and is graded BY HAND. (8/27-11/29 it sat here as a suspended level leg.)
    LEVEL_SUSPENDED = {"CREED-T-03": "RE-POINTED 2026-11-29 (WQ-762 A, Will-ruled): > 3.40 on the FDIC charts-workbook "
                       "non-owner >$250B series AND rising AND coverage falling. VX-CREED-4.01 carries the QBP COMBINED "
                       "cell, not that series, so no numeric pass. Grade BY HAND at the QBP (next ~late Feb 2027)."}
    vectors = load_vectors()
    fired = load_fired()

    scannable, blocked, unscannable, pointer_defects, expansions = [], [], [], [], []
    counted = []

    for r in registry:
        tid, op, raw_band, src = r[0], r[3], r[4], (r[8] if len(r) > 8 else "")
        band = first_number(raw_band) if op in (">", ">=", "<", "<=") else None
        vecs, range_note = vectors_named(src)
        if vecs and (band is not None or tid in LEVEL_SUSPENDED):
            counted.append((tid, vecs))
        if range_note:
            expansions.append((tid, range_note))

        # Follow the pointer and read what is at the other end. n=3 registry-pointer
        # defects in 8 days (T-08a wrong vector, T-01b DQ-on-an-SS-bar, T-03 baseline
        # not in its cited source) -- all three had rows that EXISTED and READ FINE.
        for v in vecs:
            if v not in vectors:
                pointer_defects.append((tid, v, "named vector does NOT exist in VX.tsv"))

        if tid in LEVEL_SUSPENDED:
            unscannable.append((tid, "⚖️ " + LEVEL_SUSPENDED[tid]))
            continue
        if band is None:
            unscannable.append((tid, f"no numeric band (op={op!r}, band={raw_band[:60]!r})"))
            continue
        if not vecs:
            # A numeric band with no vector CITED. Whether that is UNTRIPPABLE (no
            # instrument exists -- the K5 shape) or merely UNWIRED (the instrument is
            # one file away) is the difference between a build and a pointer, so the
            # scan must not guess. It looks, and says which.
            cands = candidate_vectors(r[2], vectors)
            if cands:
                lead = " · ".join(f"{vid} ({name})" for vid, name, _ in cands)
                unscannable.append((tid, f"⚠️ NUMERIC BAND ({op} {band}) BUT NO VECTOR CITED — "
                                         f"⇒ likely UNWIRED, not untrippable. CANDIDATE ALREADY IN "
                                         f"VX.tsv: {lead}. Confirm by hand, then wire the pointer "
                                         f"(non-band field). DO NOT build a duplicate."))
            else:
                unscannable.append((tid, f"⚠️ NUMERIC BAND ({op} {band}) BUT NO VECTOR CITED AND NO "
                                         f"CANDIDATE FOUND IN VX.tsv — UNTRIPPABLE BY CONSTRUCTION "
                                         f"(the K5 shape)"))
            continue

        live = [v for v in vecs if v in vectors]
        if not live:
            unscannable.append((tid, "every named vector is unresolvable — see pointer defects"))
            continue

        # --- A VALUE CELL THAT RESTATES ITS OWN BAND IS NOT A MEASUREMENT ---------
        # Added 2026-08-27, minutes after the wiring fix above, BECAUSE THE WIRING FIX
        # MANUFACTURED A FALSE 🔴🔴 TRIPPED ON ITS FIRST RUN. VX-CREED-5.01's value cell
        # reads "CLUSTER of realized comps >30% below basis" -- that is the THRESHOLD
        # restated in prose, not a measured quantity. The scan extracted 30 and:
        #   T-06  compared 30 > 30  -- the band against a copy of ITSELF, "0 away"
        #   T-06b compared 30 >= 1  -- a DISCOUNT PERCENT read as a COUNT OF FUND GATES,
        #         and declared it TRIPPED
        # So there are THREE states here, not two: (1) no instrument exists, (2) the
        # instrument exists and is merely unwired, (3) the instrument exists, carries the
        # CONCEPT and the EVIDENCE, and emits NO MEASURED NUMBER. State 3 is the one that
        # is dangerous to wire, because a numeric scan will happily grade prose.
        # A row is opted out explicitly via [QUALITATIVE-VALUE] in source_of_truth; the
        # self-reference check below is the backstop for rows nobody has marked yet.
        if "[QUALITATIVE-VALUE]" in src:
            unscannable.append((tid, f"⚠️ NUMERIC BAND ({op} {band}) AND A VECTOR IS WIRED, BUT THE "
                                     f"VECTOR'S VALUE CELL IS QUALITATIVE — marked [QUALITATIVE-VALUE]. "
                                     f"Wired for EVIDENCE NAVIGATION only. GRADE IT BY HAND; a numeric "
                                     f"pass on this row compares prose."))
            continue
        _probe = first_number(vectors[live[0]]["value"])
        if _probe is not None and band is not None and abs(_probe - band) < 1e-9 \
                and re.search(r"[<>]=?\s*" + re.escape(str(band).rstrip("0").rstrip(".")),
                              vectors[live[0]]["value"]):
            unscannable.append((tid, f"⛔ VALUE CELL RESTATES THE BAND ({op} {band}) — the extracted "
                                     f"number IS the threshold, quoted back. Comparing them measures "
                                     f"NOTHING. Not graded. Mark the row [QUALITATIVE-VALUE] or point it "
                                     f"at a vector that emits a measurement."))
            continue

        vid = live[0]
        cur = first_number(vectors[vid]["value"])
        if cur is None:
            unscannable.append((tid, f"{vid} carries no parseable number"))
            continue

        rec = {"tid": tid, "op": op, "band": band, "vid": vid, "cur": cur,
               "updated": vectors[vid]["updated"],
               "ctx": parse_context(vectors[vid]["value"]),
               "nvals": len(all_numbers(vectors[vid]["value"])),
               "trip": trips(op, cur, band),
               "leg": graded_leg(next((c for c in r[9:] if "STATE 20" in c[:30]), ""),
                                 cur, vectors[vid]["value"]),
               "dist": abs(cur - band),
               "frac": abs(cur - band) / abs(band) if band else None}
        (blocked if tid in BASIS_BLOCKS else scannable).append(rec)

    # ---------------- output ----------------
    print("CREED BOOT THRESHOLD SCAN — current values vs FROZEN bands")
    print(f"  registry: {len(registry)} CREED-T rows · "
          f"{len(scannable)} comparable · {len(blocked)} basis-BLOCKED · "
          f"{len(unscannable)} not scannable")
    print()

    attention = False

    print("  ── COMPARABLE ──")
    for rec in sorted(scannable, key=lambda x: (x["frac"] is None, x["frac"])):
        tid, arrow = rec["tid"], f"{rec['cur']} {rec['op']} {rec['band']}"
        if rec["trip"] and tid in fired:
            print(f"  🔴 FIRED    {tid:12} {arrow}  — exceeds, and FIRED {fired[tid]}. "
                  f"State confirmed, not a new alarm. [{rec['vid']}, {rec['updated']}]")
        elif rec["trip"] and rec.get("leg"):
            g = rec["leg"]
            print(f"  🟠 LEG {g['k']}/{g['n']}  {tid:12} {arrow}  — leg {g['k']} of {g['n']} on the "
                  f"{g['period']} print (registry state cell recorded {g['date']}). Sustain NOT met: "
                  f"not a fire. The next print decides. [{rec['vid']}, {rec['updated']}]")
        elif rec["trip"]:
            attention = True
            print(f"  🔴🔴 TRIPPED {tid:12} {arrow}  — EXCEEDS ITS BAND AND IS NOT IN THE FIRE "
                  f"LEDGER. [{rec['vid']}, {rec['updated']}]")
            print(f"       ⇒ GO GRADE IT AT PRIMARY NOW. This is the K5 state: the number and "
                  f"the band are both on file and nothing has connected them.")
        elif tid in fired:
            attention = True
            print(f"  ⚠️  WAS-FIRED {tid:12} {arrow}  — logged FIRED {fired[tid]} but the current "
                  f"value NO LONGER exceeds. [{rec['vid']}, {rec['updated']}]")
            print(f"       ⇒ A fire is not un-fired by a later print. Reconcile deliberately; "
                  f"never silently clear the ledger.")
        elif rec["frac"] is not None and rec["frac"] <= NEAR_FRAC:
            attention = True
            print(f"  🟠 NEAR     {tid:12} {arrow}  — {rec['dist']:.4g} away "
                  f"({rec['frac']*100:.2f}% of band). [{rec['vid']}, {rec['updated']}]")
        else:
            print(f"  ✅ CLEAR    {tid:12} {arrow}  — {rec['dist']:.4g} away "
                  f"({rec['frac']*100:.1f}% of band). [{rec['vid']}, {rec['updated']}]")
    print("     parsed-from (eyeball these — the cells are prose, not fields):")
    for rec in sorted(scannable, key=lambda x: x["tid"]):
        print(f"       {rec['tid']:12} {rec['cur']:>8}  ←  {rec['ctx']}")

    if blocked:
        print()
        print("  ── BASIS-BLOCKED — arithmetic shown, VERDICT WITHHELD ──")
        for rec in blocked:
            verdict = "would exceed" if rec["trip"] else "would not exceed"
            print(f"  ⛔ BLOCKED  {rec['tid']:12} {rec['cur']} {rec['op']} {rec['band']} "
                  f"({verdict}) [{rec['vid']}, {rec['updated']}]")
            print(f"       parsed-from: {rec['ctx']}"
                  f"   ⚠️ cell holds {rec['nvals']} numbers — extraction is fragile")
            print(f"       {BASIS_BLOCKS[rec['tid']]}")
        print("  ⚠️  A BLOCKED row is NOT a clear row. It cannot be graded on the registered")
        print("      basis at all — which is a worse state than being close to its band.")

    print()
    print("  ── NOT SCANNABLE — enumerated every run, by name and reason ──")
    for tid, why in unscannable:
        print(f"  ·  {tid:12} {why}")
        if "UNTRIPPABLE" in why:
            attention = True

    if expansions:
        print()
        print("  ── shorthand the scan INTERPRETED (not read literally) ──")
        for tid, note in expansions:
            print(f"  ·  {tid:12} {note}")

    if pointer_defects:
        attention = True
        print()
        print("  ── 🔴 REGISTRY POINTER DEFECTS ──")
        for tid, v, why in pointer_defects:
            print(f"  🔴 {tid:12} → {v}: {why}")

    print()
    print(f"  ── n={BASE_RATE_N} BASE-RATING COUNTER (obligation D; distinct CANONICAL periods in VX_HISTORY) ──")
    fatal, canon, invalid_hist = validate_history(HISTORY)
    if fatal:
        attention = True
        print(f"  🔴 FAIL-LOUD: {fatal}. The counter CANNOT run; do not read")
        print("     silence or zero as 'no band is due'.")
    else:
        for tid, vecs in counted:
            for v in vecs:
                if v in invalid_hist:
                    attention = True
                    print(f"  ⛔ INVALID  {tid:12} {v}: history rejected, NOT counted (neither n nor DUE):")
                    for why in invalid_hist[v]:
                        print(f"       · {why}")
                    continue
                n = len(canon.get(v, ()))
                if n == 0:
                    print(f"  ·  {tid:12} {v}: n=0/{BASE_RATE_N} (no CANONICAL rows for this vector)")
                    continue
                if n >= BASE_RATE_N:
                    attention = True
                    print(f"  🟠 DUE      {tid:12} {v}: n={n} >= {BASE_RATE_N} -> the per-band base-rating memo is OWED "
                          f"in registry/ (THRESHOLDS_NOTES header D). Not a fire; not a spawn occasion.")
                else:
                    print(f"  ·  {tid:12} {v}: n={n}/{BASE_RATE_N}")
        print("  Counts only rows with Role=CANONICAL and a numeric Value; placeholders, duplicates,")
        print("  superseded values, context providers and basis markers are excluded by design.")
        print("  A series is counted only if every CANONICAL row has a real period and a Basis, with one")
        print("  cadence, one Basis and no conflicting period; otherwise it prints ⛔ INVALID, never n or DUE.")

    print()
    print("  " + "=" * 74)
    n_ok = len(scannable)
    print(f"  A numeric pass covers {n_ok} of {len(registry)} rows. IT SAYS NOTHING ABOUT THE "
          f"OTHER {len(registry) - n_ok}.")
    print("  This scan CANNOT tell you: whether a band is still the right band; whether a")
    print("  vector's value is fresh or true; whether a qualitative trigger has fired. Those")
    print("  need a session to look. A green here certifies arithmetic on resolvable rows only.")
    print("  " + "=" * 74)

    return 1 if attention else 0


if __name__ == "__main__":
    sys.exit(main())
