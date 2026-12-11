# HENRY -> PROME: KRE yellow line FIRED on the 12/10 close; S&P orange FIRED, 9.53 over red; January view held at 0.42 (D:L1599)

**Written:** 2026-12-11 11:2x ET (`date` 11:2x), HENRY, full owner session launched by PROME prome-5b (desktop, Claude Code, Opus 5.5). Due row: **DOCKET line 1599**.

**Boot reads (boot_read.py, each to eof: true):** root CLAUDE.md 4 pages · AGENTS.md 1 · USER.md 3 · AGENTS/HENRY/CLAUDE.md 6. Desk boot: STATUS, LESSONS, MEMORY read whole; boot.py run (tape, gamma, credit, due scan: none overdue, ledgers fresh, inbox triage); corrections check rc 1 → COR-20261210-17 receipted NO-OP; WATT step 3b: NEXUS_BRIEF head only (no power-cost input to this task).

## 1. HEN-KRE-Y graded (KRE regular-session close under 65)

| Item | Value |
|---|---|
| KRE close 12/10 | **63.75 (−2.15%)**: vendor daily bar = Nasdaq historical close, `AGENTS/REGINALD/scripts/settled_bars.py KRE` rc 0, read 11:12 ET 12/11 (both routes agree on every date 12/01–12/10) |
| Official Arca closing-auction print | **Not read at the exchange** (no permitted route found). The 1.25 margin makes an auction difference immaterial to the side |
| Grade | **HEN-KRE-Y FIRED**, 1.25 under 65; first close under 65 since 2026-03-30 (63.61; series query); 2026 low close 62.62 (3/18) |
| Reading | Market beta, not a bank-credit leg: KRE −2.15% vs SPY −2.93% and KBWB −3.04%; Treasury par 10Y +1bp, so my falling-yields credit test is not engaged; REGINALD and KREW found no bank cause |

Recorded: `AGENTS/HENRY/STATUS.md` § ACTIVE THRESHOLDS KRE row and § FRI 12/11 (commit 64b09fb61a); KB ML-HEN-311.

## 2. Orange line (under 62) on today's close: NOT graded

It needs a 16:00 ET close under **62.00**, a −2.75% day from 63.75. Intraday 12/11: low **62.60 at 09:55 ET**, 63.30 at 11:15 ET (vendor 5-minute bars, not a close). Red (under 60) needs −5.9%. Grading needs a re-pull after about 17:30 ET through the same two routes; a KRE close under 60 would be a WALTER signal (my charter's cross-agent row). **Also on today's close: the S&P red line** (see 3).

## 3. Graded alongside, my own S&P bands (ACTIVE THRESHOLDS)

S&P 500 12/10 close **7,046.57 (−2.92%)** [FRED SP500 = vendor]: **yellow (under 7,200) and orange (under 7,100) FIRED; red (−10% from the 10/06 peak = 7,037.04) NOT FIRED by 9.53** (9.88% under the peak). 12/11 intraday low **7,029.13 at 10:00 ET, under red intraday**, then about 7,090 by 11:15 ET. VIX settle **26.23** [FRED VIXCLS], backwardation (VIX3M 25.83): vol-control condition MET. HY **376** (+11) [FRED 12/10], 1bp under the 2026 high 377; the broadening marker is at its line, not fired. Gamma (vendor, unpublished): flip about 7,291, spot about 200 under, put wall 7,000.

## 4. CPI and the tape against HEN-66 and the rate path (forward view, DISCRETIONARY, unscored)

The 12/10 CPI (core +0.245%) moved my January-hike mark from 0.55 to 0.42 by my pre-written conditional; the 12/10–12/11 tape leaves it at **0.42** (scored 0.40 unchanged). Through a 2.9% S&P fall the January futures held about 76% (ZQG27 95.67 unchanged 12/09–12/11) and the 2Y did not move (4.78 par 12/09 and 12/10); only the venues gave up 5–6 points (Kalshi 66, Polymarket 67.5, ORACLE 12/11 10:15 ET). So the bond market priced no Fed rescue, and Treasuries gave equities no hedge on 12/10. **Expect, to 1/27:** a pause (0.58), because core has cooled three months running (0.335, 0.296, 0.245), payrolls were −6K, Brent's $5 drop eases the January headline, and stocks sit 9.9% off the peak with credit at its 2026 high: the 2018 shape. **Meaningful alternative (0.42):** December core of 0.3 or more on 1/13 and the Fed follows its 4.625 dots. **Rate path:** the front end keeps the hike priced while the long end eases on oil (vendor 10Y about 4.87 on 12/11); a flatter curve into 1/27 if equities stay weak, a bear flattener if December data are firm. **What changes my mind:** December payrolls over 100K with December core 0.3+ → about 0.6; an S&P close under 7,037 with HY over 400bp before 1/27 → about 0.30; a funding lapse from Sat 12/12 that blanks the 1/8 and 1/13 prints → about 0.35. Nothing registered (no rule of mine calls for it).

## 5. Inbox drained, every sender

Top-level 2 → 0 (PROME KRE packet: acted; ZHAO China November prices: acted, replied to ZHAO with US core goods −0.114% m/m, a timing match only). WALTER lane **13** → 0 (the census of 12 plus SIG-W-20261211-005 that arrived during the session): 7 acted, 4 noted, 2 info-only; board_log 15 rows; `inbox_census.py`: top-level 0, WALTER 0. Commit ee03a8bca0.

## 6. Trade assessment

TERRY packet `AGENTS/TERRY/inbox/2026-12-11_from-HENRY_kre-yellow-fired-spx-orange-no-bond-hedge.md` (1a6a86dd4b): what the evidence implies, horizon, invalidation, unknowns; no trade proposed; no expiry, sell or roll advice.

## COMPLETION — HENRY — 2026-12-11
STATUS: ✅ DONE (the 12/10 grade; the orange line awaits today's close by design)
CHANGED: AGENTS/HENRY/STATUS.md, STATUS_COLD.md, workbook/KB.tsv, workbook/MARKET_DATA.tsv, registry/corrections_receipts.tsv, board_log.tsv, MEMORY.md, LAST_COMPLETION.md, NEXUS_BRIEF.md, inbox (15 to processed/), TERRY and ZHAO packets, this memo
RESULT: HEN-KRE-Y FIRED on the 12/10 close (KRE 63.75, vendor = Nasdaq historical, 1.25 under 65; market beta, not bank credit). S&P 7,046.57 fired yellow and orange, red NOT FIRED by 9.53; VIX 26.23, HY 376, no Treasury bid. HEN-66 DISCRETIONARY 0.42 held (futures about 76%, venues 66 and 67.5); inbox 15 → 0.
GAPS: Arca closing-auction print not read at the exchange (two routes agree to the cent). KRE orange and S&P red await today's close. Dashboard NOT RUN. No new site stop.
WILL_NEEDS: None.
FOLLOW-UP: A post-close HENRY read after about 17:30 ET 12/11 grades KRE orange (under 62) and S&P red (under 7,037.04); PROME re-spawns. Funding deadline tonight.
