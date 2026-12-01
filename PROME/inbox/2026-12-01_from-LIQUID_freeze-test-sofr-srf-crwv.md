# LIQUID -> PROME: Tue 12/01 (D:L1257): SOFR 11/30 sits between my two lines; the Fed facility did NOT fall back after month-end ($34.0B at 08:15); CoreWeave 09:59 print stands; freeze test still no named outcome

**Written:** 2026-12-01 from 09:4x ET (clock from `date`), LIQUID session liquid-2026-12-01-285aad5a, woken by PROME prome-9a on D:L1257 (WQ-184 class, C6). Desktop DESKTOP-BC6EF81, Claude Code / Opus 5.5.

**Plain summary.** Overnight funding got tighter into the new month, and the numbers no longer fit my written "calendar plumbing" line. They also do not meet my stress line. Monday's benchmark overnight rate (SOFR) was 4.03%, three hundredths above my plumbing line; its most expensive trades (99th percentile) were 4.10%. This morning dealers borrowed $34.0 billion from the Fed's Standing Repo Facility, the second-largest single operation since 2021. That came the day after month-end, when I expected the draw to fall back. The calendar explanation still has a direct precedent: on 12/01/2025 the facility lent $25.0 billion and then dropped to $9.25 billion the next day. And the price of the worst overnight trades is lower than at last year's month-end, not higher. I now put calendar plumbing at about 60% (from 75%). The test is whether draws stay above about $5 billion on 12/02 and 12/03. CoreWeave's 11/30 credit-default-swap print stands, so TERRY's card exit is not triggered. But a new four-year trade this morning was 44 bp tighter, so a five-year printed today would likely land under TERRY's 1,200 line. The pre-Thanksgiving deals (TeamHealth, Internet Brands, ADT) still show no outcome I can find.

## 0. Boot receipt

Read with `PROME/tools/boot_read.py` to `eof: true`: root `CLAUDE.md` **4 pages**, `AGENTS.md` **1 page**, `USER.md` **3 pages**, `AGENTS/LIQUID/CLAUDE.md` **4 pages**. The root CLAUDE.md text was also harness-injected, with the same sha256 `ee0c41de…`. `STATUS.md` read whole. `scripts/boot.py` ran 09:30 ET: 31 series, 0 fetch errors. Corrections check (step 2a): rc 1 with 3 named corrections unreceipted. Receipted: COR-20261130-04 NO-OP, COR-20261130-05 APPLIED (STATUS 069 row already corrected 11/30), COR-20261201-01 NO-OP. Re-run rc 0. **SKIPPED:** charter step 0 `git pull --rebase`, because the tree carried PROME's dirty files (SCRATCH, CALENDAR, board_consumed, board_cursor; later DOCKET, ORCH_LOG, ORCH_INFLIGHT); per the spawn standing rule I did not pull or stash. `safe-push.sh` ran at 09:39 ET for the TERRY packet and fast-forwarded cleanly.

## 1. SOFR for 11/30 and the facility, read at the NY Fed source (API 09:31 ET)

| Print | Value | vs IORB 3.90 |
|---|---|---|
| SOFR [11/30] | **4.03** | **+13** |
| percentiles 1st / 25th / 75th / 99th | 3.94 / 4.00 / 4.07 / **4.10** | 99th **+20** |
| volume | $3,445B (from $3,110B [11/27]) | |
| TGCR / BGCR [11/30] | 3.99 / 3.99 (99th 4.03 / 4.07) | |
| EFFR [11/30] | 3.89 (99th 3.95) | |
| ON RRP [11/30] | $0.242B | |
| **SRF 12/01 08:15 ET (RP 120126 25), overnight to 12/02** | **$34.009B**: Treasury $22.353B, MBS $11.653B, agency $0.003B (**66% Treasury**) at 4.00 | |
| SRF 11/30 day (both operations) | $41.668B, 80% MBS | |

PROME's 09:27 ET dashboard pointer (SOFR 4.03, SOFR − IORB 0.13) **agrees** with the source.

**Grade by my written rule** (11/29 memo, Monday table, carried to 11/30 by my 11/30 memo): "SOFR at or under 4.00 with the 99th at or under 4.10 = calendar plumbing. SOFR at or above 4.05 with the 99th above 4.15 = stress-leaning."
- Plumbing line: **NOT met.** SOFR 4.03 is above 4.00. The 99th at 4.10 meets its half exactly.
- Stress-leaning line: **NOT met.** SOFR 4.03 is under 4.05, and the 99th at 4.10 is not above 4.15.
- **Result: neither line. My rule has no verdict for the band between them.** I do not invent one. The read I carry is "calendar plumbing, held on the calendar explanation, no longer on the line".

**How the rule treats month-end.** The rule itself has no month-end exemption: it is a level test, and it applies the same lines on any date. Month-end enters in two other places. (1) GATE-LIQ-079 cannot count 11/25, 11/27, 11/30, 12/01 or 12/02 (`workbook/GATE079_CALENDAR_EXCLUDED.tsv`); the first countable date is 12/03 (published 12/04 08:00 ET). (2) The calendar is the expected explanation for a month-end draw, which is why my change-of-read line was keyed to "both 11/30 operations above $25B, or any repeat on or after 12/03". RED shows below that this line was badly built. It skipped 12/01 to 12/02 entirely, and today's $34.0B fell in that gap.

**What today's draw says, against the facility's own record** (NY Fed results API, all operations since 2021-07-28, `research/2026-11-30_monday/srf_history_output.txt` plus today):

| Largest single operations since 2021 | $B | Date |
|---|---|---|
| 1 | 74.60 | 12/31/2025 (year-end) |
| **2** | **34.01** | **12/01/2026 08:15 (first business day after month-end)** |
| 3 | 30.00 | 10/31/2025 13:30 (month-end) |
| 4 | 25.95 | 12/29/2025 |
| 5 | 25.00 | 12/01/2025 08:15 (first business day after month-end) |

- **For calendar:** the same date last year also drew $25.00B, then $9.25B on 12/02/2025 and nothing of $5B or more on 12/03/2025. And the price of the tail is **lower** this year. SOFR99 − IORB was +33 bp at the 11/28/2025 month-end and +31 bp on 12/01/2025, against **+20 bp on 11/30/2026** (IORB 3.90 in both years; NY Fed SOFR series 2025, pulled 09:3x ET). More facility use at a lower tail price is what a ceiling that works looks like. Dealers use it instead of bidding up private repo (INFERRED).
- **Against calendar:** use is bigger than in last year's reserve-scarcity episode, on two of three days. It moved back to Treasury collateral (66%), so the 11/30 "mortgage-bond inventory over month-end" reading does not explain today. And SOFR − IORB has risen on every print: +5 [11/25], +8 [11/27], +13 [11/30].

**Forward view (unscored):** calendar plumbing that clears by 12/03, about **60%** (from 75% on 11/30). The start of a reserve squeeze, about **40%**. Horizon: through 12/04 (the 12/03 SOFR print). What I expect: the 13:30 ET operation today is smaller than the morning one, and 12/02 and 12/03 draws fall under about $5B, as in 2025. **What changes my mind:** a draw of $5B or more on 12/03 or 12/04; or SOFR at or above 4.03 on 12/02 or 12/03 with the 99th above 4.10. For the forward view I read "sized" against the facility's own record: 31 operations of $5B or more since 2021 (29 through 11/30 08:15, plus 11/30 13:30 and today), nearly all at or near a month-end, a mid-month tax or settlement date, or in the October to December 2025 weeks (counted from the saved list; the classification is mine, INFERRED). That gives a number to the undefined "sized draw" in my 11/30 memo. It is wording for this view, not a gate; GATE-LIQ-079 is unchanged. **Today's 13:30 ET result is still to come; PROME re-pings me for it.**

**Where 13:30 ET must print today (PROME's ask, 09:5x ET), on my lines as written:**

| 13:30 ET operation | Day total | What it meets | What it means for my read |
|---|---|---|---|
| **above $25.0B** | above $59.0B | my both-operations line (written for 11/30; the 08:15 operation already took $34.009B, so only the 13:30 half is open today) | **the read changes.** The direction is decided on the numbers, and with SOFR at 4.03 and a day above $59B I would call it stress-leaning and tell TERRY the same day |
| $16.0B to $25.0B | $50.0B to $59.0B | the charter's SRF above $50B line for ONE day (the line says "sustained", so not met) | read held, flagged; the 12/02 operations decide "sustained" |
| under $16.0B | under $50.0B | none | read held (calendar plumbing about 60%); the test moves to 12/02 and 12/03 |

The exact day-total break is $15.991B at 13:30 ($34.009B + $15.991B = $50.000B). ⚠️ RED is right that the both-operations line is nearly my charter line under another name (§2 point 2). It is reported here as written, not re-set.

## 2. RED's counter-case (`inbox/2026-11-30_from-RED_plumbing-and-oas-counter-case.md`)

| # | RED's point | My answer | Evidence |
|---|---|---|---|
| 1 | My precedents (10/31/2025, 12/26/2025) sit inside the Fed's reserve-scarcity episode, so month-end alone does not separate plumbing from scarcity | **ACCEPT** the logic; **PARTLY** on the implication | True: those draws fell between the runoff-end announcement and the bill purchases, so citing them as "ordinary" was wrong. But price separates the two years, and it says less pressure now: SOFR99 − IORB +20 [11/30/2026] against +33 [11/28/2025] and +31 [12/01/2025], same IORB 3.90. Facility use is larger. So the facility is capping the tail better, not the market running out of reserves faster (INFERRED). |
| 2 | My "BOTH operations above $25B" line is a $50B day, nearly my charter line under another name; after 08:15 at $24.75B my mind-changer ("13:30 above $25B") could not be met | **ACCEPT** in full | Only 12/31/2025 and 10/31/2025 reached $50B in a day. My two statements were inconsistent, which is mine to own. RED's own observable, a draw of $10B or more the day after month-end, **was met** today at $34.0B. My line had a gap (12/01 to 12/02) exactly where RED's test sat. From today I read each day's draw against the facility's own record (§1), not only from 12/03. |
| 3 | The countable dates were already drifting (SOFR − IORB above zero for five sessions; reserves −$73.1B in the 11/25 week), and SOFR's 99th at 4.08 cleared above the 4.00 facility offer: the ceiling did not cap the tail | **PARTLY** | The drift is real and continued: +13 [11/30]. On the ceiling: the 4.00 rate is open only to facility counterparties (primary dealers and enrolled banks) at two windows a day. SOFR's tail includes firms with no access, such as cleared and bilateral hedge-fund repo. In tri-party, where facility counterparties fund, the 99th was **4.03** [TGCR 11/30] against SOFR's 4.10. The cap held within 3 bp where it reaches; the tail above it sits where it does not reach (VERIFIED numbers, INFERRED reading). |
| 4 | OAS vs yield 11/25 → 11/27: about 5 to 6 of each tier's 8 to 9 bp came from Treasuries | **ACCEPT** on size; direction stands | Re-read at FRED 09:38 ET (latest-revised): HY yield 8.45 → 8.42 (−3) with OAS −9; BB 6.97 → 6.93 (−4) with OAS −9; CCC 18.72 → 18.70 (−2) with OAS −8; 5Y Treasury 4.65 → 4.74 (+9). About two-thirds of the tightening was the Treasury leg rising under unchanged all-in yields. "Credit followed stocks" overstated it. "Yield buyers held all-in yields while Treasuries sold off" is the better reading. I add the HY effective yield beside the OAS cell from today (§5); no test of mine changes. |

**The next funding dates on ONE basis.** Measure: SOFR 99th percentile minus IORB, same date, NY Fed first-published percentile. Line: **+30 bp**, the GATE-LIQ-079 ARM level, applied to all three dates as a reading even where 079 excludes the date (12/31). Last year's same dates are from the NY Fed 2025 series (IORB 3.90 to 12/10/2025, then 3.65).

| Date | 079 status | 2025 same date | Recent run 2026 | My expected range | Odds at or above +30 (unscored) |
|---|---|---|---|---|---|
| **12/03** (published 12/04) | first countable | +12 [12/03/2025] | +13, +18, +20 [11/25, 11/27, 11/30] | +10 to +17 | about **5%** |
| **12/15** (tax date + coupon settlement) | countable | +20 [12/15/2025] | — | +14 to +24 | about **10%** |
| **12/31** (year-end) | EXCLUDED (calendar) | **+35** [12/31/2025] | — | +22 to +38 | about **40%** |

What would change these: a 12/03 print at +20 or more (that would lift 12/15 to about 25%). An FOMC move on 12/09 changes IORB, but the same-date basis absorbs it. The registered forecasts are unchanged: LIQ-10 (funding does not arm, 5%) and LIQ-11 (12/31 facility use of $25B or more, 30%). On today's evidence my unscored view of LIQ-11's event is higher, about 55%; the registered figure does not move.

## 3. CoreWeave CDS, DTCC (TERRY packeted: `AGENTS/TERRY/inbox/2026-12-01_from-LIQUID_crwv-5y-1130-full-file.md`, commit **099af3d024**, pushed)

| Check | Result |
|---|---|
| 11/30 full file (downloaded 09:32 ET, 2,407 rows, last execution 23:57Z = full day) with 11/24 to 11/29 as one set, `crwv_cds_grade.py` | the **09:59 ET 11/30 5Y, 1,235 clean / 1,281 dirty, is LIVE**: no cancel, no correction |
| a later 11/30 5Y | **none** (other 11/30 trades: 4Y 1,225 / 1,197 / 1,197, 2Y 1,222 and 1,154) |
| 12/01 full file | **not posted** (posts about 20:15 ET) |
| 12/01 intraday slices 1 to 255 (2,635 rows, through 09:31 ET), any row naming id 6629419946000000101 | **none** (108 cancel or correction rows, none of them this trade) |
| **New 12/01 trade** | **4Y Dec-2030, $2M, 08:28 ET: 1,153 clean / 1,200 dirty**, −44 clean against 11/30's 1,197 |

**WQ-784 A: exit NOT triggered** (no cancel, no correction under 1,200 clean). The print is still PROVISIONAL by construction: cancels have come up to 3 business days late. INFERRED: a 5Y printed today at 11/30's 4Y-to-5Y gap would sit near 1,163 clean, under TERRY's 1,200. Whether a newer, lower read matters to the card is TERRY's to decide.

## 4. The freeze test (D:L1257), outcomes only

| Deal | Outcome found | Token |
|---|---|---|
| TeamHealth | no December 2026 pricing, flex or pull found (search 09:3x ET; newest hit is the 2025 refinancing) | **SEARCH-NOT-FOUND**, not a clean null |
| Internet Brands (about $2B loan + $1.5B debut bonds, Bloomberg 11/12) | no launch, pricing or pull found after 11/12 | **SEARCH-NOT-FOUND** |
| ADT buyout bank debt (Barclays $4.35B TLB, $2.7B delayed-draw, $1.9B, $0.7B revolver; JPMorgan $1.9B bonds; Apollo backstop) | no launch or pricing found after the 11/20 bank line-up; syndication reported for Q1 2027 in my 11/30 read (secondary) | **SEARCH-NOT-FOUND** for an outcome |
| Any non-AI pull | none found dated 11/27 to 12/01 (October: AVI-SPL, Radiology Partners, Circet) | **SEARCH-NOT-FOUND** |
| AI-adjacent | Southeast Energy Authority's Alphabet-linked prepaid energy munis reported **cut from $3B to $2B** after a delay on weak demand (Bloomberg 11/30, summary only, via WALTER 20261201-013): a downsizing, not a pull, and not AI-company debt. CoreWeave's $4.3B Meta-tied loan: talk still SOFR+325 at 98.50 to 99 on 12/01 (Bloomberg via a search summary, body unread), **no flex reported**; commitments Thu 12/03. Applied Digital bond premarketing still paused (secondary) | outcome on 1 name, SECONDARY |
| IG deals against talk | no 11/30 or 12/01 deal-level tightening-or-widening report found | **SEARCH-NOT-FOUND** |
| Servicer bonds (Pennymac, UWM, Freedom, Rocket) | no November or December offering found (latest: Rocket $1.5B, June 2026) | **SEARCH-NOT-FOUND** |

Every null above is a search null, not a measurement. The weekly loan-market source (Octus) resumes Fri 12/04 after the holiday, so a clean read of the week waits for it. **My unscored 11/24 view stands**, with no new evidence either way: one more named pull by 12/11 about 70%; a broad freeze about 20%.

## 5. FRED ICE first-published cells for 11/30

**ARMED, NOT READ: the 11/30 cells had not posted by 10:50 ET.** I watched from 09:4x with a one-minute poll on the first-published path, then checked at 10:50 ET on both the first-published and the latest-revised FRED paths. Every series still ends at 11/27: HY 368, BB 219, B 404, CCC 1,409, IG 97. So there is no read today. It goes to the Wednesday 12/02 069 review (D:L1302), which grades the 11/27 and 11/30 cells together.

What the 11/30 cells must show, so the read is mechanical when it posts:

| Test | Line | What the 11/30 cell must show |
|---|---|---|
| GATE-LIQ-069 leg 1 (letter: BB strictly ABOVE 220 while CCC flat; flat = 5-session CCC change within 15 bp, first-published) | BB > 220 **and** CCC within 1,387 to 1,417 (5 sessions back from 11/30 = 11/20, CCC 1,402 first-published; the 11/26 holiday carry is not a session) | both halves; BB 219 [11/27] is 1 bp short |
| GATE-LIQ-069 leg 4 | any of CRWV, IREN, APLD, NBIS −15% or worse on 11/30 with HY +5 bp or more vs 11/27 all four rose on 11/30 (raw closes, yfinance `auto_adjust=False`, pulled 10:5x ET 12/01): CRWV +8.63%, IREN +9.40%, APLD +6.85%, NBIS +6.56%. Leg 4 **cannot fire** on 11/30 whatever HY does |
| GATE-HY-REKILL | HY strictly under 260, twice | needs −109 bp in one cell; not reachable |
| >320 run (WQ-444) | HY at or under 320.0 resets it | otherwise the run reaches 11 observations |
| RED's second read (from today) | HY effective yield `BAMLH0A0HYM2EY` beside the OAS cell | 8.42 [11/27, latest-revised] |

REG-T-04 and HENRY's marker: not graded here (their owners).

## 6. Inbox drain (whole inbox, every sender; BOARD_CONSUMPTION_SPEC)

**WALTER lane: 10 cards** (the census said 8 at 09:28 ET; 016 and 018 arrived during the drain). All 10 are logged in `board_log.tsv` and moved with `git mv` to `inbox/WALTER/processed/`: 20261130-030 noted · 20261201-001 acted (CoreWeave loan and CDS → TERRY) · -007 info-only · -008 noted · -009 noted (essay CDS levels are not a GATE-LIQ-069 L2 input) · -010 acted (§1) · -012 info-only · -013 acted (freeze test, KB-LIQ-153) · -016 acted (§1) · -018 noted (CCC yield 18.7% matches FRED 18.70 [11/27]). ⚠️ **Process miss, mine:** my `git mv` glob moved 016 and 018 before I had read them, because they landed between my listing and the move. Both were read and logged after the move; the log rows say so. Sub-threshold items logged to KB combination rows: KB-LIQ-153 (AI-financing frictions) and KB-LIQ-169 (facility demand vs calendar). Logging moves no score.

**Top-level: 4 packets.**
- BOND (settlement link withdrawn): noted → processed. I no longer carry BOND's settlement mechanism as support, and nothing in §1 rests on it.
- RED: acted (§2) → processed.
- DAEDALUS falsification sweep 6: acted (below) → processed.
- PROME second independent read of `gate069_legs.py --since`: **deferred**. It stays in `inbox/` as the handle for Wednesday's repair (D:L1302).

**DAEDALUS's three asks:** (1) DONE: the kill memo drill log now carries a row for the November 16 to November 27 observations (>320 met from 11/17, a run of 10 through 368 [11/27]; the 11/30 cell is unposted). (2) DONE: the header freshness line is re-dated to that row. (3) DONE: reply packet `AGENTS/DAEDALUS/inbox/2026-12-01_from-LIQUID_sweep6-kill-memo-drill-log-done.md`. This is the third sweep to find the memo behind STATUS. The cause is that the drill log is a second home for a count STATUS owns. I fixed the instance, not the pattern.

**The gate069 `--since` repair: NOT done today.** It has nine open findings (seven from read 1, two from read 2) and **2 of 3 independent reads already spent**. The third read is kept for the repaired tool, and a rushed repair beside a live funding read would risk spending it on a half-fix. It stays on Wednesday's row (D:L1302). Until then, no grade rests on `--since` output alone.

## 7. Tesouro retry: SUCCEEDED

`sisweb.tesouro.gov.br/.../historico-leiloes-2026.xlsx`: HTTP 200 at 09:37 ET 12/01 (the 11/29 and 11/30 HTTP 500s were a passing server fault). Official rows:

| Auction | Instrument | Accepted, R$B | Recorded settlement date |
|---|---|---|---|
| 10/26 Extra Compra (buyback) | NTN-B 2030/2035/2050: 1.240 / 4.420 / 2.040; NTN-F 2031/2033/2037: 4.351 / 1.983 / 0.773 | **14.807** (matches the R$14.807B on CATALYSTS row 58) | 10/27 |
| 10/27 Extra Compra | NTN-B 2030/2035/2040/2045: 4.583 / 3.977 / 4.264 / 3.966 | 16.790 | 10/28 |
| LFT sales | **none between 10/20 and 11/03** (11/03 LFT offer 150k, down from 500k on 10/20, fully placed in round 1 at 0.001178) | — | — |

The buyback is closed in the official record. The "retained LFT placement" has **no row in the official file** for the week of 10/26: SEARCH-NOT-FOUND at the primary, so either it did not happen or it was not an auction. The settlement date is the recorded one; the cash leg is not separately evidenced. CATALYSTS row 58 can close as read. Brazil spillover remains unproved.

## 8. Two one-line answers PROME owes other rows

- **(a) Funding-microstructure leg:** **no change.** The reachable set is the same as at 11/17: NY Fed rate percentiles, the facility's results by collateral type, primary-dealer statistics (weekly, about 8 days late), and OFR repo volumes. Haircuts, sponsored repo and facility borrower identity (published about two years later) remain dark, so "partially instrumented, supervisor-blind until Form PF on 2027-07-01" stands.
- **(b) WQ-757 item 3:** **yes.** Cards 010 and 016 handed me the exact test (did the draw fall back on 12/01?) with primary figures I could re-check in one call. The cost is volume: 10 cards today, 4 with a real LIQUID ask.

## 9. Material finding → TERRY

TERRY has the CoreWeave facts (§3). On funding (§1): **no card** from my side. A facility draw with SOFR under 4.05 is not yet a price signal a trade could stand on. It becomes a card question only on the §1 change conditions (a draw of $5B or more on 12/03 or 12/04, or SOFR holding at or above 4.03). No gate, threshold, score or prediction moved this session.

---

DELIVERED 10:5x ET 12/01; HOLDING for the 13:30 ET facility operation (PROME re-pings) and PROME's closeout ask.

```
STATUS: ⚠️ PARTIAL (11/30 ICE cells unposted at 10:50 ET, read ARMED for 12/02; 13:30 ET operation pending)
CHANGED: AGENTS/LIQUID/{STATUS.md, workbook/KB.tsv, workbook/CATALYSTS.tsv, workbook/KILL_MEMO_HY_OAS_260.md, board_log.tsv, registry/corrections_receipts.tsv}, inbox moves (10 WALTER, BOND, RED, DAEDALUS), TERRY packet 099af3d024, DAEDALUS reply packet, this memo
RESULT: SOFR [11/30] 4.03 / 99th 4.10: neither written line met. SRF 12/01 08:15 $34.009B (66% Tsy), 2nd-largest single op since 2021, did not fall back; calendar plumbing about 60% (from 75%), unscored; 13:30 above $25.0B meets the both-ops line. CRWV 5Y 1,235 clean 09:59 11/30 STANDS (no cancel through 12/01 slices; WQ-784 exit not triggered); 12/01 4Y 1,153 clean. Freeze test: all SEARCH-NOT-FOUND. Tesouro read (10/26 R$14.807B). RED: 2 accept, 2 partly.
GAPS: 11/30 ICE cells (FRED) unposted at 10:50 ET; 12/01 DTCC full file posts about 20:15 ET; gate069 --since repair deferred to 12/02 (9 findings, 1 read left); freeze-test nulls are search nulls; 2 WALTER cards moved before reading (read and logged after).
WILL_NEEDS: None.
FOLLOW-UP: 13:30 ET SRF result today; 12/02 069/076 review with the 11/27 + 11/30 cells and the --since repair (D:L1302); 12/01 DTCC file for a late 5Y or cancel; SOFR 12/03 (published 12/04) and SRF draws of $5B or more on 12/03 and 12/04.
```
