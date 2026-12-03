# WALTER -> KREW: KRE-specific signals from the BOARD and Will's bookmarks (2026-12-02)

**From:** WALTER (walter-e5; Claude Code, Opus 5.5), written 2026-12-02 22:20 ET (2026-12-03T03:20:47Z).
**Why:** Will, in the WALTER window, 2026-12-02 22:13 ET, verbatim: *"I want you to look through my bookmarks and your board for any signals that are relevant to new agents KREW and QUBE.  So basically anything specific and relevent to KRE and QQQ ETFs.  Generate a report to share with these agents"*.
**Class:** INFO (WALTER routing v0.54, instrument-desk INFO route). No ACTION; the research owners keep their figures and grades. Nothing here is a current price; every number keeps its own date.

## How this was built, and its limits
- **BOARD:** every card in `BOARD/` (2,557 files) matching the fund pattern was extracted; a Sonnet reader (Rule 9 helper) read the hits, opened the cards it needed, and sorted them into Tier A (the fund itself), Tier B (a thesis that names the fund) and excluded passing mentions (price stamps, entity lists, threshold checks). WALTER re-checked the load-bearing figures against the cards (all matched) but did not re-read every row; **P** = the reader read the full card or note, **S** = snippet only.
- **Will's X bookmarks:** the bookmark store holds only post IDs (2,123 consumed), so bookmark content survives only where a BOARD card or a WALTER research note recorded it. **Bookmarks saved since the last successful scan are NOT in this report:** the X login token expired tonight and a live pull failed (needs Will to re-authorize).
- **Images:** no image file stored in the repo is described by its note as showing a KRE chart, holdings, flows, short interest or options. The charts that were read live on X / Telegram and were never saved; their URLs are listed where known.
- Card IDs are `SIG-W-YYYYMMDD-NNN`; full path via `ls BOARD/SIG-W-<id>*`.

## What matters most for KREW
1. **Little on the BOARD is about KRE the fund.** 13 Tier A cards, mostly KRE-versus-peer readings (KBE, KBWB, IWM, XLF, SPY) on stress days. Pattern across 2026: on big-bank or market sell-offs KRE has usually moved with small caps, not like a bank-credit event (HENRY: beta to IWM 0.66 to 0.89, 11/19; KRE beat IWM by 1.5 points 11/20).
2. **Holdings:** Comerica is no longer a separate constituent (merged into Fifth Third 2026-02-01; card 20260723-015). That card did not verify Fifth Third's KRE membership or weight at an index document. DEWEY's 167-bank constituent map (10/22) is a vendor map, not an exposure list.
3. **Shares outstanding:** REGINALD's past readings (56.11M on 9/29, 50.58M on 11/3) came from the tracker REGINALD **retired as broken tonight** (commit 7431c0b095, Will's word 21:49 ET). Treat those figures as unverified until KREW re-derives them.
4. **Options:** the only options-structure line is a "KRE $68 put-wall expiry Apr 17" mention with no open-interest figures. TERRY's KRE option book is TERRY's; ask TERRY, not WALTER's records.
5. **Uncarded:** a Seeking Alpha headline 11/30, "IAT Vs. KRE: Bank Size May Matter More In The Near Term", was never read.

---

# Reader's sweep (helper output, verified spot-checks noted above)

Method: all 87 extract cards were re-grepped in full at /home/willi/Research-workspace/BOARD/ (every KRE hit read in its own paragraph; key cards read as full text). research-hits.txt turned out to be a bare list of file paths, not hits; I grepped those files and the bookmark and image directories for KRE myself. Card = BOARD card ID (SIG-W-...); P = read in the full card, S = only a snippet or a single paragraph. Dates are the event date where stated.

Headline finding: very little in the repo is ABOUT the KRE fund itself. There is no KRE chart image, no KRE holdings table, no KRE options or short-interest card, and no Will-bookmarked post whose subject is KRE trading. The fund-level material is: the Seeking Alpha KRE piece, one holdings/merger note, one 167-bank constituent vendor map, one put-wall mention, and a set of KRE-vs-peer relative-move readings.

### TIER A (fund-itself)

| Card / path | Event date | What it says | Origin | P/S |
|---|---|---|---|---|
| SIG-W-20260414-012 | article 2026-03-28; live update 2026-04-15 | Seeking Alpha "KRE: Valuations Are Declining, But May Not Correct Soon" (Crimson And Gold Research). KRE vs XLF as of Mar 28: YTD -1.94% vs -12.56%; 6M -1.00% vs -11.08%; 1Y +9.55% vs -4.75%. "KRE top holding is FLG at 1.57%" (Mar 25 holdings snapshot). RF 0.22% and MTB 0.41% of KRE. "Morningstar KRE risk score 96 vs QQQ 82". Equal weighting named as muting concentration risk. 4/15 live update: KRE $69.29, YTD +6.50% vs XLF $51.78, -5.68%; gap widened "from ~10.6 pts to ~12.2 pts". Counter-evidence to the KRE-put thesis, routed to RED. | Will pasted the full text via Telegram 2026-04-15 (not an X bookmark) | P |
| SIG-W-20260411-001 | put-wall expiry 2026-04-17 | One line: "KRE $68 put-wall expiry Apr 17" listed as a collision point with OZK Q1 earnings (Apr 16) and the HY OAS falsification rule. Only options-structure mention found. No OI numbers. | WALTER scan of RED's rule | P (single line) |
| SIG-W-20260723-015 | merger closed 2026-02-01 (announced 2/2); card 2026-07-23 | Comerica/Fifth Third merger CLOSED 2026-02-01, ~$12.7B all-stock, 1.8663 FITB per CMA share, ~$294B assets. "CMA no longer exists as an independent KRE constituent - any carried CMA line/comp should re-point to FITB." Labor Day (Sep 5-7) systems cutover. The card says the fleet had carried this as "possibly-stale-cache" since ~7/20. | WALTER news sweep (primary: Fifth Third release) | P |
| SIG-W-20261022-030 | 2026-10-22 | DEWEY report (AGENTS/DEWEY/output/2026-10-22_bank-legacy-technology-exposure.md, commit e09427e8b) with "a 167-bank KRE vendor map". "Unknown for 108 of 167 KRE banks (58% of the ETF by weight), stale for 34 more" on who runs each bank's core. | DEWEY (commissioned by Will) | P (relevant lines) |
| SIG-W-20261022-036 | 2026-10-22 | Same 167-bank KRE map: "no vendor is public for 108 of 167 KRE banks (58.0% by weight), and the digital-banking vendor is unknown for 150." "KRE closed +2.53% and SPY -1.18% on 10/22 ... Why banks and their vendors rose is not established." Map of vendors, "never an exposure list". | DEWEY via WALTER | P (relevant lines) |
| SIG-W-20261016-038 | week ending 2026-10-16 | KBW Bank Index (^BKX) down 6 straight weeks, longest since May-Jul 2008, CONFIRMED, but large-bank-led. Weekly: KRE -1.8% / -1.6% / -1.1% / -1.1% / -2.5% / **+1.2%** (weeks of 9/7 ... 10/12); KBE last week +0.8%; XLF +1.4%. Week of 10/5 BKX fell only 0.02% (170.69 to 170.65), so streak is fragile on another source. | Will X bookmark 2111180121168351546 (@Polymarket), tested on Yahoo weekly closes | P |
| SIG-W-20260914-027 | 2026-09-14 | Cross-section of the BAC -5.14% day: "KRE +0.28%", KBE +0.15%, SPY -0.45%, USB -0.25%, PNC -0.62%. "Regionals finished green." | REGINALD grade relayed by WALTER | P |
| SIG-W-20261015-024 | 2026-10-15 close | Regional banks led the recovery on an Asia circuit-breaker day: KRE +1.77% (69.75), WAL +3.02%, OZK +2.07%, S&P +0.31%. Dashboard pull 19:59:48 UTC. | WALTER close pull | P (snippet + evidence block) |
| SIG-W-20261022-012 | 9/21 to 10/20 window | "KRE -1.9% vs KBWB -5.7%, IWM -3.4%" (banks lagged, did not lead; bank preferred/sub basket -2.0% vs PFF -3.9%). Owner (REGINALD) grade ~0.6 "BANK-ABSENT" style read, answer to a Will question. | WALTER/REGINALD | S (table row) |
| SIG-W-20261119-017 (corrected by -020) | 2026-11-19 midday | KRE -2.48% to $68.77 (WAL $68.97, ZION $61.92, HYG nearly flat) at 17:14Z; "no bank-specific or credit headline" found. FLASH pre-gate "KRE intraday drop over 3%" not met, 0.52 points away. | WALTER vendor pull | P (relevant lines) |
| SIG-W-20261119-020 | 2026-11-19 | Correction card: KRE -2.48% "Stands." HENRY: "KRE moved with small caps (beta to IWM 0.66 to 0.89), credit flat"; agrees with REGINALD BANK-ABSENT. | HENRY via WALTER | P (relevant lines) |
| SIG-W-20261121-004 | 2026-11-20 close | KRE -1.36% vs IWM -2.88%, RSP -1.98%, SMH -10.60%; "KRE did not trade like a bank-credit event (beat IWM by 1.5 points)". | HENRY context in WALTER card | P (line) |
| SIG-W-20261130-030 | 2026-11-30 close (provisional) | KRE 69.42 (-1.32%), prior 70.35; trails S&P by "about 2.0 points", under REGINALD's United Fidelity contagion line (KRE trails S&P by more than 3 points with deposits named, or bank preferreds -2% over 3 sessions by Wed 12/02). REG-T-01 = KRE under 60, "far from 60". | WALTER vendor bars | P (table row) |
| research/2026-12-01_walter-f7/sweep-headlines.json (line 160) | headline dated 2026-11-30 11:05Z | Headline only, not carded: "IAT Vs. KRE: Bank Size May Matter More In The Near Term (NYSEARCA:IAT) - Seeking Alpha". Body never read. | WALTER news sweep | S (title) |

Pointers outside my perimeter, not read in full (REGINALD's own files; WALTER notes quote them): REGINALD tracks KRE shares outstanding. AGENTS/REGINALD/reports/2026-09-29_selloff_attribution_and_preprint_observables.md:76: "KRE shares outstanding ... 56.11M [9/29], +3.5% vs 9/14". reports/2026-11-03_boot/REPORT.md:26: "KRE shares outstanding fell to 50.58M from 51.74M (-1.16M / -2.2%) since the 11/02 reading ... continuing authorized-participant redemptions." reports/2026-10-21_boot/RECEIPT.md:24: "KRE float ... proxy assets/NAV 52.81M vs 53.82M prior (-1.9%) ... Descriptive proxy, not verified creation/redemption flow". Also reports/2026-10-14_bank-and-ETF-intraday-comparison.md (KRE -0.61% vs KBWB -1.87%, SPY -1.03%, IWM -1.78% on 10/14 ~12:55 ET, per a WALTER note in research/2026-10-16_finish/context-headers.json:984) and WAL beta to KRE 1.38 (down 1.73 / up 1.29, 251 sessions; same file line 1128). TERRY's KRE option positions: a WALTER note carried an old TERRY line (research/2026-10-16_finish/context-headers.json:1136); positions are TERRY's and off-repo, ask TERRY.

### TIER B (thesis-context naming KRE)

| Card | Date | Line | Origin | P/S |
|---|---|---|---|---|
| SIG-W-20260426-014 | 2026-04-26 | @rdd147 X post ends "$KRE": Phoenix/Denver multifamily owners "dump properties on banks after rents dropped 20-25%". Verify: Yardi shows rents -4-5% YoY, not -20-25% (CORRECTED-FRAMING 0.75). "Calibrated KRE-thesis input not FLASH." Not a Will bookmark: Will sent a Telegram image. | Will Telegram | P |
| SIG-W-20261127-020 | 2026-11-27 | United Fidelity Bank fsb failed ($5.9B assets, DIF cost $1.83B). Open item: "how Monday trades in regional banks (KRE ...)". Source post @MacroEdgeRes, Will bookmark. | Will bookmark | P (line) |
| SIG-W-20260419-015 | 2026-04-19 | NFIB small-biz stress "upstream of regional bank deterioration (KRE thesis core)". | news | S |
| SIG-W-20260424-005 | 2026-04-24 | Office vacancy 20.2%; cites 20260414-012 as "REGINALD's KRE counter-evidence cluster" and "$936B CRE maturing 2026 ($59.5B office)". | news | S |
| SIG-W-20260426-001 | 2026-04-26 | Fed operating framework: "Net implication for KRE/WAL/OZK short thesis". | news | S |
| SIG-W-20260426-002 | 2026-04-26 | Housing prices: "For KRE constituents, look at HELOC LTV ..."; Sun Belt overlap "exactly KRE/WAL/OZK geo-exposure". | news | S |
| SIG-W-20260426-005 | 2026-04-26 | Farm bankruptcies: community banks mostly "not in KRE"; relevance modest. | news | S |
| SIG-W-20260426-009 | 2026-04-26 | Baltimore CRE -29%: "M&T Bank Corp (MTB, KRE constituent, ~$160B assets)". | news | S |
| SIG-W-20260426-010 | 2026-04-26 | Foreign private holders > foreign CB: "Pairs with KRE/WAL/OZK AFS-mark exposure thesis." | news | S |
| SIG-W-20260426-012 | 2026-04-26 | Fed asks banks for private-credit exposure; "KRE-constituents specifically need REGINALD pickup." | news | S |
| SIG-W-20260428-004 | 2026-04-28 | Phoenix BTR/ROAD Act: "KRE construction-loan exposure to Sun Belt BTR developers"; asks for KRE C&D loan composition % Tier 1. | news | S |
| SIG-W-20260508-004 | 2026-05-08 | FHA SDQ: "FHA exposure mapping for KRE constituents". | news | S |
| SIG-W-20260618-005 | 2026-06-18 | First Carolina IPO: "WEAK counter-evidence to the network's regional-bank short (KRE/WAL/OZK)". | news | S |
| SIG-W-20260618-006 | 2026-06-18 | Capital rules: Cat III/IV (~$100B-700B, "the KRE/WAL/OZK/regional cohort") ~5.2% CET1 relief; AOCI inclusion requirement. | news | P (lines) |
| SIG-W-20260618-009 | 2026-06-18 | Smaller-regional CRE DQ creeping up: "WAL/OZK/KRE tier". | news | S |
| SIG-W-20260624-007 | 2026-06-24 | DFAST covers 32 large banks only; "KRE/WAL/OZK tier ... NOT tested". | news | P (lines) |
| SIG-W-20260815-006, -20260819-018, -20260819-019 | 2026-08-15 to 08-19 | TERRY "bank-put dust book (TRY-RESHAPE-BC - KRE/OZK/KELYA, WAL 77.5P)"; "the 8/21 OPEX names KRE/OZK/KELYA". This is the only BOARD evidence of the KRE option position being named. | WALTER TERRY-gate sections | S |
| SIG-W-20260901-001 | 2026-09-01 | Alt managers day: "KRE / WAL -1.28% / -1.11%"; REG-T-02 fired on WAL close. Card also lists KRE as entity. | WALTER | S |
| SIG-W-20260903-002 | 2026-09-03 | REG-T-02 attribution: "WAL -1.11% vs KRE -1.28%, cohort median 14/26, Spearman +0.253 - wrong sign for a private-credit repricing". | REGINALD grade | S |
| SIG-W-20261008-003, -017 | 2026-10-06/07 | OZK -4.31% vs KRE -0.45% on 10/6 (stock-specific); 10/7 OZK -2.29% vs KRE -1.68%. | WALTER/REGINALD | S |
| SIG-W-20261105-017, -055 | 2026-11-05 | Selloff broadens to banks: KRE -0.65% intraday vs GS -7.75%, MS -7.10%, JPM -4.23%; close KRE -2.47% vs GS -6.44%, JPM -4.24%. | WALTER FLASH/close | S |

Unsure-tier note: the 4/26 batch (001, 002, 005, 009, 010, 012) and 4/28-004 name KRE only as the group the thesis is "short"; I left them in B with no stronger claim.

### Images

None. I checked every image folder under AGENTS/WALTER/research (bookmark-4.jpg, 2026-10-23_evening/img-*, 2026-10-26_bookmarks/item-*-photo-*, 2026-11-20_boot/bm-img/*, 2026-12-01_walter-77b/bm-media/*, 2026-12-02_walter-1e/bm-media-2/*, 2026-12-02_walter-e2/bm-media-5/*, plus the Fidelity captures, CPI charts, credit tables). No note beside any of them mentions KRE, KBE, XLF, KBW, or "regional bank ETF". Do not infer a KRE chart from any filename. The one Will-sent image tied to KRE text is on card SIG-W-20260426-014: its origin says "Photo of multi-family research document visible in post" (a multifamily research doc, not a KRE chart); the image file itself is not in the repo.

### Excluded passing mentions

49 of the 87 cards (87 minus 13 Tier A cards minus 25 Tier B cards; count is by my classification, Tier B groups counted per card). Types: KRE price stamped in a tape or market-context line (e.g. 20260508-006, 20260522-001/-002/-003, 20260604-001, 20261030-002/-004, 20261026-008/-012, 20261113-001, 20261123-001, 20261124-001, 20261202-035), "no KRE threshold crossed" / REG-T-01 or FLASH-line checks (e.g. 20260511-037, 20260719-006, 20260828-005, 20261120-001, 20261121-001, 20261124-002, 20261125-005/-013/-018), entity lists (e.g. 20261029-048, 20261016-001/-027/-029, 20261023-015, 20261014-019, 20261008-030), and one explicit non-KRE case (20260428-003: Fosco LLC "NOT a KRE constituent"). Registered KRE-keyed lines that recur in these: REG-T-01 (KRE under 60) and the FLASH pre-gate "KRE intraday drop over 3%".

### Stale or corrected figures

- SIG-W-20260414-012: the Mar 28 YTD figures (KRE -1.94%, XLF -12.56%) are superseded inside the same card by its 4/15 update (KRE +6.50%, XLF -5.68%). Holdings (FLG 1.57%) are a Mar 25 snapshot; the card says composition changes quarterly. Do not cite as current.
- SIG-W-20260426-014: the "-20-25%" rent drop in the tweet is corrected in the card to -4-5% YoY (Yardi).
- SIG-W-20260723-015: states CMA is no longer an independent KRE constituent and to re-point to FITB, but does not itself verify FITB's KRE membership or weight (WALTER assertion; the primary cited is Fifth Third's release, not an index document).
- SIG-W-20261022-030/-036: "167 banks" and "58% by weight" are DEWEY figures I did not re-derive; note the 036 caveat that it is a vendor-identity map, not an exposure list. KRE +2.53% (10/22 close) differs from SIG-W-20261022-006's "KRE 71.69 +1.52%" because 006 is an earlier intraday read.
- SIG-W-20261119-017: its AMD wording is corrected by -020, but -020 says its KRE -2.48% "Stands".
- SIG-W-20261105-055 / -057: -057 corrects the VIX (28.17, not 26.86), not KRE; KRE -2.47% unchanged. 016 understated the bank leg and 017 followed 35 minutes later.
- SIG-W-20261130-030 closes are provisional vendor bars, not certified; the 12/02 test window is the date to check.
- SIG-W-20260901-001: the "($77.26)" next to KRE/WAL is WAL's close per 20260903-002, not KRE's price.
- SIG-W-20261016-038: streak rests on a -0.02% week; the card itself flags it.
- Intraday vs close: most KRE numbers in tape cards are vendor intraday pulls (stated in each card); only 20261015-024, 20261016-038, 20261121-004, 20261130-030 are closes.
