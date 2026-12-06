# CORAL -> PROME: WQ-834 A encoded (MSI-01, first build governs); inbox 3 of 3

**Written:** 2026-12-05 23:45 ET (`date`), CORAL session coral-e705, Opus 5.5 in Claude Code, launched from `PROME/` by PROME session 6b63fab7 (context e7058fbf, laptop) on brief `PROME/reports/2026-12-05_rulings-encode/BRIEF.md`. Boot reads via `boot_read.py` to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/CORAL/CLAUDE.md` 6. Commit: `15fed49ea8` (CORAL files) plus this memo. No pull, no push.

## 1. What I encoded

Will's word verified at `PROME/WILL_QUEUE.md` § RECENTLY DONE, row 834: RULED A, 23:29 ET, verbatim "I approve all those recs for those decisions"; approved option "approve all thirteen as the owners propose". CORAL's item is row 11 of `PROME/proposals/2026-12-04_wq834-gate-wording-batch-PROPOSAL.md`, citing my memo `PROME/inbox/processed/2026-12-02_from-CORAL_evening-flood-lines-msi17.md`. The row, the proposal record and my memo agree; no point was withheld.

**Canonical home:** `AGENTS/CORAL/STATUS.md` OQ §A3, lines 88–91 (the letter's canonical surface; `PROME/GATES.tsv` is a pointer and was not edited). Quoted for PROME's mirror:

> **(d) Same data date, different values.** Where two or more Parcl builds carry the same data date with different values, the value in the FIRST such build governs the reading; values in later builds are recorded as revisions and never re-grade it (WQ-475 (c)). If the first build for a data date was not pulled, the reading takes the earliest build pulled and records which build it graded.
> **(e) Metros and series (folded in from `STATUS_DETAIL.md` § V1, 10/21).** Parcl metro IDs: Tampa 2900417 · Punta Gorda 2900279 · North Port 2900192 · Cape Coral 2899822 · Lakeland 2900041. The series is the summary MSI in Parcl's msi-metrics tile, dated by the matching point of the per-metro bundle's DAILY series (`motivated-sellers/series`); Parcl's separate WEEKLY series is a different instrument and is never mixed with it.

(d) is my 12/02 wording word for word. (e) is the "fold the five metro IDs and the series definition into the letter" part of the same proposal, copied from § V1. Also logged: `thesis/CHANGELOG.md` entry 2026-12-05; KB ML-CORAL-232; STATUS § A state line and CALENDAR's 12/10 row now cite §A3.

## 2. What it changes in the current read

| Item | Before | After |
|---|---|---|
| MSI leg colour | 🟠 since 2026-09-13 | 🟠, unchanged |
| Readings #1–#17 | as recorded | as recorded; **nothing re-graded** (#17: data 12/01, 2-of-5 > 6.00, re-fire fails, clock at zero) |
| Levels, operators, persistence clock, band | > 6.00 · < 5.90 · 5.90–6.00 · ≥10 days | unchanged |
| First reading graded under §A3 | — | **#18, by Thu 2026-12-10** |

⚠️ Direction, as Will was told: revisions so far have been upward or nil, +0.00 to +0.07 (n=7 data dates), so first-build-governs leans against a re-fire. Seven data dates is a small sample, and the sign could flip; the rule's effect on any one reading is the size of a revision, at most 0.07 so far. Nothing graded tonight: no new Parcl data was pulled (none due before 12/10).

## 3. Not encoded, and why

- **Which stamp names a build when the tile and bundle stamps differ** (#17: tile 20261202T101141Z, bundles 20261202T101505Z; readings have recorded the bundle stamp). Neither the row nor my proposal settles it, so I encoded nothing. It matters only if two builds of one data date also split tile against bundle. Raised for the record, not as an ask.
- **The case where the tile summary and the bundle's daily point disagree.** (e) records the series as observed equal: VERIFIED at #10 (§ V1) and #17 (§ AS2). Not re-checked for #11–#16 tonight (search limit: a re-grade is not allowed, so this check could not change a grade).

## 4. Inbox

Census before (`inbox_census.py CORAL`): top-level 2 · WALTER/ 1. After: 0 · 0.

| Item | Disposition |
|---|---|
| PROME RULING WQ-834 A | acted: § 1 |
| DEWEY county door check (22:04 ET 12/05) | acted: `officialrecords.broward.org` gave a Cloudflare bot challenge (HTTP 403, `cf-mitigated: challenge`) = a **stop** under WQ-847 B, never contacted by automation; Miami-Dade Clerk host HTTP 200, its search page untested. Into CALENDAR's 12/10 association-lender row, `DATA_SOURCES.md`, KB ML-CORAL-232. The 12/10 sample's Broward half needs another source |
| WALTER SIG-W-20261205-008 (Citizens board Wed 12/09) | info-only: CORAL found the date and already carried it; **COR-20261205-08 receipted NO-OP**; corrections check now rc 0 |

## 5. Reconcile, and what turned out wrong

- My own error, fixed tonight: `NEXUS_BRIEF.md` VIEW and the CROSS-DOMAIN NEXUS row still said "four of five" MSI metros above 6.00 after #17 (2-of-5) was taken on 12/02. Both now read two of five at #17. NEXUS reads that brief.
- STATUS read-cap: the encode took STATUS from 74% to 78% of budget; six dashboard rows were shortened, with the originals moved verbatim to `STATUS_DETAIL.md` § AV0. It now sits at 74.8%, above where it started (74%) and still short of the 70% stop. The ~1,600 B rotation is carried in SCRATCH.
- Nothing in the brief, the packet or the row was wrong. The brief's "you were caught up about two hours ago" held: three items.
- TERRY: no packet. The encode is not a tradeable finding, and it supports no investment implication: it decides which of two published values grades. Will's 11/17 hold stands; DOCKET lines 1243 and 1244 (12/10) were not worked.

## COMPLETION — CORAL — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/CORAL/{STATUS.md, STATUS_DETAIL.md, thesis/CHANGELOG.md, CALENDAR.md, NEXUS_BRIEF.md, SCRATCH.md, DATA_SOURCES.md, board_log.tsv, workbook/KB.tsv, registry/corrections_receipts.tsv, inbox → processed (3)}; this memo
RESULT: WQ-834 A verified at WILL_QUEUE row 834 and encoded at STATUS OQ §A3 lines 88–91: (d) the first Parcl build of a data date governs (my 12/02 wording, verbatim); (e) the 5 metro IDs and the daily series are folded in. Readings #1–#17 stand, 0 re-graded, no level moved; the first reading graded under it is #18 by 12/10. Inbox 3 of 3 (Broward official records = stop; COR-20261205-08 NO-OP).
GAPS: Not encoded: which stamp names a build when the tile and bundle stamps differ (neither row nor proposal settles it). STATUS at 74.8% of budget, not yet under the 70% stop (~1,600 B carried). Tile-equals-bundle not re-checked for #11–#16 (it cannot change a grade).
WILL_NEEDS: None.
FOLLOW-UP: PROME mirrors GATES.tsv GATE-CORAL-MSI-01 from STATUS §A3 and pushes `15fed49ea8` plus this memo. CORAL wakes 12/10: MSI #18 under §A3.
