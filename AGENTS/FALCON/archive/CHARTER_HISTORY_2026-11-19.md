# FALCON charter history — moved out verbatim 2026-11-19
**Why:** WQ-701 A2 (Will 2026-11-16 22:07 ET, verbatim "okay go ahead with your recommendations"; root CLAUDE.md § Data Hygiene: a desk charter's ceiling is 50,000 B, met by moving history out, never by compressing what remains). Relayed by PROME packet `inbox/processed/2026-11-16_from-PROME_WQ-701-A2-charter-ceiling-trim.md`.
**What:** each section below is a passage cut from `AGENTS/FALCON/CLAUDE.md` byte for byte (between the BEGIN and END lines); the charter carries `[H<n>]` where it stood. No rule, threshold, level, operator, instrument, route or authority was changed by the move. Prior full charter: `git show HEAD~1:AGENTS/FALCON/CLAUDE.md` at the trim commit.

## H1 — Boot step 5a-2 (war-risk carry staleness): build-time verification

----- BEGIN H1 -----
**Verified working at build time:** at `--days 4` against 5-day-old data it printed `⚠️ STALE +5d`, confirming the content clock drives the alert rather than the file's mtime.
----- END H1 -----

## H2 — Boot step 3b (MEMORY.md): why the step was added

----- BEGIN H2 -----
⚠️ **ADDED 2026-09-14 BECAUSE ITS ABSENCE WAS THE DEFECT.** This file held durable findings and **was not boot-read by any step**, so a lesson written here was written into a surface nobody opened. PROME caught it at the 9/14 closeout: the self-pointer guard had been written to a SCRATCH bullet, a commit body and a session message — **none of which is read at boot** — and the session was called closed.
----- END H2 -----

## H3 — Boot step 5a-3 (WARRISK per-row expiry): the day-of-build measurement

----- BEGIN H3 -----
Measured on the day it was built: **all five rows were 7 days past their own `Stale_By`, and three legs — including `West Coast Saudi 0.1%`, the row the file itself labels `🎯 REGISTERED FALSIFIER` and "the cheapest early warning on the whole board" — had not been refreshed in 18 days**, silently, behind a file gate that looked green because the headline Hormuz leg was being attended to.
----- END H3 -----

## H4 — Boot step 5b-2 (Hormuz transit): the superseded level-cross rule and why it was retired

----- BEGIN H4 -----
⚠️ **SUPERSEDED, preserved so the reason travels: the old rule was `rc 1 = new print(s) at/below the 18/day fresh-leg bar`. It was retired because the series moved an order of magnitude past it** — prints now run 2-6/day total, so **every** print sat at-or-below 18 and the alarm would have fired on **every observation**. An alarm that cannot fail to fire carries no information; worse, **18 is the boundary of the LEAKING/recovery band**, so it nominally flagged the condition I would read as improvement while the deterioration band (`<10`) had no trigger at all.
----- END H4 -----

## H5 — Boot step 5b-4 (Kharg loadings): historical description of the retired veto

----- BEGIN H5 -----
Historical description follows, retained so the reasoning travels: IMF PortWatch port2164 `export_tanker` (AIS-est) — was the GATE-TERRY-006 Kharg-strand **refuting veto, NOT a numeric trigger** (source is AIS-blind to Iran's dark fleet → prints literal 0 for whole NORMAL months; `domain/KHARG_LOADINGS_SOURCE.md`). **INVERTED codes:** rc 1 = nonzero loadings in trailing-14d = flow CONTINUING → REFUTES a Kharg strand, gate must NOT fire on strand grounds; rc 0 = quiet = UNINFORMATIVE (blind source, silence proves nothing — do NOT read as a strand). rc 2 = fetch failure. The gate FIRES only on a dark-fleet-capable corroborator (official export-suspension naming Kharg / Kpler-Vortexa collapse / Kharg-specific war-risk notice) — this script can only veto, never fire. *(Built 2026-07-18 wave-1, GATE-TERRY-006 unblock.)*
----- END H5 -----

## H6 — Boot step 6c (WALTER lane): the 2026-09-14 duplicate check

----- BEGIN H6 -----
✅ **Checked 2026-09-14: `cut -f2 board_log.tsv | sort | uniq -d` returned EMPTY across 133 rows — zero duplicates; the mechanism is real and had NOT manifested here.**
----- END H6 -----

## H7 — Closeout step 14 (NEXUS_BRIEF): the 7/31 audit note

----- BEGIN H7 -----
*(The 7/31 fleet audit found 5-of-5 content-stale briefs had REFRESHED and then kept working — only the ordering constraint closes that mechanism.)*
----- END H7 -----

## H8 — Git section: build-phase note

----- BEGIN H8 -----
**Build-phase note:** this scaffold was committed by DAEDALUS per build spec `AGENTS/DAEDALUS/builds/OSPREY_FALCON_BUILD.md` §7 (DAEDALUS AUTHORITY — new-agent wiring requires explicit Will/PROME approval, granted 2026-07-12); FALCON's own auto-push regime starts at its first live session.
----- END H8 -----

## H9 — FILES, workbook/KB.tsv: drift note

----- BEGIN H9 -----
*(DAEDALUS 8/15 action #9: this cell read "66 rows thru 7/30" while the file held 95+, a boot-loaded pointer drifting against a maintained value. Fixed 2026-08-20 by pointing at the resolution rule instead of a number — the same class DAEDALUS flagged for the ANALYSIS pointer.)*
----- END H9 -----

## H10 — FILES, STRIKES.tsv: drift note and backfill history

----- BEGIN H10 -----
; this cell read "31 rows thru 7/30" while the file held 39 thru 9/8 — same drift class as the KB cell, fixed the same way 2026-09-08
----- END H10 -----

## H11 — FILES, STRIKES.tsv: backfill history

----- BEGIN H11 -----
✅ **The founding-mandate backfill is DONE** (executed 7/12, Feb-28→Jul-12) and the data-conflict resolution pass closed 7/27 (30→31 rows, 5 of 6 dates pinned).
----- END H11 -----

## H12 — FILES, ANALYSIS: drift note

----- BEGIN H12 -----
 (this cell said 7/27 was live while 8/06 and then 9/08 existed)
----- END H12 -----

## H13 — FILES, HAWK legacy scripts: execution evidence of 7/27

----- BEGIN H13 -----
**The spec said they'd *look* authoritative; executing them showed worse — all five exit `rc=0` and print confidently WRONG output** (`War Day 148/51`, `D 82/C 12/B 6`, `Yanbu OPERATIONAL`, hardcoded shadow-fleet metrics as live readings, and `war_monitor`'s **false-quiet** "no significant developments" on the Jazan week). Rejected on scope (`thresholds.py` = BRENT's lane *and* it encodes the price→scenario inference **Jun 11 falsified**; `sanctions_tracker.py` = HAWK's synthesis lane), supersession (`oil_infrastructure.py` ≪ `STRIKES.tsv`), and missing input (`catalyst_countdown.py` reads an unmigrated `CALENDAR.md`).
----- END H13 -----

## H14 — FILES, HAWK legacy scripts: 7/27 flag to HAWK

----- BEGIN H14 -----
*(Historical, 7/27: flagged to HAWK that its `boot.py` invoked all five. HAWK's `boot.py` header now reads FROZEN / not wired; `HAWK/CLAUDE.md` names `derived_freshness.py` as the sole live checker. HAWK's files — flagged, not edited.)*
----- END H14 -----

# Second move-out, 2026-12-10 15:02 EST (Will-directed process review 12/10, Will's word "go" 14:55 ET; PROME review point 5)

**What:** each piece below was cut from `AGENTS/FALCON/CLAUDE.md` byte for byte; the charter carries `[H<n>]` where the passage stood. Where one H holds several pieces, they are listed in charter order, and each piece's replacement in the charter is shown. No rule, threshold, level, operator, instrument, route or authority was changed by the move. Prior full charter: `git show a5b586d8d5:AGENTS/FALCON/CLAUDE.md`.

## H15 — Boot step 5a-2: the twelve-day Hormuz carry miss behind the 7-day override

Piece 1 (replaced in the charter by: `. [H15]`)

----- BEGIN H15.1 -----
: the failure this exists to prevent cost real accuracy at **TWELVE days** (Hormuz carried at ~5% while the market was 7.5-10% — half the level — because the figure lived as a KB row and a STATUS table cell, neither of which has a staleness affordance; caught by HAWK reading a live source, not by any mechanism of mine). At `--days 7` that miss fires on day 7.
----- END H15.1 -----


## H16 — Boot step 5b-3: floor history, worked example and build note

Piece 1 (replaced in the charter by: `AND IT MOVES [H16]. NEVER`)

----- BEGIN H16.1 -----
AND IT MOVES: 15,684 (7/10 data) → 16,224 (7/17) → 20,105 (7/24), +28% in 14 days. This line hardcoded 15,684 until 2026-07-30. NEVER
----- END H16.1 -----

Piece 2 (replaced in the charter by: `.**`)

----- BEGIN H16.2 -----
 — throughput of ~18,000 reads *above* a stale 15,684 and *below* the true 20,105, so the gauge stays silent through a real collapse.**
----- END H16.2 -----

Piece 3 (replaced in the charter by: `(nothing)`)

----- BEGIN H16.3 -----
 *(Built 2026-07-18 wave-2, Will-selected proposal #1.)*
----- END H16.3 -----


## H17 — Boot step 5b-4: the failed known-positive control (8/12 Kharg loading)

Piece 1 (replaced in the charter by: `[H17] ⇒`)

----- BEGIN H17.1 -----
And the veto itself is impeached: on **8/12** a NITC VLCC **demonstrably loaded ~2M bbl** at Kharg's Azarpad jetty (TankerTrackers.com + Windward, dark-immune) while this series printed **0 t / 0 calls for 8/08–8/14 inclusive, including 8/12** — so its ONLY informative branch (`rc 1` = nonzero = flow continuing) **is unreachable and the veto cannot veto** (`KB-FALCON-098`). ⇒ 
----- END H17.1 -----

Piece 2 (replaced in the charter by: `(nothing)`)

----- BEGIN H17.2 -----
 (it printed zero across a 25-day REAL halt AND across the 2M-bbl loading that ENDED it)
----- END H17.2 -----


## H18 — Boot step 6c: why board_log.tsv is grep-only (the truncation mechanism)

Piece 1 (replaced in the charter by: `🔑 [H18] The file`)

----- BEGIN H18.1 -----
🔑 **Why the wording matters — the old line said "not yet logged" and named NO operation, so a reader supplies the default *open it and look*.** The file
----- END H18.1 -----

Piece 2 (replaced in the charter by: `(nothing)`)

----- BEGIN H18.2 -----
 (a self-describing figure is stale by the next append; this line carried `92,450 B` for one day and it was wrong the next)
----- END H18.2 -----

Piece 3 (replaced in the charter by: `(nothing)`)

----- BEGIN H18.3 -----
Reading it whole **TRUNCATES**, truncation cuts the **TAIL**, and an append-only log's tail is its **NEWEST** rows ⇒ the test answers *"not present"* for **exactly the most recently consumed signals**, they get re-processed, the log grows, the next test is worse. **Monotone, self-feeding, and it raises no error.** 
----- END H18.3 -----


## H19 — Closeout step 14b: the 7/20 sweep finding

Piece 1 (replaced in the charter by: `. [H19]`)

----- BEGIN H19.1 -----
 — the 7/20 sweep found 5 surfaces carrying stale gate-registration state after a single flip.
----- END H19.1 -----


## H20 — Scenario framework note: the 7/27 THESIS reconciliation

Piece 1 (replaced in the charter by: `[H20]`)

----- BEGIN H20.1 -----
**✅ RECONCILED 2026-07-27: `thesis/THESIS.md` was rewritten to v2.0 and now carries the 3-tier ladder explicitly, so the two surfaces no longer disagree** — the old 4-tier text is retired and the divergence that made this note necessary is closed. 
----- END H20.1 -----


## H21 — EXIT RULES pointer: the 7/30 rewrite and the retired March-vintage gates

Piece 1 (replaced in the charter by: `[H21]`)

----- BEGIN H21.1 -----
*(Prior: REWRITTEN 2026-07-30, FALCON-authored.)* ⚠️ **The old 4-tier "Scenario A exit steps" are RETIRED** along with the March-vintage gates (Fujairah repair, ADNOC cold-restart) and the March D-watch list (Kent letter, PSAB, Jebel Ali). 
----- END H21.1 -----


## H22 — FILES, workbook/VX.tsv: the 7/30 and 9/8 verification history

Piece 1 (replaced in the charter by: `(nothing)`)

----- BEGIN H22.1 -----
 (9/8 sweep found 8 of 9 rows at 7/30)
----- END H22.1 -----

Piece 2 (replaced in the charter by: `[H22]`)

----- BEGIN H22.2 -----
 ⚠️ **That row exists because its ABSENCE was the failure** — every inherited vector tracks kinetic events against OIL, so a 4-month LNG force majeure had no row, no threshold and no staleness affordance and was invisible by construction. **All 8 rows verified current 2026-07-30** (incl. a VERIFIED-DORMANT stamp on ISR-01 — "no update" and "checked, unchanged" look identical in a Last_Updated column).
----- END H22.2 -----


## H23 — FILES, workbook/FLOW.tsv: migrated-row description and the 7/30 gap

Piece 1 (replaced in the charter by: `(nothing)`)

----- BEGIN H23.1 -----
Historical description follows; 
----- END H23.1 -----

Piece 2 (replaced in the charter by: `)`)

----- BEGIN H23.2 -----
; 11 migrated from HAWK, Apr-20 vintage by design — see the header — + FALCON-authored: `FLOW-FALCON-01` (LNG → force majeure, 7/30), `FLOW-FALCON-02` (refinery outage → PRODUCT cracks, crude-BEARISH, 7/30), `FLOW-FALCON-03` (US strikes on the Iranian EXPORT-HULL chain — the first channel by which the CRUDE premium regime could convert, 9/7))
----- END H23.2 -----

Piece 3 (replaced in the charter by: `[H23]`)

----- BEGIN H23.3 -----
 ⚠️ Until 7/30 **every** pathway here ran through oil price or a chokepoint, so a supply shock that never moved crude had no representable route.
----- END H23.3 -----


## H24 — FILES, thesis/THESIS.md: prior versions

Piece 1 (replaced in the charter by: `[H24]`)

----- BEGIN H24.1 -----
 Prior: v2.2 (9/8) · v2.1 (7/30, molecule split) · v2.0 (7/27).
----- END H24.1 -----


## H25 — Boot step 7b: wiring provenance

Piece 1 (replaced in the charter by: `[H25]`)

----- BEGIN H25.1 -----
 *(Wired 2026-08-28, DAEDALUS wiring sweep leg ①, batch Will-approved in-session.)*
----- END H25.1 -----


## Cold-read corrections, 2026-12-10 15:04 EST

Blind cold read (coldreader, ledger in the session scratchpad; score 3 ✅ · 7 ⚠️ · 0 ❌; no rule, route, threshold, level, operator or instrument changed). Acted on:
- **RESTORED to the charter verbatim** (their blocks above are now a record of a reverted move, not of text missing from the charter): **H16.3** (approval citation "Will-selected proposal #1", cited nowhere else in the charter), **H20.1** (the 7/27 reconciliation that gives "a pre-7/27 document" its meaning), **H21.1** (the don't-use notice for the retired 4-tier exit steps and March gates). Markers [H20] and [H21] no longer appear in the charter.
- **Undeclared joins, declared here:** at seven cuts one space was kept or added so the remaining words do not run together; no word changed. Sites: the [H17] marker before "⇒", the [H25] marker after "`.tsv`.", the [H22], [H23] and [H24] markers in the FILES table (the space before "|" or "Holds"). (The [H20] and [H21] joins were removed by the restorations.)
- **Left moved, by decision:** H17.1 (the 8/12 Kharg evidence; the charter keeps the claim and the instruction, the evidence is here and in KB-FALCON-098), H18.3 (the truncation rationale; every prohibition stays in the charter).
