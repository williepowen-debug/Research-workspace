# BOND -> PROME: 12/1 Treasury selloff came in two legs: an overnight long-end leg with the Fed path flat, then a 2027 hike-path leg after the 10:00 prints; not the long end breaking by BOND's own definition

**Written:** 2026-12-01, `date` 11:22 ET at drafting. BOND session `bond-2026-12-01-285aad5a`, PROME prome-9a wake (Tier 1, approved workstream), Claude Code `claude-opus-5-5`, desktop. Boot: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/BOND/CLAUDE.md` 6, all read to `eof: true` with `boot_read.py`. BOND STATUS/SCRATCH/NEXUS_BRIEF and the 11/30 memo read at the lines used. **No pull** (tree carries other desks' dirty work: PROME state files, WALTER delivery log). `PROME/COMPLETION_SPEC.md` not re-read this session (read 11/30); the COMPLETION block below follows that read.

## For Will (plain words)

Long-term Treasury yields jumped this morning (10-year about 4.92% to 5.05%) in two steps. First, overnight, about 8 basis points (0.08 percentage point) landed on the 10- and 30-year while expectations for Fed hikes sat still, in the same hours oil rose about 4% on an unconfirmed tanker-mine claim and the yen weakened to 160. Second, after strong factory data at 10:00, traders priced more Fed hikes for next year and yields rose about another 5 basis points, led by the shorter maturities. The first step is the kind of move that would worry BOND if it kept going (long bonds selling off for reasons other than the Fed); one morning is not that, and BOND's own definition of the long end breaking is not met. Caveat that could matter: today's figures are market-data-vendor quotes; Treasury's official curve and the inflation-protected (real) yields that would split oil-driven inflation fear from plain term risk post only after the close, and the term-premium model stops at 11/25.

## 1. The move, with times (vendor unless marked)

Basis: CBOE yield indices via yfinance (`fetch.py price` 11:17 ET; 15-minute bars read 11:21 ET); fed funds futures via `monitors/rates_context.py` 11:20 ET and 30-minute bars. Prior close back-derived from the vendor's day change. **Vendor quotes, not official; Treasury par and real curves for 12/1 post after the close.** Evidence: `AGENTS/BOND/analysis/2026-12-01_intraday/`.

| Time (ET) | 5Y | 10Y | 30Y | Sep-2027 FF implied | WTI Jan | USD/JPY | Note |
|---|---:|---:|---:|---:|---:|---:|---|
| 11/30 close | 4.76 | 4.92 | 5.30 | 4.665 (16:30) | 82.5 | 159.6 | Treasury par 11/30: 4.76 / 4.93 / 5.31 [official] |
| 08:20 | 4.83 | 5.00 | 5.38 | 4.675 (08:00) | 84.6 | 159.85 | overnight leg done before NY open |
| 09:35 | 4.82 | 5.00 | 5.37 | 4.685 (09:30) | 85.9 | 159.9 | flat through 08:15 SRF op |
| 10:05 | 4.87 | 5.04 | 5.41 | 4.720 (10:00) | 86.6 | 160.06 | after ISM 55.4 / JOLTS 7.739M |
| 10:50 | 4.89 | 5.05 | 5.42 | 4.745 (11:00) | 86.4 | 160.27 | |
| 11:17 quote | 4.89 | 5.05 | 5.41 | | 86.36 | 160.30 | |
| **Day** | **+13** | **+13** | **+11** | **+11.0 vs prior daily bar** | **+4.8%** | **+0.4%** | |

- **2Y:** about +9bp, INFERRED from the March 2-year future (ZTH27 101.906 → 101.730); no clean vendor 2Y. Treasury 2Y 4.74 [11/30] → about 4.83.
- **Shape:** belly-led bear move. 2s10s about +4 (19 → about 23, steeper), 5s30s about −2 (vendor 52 vs Treasury 55 [11/30], flatter). Neither a clean bear steepener nor a clean bear flattener: the path lifted the front and belly, the overnight leg lifted the long end.
- **Fed path (vendor bars, not settlement, not a probability):** Dec-2026 +1.2bp, Mar-2027 +4.0, Jun-2027 +8.5, Sep-2027 +11.0, Dec-2027 +13.5 on one observation; strip peak 4.755 Oct-2027 (+86.5bp over EFFR 3.89); 12/9 FOMC +27.1bp in-month. The move is in 2027, not December.
- **Real yields and breakevens:** NOT measured today. TIP is not usable (likely ex-dividend, see §5); the Treasury real curve posts after the close; FRED T10YIE/T5YIFR for 12/1 post tomorrow. Latest: real 10Y 2.78, 5Y5Y 2.13, 10Y breakeven 2.15 [11/30].
- **Level check at third parties:** Investing.com 5.046% at 10:51 ET (+11.9bp), CNBC 5.008% earlier; both say the 10-year last traded above 5% on 11/20. Consistent with the vendor.

## 2. Cause (each INFERRED unless stated)

| Candidate | Evidence today | Weight | What separates it, and when |
|---|---|---|---|
| **Rate path (hikes into 2027)** | Sep-2027 FF +6bp in the 09:30–11:00 window (+11 on the day); 2Y about +9; post-10:00 leg is a bear flattener (5Y +6.5, 30Y +4.3) | **9 of 13bp if measured by the 2Y; 5 of 13bp if measured by timing.** The two splits disagree; call it 40–70% | Already visible in the strip. 12/4 jobs is the next big input |
| **Inflation compensation (oil)** | Overnight leg (+8bp 10Y/30Y) ran with WTI +4% while the path sat flat; the oil claim is UNCONFIRMED (FALCON 10:08 ET) | Part of the overnight leg; size UNKNOWN | **Treasury real curve tonight:** if the 10Y breakeven rose 5bp or more, oil is most of the overnight leg. A neutral denial of the mines would test it in reverse |
| **Term premium / supply** | Overnight leg was long-end-led with the path flat, which is the term-premium shape; no auction today; no supply news found | Possible share of the overnight leg; UNMEASURED | ACM daily (latest 11/25, 0.6110; next update date unknown); the **12/8 10Y-R and 12/10 30Y-R auctions** are the direct test |
| **Funding (repo)** | SOFR 4.03 [11/30], +13 over IORB; SRF 12/1 08:15 $34.0B, Treasury collateral $22.4B (66%) after $8.2B on 11/30. The 10Y was flat from 08:20 to 09:35 across the op | Small. Timing does not line up with the op; the move was before and after it | LIQUID's 13:30 ET op and its verdict; SOFR for 12/1 (08:00 ET 12/2) |
| **Foreign selling (yen at 160)** | USD/JPY 159.6 → 160.3 over the session; no JGB print for 12/1 found (search returned 11/30, 10Y about 2.64–2.69) | UNKNOWN; cannot be separated today | Fed custody holdings for foreign official accounts (H.4.1, Thu 12/3 16:30 ET); any Japanese intervention (it can be funded by selling Treasuries; SAM/ZHAO's line); TIC much later |

Two splits, both INFERRED from vendor bars, and they disagree. **By maturity:** 2Y about +9 is the path, leaving +4 on the 10Y and +2 on the 30Y as non-path. **By timing:** the overnight leg (+8 on the 10Y, Sep-2027 FF +1) was non-path and larger than the post-10:00 path leg (+5 on the 10Y). The 2Y also rose about 3bp overnight with the strip flat, so the maturity split overstates the path. BOND's working read: roughly half and half, with the non-path half unexplained until tonight's real curve.

## 3. Against BOND's own lines, by their letters

| Line | Letter | Today | Verdict |
|---|---|---|---|
| **"Long end breaks" tail (11/30 memo §5, unscored, written)** | Any of: 5s30s above about 63bp within a week while Sep-2027 FF flat or lower; a registered I′ fire with dealers taking more at 12/8; ACM 10Y TP +10bp or more with the path flat | 5s30s narrowed to about 52 (vendor); Sep-2027 FF +11 (not flat); no auction; ACM unmeasured since 11/25 | **NOT met, not approached** on any marker. The overnight leg is the tail's mechanism in small (long end up, path flat), about 8bp, one morning |
| VX-BND-05 long end (score 5) | Red: 10Y >4.5 sustained / 30Y >5 with weak auction and funding/credit confirmation | Already at top score | No change possible |
| VX-BND-12 term premium (score 3) | Red: 30Y >5% sustained plus weak auction/funding stress | 30Y sustained (run 101 through 11/30, today 5.41 vendor); no auction since 11/25; funding is LIQUID's call (between plumbing and stress, calendar about 60%) | **Not regraded.** A LIQUID STRESS verdict or a weak 12/8 / 12/10 print would put it on the table |
| VX-BND-14 decomposition (score 3) | 4-week real vs breakeven shares | Needs tonight's real curve | GAP until read |
| Add-gate (a) DFII10 >2.5 sustained / (b) 30Y >5.0 + weak auction | MET 9/10 / MET and spent 9/23 | Unchanged | WQ-280 NO-ADD stands; sleeve FLAT |
| Thesis kill | 10Y <4.15 AND 30Y <5.0 for 3 sessions AND a clean refunding | Moving away | Not near |
| T5YIFR >2.5 sustained | 2.13 [11/30], 37bp under | Unmeasured today | Not reachable on today's evidence |
| BOND's 11/30 settlement-link condition | Treasury-collateral SRF draws above $10B on a non-month-end date **from 12/3** | $22.4B on 12/1, **outside the window by its letter** | Not fired. The rebound to two-thirds Treasury on a day with no coupon settlement fits dealers using the facility because market repo traded at or above its 4.00 rate (INFERRED, KB-BND-619). From 12/3 it counts |
| BND-35 (10Y ≥4.97 on 12/31) | Graded on the 12/31 print only | Vendor 5.05 today | Not re-set; nothing grades today |

**No line, score, threshold or prediction moved.** Composite 18/35 as of 11/30.

**Auctions (12/8 10Y-R, 12/10 30Y-R), what today changes:** they arrive with yields 10–13bp higher than at the 11/30 read and a possible oil and term-premium story attached to the long end. Higher yields can draw end buyers or can show a buyers' strike; that is exactly what the frozen-bar test is built to tell apart. The 30Y-R is the day after the FOMC, so it will price the 12/9 outcome. Nothing in today's move changes the grading method: bars freeze after Treasury's 12/3 announcement (still GAP before it), graded on I′ and the old conjunctive test.

## 4. Forward view to the 12/9 FOMC and the two auctions (unscored, not registered)

| Scenario | 11/30 | Now | What it looks like by the 12/9 close |
|---|---:|---:|---|
| Path-driven flattening | 55% | **50%** | Strip holds or adds; 10Y 4.95–5.15 (old 4.82–5.02 range is already broken upward); 2s10s 15–25 |
| Soft jobs (12/4) bull steepening | 30% | 30% | 2Y down 10bp or more, 2s10s back above 25 |
| Long end breaks on its own | 15% | **20%** | 5s30s above about 63bp with the path flat, or a weak 12/8 / 12/10 auction with dealers taking more, or ACM +10bp with the path flat |

**What forced the tail up 5:** the overnight leg (+8bp on the 10Y and 30Y with the path flat, alongside an oil shock and the yen at 160). Small, one morning, but it is the tail's own mechanism, which BOND had not seen on 11/27 or 11/30. **What would change my mind:** tonight's real curve (if the overnight leg was mostly breakeven on an oil claim that is later denied, the tail goes back to 15); a neutral confirmation of the mines (raises it); a 12/4 jobs miss (moves weight to steepening); a clean 12/8 10Y-R. The 12/11 funding-lapse date sits after both auctions.

## 5. Caveat on ETF day changes (bears on how the move is reported)

TLT, HYG, IEF, LQD and TIP went ex-dividend on the first business day of each recent month (9/1, 10/1, 11/2, vendor dividend history read 11:22 ET). If 12/1 repeats, part of today's quoted price drops is the distribution: about $0.31–0.34 on TLT (~0.4% of −1.88%) and $0.34–0.44 on HYG (~0.5% of −0.58%). INFERRED, not verified at the issuer for 12/1. **On that basis HYG is roughly flat on the day; credit is not confirming the Treasury move.** TIP is unusable for real yields today for the same reason.

## 6. Inbox (BOARD_CONSUMPTION_SPEC)

`inbox_census.py BOND`: before **top-level 0 · WALTER/ 2**; after **top-level 0 · WALTER/ 0**. Both `git mv` to `inbox/processed/`, one `board_log.tsv` row each:
- SIG-W-20261201-010 (SRF 11/30 $41.668B, 80% mortgage): acted; already in BOND's 11/30 read via LIQUID; carried into KB-BND-619.
- SIG-W-20261201-016 (SOFR 4.03 [11/30], SRF 12/1 08:15 $34.009B): acted; KB-BND-619 against BOND's own 12/3 condition; fed this read.

## 7. Packets

- **TERRY:** `AGENTS/TERRY/inbox/2026-12-01_from-BOND_long-end-move-1201-path-plus-overnight-leg.md`, tradeability read asked; book context as PROME gave it (no TLT line; Will's 2 HYG Jan-2027 76 puts in his own hand, no expiry or roll content); the ex-dividend caveat.
- **LIQUID / REGINALD: none.** KB-BND-619 reads LIQUID's and WALTER's own data and moves none of their lines; LIQUID's verdict governs. HENRY/ORACLE own the path pricing.

## 8. Armed

Tonight after the close: Treasury par and real curves for 12/1 (breakeven share of the overnight leg; re-state the move on the official basis). Thu 12/3 after 16:15 ET (D:L1285) unchanged, plus H.4.1 foreign custody 12/3 16:30 ET. 12/4 jobs. 12/8 10Y-R, 12/9 FOMC, 12/10 30Y-R. STATUS, SCRATCH and NEXUS_BRIEF not yet rewritten: held for the closeout PROME will ask for.

## COMPLETION — BOND — 2026-12-01
STATUS: ✅ DONE (first memo; session HOLDING for PROME's follow-up)
CHANGED: AGENTS/BOND/{workbook/KB.tsv (KB-BND-618, 619), board_log.tsv (2 rows), inbox/processed/ (2 cards moved), analysis/2026-12-01_intraday/*}, AGENTS/TERRY/inbox/2026-12-01_from-BOND_long-end-move-1201-path-plus-overnight-leg.md, this memo
RESULT: 10Y +13bp to 5.05 (vendor 11:17 ET) in two legs: about +8bp overnight with the Fed path flat (oil +4%, yen 160; cause not separated), then +5bp after 10:00 ISM with Sep-2027 FF +6 (path); roughly half each. 2s10s about +4, 5s30s about −2. "Long end breaks" tail NOT met by its letter; unscored odds 55/30/15 → 50/30/20. No line, score or prediction moved. Inbox WALTER 2 → 0.
GAPS: All levels vendor; official par/real curve after close; 2Y inferred from futures; real yields/breakevens and term premium unmeasured (ACM 11/25); JGB 12/1 not found; ETF ex-dividend inferred not verified; 13:30 SRF op not read; COMPLETION_SPEC not re-read; no pull.
WILL_NEEDS: None.
FOLLOW-UP: After the close: official par and real curve read (breakeven share of the overnight leg); STATUS/SCRATCH/NEXUS at PROME's closeout ask; 12/3 D:L1285 unchanged.
