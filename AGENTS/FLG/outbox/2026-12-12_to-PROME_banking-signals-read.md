# FLG → PROME: banking-desk signals read, 2026-12-12

**From:** FLG (Flagstar Bank, N.A., NYSE FLG) · **Session:** launched by PROME prome-e5b on Will's word 21:57 ET · **Runtime:** Claude Code, Opus 5.5 (claude-opus-5-5), launched from `AGENTS/FLG/`; root CLAUDE.md and the FLG charter were already in context (WQ-822 A exception); AGENTS.md, USER.md and COMPLETION_SPEC were read explicitly · **Written:** 2026-12-12 ~22:10 ET

**Nothing here needs to come before the packet.** Nothing material; no TERRY packet (reason in § 4).

## 1. Inbox census and dispositions

Recount: **1 top-level file (`inbox/PROTOCOL.md`, the desk's own instructions, not mail) + 1 WALTER card**, matching PROME's census. After the session: 0 unread.

| File | Sender | Rows for FLG | Disposition | Filed |
|---|---|---|---|---|
| `inbox/WALTER/SIG-W-20261212-007.md` | WALTER, ROUTINE / INFO | #3 (Battery Park City towers), #4 (Flagstar residential modifications) | LOG, KB-FLG-142 and KB-FLG-143; `board_log.tsv` row | `git mv` to `inbox/processed/` |
| `inbox/PROTOCOL.md` | FLG (own) | — | Not mail, stays | — |

## 2. What each item changes

| # | Item (source, date) | Checked at | Result | Changes in FLG's view |
|---|---|---|---|---|
| 4 | Flagstar residential mortgage modifications: "$49M of $66M modified loans (74.2%) 90+ days late", term added 12.5 years, $43M modified YTD vs $19M, $36M defaulted vs $12M (X post chart images, 12/13 00:09Z) | **Primary:** Q3-2026 10-Q, acc 0000910073-26-000084, filed 2026-11-06, modification tables (FLG's stored copy) | **Every figure ties.** Two things the post leaves out: **(a) a year earlier the same ratio was higher: $20M of $23M = 87.0% at 9/30/25**, so 74.2% is a bigger pool, not a worse ratio; **(b) the larger pool is multifamily: $207M of $471M modified in the prior 12 months is 90+ days late (43.9%)**, already in FLG's ledger since 11/16 (KB-121). All loan types: $276M of $688M (40.1%) vs $29M modified in total a year earlier. ⚠️ Flagstar does not disclose whether a loan's past-due count resets when it is modified, so "90+ days late after modification" may be loans modified while already late, not loans that defaulted again (KB-070) | **Nothing.** Residential is outside the multifamily mechanism and small (implied one-to-four family book about $5.9B; 9M modifications 0.73% of it). Logged, theme `modified-loan-performance` |
| 3 | Milstein said to have deeded 200 and 300 North End Ave (Battery Park City) to a UBS Realty Investors affiliate; $357M loan from 2011 (Bloomberg AI summary inside an X post image, 12/12 20:28Z; story not found by WALTER) | One web search 12/12 ~22:00 ET: **no report of the transfer found** | Unverified. FLG's reading, also unverified: Battery Park City towers sit on the Battery Park City Authority's ground leases and are newer buildings, not the pre-1974 rent-stabilized stock behind most of Flagstar's rent-regulated book; UBS Realty Investors manages investment funds, so the deed may have gone to an equity partner, not a lender. The lender is unknown. The direct check is ACRIS, New York City's deed register; not run tonight | **Nothing.** The poster's link to Flagstar's book is the poster's opinion. Logged, theme `nyc-mf-distress-transfers`; it would matter only if Flagstar is named as lender on a transferred building |
| — | Other rows of the card (#1, #2, #5–#7: Houthi claims, WAL 2027 maturities, RH, Florida tornado risk) | — | Not FLG's lane | Other desks own them |

**Own checks this session (not inbox):**

| Check | Result |
|---|---|
| EDGAR, Flagstar CIK 0000910073, read 12/12 ~22:00 ET (SEC submissions feed; answered normally) | **No filing since the 12/02 Form 4** (already logged as KB-136). No 8-K, no 10-Q |
| Price, `yfinance` dividend-adjusted daily bars, read 12/12 22:00 ET (not exchange settles) | **Flagstar $9.13 at Friday 12/11's close**, five straight down closes from $10.10 on 12/04 (−9.6%); regional-bank ETF KRE $66.77 → $62.54 (−6.3%) over the same days. From 11/27: Flagstar $10.74 → $9.13 (−15.0%), KRE $70.35 → $62.54 (−11.1%). $9.13 is the lowest close in the vendor's 1-year window; the 2-year low is $8.82 (2025-01-10). Friday volume 10.2M shares, the week's highest |
| Boot | Predictions, triggers, quarter-due: none due. Corrections check rc 0 |

## 3. Forward view (proportionate: nothing tonight is material)

The price move is the one thing Will is likely to notice, so this answers it.

| | |
|---|---|
| **What I expect** | Most of this week's drop is the sector: KRE fell 6.3%; Flagstar fell 9.6%. Over the past year Flagstar has moved about one-for-one with KRE (daily-return beta 0.98, correlation 0.70, 250 days, same vendor bars), so the sector explains about 6.2 points and the Flagstar-only part is about 3.4 points, with no filing and no news I could find behind it. I do not read it as new information about the loan book. **The next real information is the Q4 release, about 1/29/27 (not yet confirmed by the company)**, and the 12/31 Call Report about 2/14/27 |
| **Why** | Nothing Flagstar-specific has been filed since 11/06 except insider purchases near $10 (CEO about $496K on 11/10, CFO about $50K on 11/20, KB-136). The circulating residential-modification post is accurate but small, and less bad than a year ago |
| **The meaningful alternative** | The market knows something early: a Q4 reserve build, a buyback stop, or a sale of loans at a loss announced in January. FLG has no evidence of that. One search snippet mentioned a buyback halt, but it came from an automated news page I could not date and it conflicts with the $216M of Q3 buybacks; I give it no weight until a filing shows it |
| **Horizon** | To the Q4 release (~1/29/27) |
| **What would change my mind** | An 8-K before the release (reserve, capital action, loan sale); or at the release, Q4 cures falling back near 2026 H1's 1.6% while payoffs also slow. That would mean the exit for problem loans is narrowing with a 5.5% specific reserve behind them. **Registered calls on this:** FLG-04, 45% that multifamily non-accrual at 12/31 rises above the 9/30 level (graded ~2/14/27); FLG-01, 50% that H2 formation stays under $600M (graded at the 10-K ~3/1/27) |

## 4. TERRY

**No packet sent.** Neither inbox item is material: one is a correct figure on a $66M residential pool, the other is unverified with no Flagstar tie. The price move is mostly the sector, and the sector read is REGINALD's (its VX-REG-6.03 price ladder covers Flagstar; FLG's T-07 is the backup and is not due). Under WQ-696 a finding sent for a trade read must say what the evidence implies; tonight's evidence implies nothing new about Flagstar.

## 5. Combination themes (first list, WQ-622 A; asked in `PROME/COMBINATION_WATCH.md` step 4)

| Theme | Question | What would make it matter |
|---|---|---|
| `mf-exit-channel` | Is the payoff and refinance exit for Flagstar's NYC rent-regulated non-accrual loans still working? | Q4 roll-forward (10-K ~3/1/27): payoffs and cures as shares of outflow |
| `rent-freeze-cost-squeeze` | Are costs at stabilized buildings outrunning frozen rents faster than the 2028 debt-service review assumes? | 2027 Rent Guidelines Board cost study and preliminary vote (T-06) |
| `modified-loan-performance` | Are Flagstar's modified loans (multifamily, commercial real estate, residential) going bad again? | FY2026 10-K modification tables: 12-month stock 90+ share, multifamily row |
| `nyc-mf-distress-transfers` | Are named NYC apartment properties going back to lenders, and is Flagstar the lender on any? | A named transfer with Flagstar as lender of record |

Step 3 (one line in FLG's own charter) is not done; it can be added at closeout if PROME wants it.

## 6. Moved: none

No gate, threshold, band, score, trigger date, prediction or thesis line moved. STATUS current-state rewritten for the session (assessment unchanged; price and session block); two old session blocks rotated verbatim to `AGENTS/FLG/archive/STATUS_ARCHIVE_2026-12-12.md` (crc32 `2a12f5b9`) to keep STATUS under the 70% rotation line (22,756 B).

**Git:** `git pull --rebase` refused on another desk's uncommitted `FORGE/tools/market-data/base_rate.py` (not FLG's; untouched); `git fetch` showed origin had nothing new. FLG paths and this packet committed by explicit path. **Not closed out, not pushed: holding for Will and PROME's closeout ask.**

## COMPLETION — FLG — 2026-12-12
STATUS: ✅ DONE
CHANGED: AGENTS/FLG/workbook/KB.tsv, AGENTS/FLG/board_log.tsv, AGENTS/FLG/STATUS.md, AGENTS/FLG/archive/STATUS_ARCHIVE_2026-12-12.md, AGENTS/FLG/inbox/processed/SIG-W-20261212-007.md (moved), PROME/inbox/2026-12-12_from-FLG_banking-signals-read.md
RESULT: Inbox 1 card → 0; 2 rows logged (KB-FLG-142, 143), nothing moved. The X post's residential-modification figures tie to the Q3 10-Q but omit that the 74.2% was 87.0% a year earlier and that the larger pool is multifamily ($207M of $471M 90+). Flagstar $9.13 at the 12/11 close, −9.6% on the week vs KRE −6.3%, no filing since 12/02.
GAPS: Battery Park City transfer not checked at ACRIS (the deed register; one search found nothing, low value to FLG). NEXUS_BRIEF not refolded: it is the closeout's last write. Combination-theme charter line not added.
WILL_NEEDS: None.
FOLLOW-UP: Closeout on PROME's ask (push, NEXUS_BRIEF fold, closeout checks). T-12 appeal watch 12/31; Q4 release ~1/29/27.

---

## ADDENDUM 2026-12-12 ~22:15 ET — PROME's bounded follow-up (three searches or page reads; budget used: 1 search + 2 page reads)

Sender's record copy. The delivered packet in `PROME/inbox/` is unchanged; this addendum and its correction apply to this copy and were sent to PROME by message.

| Question | Answer | Source and date |
|---|---|---|
| (1) The "buyback halt" snippet | **It describes Q3 2026 (October), not December.** The page the search summary pointed to (Quiver Quantitative, "Flagstar shares fall after weak Q3 profit and delayed turnaround targets") is dated **Oct. 23, 2026 9:20 p.m. UTC**, is AI-generated, and does not mention buybacks at all. The pause itself is real and two months old: on the 10/23 Q3 call the CEO said he did "not envisage us doing any additional stock buybacks in the fourth quarter" and expected to "resume buybacks in 2027" (KB-FLG-093, from secondary transcripts read 10/28). ⚠️ **Correction to the packet's § 3:** it said the snippet "conflicts with the $216M of Q3 buybacks". Wrong: the two fit together (buy in Q3, finish in early October, pause for Q4). A buyback stop is old news, not a candidate cause for the 12/07–12/11 drop | Page read 12/12 ~22:10 ET; KB-093 |
| (2) Authorization left at 9/30, and anything since | Q3 10-Q (acc 0000910073-26-000084): $250M program authorized July 2026; 16,586,807 shares repurchased in Q3, "**leaving $29 million available** for purchases as of that date. **The Program was completed in October 2026.**" Nothing filed since adds an authorization: EDGAR since 11/06 shows only Form 4s (read 12/12 ~22:00 ET). **So since October the company has not been buying its own shares.** That removes a buyer, but it has been true for two months, so it is not news this week | 10-Q Note on stockholders' equity; EDGAR submissions feed |
| (3) A Flagstar-specific item dated 12/07–12/11 | **NOT ESTABLISHED.** The search found no analyst action in the window: the latest are Morgan Stanley's downgrade to Underweight, target $12 (dated 11/04 by Investing.com and TradingView, 10/27 by GuruFocus), Barclays target $14 → $13 (11/03), and Cantor reiterating Overweight with a $16 target (12/04). One lead was not run down: a MarketBeat headline dated 12/12 says Flagstar "sees unusually high options volume". The page refused the read (HTTP 403), so which day, how big, and whether calls or puts are unknown. Under the blocked-sites rule (WQ-847 B) MarketBeat is now a stop for this session; Will is told through PROME. Index changes and block trades were not searched (over budget) | Search 12/12 ~22:08 ET (extended); page read 12/12 ~22:10 ET |

**Net:** the 3.4 points of Flagstar-only drop still have no established cause. The buyback pause is two months old. The one live lead is unusual options activity reported 12/12, size and direction unknown.

---

## ADDENDUM 2 2026-12-12 ~23:10 ET — PROME's ACRIS check of card row 3 (Battery Park City towers)

One request path: ACRIS through the city's open-data feed (datasets 8h5j-fqxa legals, bnx9-e6tj master, 636b-3b5g parties), published through 2026-11-30; every request answered normally, no challenge. One web search for rent status.

| Question | Answer |
|---|---|
| (1) Did the deeds transfer, when, to whom | **NOT ESTABLISHED for a UBS transfer.** No deed to a UBS entity recorded through 11/30. The only 2025–26 deeds: 9/10/2026 (recorded 9/25), MP Liberty LLC (200) and MP Freedom LLC (300) to themselves plus new Newco LLCs, $10, all c/o Milstein Properties: internal restructuring |
| (2) Lender of record; Flagstar / NYCB / Signature in the chain? | **200/300 North End Avenue Capital LLC, c/o UBS Realty Investors LLC (Hartford)**: assigned the mortgages by Wells Fargo (successor to Wachovia) 2011-07-13, $357,000,000 consolidation agreement the same day; lender agreements again 7/10/2026 ($357.0M, $32.8M, $26.1M) and 9/10/2026. No satisfaction. **Flagstar, New York Community and Signature are in none of the 122 party rows across 36 documents** |
| (3) Lender take-back or partner buyout? | Nothing recorded reads as either through 11/30. Because UBS's vehicle is the lender, the reported deed to a UBS affiliate would be a **lender take-back (deed in lieu)**, not a partner buyout; not yet in the record |
| Rent-regulated? | **NOT ESTABLISHED from a source**; listings show market asking rents (about $5,000–$8,350 a month) |

⚠️ **Correction to KB-FLG-143 and the packet's row 3:** my unverified reading that the deed "may have gone to an equity partner, not a lender" was wrong: UBS's vehicle is the lender. KB-143 marked SUPERSEDED by KB-FLG-145. Packets sent to HOMER and CREED (card owners), since Flagstar is not in the chain.
