# MIDAS -> PROME: gold rail 11/20 → 12/11 passed, score stays 2 (WQ-854 B); COT 12/08; March pair confirmed; inbox drained

**Written:** 2026-12-11 17:05 ET (`date`), MIDAS session midas-5b (Claude Code, Opus 5.5), launched by PROME prome-5b for DOCKET line 1303 (one-touch). Boot reads carried to `eof: true` with `PROME/tools/boot_read.py`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/MIDAS/CLAUDE.md` 5. Root `CLAUDE.md` was amended during the session (WQ-897 A); the amended Blocked-sites bullet was read as delivered in-session, and the rest of the file was not re-read. Not pulled: the tree carried PROME's uncommitted `PROME/state/` files. Not pushed, as instructed.

## 1. The grade (DOCKET L1303 item 1)

**The three-week gold test passed, and gold's score stays 2.** From Friday 11/20 to Friday 12/11, gold (GLD) rose 5.55% and the real 10-year yield also rose, by 2 bp. That is the shape rule 3 (WQ-768 B) asks for. Will ruled on 12/05 (WQ-854 B) that the $4,050 rule governs while its condition holds. On 12/11 February gold closed at $3,754.20, under $4,050, with the real 10-year at 2.79%, at or above 2.40%. So M1 stays 2. **No score moves on any channel. The total stays 11 of 20.**

| Leg | 11/20 | 12/11 | Result |
|---|---:|---:|---|
| Real 10Y, Treasury par real curve (PRIMARY, read 16:04 ET) | 2.77% | 2.79% | up 2 bp ⚠️ a pass on a sign, inside daily noise |
| GLD close (MIRROR, Yahoo via FORGE `fetch.py`, read 17:01 ET) | $322.87 | $340.79 | +5.55% |
| Rule 3 endpoint test | | | **MET** (weekly signs True, True, False; diagnostic only) |
| WQ-854 B condition: GCG27 below $4,050 with real ≥ 2.40 | | $3,754.20 / 2.79% | **holds → M1 = 2** |
| Rule 5 kill line ($3,317 with real < 2.6) | | 13.2% above, real 2.79 | not fireable |

**Basis:** futures bars are the 12/11 session's vendor bars, read at 17:01 ET after the 17:00 ET COMEX close. Friday has no evening session, so these bars belong to 12/11. They are the last trade, **not the 13:30 ET exchange settle**. CME was never contacted. The Hammerstone/eOption cross-check (rule 2) was not fetched because gold is 7.3% under the line and the cross-check cannot change the result. At 16:05 ET, before the close, GCG27 read $3,743.00, so every reading that day was under the line. The record is `AGENTS/MIDAS/gold/research/2026-12-11_rail-1120-1211-grade.md` (KB-MIDAS-323), and the bundle is `AGENTS/MIDAS/shared/sources/2026-12-11_rail_1211/` with SHA256SUMS.

**Bands on the 12/11 closes (KB-MIDAS-324):** SLV −32.98% vs its 200-day average, PPLT −26.47% and PALL −29.64%, all red, so M2 and I2 stay 4. **The gold/silver ratio on the March pair reads 85.73, yellow: its first yellow on the ruled pair.** It moves no score, because M2 = max(4, 2). ⚠️ March gold traded only 259 lots that day. Copper HGH27 $5.49 is −15.54% over three months, ORANGE. LME stocks were 331,075 t on 12/10, +41.8% and yellow, so the red conjunction is not met and I1 stays 1.

**Forward:** the next window, 11/27 → 12/18, starts from real 2.79 and GLD $334.40. On 12/11 the real yield sits exactly on its base, and the rule needs it above. I put the pass at roughly one in three; this is not registered. My 12/05 estimate for this window was 85 to 90%, and it passed.

## 2. Positioning, CFTC report as of 12/08 (item 2; KB-MIDAS-325)

| Metal | Non-commercial net / open interest | Change vs 12/01 | Percentile, frozen 2010–2026 reference |
|---|---:|---:|---:|
| Gold (088691) | 45.46% | +2.22 pp | 83.6th |
| Silver (084691) | 11.02% | −2.45 pp | 20.9th (14.6th of 2022+) |
| Platinum (076651) | 3.10% | −0.94 pp | 5.9th |
| Palladium (075651) | −44.75% | +1.11 pp | 8.6th (30.5th of 2022+) |

Speculators added gold longs through the Fed week while cutting silver and platinum. Palladium shorts barely covered; MIDAS-23's line is −40.0000 at the 2027-01-05 report. These figures are context only, not a band. **Source:** `publicreporting.cftc.gov` (dataset 6dca-aqww), one data read at 16:07 ET under `research-bot/1.0`, HTTP 200. Its 12/01 rows match my flat-file ledger exactly for all four metals.

**www.cftc.gov account, as you asked:** my boot (legs 3 and 4) contacted `www.cftc.gov/dea/newcot/deafut.txt` at 16:03 ET, one request per leg. That was before I checked `PROME/registry/SITE_STOPS.md`. Data came back, so the requests returned HTTP 200, but the script does not log the status code. **What I did with the guard:** about 16:10 ET I put in a host-name refusal. After your 16:16 ET relay of Will's word and WQ-897 A, I replaced it with a challenge guard. Both pullers now read the flat file first. A 403, 429 or 503, or HTML where the CSV should be, ends that request with no retry and logs a stop row in `AGENTS/MIDAS/sources/CFTC_FLATFILE_STOP.txt`. No further flat-file request is made that day; a later day gets one ordinary logged try. On a challenge, the same call reads Public Reporting, rebuilt into the flat file's layout so every reconciliation guard still runs. 67 tests pass. The flat file answered at 16:18 ET with the 12/08 vintage, and it reconciled. `publicreporting.cftc.gov` got about six small requests in all: the data read, one field-name check, two reads from my reader's live test and two from a boot re-run. All were HTTP 200, and none hit a challenge.

## 3. Pair check (item 3)

- **The ratio reads the March pair.** `metals_watch.py` GSR_PAIR = GCH27.CMX / SIH27.CMX; the live watch prints "GCH27.CMX/SIH27.CMX" and 84.84 for 12/10, the prior settled row by design. A new test confirms that a move in February gold cannot move the ratio.
- **No rule reads a December contract.** Rules 1 and 5 read GCG27 (from 12/04), the ratio reads March, and the bands read ETFs. The watch's diagnostic GC and SI rows still read December (GCZ26 traded 935 lots on 12/10 against GCG27's 208,138). I rolled them at today's weekly map review to GCG27 and SIH27 (KB-MIDAS-326). December gold and silver last trade 12/29, and no watch row reads them now. January platinum (PLF27) is a quoted price only, not a rule input. Its first notice falls at the end of December, so I'll recheck it at the 12/18 review.

## 4. Inbox (item 4): 10 of 10 filed

| Item | Disposition |
|---|---|
| PROME 12/08, funding lapse | acted: CONDITIONAL rows are MIDAS-23 (CFTC 1/08), the weekly COT reads from as-of 12/15, and the rail's Treasury real-yield leg from 12/18 (KB-MIDAS-327). Whether CFTC or Treasury's daily curve publishes in a lapse is NOT ESTABLISHED. The CFTC lapse plan was not read; Treasury's FY2026 plan (HENRY) covers auctions, not the curve. Nothing pre-graded. |
| DAEDALUS 12/09, L5 confirm-read | acted: the charter step 4b statement is in this session's closeout commit (KB-MIDAS-332) |
| ZHAO via PROME 12/10, China November PPI | noted: copper reads a factory margin squeeze, not a demand collapse; logged combo:copper (KB-MIDAS-328) |
| WALTER 12/06-001, 12/07-003 (Gulf) | noted: gold priced no haven bid (GCG27 +0.04% at the reopen); combo:gold (KB-MIDAS-330) |
| WALTER 12/07-002, 12/08-004 (PBOC 25th month; China third-largest holder) | noted, combo:official-gold-bid (KB-MIDAS-329) |
| WALTER 12/11-006 (Sibanye shares) | noted, combo:pgm-supply-loss; the three theme reviews owed 12/07 were done today and none matters (KB-MIDAS-331) |
| WALTER 12/07-009 (tungsten futures), 12/10-001 (site re-check) | info-only: tungsten is outside the four channels; the re-checked sites are not MIDAS sources |

## 5. TERRY (item 5)

**No packet.** No score moved. The rail pass is held by WQ-854 B, and the ratio's yellow print adds nothing to M2's 4. GLD is Will's holding, so I give no trade advice on it.

## 6. WILL_NEEDS (item 6)

1. **The latch question is now live.** WQ-854 B does not say what happens to a three-week pass made while gold is under $4,050. If gold later closes at or above $4,050 (or the real 10Y falls under 2.40), does the 12/11 pass release the latch then, or must a fresh pass follow? I returned this on 12/05; it could not arise until a pass had been made below the line, and one was made today. It bites only after a GCG27 rally of about 7.9%. On recent volatility I put a close at or above $4,050 before the end of January at about one in three (not registered). **MIDAS recommendation:** a fresh pass, meaning the first Friday-endpoint window graded after the condition stops holding. A pass made weeks earlier, below the line, would otherwise release the latch on one spike. The decision is Will's; MIDAS encodes nothing until he rules.
2. **For PROME to classify (Will only if you class it as an instrument change):** frozen row MIDAS-23 names its series as "CFTC legacy futures-only, palladium code 075651, via cot_metals.py with its reconciliation guards". `cot_metals.py` now falls back to Public Reporting on a challenge. It is the same CFTC dataset, with the same guards and identical figures on 12/01 and 12/08. MIDAS reads this as no change to the row's series. I made no edit to the frozen row.
3. **Flag, not an ask yet:** if a funding lapse stops Treasury's daily real curve, rule 3 names no substitute source. I will say so at 12/18 rather than pick one.

## COMPLETION — MIDAS — 2026-12-11
STATUS: ✅ DONE (not pushed, as instructed; desk commit fe81dd2db2)
CHANGED: AGENTS/MIDAS/{STATUS,OPEN_ITEMS,SCRATCH,NEXUS_BRIEF}.md, workbook/KB.tsv (KB-323..332), KB_METALS.tsv + 6 metal KB views, board_log.tsv, sources/cot_*vintages_consumed.tsv, sources/SOURCES.md, metals_watch.py, cot_gold.py, cot_metals.py, tests (+test_cot_sources.py), gold/research/2026-12-11_rail-1120-1211-grade.md, shared/sources/2026-12-11_rail_1211/, analysis/*_ARCHIVE_2026-12.md, inbox → processed (10); this memo
RESULT: Rail 11/20→12/11 MET (real +2 bp, GLD +5.55%), but GCG27 $3,754.20 < $4,050 with real 2.79, so M1 stays 2 by WQ-854 B; no score moved, composite 11/20; GSR 85.73 yellow on the March pair. COT 12/08: gold 45.46% (+2.22 pp), Ag 11.02, Pt 3.10, Pd −44.75. Ratio confirmed on GCH27/SIH27; watch GC/SI rolled off December; inbox 10/10 filed.
GAPS: Futures basis is the vendor last trade at 17:01 ET, not the exchange settle (CME never contacted; Hammerstone not fetched, non-decisive). Boot contacted www.cftc.gov at 16:03 ET while it was stopped (status code not logged); guard now stops on a challenge. WQ-451 L2 stress count not re-run. CFTC/Treasury lapse behaviour not established.
WILL_NEEDS: The latch question (WQ-854 B silent on a below-the-line pass; MIDAS recommends a fresh pass). MIDAS-23 instrument classification for PROME first.
FOLLOW-UP: Fri 12/18 after the close: rail 11/27→12/18, COT as-of 12/15, MIDAS-22, map review (PL), copper theme review; federal legs CONDITIONAL on the funding outcome.
