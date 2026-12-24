#!/usr/bin/env python3
"""Install KURA (workbook librarian) at the ten desks of batch 2. Run once from the repository root.
Authority: Will, DAEDALUS's window, 2026-12-24 14:12 and 14:20 ET. Writes, per desk: two charter lines, workbook/KURA.md,
KURA_MEMORY.md, KURA_QUEUE.tsv, KURA_QUEUE_ARCHIVE.tsv. Refuses a desk that already has workbook/KURA.md, an anchor that
does not match exactly one line, or a step label already in use. --dry prints what it would do. DAEDALUS, 2026-12-24."""
import os, re, subprocess, sys
DRY = "--dry" in sys.argv
TODAY = "2026-12-24"
Q = "QID\tOpened\tRun\tType\tTarget\tAsk\tState\tClosed\tDisposition\tGroup\n"
STD = "ACTIVE|CONFIRMED"
D = {
 "OZK": dict(idp="KB-OZK-", q="OZQ", live="ACTIVE|LIVE|CONFIRMED", short=False,
   boot=("7a. **R1 corrections check", "7b."), close=("before", "11. **Run session close checklist**", "10b."),
   where="changed parts of `STATUS.md`, `THESIS.md`, `CHANGELOG.md`, `CALENDAR.md`, `TRADE.md`, `workbook/PREDICTIONS.tsv` (OPEN rows only), the current files in `research/threads/`, packets in `inbox/` and `inbox/processed/`",
   part="OZK has no `SCHEMA.tsv`: the 13 columns are the fleet's, and item 6's check of `Status` words does not apply here (`LIVE` and `ACTIVE_PARTIAL` are in use and count as live). A bank figure for a named past quarter or filing does not expire; \"latest\" or \"current\" does. `workbook/KB_INDEX.md` mirrors row and group counts: an ask that changes a count says so. REGINALD owns the regional-bank thesis: where an OZK row disagrees with it, the ask is to match or cite the owner."),
 "AEOLUS": dict(idp="KB-AEO-", q="AEQ", live="ACTIVE|CONFIRMED|WATCH", short=True,
   boot=("6b. **R1 corrections check", "6b-2."), close=("before", "5. **Git**", "4b."),
   where="changed parts of `STATUS.md`, `THESIS.md`, `CALENDAR.md`, `TRADE.md`, `NEXUS_BRIEF.md`, `workbook/PREDICTIONS.tsv` (OPEN rows only), `workbook/VX.tsv`, `workbook/FLOW.tsv`, packets in `inbox/` and `inbox/processed/`",
   part="Live here includes `WATCH`. An observed event, a published past reading or a closed season total does not expire; a forecast, an outlook or a \"current\" condition does. AEOLUS and CORAL share Florida climate and coastal figures and reconcile them to one figure (root canon): where the two disagree, the ask names both rows and asks for the reconciliation, it does not pick a winner."),
 "ORACLE": dict(idp="KB-ORC-", q="ORQ", live=STD, short=False,
   boot=("6a. **R1 corrections check", "6b."), close=("before", "14. **Git**", "13b."),
   where="changed parts of `STATUS.md`, `SCRATCH.md`, `TRADE.md`, `NEXUS_BRIEF.md`, `workbook/VX.tsv`, the current files in `analysis/` and `domain/`, packets in `inbox/` and `inbox/processed/`",
   part="Market odds are pulled live and logged in `workbook/ODDS_LOG.tsv` and `KALSHI_ODDS_LOG.tsv`: never ask for a KB row to carry a current price. A resolved market, a dated odds reading or a scored result does not expire; \"currently trades at\" does. ORACLE has no `PREDICTIONS.tsv`."),
 "LABOR": dict(idp="KB-LAB-", q="LBQ", live="ACTIVE|CONFIRMED|CURRENT|LIVE", short=True,
   boot=("B5c. **R1 corrections check", "B5d."), close=("before", "C6. **Git:**", "C5b."),
   where="changed parts of `STATUS.md`, `workbook/PREDICTIONS.tsv` (OPEN rows only), `workbook/PAYROLL_VINTAGES.tsv`, `workbook/PUBLISHED.tsv`, `docket/CATALYSTS.tsv`, the cards in `docket/` and `docket/graded/`, `NEXUS_BRIEF.md`, packets in `inbox/` and `inbox/processed/`",
   part="Live here includes `CURRENT` and `LIVE`, words the schema may not list. `KB.tsv` is an append-only evidence log: `STATUS.md` holds the live indicator levels, so never ask for a KB row to carry a current level. A first print is a dated fact and does not expire; when a print was later revised, the ask adds the revision and its vintage, it does not overwrite the first print. `VX.tsv` and `FLOW.tsv` are frozen: no ask on them."),
 "CARL": dict(idp="KB-CARL-", q="CAQ", live=STD, short=True,
   boot=("7e. **R1 corrections check", "7f."), close=("before", "16. **Git", "15c."),
   where="changed parts of `STATUS.md`, `ROADMAP.md`, `TEAM.md`, `thesis/CHANGELOG.md`, `thesis/PREDICTIONS.tsv` (OPEN rows only), `docket/CATALYSTS.tsv`, `workbook/VX.tsv`, `TRADE.md`, `NEXUS_BRIEF.md`, packets in `inbox/` and `inbox/processed/`",
   part="CARL's table has 15 columns: `Last_Refreshed` ($14) and `Delegated_To` ($15) follow `Notes`. A row with `Delegated_To` set is owned by that sub-agent or desk after handoff: an ask on it says so and proposes the owner's figure or a pointer, not CARL's own rewrite. Do not read the sub-agents' directories under `sub_agents/` except by a path a CARL row cites. A published past print does not expire; \"latest\" or \"current\" does."),
 "ZHAO": dict(idp="KB-ZHAO-", q="ZHQ", live=STD, short=False,
   boot=("3c. **R1 corrections check", "3d."), close=("before", "6. **Git** — see GIT PROTOCOL below", "5b."),
   where="changed parts of `STATUS.md`, `workbook/PREDICTIONS.tsv` (OPEN rows only), `docket/CATALYSTS.tsv`, `workbook/VX.tsv`, `workbook/FLOW.tsv`, `TRADE.md`, `NEXUS_BRIEF.md`, packets in `inbox/` and `inbox/processed/`",
   part="A published official figure for a named month (TIC, SAFE, PBoC, GACC) does not expire; when it was later revised, the ask adds the revision and its vintage. \"Latest\" or \"current\" does expire. Before an ask touches a row an OPEN prediction reads, check `PREDICTIONS.tsv` for a ruling on that prediction and cite it. SAM owns Japan and BOND owns Treasury auctions: where a ZHAO row disagrees, the ask is to match or cite the owner."),
 "VIOLET": dict(idp="KB-VIO-", q="VIQ", live=STD, short=False,
   boot=("5c. **R1 corrections check", "5d."), close=("before", "14. **Git:**", "13c."),
   where="changed parts of `STATUS.md`, `MEMORY.md`, `CALENDAR.md`, `thesis/VIX_THESIS.md`, `thesis/CHANGELOG.md`, `workbook/PREDICTIONS.tsv` (OPEN rows only), `workbook/CATALYSTS.tsv`, `TRADE.md`, `NEXUS_BRIEF.md`, packets in `inbox/` and `inbox/processed/`",
   part="Volatility levels are pulled live by `scripts/boot.py` and logged in the history tables (`VX_DAILY.tsv`, `MOVE.tsv`, and the others): never ask for a KB row to carry a current level. A dated close or a graded result does not expire; a regime call or a \"current\" reading does. `scripts/validate_workbook.py` enforces the enums at boot: use only words it accepts."),
 "CRUISE": dict(idp="KB-CRU-", q="CRQ", live=STD, short=False,
   boot=("3d. **Ledger staleness check:**", "3e."), close=("after", "7. **If the task changes your thesis or key numbers, update STATUS.md before finishing**", "7b."),
   where="changed parts of `STATUS.md`, `workbook/PREDICTIONS.tsv` (OPEN rows only), `workbook/VX.tsv`, `workbook/FLOW.tsv`, `TRADE.md`, the current files in `domain/`, packets in `inbox/` and `inbox/processed/`",
   part="The desk's live scope was re-set on 2026-10-16 (charter § Live scope): operator dispersion and NCLH, cruise as a consumer-demand read, Florida and Gulf ports. The March fuel-cost mission and the 7/2 arm-CCL ladder are history: a live row that still states either as current is an EXPIRE ask, never a repair. FALCON owns the Gulf theater and BRENT owns the oil price: match or cite the owner. A reported quarter does not expire; guidance and \"current\" bookings do."),
 "CYPHER": dict(idp="KB-CYP-", q="CYQ", live="ACTIVE", short=False,
   boot=("2b. **R1 corrections check:**", "2c."), close=("before", "6. Closeout per root", "5b."),
   where="changed parts of `STATUS.md`, `workbook/INCIDENTS.tsv`, `workbook/ESCALATION_WATCH.tsv`, `workbook/PREDICTIONS.tsv` (OPEN rows only), `docket/CATALYSTS.tsv`, `workbook/VX.tsv`, `TRADE.md`, `NEXUS_BRIEF.md`, packets in `inbox/` and `inbox/processed/`",
   part="CYPHER has no `SCHEMA.tsv` of its own: the schema is `AGENTS/FERT/workbook/SCHEMA.tsv`, enums `AGENTS/VOCABULARIES.tsv`. `workbook/INCIDENTS.tsv` is the incident ledger and outranks a fact row on an incident's dates, class and confirmation state. \"No compromise confirmed\" is weak evidence, not an all-clear: never propose wording that turns it into one. CYPHER owns the event; the bank, insurance, energy and grid consequences belong to the desks its charter names."),
 "CREED": dict(idp="KB-CREED-", q="CEQ", live=STD, short=False,
   boot=("7b. **R1 corrections check", "7c."), close=("before", "9. Git per root", "8d."),
   where="changed parts of `STATUS.md`, `SCRATCH.md`, `CALENDAR.md`, `thesis/CHANGELOG.md`, `workbook/PREDICTIONS.tsv` (OPEN rows only), `workbook/PREDICTIONS_SCOREBOARD.md`, `workbook/VX.tsv`, the file marked CURRENT in `catchups/`, packets in `inbox/` and `inbox/processed/`",
   part="CREED's table has 14 columns: `Last_Refreshed` is $13 and `Notes` is $14. Every `Conf` is an Admiralty score, never a percentage. An MBA figure is attributed by a perimeter the row must name (charter rule 5): an ask that touches one keeps or adds the perimeter. A reported quarter or a dated servicer print does not expire; \"latest\" does. REGINALD's older CRE table is not this one: do not read it."),
}

def sh(*a):
    return subprocess.run(a, capture_output=True, text=True, check=True).stdout.strip()

def stats(desk, c):
    live = re.compile(rf"^({c['live']})")
    n = b = e = 0
    for l in open(f"AGENTS/{desk}/workbook/KB.tsv", encoding="utf-8"):
        f = l.rstrip("\n").split("\t")
        if not l.startswith(c["idp"]) or len(f) < 10 or not live.match(f[8]):
            continue
        n += 1; b += len(l.encode("utf-8"))
        if re.match(r"20\d\d-\d\d-\d\d", f[9]) and f[9][:10] < TODAY:
            e += 1
    return n, b, e

def sheet(desk, c):
    a = f"/^{c['idp']}/ && ($9 ~ /^({c['live']})/)"
    k = f"AGENTS/{desk}/workbook/KB.tsv"
    return f"""# KURA at {desk}: desk sheet

**Read `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md` first**; it is the brief, and its last section is {desk}'s own steps. This sheet holds only what is particular to {desk}. Installed {TODAY} by DAEDALUS on Will's word; {desk} may change it.

| Item | {desk} |
|---|---|
| Row IDs | `{c['idp']}NNN` |
| Ask prefix | `{c['q']}-0001` upward |
| Where corrections show up | {c['where']} |

**Commands, from the repository root**

- Live rows, whole (AUDIT): `awk -F'\\t' '{a}' {k}`
- Short index (HARVEST): `awk -F'\\t' '{a}{{print $1"\\t"$2"\\t"$9"\\t"$10"\\t"$4"\\t"substr($5,1,300)}}' {k}`
- One row: `grep -P '^{c['idp']}NNN\\t' {k}`
- Expired: `awk -F'\\t' -v t="$(date +%F)" '({a}) && $10 ~ /^20/ && $10<t {{print $1"\\t"$9"\\t"$10"\\t"$4}}' {k}`
- Rows changed since the watermark: `git diff <commit>..HEAD -- {k} | grep -E '^[+-]{c['idp']}'`
- Files changed since the watermark: `git log <commit>..HEAD --name-only --format= -- AGENTS/{desk}/ | sort -u`

**Particular to {desk}:** {c['part']}
"""

def memory(desk, c, wm, n, b, e):
    return f"""# KURA MEMORY ({desk})

State file for {desk}'s workbook librarian. Brief: `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md`; desk sheet: `KURA.md`. Open work: `KURA_QUEUE.tsv`. Reports: `kura_runs/`.
KURA appends to RUN LEDGER and rewrites NEXT RUN HINTS. {desk} writes everything else.

## WATERMARK

Watermark: {wm} (starting point set at install; nothing before it has been checked by KURA)
Last AUDIT: never

## RUN LEDGER

| Run | Date | Type | Model | Window | Bytes read | Coverage of live rows | Queue rows opened | Report | {desk} outcome (applied, reworded, declined; KURA errors; worth the time?) |
|---|---|---|---|---|---|---|---|---|---|

## CALIBRATION ({desk}'s standing rules)

1. None yet. {desk} adds one when it declines or rewords an ask for a reason that will recur.

## NEXT RUN HINTS

1. The first run is an AUDIT. It has no window to harvest: do work items 3 and 6 first, then item 2 for corrections since 2026-10-01.
2. At install ({TODAY}): {n} live rows, {b:,} bytes; {e} past their `Stale_By` date. At BOND, 37 of 38 such rows only needed the date cleared.
3. From the first five desks' rulings (12/24): put no date inside an inline tag in proposed text, because the desk applies it on another day. In an EXPIRE ask, name a newer row only if it answers the same question as the old one; if none does, say the row is stale with no replacement.
"""

def charter(desk, c):
    p = f"AGENTS/{desk}/CLAUDE.md"
    L = open(p, encoding="utf-8").read().split("\n")
    (banchor, blabel), (mode, canchor, clabel) = c["boot"], c["close"]
    for lab in (blabel, clabel):
        assert not any(l.startswith(lab + " ") for l in L), (desk, "label in use", lab)
    if c["short"]:
        bl = f'{blabel} **KURA line:** `python3 "$(git rev-parse --show-toplevel)/scripts/kura_due.py" {desk}` (rc 2 = UNKNOWN).'
        cl = f"{clabel} **KURA:** rule on asks in `workbook/KURA_QUEUE.tsv`; if boot said DUE, start a run. Steps: `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md` § FOR THE DESK."
    else:
        bl = (f'{blabel} **KURA line** (your workbook librarian; installed {TODAY}, Will): `python3 "$(git rev-parse --show-toplevel)/scripts/kura_due.py" {desk}`. '
              'Says if a run is due; you act on it at closeout. rc 2 = UNKNOWN, not "not due".')
        cl = (f"{clabel} **KURA:** rule on asks waiting in `workbook/KURA_QUEUE.tsv`; then, if the boot line said DUE and there is time, start a run. "
              "Steps: `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md` § FOR THE DESK.")
    bi = [i for i, l in enumerate(L) if l.startswith(banchor)]
    assert len(bi) == 1, (desk, "boot anchor", len(bi))
    j = bi[0] + 1
    while j < len(L) and L[j][:1] in (" ", "\t") and L[j].strip():
        j += 1
    L.insert(j, bl)
    ci = [i for i, l in enumerate(L) if l.startswith(canchor)]
    assert len(ci) == 1, (desk, "close anchor", len(ci))
    L.insert(ci[0] if mode == "before" else ci[0] + 1, cl)
    return p, "\n".join(L), (j + 1, bl[:60], ci[0] + 1, cl[:40])

for desk, c in D.items():
    wb = f"AGENTS/{desk}/workbook"
    assert not os.path.exists(f"{wb}/KURA.md"), (desk, "already installed")
    n, b, e = stats(desk, c)
    wm = sh("git", "log", "-1", "--format=%ad %h", "--date=short", "--abbrev=10", "--", f"{wb}/KB.tsv")
    p, text, where = charter(desk, c)
    before = os.path.getsize(p)
    out = {p: text, f"{wb}/KURA.md": sheet(desk, c), f"{wb}/KURA_MEMORY.md": memory(desk, c, wm, n, b, e),
           f"{wb}/KURA_QUEUE.tsv": Q, f"{wb}/KURA_QUEUE_ARCHIVE.tsv": Q}
    print(f"{desk:7} live {n:>3} rows {b:>8,} B expired {e:>3} | watermark {wm} | charter {before:,} -> {len(text.encode('utf-8')):,} B | lines {where}")
    if not DRY:
        for path, t in out.items():
            open(path, "w", encoding="utf-8").write(t)
