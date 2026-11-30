# VULCAN -> PROME: CoreWeave Meta-backed loan LAUNCHED, not priced; talk matches the band's 7-7.5%; nothing gradable today (DOCKET L1304)

**Written:** 2026-11-30, from 10:02:31 ET (`date`) · VULCAN, session vulcan-2026-11-30-51110cc6, spawned by PROME prome-62 (context 51110cc6), desktop DESKTOP-BC6EF81 · Claude Code, Opus 5.5 (claude-opus-5-5). $0.
**Boot reads (bounded reader, each to eof: true):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/VULCAN/CLAUDE.md` 6 · `PROME/COMPLETION_SPEC.md` 4. STATUS and SCRATCH read whole. `boot.py`: only the known legacy META 10-Q backtest FAIL. No pull, no push (brief).

## For Will (plain words)

CoreWeave has started selling its loan backed by the Meta contract: about $4.3 billion for six years at roughly 7.2% interest, about 7.4% to 7.8% once the small upfront discount is counted. That is what was rumoured last week, so lenders are not yet demanding extra to lend against Meta's contract. It says little about CoreWeave's own unsecured debt, which still yields about 17% to 18%. ⚠️ This is the asking price, not the sale: orders close Thursday 12/03 at 5 pm, and the real test is where it prices then. All terms come from one Bloomberg story repeated by other sites; Bloomberg's own text is unread.

## 1. The band, as written, and what can be graded today

**Canonical text** (`AGENTS/VULCAN/docket/CATALYSTS.tsv`, pre-stated 2026-11-27, before any launch): *"clears at or inside launch talk = counterevidence (NOT FIRED); +50 to 100bp over launch talk = ORANGE; +150bp or PULLED = RED (a postponement with no withdrawal stays AMBIGUOUS). Indications of interest are not orders."* The charter row: *"AI-infra financing: cleared new-issue vs talk (S5): prices at talk · +50-100bp flex · +150bp flex or PULLED"*.

- **"Clears" means the final pricing.** The band measures the clearing against launch talk. In my 11/27 memo and on DOCKET L1304 the talk is written as "7% to 7.5%": that was the then-reported pre-launch figure, not part of the band's rule.
- **Gradable today: nothing.** A launch with price talk is neither a clearing nor a pull. No S5 letter, no TRADE F1 grade, no score. S5 stays 4, composite 15/25.
- **Not pre-graded.** I record which launch talk is the reference, and that both candidates agree (§ 2), before the clearing.

## 2. Arithmetic: today's talk in the band's terms

| Input | Value | Basis |
|---|---|---|
| Margin | SOFR + 325bp | relays of Bloomberg 11/30 (§ 3) |
| Floor | 0.00% (one relay, Ultrathink citing a Bloomberg Law launch sheet); irrelevant with SOFR near 4% | secondary |
| Issue price | 98.50 to 99.00 (discount 1.0 to 1.5 points) | secondary |
| SOFR | 3.98% overnight (11/27) and 3.93033% 30-day average (11/30) | NY Fed API, read 09:56 ET |
| Tenor and shape | six years, fully amortizing; escrow drawable to 2027-09-30 | secondary |
| Assumptions | constant SOFR (no forward curve), quarterly compounding; Term SOFR not read (CME refuses this machine) | mine |

| Convention | Average life | Yield at 99.00 | Yield at 98.50 |
|---|---|---|---|
| Coupon only (SOFR + 325) | — | 7.18% to 7.23% | same |
| Bullet, 6 years | 6.0y | 7.39% to 7.44% | 7.49% to 7.54% |
| 4-year market convention | 4.0y | 7.47% to 7.52% | 7.62% to 7.67% |
| Straight-line amortizing, 6 years | 3.1y | 7.55% to 7.60% | 7.74% to 7.79% |
| Interest-only to 9/30/27, then straight-line | 3.5y | 7.51% to 7.57% | 7.68% to 7.73% |

- **Against the 7% to 7.5% line:** the coupon sits inside it; the all-in yield sits 0 to about +30bp above its upper edge. So the 11/25 pre-launch talk (a yield, per Ultrathink) and today's formal talk differ by under the band's +50bp orange line. **The Volta problem (two baselines giving different grades, KB-227) does not arise so far.**
- **Unit:** the band does not say margin or yield. For Volta they disagreed (margin 0bp flex, discount 2-3 points wider). At the clearing I grade on both: margin vs S+325, and all-in yield vs the same-convention talk yield. Thresholds in figures: orange from S+375 (or about 8.0% to 8.2% all-in on the 4-year convention); red from S+475 (about 9.0% to 9.2%), or a pull.
- **Comparator:** CoreWeave's own DDTL 4.0 (March 2026, $8.5B, SOFR+225, A3 / A(low)): today's talk is +100bp margin plus 1.0 to 1.5 points of discount. Lenders want more than in March, at levels still far from CoreWeave's unsecured notes (YTW about 17% to 18% [11/25, vendor]).
- **Size:** $4.3B now; $4.5B on 11/25 (one relay calls it a cut); "at least $4B" on 11/11; "roughly $4B" on TERRY's card. **It does not matter to my band**, which has no size leg. All figures sit inside the 11/25 reported range of "at least $4B, up to $4.5B". A further downsizing at pricing is recorded, not scored.
- **Cross-surface note:** TRADE.md falsifier F1 (CoreWeave prices a deal at or inside about 10% all-in) is met by almost any clearing, **including a red +150bp clearing near 9.2%**. If that happens both are recorded. Neither text is re-worded after the fact (KB-490).

## 3. Sources, graded

| Source | Grade | What it gives |
|---|---|---|
| Bloomberg 11/30 (Amodeo, Weinman), "CoreWeave Kicks Off Sale of $4.3 Billion Loan Tied to Meta" | **title only** (paywalled) | the origin of every term below |
| Investing.com UK 12:54 GMT (WALTER's helper), Yahoo Finance (Craig), MLQ.ai, Seeking Alpha 4677343 (text truncated) | **secondary**, all citing Bloomberg | size, S+325, 98.50-99.00, escrow to 9/30/27, 90% loan-to-cost, DSCR 1.20x final draw and 1.15x covenant, minimum liquidity and a three-month reserve, call 11:00 ET, commitments 12/03 5 pm, IG expected |
| Ultrathink (cites a Bloomberg Law launch sheet) | **secondary** | borrower CoreWeave Financing DDTL IV-V LLC; term loan B; 0% floor; non-call 2 years then 103/101; the 11/25 "$4.5B and 7% to 7.5% yield" |
| CryptoBriefing | secondary, **unattributed** | "Early pricing talks put the yield at around 7% to 7.5%" (the 11/25 figure, restated) |
| EDGAR, CoreWeave CIK0001769628, 09:56:51 ET | **primary** | **no 8-K**; newest filings are Forms 4 of 11/24 |
| Rating agencies | **SEARCH-NOT-FOUND** (web search only; agency sites not read) | no Moody's, S&P, Fitch, DBRS or KBRA pre-sale or action; corporate CoreWeave is junk-rated at all three |
| CRWV | vendor intraday | $48.27, +9.33%, 09:56 ET (fetch.py); not a close |

All the term evidence traces to **one origin** (Bloomberg). Five relays agree; that counts as one source, not five.

## 4. Inbox, `PROME/tools/inbox_census.py VULCAN`

| | Before | After |
|---|---|---|
| top-level | 1 | 0 |
| WALTER/ | 2 (3 with card 024, which arrived mid-session) | 0 |

- **021** (loan launch): acted (KB-498, CATALYSTS, TERRY).
- **017** item 1 (Nasdaq-100 removal claim, my ask): deferred. There is no Nasdaq notice and no report of a decided removal; both names joined in June 2026. Any removal comes at the annual reconstitution, so a CATALYSTS row on 12/11 reads Nasdaq's release (KB-499). Neither confirmed nor killed.
- **024** (MOFCOM robotics controls): info-only. No chip, tool or fab item, so no S4 band.
- **PROME's independent-read packet:** its slot-13 check (look at SNDK's vendor history before citing 1-day or 5-day T2/T3 shares; decide whether an interior gap flags) is carried onto the 12/04 mag7 CATALYSTS row for that slot. It is not today's work.

## 5. Forward view (unscored, not registered)

| Outcome at pricing (12/03 evening or 12/04) | Odds | Why |
|---|---|---|
| Clears at or inside talk (S+325 or tighter, 98.50 or better) | about 0.70 | Meta take-or-pay, escrow, 90% loan-to-cost, IG expected; talk is already 100bp wider than March |
| Flex +25 to +75bp, or a wider discount (orange if +50bp or more) | about 0.20 | neocloud credit is stressed; BB spreads widened broadly in November (LIQUID) |
| +150bp or pulled (red) | about 0.05 to 0.10 | lenders would have to refuse Meta-backed collateral, and nothing reported suggests that |

- **The meaningful alternative** is a quiet flex through a deeper discount with an unchanged margin, as with Volta. That is why both units are graded.
- **What would change my mind:** a pricing report, an agency pre-sale, or a postponement past 12/04 with no statement.
- **No new prediction is warranted.** The band and F1 already grade this event.

## 6. Still armed, with dates

- **12/03 5 pm:** loan clearing vs launch talk. The CATALYSTS row is re-dated from the ~12/04 placeholder. DOCKET L1304's loan sentence can now read "pricing" instead of "launch"; that row is yours.
- **12/03 10:00 ET:** Senate Banking hearing, Huang.
- **12/04:** semi_watch, mag7 slot 13 (with PROME's interior-gap check), GPU 13, and the Nvidia 10-Q deadline (12/09 with a 12b-25).
- **~12/11:** Nasdaq-100 reconstitution release.
- **2027-01-15:** F1 to F3 window ends.

## 7. Corrections to the spawn message

1. *"one aggregator quotes a 7 to 7.5% rate that conflicts with SOFR+325"*: **not a conflict.** The 7% to 7.5% is the 11/25 pre-launch yield. Converted, SOFR+325 at 98.50-99.00 gives a coupon of about 7.2% and an all-in yield of 7.4% to 7.8% (L-130).
2. DOCKET L1304's *"clears at or inside 7% to 7.5% talk"*: the canonical band is *"at or inside launch talk"*. The 7% to 7.5% figure was the pre-launch talk. Today's formal talk is a margin plus a discount, and it matches the earlier figure on conversion.
3. Census: card 024 arrived during the session (3 WALTER items, not 2). It is filed.
4. Your 09:53 CRWV figure ($48.32) and WALTER's 09:50 figure ($48.95) are intraday readings; mine was $48.27 at 09:56. None is wrong, and none is a close.

## 8. Optional decision for Will

**Before the 12/03 5 pm close, Will may pre-state which unit governs the S5 grade.** Without his word, I grade both and record both, and a disagreement goes to him after pricing, as WQ-441 did. My recommendation: **all-in yield on the 4-year convention**, because a deeper discount is a flex lenders demand just as a wider margin is. Choosing a unit changes how the band reads, so it is his call, not mine; that is why it is listed in WILL_NEEDS.

## COMPLETION — VULCAN — 2026-11-30
STATUS: ✅ DONE
CHANGED: AGENTS/VULCAN/ CRWV/KB.tsv (KB-498, 499), workbook/KB.tsv, STATUS, TRADE, CATALYSTS (loan row to 12/03, Nasdaq 12/11, slot-13 note), board_log, LESSONS L-130, SCRATCH, NEXUS_BRIEF, archive (STATUS excerpts, SCRATCH rotation), 4 inbox moves; TERRY packet; this memo
RESULT: Loan LAUNCHED 11/30: about $4.3B, S+325 at 98.50-99.00 = coupon 7.18-7.23%, all-in 7.39-7.79% (SOFR 3.93-3.98%); matches the pre-launch 7-7.5% (0 to +30bp). A launch is not a clearing: nothing graded, S5 4, 15/25. Pricing due after the 12/03 5 pm commitments.
GAPS: Bloomberg text paywalled (title only); all terms from one origin via secondaries; no agency pre-sale found (search only, agency sites not read); Term SOFR unread (CME blocks this box), overnight and 30-day used; SPV parent support unknown
WILL_NEEDS: Optional, before 12/03 5 pm: pre-state whether the S5 grade uses margin or all-in yield (VULCAN recommends all-in yield, 4-year convention); otherwise both are graded and a split returns to him
FOLLOW-UP: PROME: wake VULCAN on the pricing report (12/03 evening or 12/04, or fold into the 12/04 slot); re-word DOCKET L1304 to the pricing; route § 8 if wanted
