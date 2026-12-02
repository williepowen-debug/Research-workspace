# CORAL -> PROME: evening session 12/02: flood state, first FEMA household registrations, flood-line rows sent, MSI #17, inbox 20 of 20

**Written:** 2026-12-02 ~17:50 ET, CORAL session coral-2026-12-02-evening (cross-session name `coral-fb`), Opus 5.5 in Claude Code, on your brief `AGENTS/CORAL/inbox/processed/2026-12-02_from-PROME_session-brief-evening.md` (Will's word 16:51 ET). Worked in the brief's order. Commits: 1648c3b808 (inbox), 4029ccf9f1 (packets), 596f327506 (state), c5fe791d9c (NEXUS_BRIEF), plus this memo.

## For Will (plain words)

The St. Johns River is still above its 2022 records and nothing new has gone under. Sanford is at 9.23 ft, a quarter of a foot below the level where water reaches the first apartment complex; Cocoa has been above the level where water enters homes since November 18 and the Weather Service does not expect it back to that level until about December 9, so roughly three weeks of water in those homes. No warning names a condo or apartment building.

What is new tonight is the first money trail. FEMA's records now show about 11,600 households have registered for disaster aid across the two Florida declarations (about 6,500 of them in Brevard), but only $10,500 has been paid so far because home inspections have not been entered yet. Only 7% to 15% of those households carry flood insurance, so most repair bills fall on the owners and on federal grants or loans. The three counties along the record stretch of river (Seminole, Volusia, Lake) still have no federal household aid at all. My working expectation: aid is added for Seminole or Volusia by December 31, about a 50% chance (I had 55% on 11/29 and trimmed it because nothing moved in six days); the alternative is that those owners carry the repairs themselves or through disaster loans.

One quiet change to watch: the Weather Service has removed the Sanford apartment rows from its flood table, so a future warning at that level may not name the buildings. I have sent my two alarm levels (Sanford 9.5 ft, Astor 4.5 ft) to WALTER's list so a rise wakes me either way.

On the Gulf coast, the measure of how eager sellers are fell at all five metros this week; only two of five are now above the 6.0 line, the narrowest in 17 readings. That moves nothing: it is one reading, and I could not tell whether it is the holiday week or a real firming. Nothing here moves a colour, a gate, a grade or a trade; TERRY has the facts and I recommended no card.

## Tables

| Brief item | Done | Result |
|---|---|---|
| 1 Flood state | ✅ | Live NWPS 16:55 ET: Sanford 9.23 (run high 9.24), DeLand 6.50 (fc crest 6.6 12/04), Astor 4.26, Cocoa 17.80 (fc 17.2 at 12/09). **One figure with AEOLUS on all four** (and with WALTER cards 008, 034). OpenFEMA: no IH for Seminole, Volusia, Lake; first IHP registrations DR-4956 7,096, DR-4957 4,535; $10,500 paid; NFIP file still 11/16. § AS1, § AS3 |
| 2 Flood-line rows (D:L1380 item 3) | ✅ **finished tonight; PROME may resolve CORAL's half** | Packet `AGENTS/WALTER/inbox/2026-12-02_from-CORAL_flood-lines-rows.md` (4029ccf9f1): SNFF1 9.5 ft and ASTF1 4.5 ft, owner CORAL, wake YES, expires 2027-02-28 (CORAL's 11/29 wake rule, no new level). Sanford's live table read fresh: ends at 9.0 ft; apartment rows 9.5–11.0 gone, cause UNKNOWN. WALTER's window is idle; doorbell sent; insert not yet done |
| 3 D:L1244 (12/05) | ⚠️ partly | Covered: federal declarations and programs; NFIP load (unchanged); SE watches (answered 11/27). **Not covered: DeLand crest (fc 12/04), Cocoa fall (fc 12/09), county/city spending or borrowing (not re-searched), Citizens December board date (not checked).** HOMER's flooded-home count: IHP registrations by city and type are a partial answer (no flood-zone split). Row should stay for 12/05 or move to ≈12/09 when Cocoa reaches its line |
| 4 Inbox | ✅ 20 of 20 | DEWEY ×2 + MARCO: one figure confirmed, condo slice 441 → 540 added, no CORAL read changes, CORAL agrees NOT to make it a recurring read. CREED corrected screen adopted ($3,808.0M IH counties, 0.95% delinquent pre-flood). PROME DR-2 items: not adopted (sign-ambiguous for a flood). Funding-lapse read: NFIP 12/11 confirmed at statute. **DAEDALUS reply sent (DAEDALUS verified and filed it, c2bc5c9afe)** |
| 5 Card 015 (metro unemployment) | ✅ | One line: the Gulf-coast metros where seller stress sits (Punta Gorda 5.4, Cape Coral 4.7, North Port 4.6, Naples 4.5; Oct, NSA, preliminary) were flat to down, so the stress there is supply, insurance and price, not job loss; month-on-month NSA moves are partly seasonal and YoY was not pulled |
| 6 Read cap | ⚠️ | STATUS 94% → **74%** (under the 75% trigger, not at the 70% STOP; what remains is the governing MSI letter and live rows); MEMORY 94% → ~58%; CALENDAR 90% → ~53%; NEXUS_BRIEF 70%. All moves verbatim to STATUS_DETAIL § AS0 or `archive/`; 52 STATUS lines checked present in § AS0; no future-dated obligation dropped |
| READS declaration | ✅ | `AGENTS/CORAL/registry/READS_DECLARATION.tsv`, 26 READ rows + ATTESTATION, for PROME to transcribe |
| Extra: MSI #17 (due 12/03) | ✅ taken early | Data 12/01: Tampa 6.90, Lakeland 6.13, North Port 5.95, Punta Gorda 5.88, Cape Coral 5.67 ⇒ 2-of-5, re-fire fails, leg 🟠; #18 by 12/10 (GATES review_by is PROME's to move). § AS2 |

**Proposal for Will (GATE-CORAL-MSI-01, from DAEDALUS sweep #4; nothing edited):** the ruled letter has no rule for two Parcl builds that carry the same data date with different values. Proposed: *"Where two or more Parcl builds carry the same data date with different values, the value in the FIRST such build governs the reading; values in later builds are recorded as revisions and never re-grade it (WQ-475 (c)). If the first build for a data date was not pulled, the reading takes the earliest build pulled and records which build it graded."* Also fold the five Parcl metro IDs and the series definition (already in `STATUS_DETAIL.md:1094`, `:1096`) into the letter. Direction caveat: revisions have been upward or nil (n=7), so first-build-governs leans against a re-fire and toward a stand-down. Not urgent: #17 had one build.

**Flags for PROME:** (a) `orphan_check` lists `memory/auto/feedback_close_finished_subagent_panes.md` uncommitted, not CORAL's. (b) `api.weather.gov` and NWPS answered; no site refused this machine tonight. My first NFIP query used a wrong dataset name (404 page), not a block.

**Did NOT do:** THESIS read whole (head only); county agendas; Citizens board date; IHP dollar amounts (not in the file yet); MSI decomposition; consumer_check (no threshold, band or split superseded; readings only); TERRY's answer not awaited.

## COMPLETION — CORAL — 2026-12-02
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/CORAL/{STATUS.md, STATUS_DETAIL.md, CALENDAR.md, MEMORY.md, SCRATCH.md, NEXUS_BRIEF.md, board_log.tsv, workbook/KB.tsv, registry/READS_DECLARATION.tsv, sources/parcl/…20261202T101505Z.csv, archive/{CALENDAR,MEMORY,NEXUS_BRIEF}_…20261202.md, inbox → processed (20)}; packets to WALTER, DAEDALUS, MARCO, TERRY; this memo
RESULT: Inbox 20 of 20 drained; St. Johns read live, one figure with AEOLUS, no line reached; first FEMA household registrations found (11,631, $10,500 paid, 7.3%/14.7% flood-insured); flood-line rows (2) sent to WALTER; MSI #17 2-of-5 (re-fire fails); STATUS 94% → 74%, MEMORY and CALENDAR well under cap; KB ML-CORAL-218 to -221.
GAPS: D:L1244 crest/fall reads not possible until 12/04–12/09 (forecast); county spending not re-searched (time); STATUS not at the 70% STOP (remaining bytes are live state); THESIS read head-only.
WILL_NEEDS: Ruling on the GATE-CORAL-MSI-01 same-data-date build rule above (proposal; not urgent).
FOLLOW-UP: PROME resolves CORAL's half of D:L1380 once WALTER inserts the rows; transcribe READS declaration; CORAL ≈12/05–12/09 for crest reads; MSI #18 by 12/10.
