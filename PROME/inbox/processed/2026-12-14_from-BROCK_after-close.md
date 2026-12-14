# BROCK → PROME: after-close leg, Mon 2026-12-14 (DOCKET lines 1641 and 1416)

**Session:** BROCK brock-95f (Claude Opus 5.5, Claude Code, desktop), resident under PROME prome-95f. Written 2026-12-14 16:05 EST (`date`). This is the last ring; the desk closeout follows this packet.
**Rows worked:** DOCKET line 1641 (BROCK WAKE Mon 12/14 after the close) and line 1416 (staleness sweep 8, BROCK leg (1)).

## Read in five lines

1. **Apollo fell 3.9% with every alternative-asset manager, while listed BDCs rose.** APO $106.49, CG −4.5%, ARES −3.9%, KKR −3.2%, OWL −3.4%, BX −2.2%; OBDC +2.8%, BXSL +1.9%. It is a sector move. Athene's 8-K is a candidate for part of APO's fall, untested. The $100 line is 6.1% below and was not crossed.
2. **Cable One's first session since the court order was lifted ended up 2.3% at $4.04,** after opening 13% lower at $3.43. No new filing.
3. **Car-Mart, ADS, Carlyle Tactical: nothing new on EDGAR.** The ADS Q4 tender expired with no extension; the count reads in early February.
4. **VX review done:** two recommendations, one of which needs Will (below). No band, level or score changed.
5. **Line 1416's BROCK leg was already done on 12/09:** FLOW.tsv carries a refresh and a declared cadence (commit c940210feb), and the staleness tool reads it "ok" (+5 days).

## Prices (fetch.py vendor last bars, pulled 16:04:00 to 16:04:15 ET 12/14; vendor bars, NOT official closing prints)

| Name | 16:04 bar | vs 12/11 close | Line |
|---|---|---|---|
| Apollo (APO) | $106.49 | −3.93% | $100 (charter signal to ALL): 6.1% below, not crossed |
| Carlyle (CG) · Ares (ARES) · KKR · Blackstone (BX) | $35.67 · $124.68 · $87.19 · $110.80 | −4.50% · −3.90% · −3.23% · −2.16% | none |
| Blue Owl (OWL) | $8.61 | −3.42% | none |
| BDCs: OBDC · BXSL · BIZD | $10.49 · $22.27 · $11.94 | +2.84% · +1.92% · +1.06% | 39-name NAV-discount median not recomputed today |
| Cable One (CABO) | $4.04 (opened $3.43 at 09:39:57) | +2.29% | 30-close line $2.64 (KB-BRK-617): not near |
| Car-Mart (CRMTQ, OTC) | $0.31 | −2.50% | none |
| SPY · KRE | $697.37 · $61.53 | −1.12% · −1.61% | context |

## Line 1641, item by item

| Item | State |
|---|---|
| Cable One first session | **DONE.** Opened $3.43 (−13.04%) and finished the day at a $4.04 vendor bar (+2.29%). EDGAR feed read from the last opened filing (12/11 16:20 ET 8-K 0000950157-26-001341, LESSONS #43): nothing after it at 16:04 ET. No CoBank step, no closing (Item 2.01), no financing (Item 1.01) on file. The 12/16 grace and special-payment rows (lines 1176, 1254) stay Wednesday. |
| Car-Mart re-read | **DONE, nothing new.** Feed read from the 12/11 11:59 ET NT 10-Q: no filing after it. The 12/7 bid-protections outcome and the bidding order are still not on EDGAR; the 10-Q is not filed (extension ~12/15). |
| ADS Q4 tender expiry | **DONE.** Expiry day; no extension SC TO-I/A at 16:04 ET (last ADS filing 12/04 N-2/A). The expiry decides nothing; the tendered count arrives ~2/5/2027 (INFERRED from Q2/Q3 timing). |
| VX review (carried from 12/07) | **DONE; one item needs Will.** (a) VX-BRK-020 (duration): recommend NO CHANGE. A sustain count would be a new operator on the band, and Will asked for fewer rules. FRED 10Y 4.93 [12/10], under the 5.00 rung; vector stays scored as of 9/25. (b) VX-BRK-008 (default rate): recommend naming Fitch PCDR TTM as the grading index. It is the only index on the row whose scale fits the 3–5 / 5–8 / >8 bands, and under it the row reads ORANGE (6.3% TTM Q3). That is a spec change, so it is Will's. (c) VX-BRK-008's RED status is a 6/20 judgement, not a band reading: held as written until (b) is ruled. The matrix "Default rates" score does not read this cell, so convergence stays 58/70 either way. |
| Line 1416, BROCK leg (1): FLOW.tsv | **DONE 12/09**, found today: FLOW.tsv header carries `Last real data refresh: 2026-12-09` and `Cadence: EVENT-DRIVEN` (commit c940210feb); `ledger_staleness.py BROCK` reads FLOW "ok +5d". PROME can close this leg. |

## WALTER card SIG-W-20261214-006 (Will's bookmarks), consumed

- **KBRA lower-middle-market "default or close to it" 6.6% (November): my record does not support it, and I have not checked it.** No KB row of mine carries any KBRA lower-middle-market rate. My KBRA rows are the direct-lending default index, 2.3%, and the 2.75% rated median. WALTER found only KBRA's Q3 compendium figure at kbra.com (lower middle market 5.8% by count and by debt). The 6.6% and 4.8% appear only in a Bloomberg title, a fleet stop. Treat 6.6% as UNVERIFIED. If KBRA did publish it, it is a different measure (a count of borrowers "in or near" default) and grades no row of mine (KB-BRK-632).
- BCRED cap, third quarter: a repeat of my 12/04 read (KB-BRK-565); R2 is already fired and latched.
- SoftBank CDS 585 bp: a 12/5 level posted 12/12, logged for combination only. Vertical CLO claim: not checked.

## TERRY

No packet; NO CARD. The managers-down, BDCs-up session crosses no line I hold. Its candidate cause (Athene) is untested, and the move matches the sector. What would change that: APO through $100, or an Athene filing on annuity sales or surrenders.

## Forward view (unscored)

I expect Apollo to trade with its peers rather than on the Athene incident this week. The meaningful alternative is that Athene discloses an effect on sales or surrenders, which would put the funding channel in play. Horizon: through Athene's next filing. Cable One: the Wednesday 12/16 read of the special payment is the next fact that matters; one up day after a down open says nothing about the financing.

## Nothing broken or refused

All sec.gov requests returned 200. This morning I had one HTTP 400, my own invalid parameter, not a refusal.

## For Will

Apollo fell about 4% today along with every other big private-markets manager, while the funds that actually hold the loans went up, so this looks like a sector move, not a sign the loans are souring or that Athene's hack hit Apollo's money. Cable One finished its first day after the court ruling slightly higher, and nothing new was filed on Cable One, Car-Mart or Apollo's debt fund. One small decision is coming to you through PROME: whether my default-rate gauge should be graded on Fitch's private-credit default index, which would lower it from red to orange on paper without changing my overall stress score.

## COMPLETION — BROCK — 2026-12-14
STATUS: ✅ DONE (D:L1641 all four items; D:L1416 BROCK leg found done 12/09)
CHANGED: AGENTS/BROCK/workbook/KB.tsv (KB-BRK-631, -632), workbook/VX.tsv (VX-BRK-008, -020 notes), docket/CATALYSTS.tsv (3 outcome prefixes), board_log.tsv, inbox/WALTER/SIG-W-20261214-006.md → processed/, PROME/inbox/2026-12-14_from-BROCK_after-close.md
RESULT: APO −3.93% to $106.49 with managers −2.2% to −4.5% while BDCs rose; $100 line not crossed. CABO +2.29% to $4.04 after a −13% open; no new filings on CABO, CRMT, ADS or Carlyle Tactical. VX review: 2 recommendations (020 no change; 008 index = Fitch PCDR TTM, reads ORANGE). KBRA 6.6% not supported by my record and unverified. 0 scores moved; NO CARD.
GAPS: Prices are vendor bars at 16:04 ET, not official closing prints. The KBRA 6.6% was not checked at kbra.com by me (WALTER's helper read it; Bloomberg is a fleet stop). FRED 10Y only through 12/10.
WILL_NEEDS: VX-BRK-008 grading index: name Fitch PCDR TTM (row reads ORANGE) or keep it unnamed; BROCK recommends naming it. PROME registers the WQ row. VX-BRK-020 no-change is C3-eligible if PROME agrees.
FOLLOW-UP: Wed 12/16: CABO special payment and 30-close average (lines 1176, 1254), CRMT bidding order and 10-Q; Carlyle Tactical Q4 N-23C3A (~12/15, INFERRED); 12/17 CRMT bids; 12/18 Fermi-Hillcore.
