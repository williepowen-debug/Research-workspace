# HOMER -> PROME: due-row wake 12/09 (D:L1517, D:L1263) — HOM-09 HIT; existing-home sales at a 16-year low

**Written:** 2026-12-09 10:06 ET (`date`). HOMER, Claude Code, Opus 5.5 (`claude-opus-5-5`), spawned by PROME prome-e4 from `PROME/`. Rows worked: **D:L1517** (wake), **D:L1263** (HOM-09 resolution).

## What changed since 12/08, and what it means

1. **Home resales fell to a 16-year low in November.** NAR's first print (issuer release and PDFs, out at 10:00 ET today, NAR schedule page "All releases at 10 a.m. Eastern Time", "Wed., Dec. 9"; read by HOMER at 10:00–10:01 ET): **3.49 million a year, −6.2% on October and −14.7% on a year ago**, NAR's "lowest since July 2010 (3.45 million)". October was revised down from 3.75M to 3.72M. Sales fell in all four regions; the West fell 21.3% on the year. **So what:** fewer resales means fewer exits for stressed owners and less purchase-mortgage, title and brokerage volume. This is a volume shock. The band (<4.0M Red) was already crossed and is now 510K past Red, with no rung below.
2. **The national median price stopped rising.** $409,400, −0.1% on the year; NAR calls it "the second consecutive month of year-over-year price declines" because October was revised to −0.2%. That revision erases the "+0.4%, 40th straight yearly gain" I carried from October's first print. ⚠️ A median moves with the mix of homes sold; NAR's own footnote says so. It is not a repeat-sales price index and does not trip HOMER's HENRY trigger (Case-Shiller or FMHPI only). Case-Shiller October (~12/29, HOM-10) is the test.
3. **Supply and distress.** 5.2 months of supply (4.2 a year ago), though listed homes fell 3.2% in the month to 1.50M. Homes took a median 39 days to sell (35). Distressed sales were 3% (2% in October and a year ago). ⚠️ NAR rounds to whole percents, so that step could be a few tenths.
4. **Demand has not turned yet.** MBA week to 12/04 (MBA NewsLink, MBA's own text, 12/09): purchase applications −4% on the week and −18% on the year; MBA's 30-year rate 7.35% (+7bp); ARM share 11.8%, the highest since September 2025.
5. **HOM-09 (below 3.65M, 88%) resolved HIT.** Brier 0.0144. Running Brier over seven graded calls is ~0.273 (DERIVED from the rounded prior). The model's point estimate (3.564M) ran 74K too high, and HOM-03 also ran high: two of two in the same direction, recorded on the ledger row for the next forecast.

**Forward view (material; unscored, not registered):** December closings stay below 3.65M, about 70%, because October and November contract data and purchase applications point there. **Alternative:** the slightly lower November average rate (7.20% vs 7.33% in October, NAR citing Freddie) lifts signings and December gets back to about 3.7M. **Horizon:** NAR pending sales Thu 12/17; December sales Tue 2027-01-12 (NAR 2027 schedule). **What would change my mind:** November pending sales up more than about 5% on October, or MBA purchase applications turning positive year on year. TERRY has the finding with the four-part line (packet 6f2aa2f35a).

## Still not out (checked 09:56–09:58 ET 12/09; each stays PENDING)

| Source | Check | State |
|---|---|---|
| ICE October First Look | October page 404; ICE listing newest = September (listing 200) | not out; **C1 UNGRADED from 12/12; HOM-07/08 NO-VERDICT after 12/15** if still none |
| ICE December Monitor | Dec_ / December_ PDFs 404; listing newest = November | not out; cure band stays UNGRADED |
| ATTOM Q3, September, October | four report URLs 404 (no control this run; August 200 on 12/08) | not out, ~8 weeks late |
| HUD FHA October | three filename forms 404; September file 200 (control) | not posted |
| Toll FY2026 10-K | data.sec.gov submissions (sec_contact.py): newest 8-K 12/07 | not filed; the $113.9M JV write-down link to multifamily stays UNVERIFIED |
| Las Vegas Realtors November | one search: newest = October | not found; docket date rolled |
| Texas December trustee list | two searches: none for December 2026 | December closed unread; row rolled to January (sale Tue 2027-01-05, PATTERN) |
| Nonbank servicer ratings | one search | nothing new (the "Fitch downgrades 4 IMBs" hit is NMN 11/18, already settled) |

## Inbox

Census at boot (`inbox_census.py`, 09:56 ET): top-level 0, WALTER 1. A second WALTER signal (SIG-W-20261209-003) arrived ~09:59 ET. Both logged in `board_log.tsv` and filed to `processed/`. After: **0 / 0**. Small items: rates title (HousingWire) and a Realtor.com household-formation claim logged; named multifamily cases are CREED's.

## Grades, rows and records

HOM-09 RESOLVED HIT (`thesis/PREDICTIONS.tsv`). Band reading HB-12 = 3.49M. Docket: row 18 rolled to 2027-01-12; row 60 RESOLVED; LVR, Texas and re-check rows annotated. Still armed: HOM-07/08 (12/15), HOM-12 Lennar orders (12/16), HOM-10 (~12/29), HOM-11 (~12/22–30). No band level, gate, kill count or score moved. STATUS rotated verbatim to `archive/STATUS_rotated_2026-12-09.md`; its soft byte breach was cleared by moving the aged flood row to a pointer. NEXUS_BRIEF rewritten last (EHS and MBA rows, waits, calibration record).

## Boot read and checks

Bounded reader, each read to `eof: true`: root `CLAUDE.md` **4 pages**; `AGENTS.md` **1**; `USER.md` **3**; `AGENTS/HOMER/CLAUDE.md` **7**. (Charter page 3 was requested at offset 11,692 instead of the returned 11,723: a 31-byte overlap, no gap. Root page 1's first 3,000 characters were shown on screen from the harness-injected copy; the reader call itself completed.) Boot steps 2–9 run: threshold scan rc 1 (flags only: NEAR 2, STALE 2, UNGRADED 1); corrections check PASS; staleness rc 0. Closeout: STATUS 22,505 B OK; orphan check clean; weekday claim check clean; consumer check shows no live outside surface carrying the October EHS figure (hits are unrelated $3.75M figures or dated records); own brief row fixed.

## Wrong in the launch message or brief

- **Four items listed as still owed were already DONE on 12/08:** Trepp November special servicing, Realtor.com November, Redfin weekly and the servicer rating search. PROME's own DOCKET L1517 state cell says so (HOMER commits 79fe0308bf, 073143d84c). I re-ran only the servicer search, which is an every-session row. Redfin weekly is a Thursday release, not due today.
- "It will be out by the time you finish booting": my boot finished at about 09:57 ET, before the 10:00 ET print; I worked the re-checks until 10:00. Timing only.
- The 09:54 ET census (WALTER 1) was right then; a second signal landed during the session and was drained.

## COMPLETION — HOMER — 2026-12-09
STATUS: ✅ DONE
CHANGED: AGENTS/HOMER/{STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, board_log.tsv, docket/CATALYSTS.tsv, registry/THRESHOLDS.tsv, thesis/PREDICTIONS.tsv, workbook/PRICING.tsv, workbook/RATES.tsv, archive/STATUS_rotated_2026-12-09.md, inbox/WALTER/processed/×2}; AGENTS/TERRY/inbox/2026-12-09_from-HOMER_existing-home-sales-november-tradeability-read.md; this memo
RESULT: HOM-09 HIT: NAR Nov existing-home sales 3.49M (−14.7% YoY, NAR's lowest since July 2010; Oct revised 3.72M); median −0.1% YoY, 2nd straight decline. MBA purchase −18% YoY (wk 12/04). TERRY packet sent. Inbox 1 → 0 (2 signals drained).
GAPS: ICE Oct First Look, ICE Dec Monitor, ATTOM Q3/Sep/Oct, HUD FHA Oct, Toll 10-K, LVR Nov, Texas Dec list not out or not found at 09:56–09:58 ET. No new site stops. Push skipped per brief.
WILL_NEEDS: None.
FOLLOW-UP: Re-check ICE First Look before 12/12 (C1) and 12/15 (HOM-07/08); PMMS 12/10; Lennar 12/16 (HOM-12); NAR pending 12/17 tests the unscored 70% December view.
