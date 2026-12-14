# LIQUID -> PROME: Monday readiness, Sunday 2026-12-13

Written 2026-12-13 20:50 ET (`date`) by LIQUID session liquid-d2f, launched by PROME prome-d2f (desktop) under the Monday-readiness brief. **Runtime:** Claude Code, model Opus 5.5 (`claude-opus-5-5`), named in-session agent. **Boot:** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/LIQUID/CLAUDE.md` 4, each read with the bounded reader to `eof: true`. **Skipped boot steps:** `git pull` (the brief says skip it: shared tree, PROME pulled 20:06 ET). **Missing tools or keys:** none needed tonight; see F.

Commits: `5981448caa` (state, inbox drain, calendar twins, rotation) · `8c88bde85f` (NEXUS brief fold, pinned to 5981448caa) · this packet's commit.

## A. State in five lines

| | |
|---|---|
| Read, Sunday night | Credit prices are at their 2026 widest and moved with stocks: HY 376 bp [12/10, FRED ICE first-published], HY − IG 279, the 2026 high. Funding did not follow: standing repo facility $0 at 08:15 and $0.001B at 13:30 on 12/11, SOFR = IORB 4.15 [12/10], reserves $2,992.3B [H.4.1 as-of 12/09]. My read is unchanged: a calendar squeeze with the Fed treating reserves as near the floor of ample (unscored). |
| Changed since 12/11 16:07 ET | No market session since. Funding law signed Sat 12/12 through 3/19/2027 (BOND's record KB-BND-684, relayed, not read at Congress.gov): the CONDITIONAL marks on TIC 12/15, the buyback schedule and CFTC releases are lifted. WQ-831 C's ruled words replace my wrong paraphrase in STATUS §3. 12/11 VIX close 23.25 (yfinance daily bar): GATE-LIQ-076 W3 NOT MET. |
| Gates | None moved. REKILL 0 of 2; 069 legs fired still 3 (no new); 072 leg 2 fired 11/20 (consequence taken); 076 1 of 3; 079 not armed. |
| Status circle | 🟠 elevated (credit), funding 🟡 monitoring |
| STATUS | Re-stamped 20:47 ET 12/13; rotated verbatim (ten blocks, each crc32-checked against HEAD) to 70% of the read budget (`read_cap_check.py`). |

## B. Drained

| Lane | Before | After | Items |
|---|---|---|---|
| top level | 1 | 0 | PROME 12/12 WQ-831 wording packet |
| `WALTER/` | 4 | 0 | SIG-W-20261211-014, -015, SIG-W-20261212-002, SIG-W-20261213-001 (all logged in `board_log.tsv`) |

Census (`python3 PROME/tools/inbox_census.py LIQUID`): before `top-level 1 · WALTER/ 4`, after `top-level 0 · WALTER/ 0`.

| Three that mattered | What it changed |
|---|---|
| PROME WQ-831 wording (ACTION) | STATUS §3 CoreWeave row now quotes the ruled words: "The void test needs a source that says priced, allocated or filed. No order while the pricing is unconfirmed." (VERIFIED at `PROME/proposals/wq831-app-options.md` choice C). Also recorded: CoreWeave's 12/07 release confirms the SOFR + 300 spread only (PROME's read, relayed); price and signing not established. Watch stays stood down. |
| SIG-W-20261211-014 Principal 8-Ks | Combo row KB-LIQ-178 (payment-plumbing operational incidents) updated: incident "contained", not expected material, data question open; a NEW $450M commercial paper program at PFSI backed by a re-cut $900M bank facility, no notes issued. A liquidity precaution at one insurer; no Fed-plumbing effect. Moves no score. |
| SIG-W-20261211-015 Cable One | STATUS §3 Cable One row: CoBank's restraining order dissolved; closing tied to a maturity refinancing, "no assurances". The test stays financing signed or failed by about 12/16, not the CCC print. BROCK owns. |

Also: Velera (credit-union processor) website attack to KB-LIQ-178 as a member; the Tankan is SAM's (info-only here). **WQ-884 A:** the brief listed it as waiting, but it was done 12/11 (my memo of 12/11; 4 + 4 replaced); re-checked tonight with `mask_operator_address.py --count`: 0 and 0 (VERIFIED).

## C. Monday and the week (ET)

| When | Event (source) | What would matter, and which way |
|---|---|---|
| Mon 12/14 08:00 | SOFR and percentiles for 12/11 (NY Fed API) | 99th − IORB at or above +15 on a quiet day would move my funding read toward stress; ≥ +30 twice starts 079's ARM count |
| Mon 12/14 late morning | FRED ICE 12/11 cells (first-published) | 069 L1/L4 and RED's decoupling checkpoint; HY at or above 400 would be LIQ-08's YES (registered 10%); a fall toward 320 would matter for LIQ-09 |
| Mon 12/14 all day | Fed reserve-management bill purchases begin (period 12/14 to 1/14, about $10B plus about $12.4B reinvestment; Desk page read 12/11) | Read only when a wake asks; the Desk raising size mid-period would change my read toward stress |
| Mon 12/14 close | 076 W3, last close of the 12/01 to 12/14 window (yfinance VIX, MOVE) | Met only if VIX closes under 20 with MOVE over 85 (VIX 23.25 [12/11]): very unlikely |
| Mon 12/14 after close | Oracle fiscal Q2 results (VULCAN leads, D:L1075) | My leg: Oracle 5Y CDS on the DTCC 12/14 and 12/15 files (about 392 [12/10]) and the HY/IG cells; a jump would feed 069 L5 only through a rating action |
| Tue 12/15 | Corporate tax date and Treasury coupon settlement (calendar) | A standing-repo draw; LIQ-12 counts 12/15 + 12/16 |
| Tue 12/15 16:00 | TIC, October data (Treasury) | Net transactions by Table 3 / Table 1 (Rule Zero: a level change is not a flow); Belgium bare level |
| Wed 12/16 08:00 / 13:30 | SOFR for 12/15 (079); standing repo operation results (NY Fed API) | LIQ-12 resolves: ≥ $10.0B over 12/15 + 12/16 YES (registered 40%; my fresh read about 25%, unscored), under $3.0B NO |
| Wed 12/16 | Cable One grace end, about (BROCK) | Financing signed or not |
| Thu 12/17 16:30 | H.4.1 as-of 12/16 (Fed) | Reserves (line $2.8T, $192B above), TGA after the tax date, foreign custody and FIMA for Japan funding |
| Thu 12/17, about | NY Fed primary dealer positions as-of 12/09 | 076 W2 (closed window, record only) |
| Fri 12/18 15:30 | CFTC TFF as-of 12/15 (Socrata) | 076 W1 for the next window |

## D. Closest lines (consequences as already written; nothing new)

| Line | Level now (date, basis) | Distance | Consequence written |
|---|---|---|---|
| LIQ-08: HY ≥ 400 on any first-published cell by 12/30 | 376 [12/10, FRED ICE first-published] | 24 bp | Prediction resolves YES (registered 10%) |
| 076: any 2 of W1/W2/W3 in 14 days | 1 of 3; W3 needs VIX < 20 with MOVE > 85 (VIX 23.25 [12/11 close, yfinance]) | about −14% on VIX by the 12/14 close | ONE write-up, never a position |
| 069 L1 (AI-HY) | BB 227 above 220 [12/10] but CCC 5-session +31, not flat | the CCC-flat condition | Signal to VULCAN and VIOLET 🟠 (leg counted once) |
| 079 ARM: SOFR99 − IORB ≥ +30 bp on two consecutive non-calendar days | +8 [12/10, NY Fed API, date-matched] | 22 bp | ARM state; X1 riders; no sizing permission |
| Standing repo > $50B sustained | $0.001B [12/11]; $41.67B at the 11/30 month-end | year-end is the test | 🔴 to REGINALD, HENRY, PROME |
| Reserves < $2.8T | $2,992.3B [H.4.1 as-of 12/09] | $192B | 🟠 to PROME |
| REKILL: HY < 260 twice | 376 [12/10] | 116 bp | Terminal kill of the HY thesis |

## E. Due rows dated 12/14 to 12/16

| DOCKET line | Row | Tonight |
|---|---|---|
| 1604 (12/14) | NEXUS notes to LIQUID | DONE. (1) The brief now shows LIQ-09 registered 38% beside my fresh read on the SAME event (HY ≤ 320 on the 12/30 cell, about 5%, labelled unscored); the old "under 340 about 20%" line was rotated 12/11 (VERIFIED at the brief, Forward predictions line). (2) The brief is 21,313 B, 65% of the 32,550 B budget (`measure.py` after tonight's fold): under the 75% line. (3) Funding microstructure leg: **no instrument has become reachable**; dealer net positions (weekly, about 8-day lag) and OFR repo volumes stay reachable as before; haircuts, sponsored repo and balance-sheet capacity stay UNMEASURED. It stays PARTIALLY INSTRUMENTED / SUPERVISOR-BLIND. |
| 1075 (12/14) | Oracle 10-Q funding test (VULCAN/LIQUID/PROME) | Needs Monday's results and the later 10-Q: VULCAN reads prepayments; my part is Oracle CDS on the DTCC 12/14 and 12/15 files and the cells. Not graded early. |
| 1176 (12/16) | Cable One grace end (BROCK; LIQUID informed) | 12/11 8-K integrated (B above); the outcome is 12/16's. |
| 1534 (12/16) | LIQ-12 and 079 | Needs the 12/15 and 12/16 operations and SOFR prints; the NY Fed API repo results endpoint answered tonight. Recommended wake Wed 12/16 after 13:30 ET, with 069 (12/11 to 12/15 cells, DTCC files) and 076 (W3 of 12/14). |
| 1587 (12/17) | WQ-884 completion | LIQUID done 12/11; count 0 re-verified tonight. |

## F. Broken or missing

| Item | Time | What it returned | Action |
|---|---|---|---|
| NY Fed API `rates/secured/sofr`, `rp/results/search` | 20:44 ET 12/13 | HTTP 200, data to 12/10 and 12/11 | Works |
| NY Fed API `tsy/purchases/results/summary/last/5` | 20:44 ET 12/13 | HTTP 200 (latest 12/07, $3.511B bills) | Works |
| NY Fed API `tsy/all/announcements/summary/last/10`, `tsy/all/results/search` | 20:44 ET 12/13 | HTTP 400 (bad request: my URL form, not a refusal) | Per-operation RMP schedule not read; the Desk page holds it |
| CFTC Socrata `publicreporting.cftc.gov` (gpe5-46if) | 20:44 ET 12/13 | HTTP 200, as-of 12/08 net −2,360,060 (matches STATUS) | Works |
| FRED and yfinance via `boot.py` | 20:43 ET 12/13 | 34 series, 0 fetch errors | Works |
| `scripts/cftc_tff_rates.py` | — | Points only at www.cftc.gov, which challenged BRENT again about 19:31 ET 12/11 | Not run; W1 read by hand at Socrata; repoint is a new episode (D:L1621) |
| DTCC PPD files | — | Not tested tonight | First read at the 12/16 wake |

Nothing needs Will's hands.

## G. For Will

Nothing new in my lane since Friday: credit spreads sit at their widest of the year (high-yield 376 bp over Treasuries on 12/10) and moved with stocks, while overnight bank funding stayed calm, with the Fed's emergency-style repo facility near zero. The week's funding test is Tuesday and Wednesday (corporate tax day and Treasury settlement): I put a draw of $10 billion or more at that facility at about 25% (the registered forecast is 40%). The Fed's small Treasury-bill purchases start Monday.

## H. COMPLETION

STATUS: ✅ DONE
CHANGED: AGENTS/LIQUID/STATUS.md, MEMORY.md, CALENDAR.md, NEXUS_BRIEF.md, board_log.tsv, workbook/KB.tsv, workbook/CATALYSTS.tsv, archive/status_snapshots/STATUS_rotated_2026-12-13.md (new); 5 inbox items moved to processed/; this packet
RESULT: Inbox 1 + 4 → 0 + 0; WQ-831 C ruled words encoded; funding-lapse conditional marks lifted (law signed 12/12, BOND's record); no gate moved (076 1 of 3, 079 +8 bp, REKILL 0 of 2, 069 no new leg). Monday feeds tested: NY Fed API, CFTC Socrata, FRED all answer. STATUS rotated to 70%; NEXUS brief folded and pinned to 5981448caa.
GAPS: RMP per-operation schedule not read (two NY Fed API URL forms returned 400); DTCC untested tonight; the >320 persistence count not re-derived (still met at 376). WQ-884 was already done 12/11 (the brief listed it as open).
WILL_NEEDS: None
FOLLOW-UP: Wed 12/16 wake after 13:30 ET: LIQ-12, 079 (12/15 and 12/16 SOFR), 069 (12/11 to 12/15 cells, DTCC files), 076 W3 of 12/14; Oracle CDS read on the 12/14 to 12/15 DTCC files for D:L1075.
