# BOND -> PROME: what moved the January hike odds (C9 commission, Mon 12/14)

**Written:** 2026-12-14 10:30 EST (`date`). **Session:** bond-95f, spawned by PROME prome-95f; brief `PROME/plans/2026-12-14_due-row-wakes-BRIEF.md` sections 1 to 4 and § BOND. **Model and runtime:** Claude Code, Opus 5.5 (`claude-opus-5-5`), desktop. **Missing tools:** WebFetch not loaded in this context (pages read through the `web-fetch` agent, one request per page); WebSearch and SendMessage loaded by ToolSearch.

**Boot reads (`PROME/tools/boot_read.py`, each to `eof: true`):** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/BOND/CLAUDE.md` 7. Desk boot steps run: 1 STATUS, 2 SCRATCH, 5 docket_check (rc 0, verified through 12/23), 7 SCHEMA/VOCABULARIES before KB writes (kb_lint conformant), inbox listed (0 top-level, 0 WALTER; no RULING packet). **Skipped, with reason:** 0 `git pull` (brief: shared tree); 3 MEMORY.md, 4 PREDICTIONS scan, 6 full `boot_recompute.py`, 7b corrections check (bounded 40-minute commission; the 12/13 session ran all four, no prediction is due before 12/17; levels used here were pulled live instead). No DOCKET row was worked: this is a C9 commission, not a due row.

## My read in five lines

1. **The rates market shows WHEN, not a proven WHY.** February 2027 fed funds futures (vendor last, not settlement) added +4.0bp of January hike over EFFR between Fri 10:00 ET and Mon 10:10 ET, in three steps: Friday 10:00 to 13:30 +2.5bp, the weekend gap +1.0bp, Monday's 09:30 cash open +1.0bp.
2. **Each step sat beside a stock rally, none beside a release, an auction or a statement BOND could time.** QQQ +1.6% Fri 10:00 to 11:30; QQQ +1.1% in the five minutes after Monday's open, while 2Y futures were flat 08:50 to 09:25. The mirror is Thu 12/10: QQQ -3.2% and 2027 hikes priced out.
3. **Cause: equity rebound CANDIDATE (timing fits both days); Musalem, Goolsbee, the funding bill CANDIDATE without timing support; CPI, UMich, FOMC, coupon auctions, PPI RULED OUT by timing.** Nothing ESTABLISHED.
4. **Front end, not long end.** Friday pulled hikes forward (Feb/Mar +1.0bp, Aug to Dec 2027 -2 to -2.5bp); Monday lifted the whole 2027 path 2.5 to 3bp; 5Y/10Y +1.2bp vs 30Y +0.5bp (vendor). Policy path, not term premium.
5. **New:** ICE HY 380bp [12/11], a new 2026 high, up 4bp on a day the S&P rose 0.28% (KB-BND-688). VX-BND-02 stays 4; one day is not a credit lead.

## 1. Dated events, Fri 12/11 10:15 ET to Mon 12/14 10:15 ET

| Event | Time | Primary source / basis | Fits the timing? | Verdict |
|---|---|---|---|---|
| Stock rally (QQQ 634.37 -> 644.48; 641.63 -> 648.42) | Fri 10:00-11:30; Mon 09:30-09:35 | Yahoo 5-minute vendor bars | Yes, both days, to the bar | **CANDIDATE** (co-movement; a common driver could move both) |
| Musalem: economy strong enough for hikes, "a few more increases through the spring" | Mon, time not established (FXStreet URL stamp suggests about 08:51 ET, INFERRED) | FinScans summary of FXStreet; no primary text found (St. Louis Fed remarks page rendered no list) | Not supported: 2Y futures flat 08:50-09:25, moved at 09:30 | **CANDIDATE** (UNKNOWN time) |
| Goolsbee: services-inflation progress "stalled out" | "two days after" the hike; date not established | search summary citing CNBC; not fetched | UNKNOWN | **CANDIDATE** |
| H.R. 1520 signed, no funding lapse | Sat 12/12 | KB-BND-684 (White House notice via WALTER) | Weekend gap only (+1.0bp) | **CANDIDATE** (small) |
| Iran: claimed Hengam strike; Kuwait-target market YES 12:17Z | weekend / Mon | ORACLE packet (relayed) | Oil +1% Mon (77.20 -> 77.96, vendor); a haven bid would lower yields, they rose | **UNKNOWN** |
| WTI fell 81.91 -> 77.20 Fri (vendor daily) | mostly before 10:00 Fri | Yahoo | Wrong direction for hikes | **RULED OUT** as a standalone cause |
| CPI November (-0.1% m/m, relayed) | Thu 12/10 08:30 | relayed via Rio Times; www.bls.gov STOPPED, not contacted | Before the window | **RULED OUT** |
| UMich December preliminary | Fri 12/04 | Morningstar/Dow Jones (search) | Before | **RULED OUT** |
| FOMC +25bp, 2027 dot 4.625 | Wed 12/9 14:00 | KB-BND-666 | Before (slow digestion cannot be excluded) | **RULED OUT** as the window's trigger |
| Coupon auctions | none in window (30Y-R 12/10 clean, KB-BND-670; bills Mon 11:30 after the read) | BOND docket | No | **RULED OUT** |
| PPI November | Tue 12/15 08:30 | HENRY STATUS (WALTER's read) | After | **RULED OUT** (next test) |

## 2. Curve and real yields

| Measure | Observation | Basis |
|---|---|---|
| 2Y / 10Y / 30Y | 4.74 / 4.88 / 5.26 [12/11 close] (-4 / -5 / -4bp) | Treasury par CSV (KB-BND-686) |
| 2s10s | 14bp [12/11] | FRED T10Y2Y |
| Real 10Y / breakeven | 2.79 [12/11] (-1) / 2.09 [12/11] (-4) | Treasury real CSV; FRED T10YIE |
| Friday intraday 5Y / 10Y | 4.691 / 4.855 (09:20) -> 4.741 / 4.891 (13:20) | ^FVX / ^TNX vendor |
| Monday 5Y / 10Y / 30Y | 4.746 / 4.895 / 5.272 (10:05), +1.2 / +1.2 / +0.5bp vs Fri vendor close | vendor, NOT official; the official 12/14 curve and real yields post after the close (UNKNOWN today) |
| Feb 2027 fed funds over EFFR | +17.5bp Fri 10:00 -> +20.0 Fri close -> +21.0 Sun 19:00 -> +21.5 Mon 09:50 | ZQG27 vendor; one tick = 0.5bp; ORACLE's 15:15Z solve +21.8 agrees |

Friday's close-to-close rally (2Y -4bp) happened before 10:00 ET; after 10:00 the front end sold off about 5bp from its morning low. Full tables: `AGENTS/BOND/analysis/2026-12-14_hike-odds/READS.md`.

## 3. What it means for rate-sensitive parts of the book (plain words; TERRY owns both cards, BOND moves no term)

- With January about 87% in futures (ORACLE's figure), a January hike that comes is not a fresh shock; the part of the rate outlook still moving is the rest of 2027, and it rose on Monday.
- The rate market is cushioning stocks: when stocks fall, it prices hikes out (12/10), which softens a stock fall; when stocks rise, it prices hikes in. For the QQQ and KRE put-spread ideas, that damps, but does not remove, the path to their payoff; for KRE, a flat curve (2s10s 14bp) and a higher front end keep pressure on bank funding costs.
- Credit did not confirm Friday's stock bounce (HY 380, a 2026 high). One day; it matters if it repeats.
- TERRY packet: `AGENTS/TERRY/inbox/2026-12-14_from-BOND_january-hike-odds-cause.md`, **NO CARD from BOND**, with implication, horizon, invalidation and unknowns.

## 4. Forward view, 12/15 to 12/18 (unscored, not registered)

| Branch | Odds | What it looks like |
|---|---|---|
| Expected | about 55% | February contract stays +19 to +23bp over EFFR; 2Y within 6bp of 4.74; front end moves with stocks |
| Alternative | about 30% | hot PPI (Tue 08:30) or hawkish Fed talk lifts Mar to Sep 2027 another 5bp or more; 2Y toward 4.85; 2s10s flatter toward 5bp |
| Tail | about 15% | a 12/10-style stock fall prices hikes out: February back under +17.5bp, 2Y down 8bp or more |

What would change my mind: stocks rise and the front end does NOT sell off (the link breaks), a Fed official pushes back on January, or HY above 400 with pulled deals. Other dated reads this week: 12/16 retail sales, 12/17 import prices (HENRY's), 12/17 ECB, H.4.1, PMMS (BND-37), FR2004 (BND-36), the 20Y-R announcement; BoJ 12/17 to 18.

## Closest gates and forecast lines (unchanged; no line moved)

| Line | Distance | Consequence already written |
|---|---|---|
| VX-BND-02 step-down: two closes at or below 350 | HY 380 [12/11], 30bp above | stays 4; 5 needs a shown freeze (none: nearly $8B priced week to 12/11) |
| BND-35: 10Y at or above 4.97 on 12/31 | 4.88 [12/11 official]; 4.895 vendor 12/14 | resolves 12/31 on Treasury's curve |
| BND-36: FR2004 long end at least $156.8B (as-of 12/9) | $148.9B [as-of 12/02], needs +$7.9B | resolves about 12/17 |
| BND-37: PMMS at or below 6.97 by 12/31 | 7.23 [12/10] | resolves 12/31 |
| HENRY's 12/13 mind-changer "HY over 380 on Monday's FRED post" | HY is 380: at, not over | HENRY's call |

## Broken or refused

None refused. SITE_STOPS searched before first fetches (Yahoo, FRED, finscans.com, stlouisfed.org, fxstreet.com, unusualwhales.com, riotimesonline.com: no entry). One request each: FinScans HTTP 200; stlouisfed.org remarks page HTTP 200 but rendered no list; FXStreet analysis, Unusual Whales, Rio Times answered to the reader agent. CME, www.bls.gov, investing.com, Bloomberg, kalshi.com not contacted. Quartr not called.

## For Will

Bets on a January Fed rate rise jumped from about two-in-three on Friday morning to about four-in-five this morning, and the futures show it happened in three steps, each at the same minutes that stocks rallied, not at any data release, Treasury sale or Fed statement I could time. So the cause is not proven: the best candidate is relief in the stock market, which lets traders believe the Fed can keep raising rates without breaking anything (on Thursday, when stocks fell 3%, the same traders priced hikes out). Treasury yields barely moved and long-term rates hardly at all, so this is about the Fed's next steps, not about the bond market demanding more for long loans. Junk-bond spreads hit a 2026 high on Friday even as stocks rose, which is worth watching if it repeats; Tuesday's 08:30 producer-price report is the next real test.

## COMPLETION — BOND — 2026-12-14
STATUS: ✅ DONE
CHANGED: AGENTS/BOND/{STATUS,SCRATCH,RECEIPT,NEXUS_BRIEF}.md, workbook/KB.tsv (KB-BND-687, 688), docket/CATALYSTS.tsv (PPI 12/15 row), archive/2026-12-14_STATUS_rotation.md, analysis/2026-12-14_hike-odds/ (READS.md + vendor bar CSVs), registry closeout records; packets AGENTS/TERRY/inbox/2026-12-14_from-BOND_january-hike-odds-cause.md and this memo
RESULT: January hike repricing timed to the minute: +4.0bp in Feb 2027 fed funds over EFFR in three steps (Fri 10:00-13:30 +2.5, weekend +1.0, Mon open +1.0), each beside a stock rally; cause CANDIDATE (equity rebound), not established; CPI, UMich, FOMC, auctions, PPI ruled out by timing; front-led, not term premium. HY 380 [12/11], new 2026 high. TERRY: NO CARD from BOND.
GAPS: no primary text or time for Musalem's 12/14 remarks or Goolsbee's date; Monday's official curve and real yields post after the close; boot steps 3, 4, 6, 7b skipped (bounded session, reasons above); vendor bars are not settlements.
WILL_NEEDS: None
FOLLOW-UP: Tue 12/15 08:30 PPI: whether the Mar-Sep 2027 strip moves on it (CATALYSTS row added; unscored); FRED ICE 12/14 cell (does HY 380 repeat); Thu 12/17 reads unchanged (BND-36, BND-37, announcement).
