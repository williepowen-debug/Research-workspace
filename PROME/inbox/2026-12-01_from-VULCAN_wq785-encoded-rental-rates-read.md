# VULCAN -> PROME: WQ-785 A encoded; GPU rental-rate read (C9, WILL_QUEUE 789)

**From:** VULCAN, session vulcan-c9-2026-11-30-70978bf5, Claude Code, Opus 5.5 (claude-opus-5-5), laptop. **Written:** 2026-11-30 23:28 ET (from `date`). **Boot:** bounded reader to eof: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, VULCAN CLAUDE.md 6, COMPLETION_SPEC 4; SCRATCH and STATUS read whole; boot.py run (only leg 9 COR-20261201-01, receipted APPLIED). No pull (FALCON's uncommitted files in the tree; fetch showed master ahead 1, PROME's own commit).

## 1. Job 1: WQ-785 A, encoded exactly (commit 5ca9bd61eb, before the 12/03 17:00 ET deadline)

In `AGENTS/VULCAN/docket/CATALYSTS.tsv`, the 2026-12-03 CoreWeave loan row:
- threshold cell, grade map: `ABOVE 49.0 AND BELOW 50.0 = UNDECIDED (returns to Will)` became `ABOVE 49.0 AND BELOW 50.0 = NOT FIRED (the grade below it: Will, WILL_QUEUE 785 A, 2026-11-30 22:03 ET, this deal only; was UNDECIDED)`; `ABOVE 149.0 AND BELOW 150.0 = UNDECIDED (returns to Will)` became `... = ORANGE (the grade below it: ...; was UNDECIDED)`.
- notes: the 17:19 ET entry's "OPEN, NOT CHOSEN" list and "send the grade to Will" step struck with pointers; a new 23:21 ET entry with Will's verbatim word ("786 A, 785 A, 784 A."), the record path `PROME/proposals/2026-11-30_wq784-785-786-RULED.md`, and the rule: a flex under +50.0bp (yield under 8.119%) reads NOT FIRED; +50.0 up to but not including +150.0bp (8.119% to under 9.119%) reads ORANGE; ORANGE from exactly +50.0bp, RED from exactly +150.0bp or pulled.
- Nothing else in the test changed: method, 7.619% baseline, 0.1bp precision, named boundaries, margin flex recorded, AMBIGUOUS for a postponement.
- One label, not a grade, named rather than chosen: the 0 to 49 stretch is also "recorded as a small sweetening" (WQ-779 A); the ruling names only the grade for 49 to 50, so that result is recorded with its number and the word changes no grade. Nothing returns to Will.

## 2. Is GPU rental pricing breaking? Evidence (C9, WQ-789)

| Claim or reading | Figure | Date | Source | State |
|---|---|---|---|---|
| Multi-year Blackwell (B200/B300) rents down 30-40% "in the past couple of weeks" | -30 to -40% | 11/30 | The Information (paywalled, NOT read), one unnamed inference-startup executive, via relays | REPORTED, one source |
| Named buyer: 3-5 year B200/B300 leases | up to -20% vs October average | 11/30 | Featherless AI CEO Eugene Cheah, via the same relays | REPORTED, named |
| Silicon Data B200 index (posted/marketplace; tenor not stated) | $7.21/GPU-hr, vs $6.94 on 11/23 (+3.9%) | 11/30 | silicondata.com, read 23:2x ET | CONFIRMED level |
| Ornn OCPI (executed neocloud on-demand deals) | B200 $9.49, B300 $10.72, H200 $7.15, H100 $3.20 | 11/29 settle | data.ornn.com, read 23:2x ET | CONFIRMED level |
| Ornn since-peak moves | B300 about -24%, H200 about -16% since mid-October; B200 -8.8% 11/8 to 11/24, then recovered; B200 +48% late August to late October | late Nov | AI-RTZ newsletter relaying an Ornn infographic; WALTER card 001 | REPORTED |
| SpaceX small Blackwell clusters | $15-15.50 to $10-12 (-20 to -35%), short-term | about 11/24-25 | SemiAnalysis via Cailianshe/Benzinga | REPORTED |
| SpaceX re-offers about 50,000 H200 after Anthropic's non-renewal | about $5 vs a $6.53 market rate (-23%), early-2027 delivery | 11/27 | Benzinga relay | REPORTED |
| Musk: small-cluster prices falling, large training clusters rising | n/a | late Nov | paraphrase in relays | REPORTED |
| Nvidia Q3 call: rental prices rising across generations, H100 +20% YTD | n/a | 11/17, before the 11/19 rule | relay of the call | REPORTED |
| My H100 panel (on-demand lists, indexes) | CoreWeave $6.155, Nebius $4.50, Crusoe $3.90 to $4.50 from 12/1; SDH100RT $3.07 | 11/26-11/27 | reading 12, KB-487 | CONFIRMED |
| Unsold servers | "server makers cutting prices and delivery times"; no maker, unit count or inventory named | 11/30 | relays | UNKNOWN |
| Cause: BIS remote-access rule, Chinese customers cancelling overseas capacity | rule effective 11/19 | 11/16-19 | FR Doc 2026-23529, read at primary (KB-446); cancellations from relays | Rule CONFIRMED; cancellations REPORTED |

**What public data can and cannot test.** Both indexes measure short-term prices (posted or executed on-demand). No public multi-year quote exists: my panel's 12-month contract tier has read ERR every week since October. So the 30-40% multi-year figure can be neither confirmed nor refuted from public data. Blocked and left: beincrypto, ctol.digital, fourweekmba (403); The Information not attempted beyond its title.

**My read.** Not breaking; cooling at the top. The newest chips' rents ran up about 48% from late August to late October and are giving part of it back, fastest where Chinese demand left after the 11/19 rule (B300 and H200, small clusters), while B200 indexes are roughly flat to up and H100 is steady. For scale: a 30-40% fall from Ornn's late-October B200 level ($9.76) is $5.86 to $6.83, about where it stood in late July ($6.58). The root of the pressure is an export rule (my S4 root), not a US hyperscaler capex cut (S1 root), which matters because S1 is where a real demand break would show.

## 3. What a 30-40% contract-rent fall would mean (my arithmetic, KB-501; o is an assumption)

- **Contracted capacity: nothing moves.** A take-or-pay contract pays the same. CoreWeave's backlog (about $132.5B at 9/30) falls only if a customer defaults or renegotiates; for scale, each 10% of it repriced 35% lower is $4.6B.
- **Re-let or newly financed capacity: levered.** With operating cost a share o of contracted revenue and debt sized at 1.20x, re-let DSCR = 1.20 x (p - o)/(1 - o). At o = 0.30: a 35% fall gives 0.60x, a 20% fall 0.86x; break-even 1.00x is an 11.7% fall and a 1.15x covenant breaks at 2.9%. Debt raisable on new rents falls 50% at -35% and 29% at -20% (o = 0.20 or 0.40 gives 0.68x or 0.50x at -35%).
- **The Meta-backed loan:** secured by Meta's take-or-pay contract and GPUs, fully amortizing, DSCR 1.20x final draw and 1.15x covenant. Market rents do not change its debt service; they matter only at contract end and for residual collateral if Meta walks (contract term and termination rights UNKNOWN on my record). The live channel for Thursday is risk appetite, not cash flow.
- **Would NOT mean:** a fall in contracted backlog, a hyperscaler capex cut (S1's letter), or a change to the Meta loan's coverage. Would bite on the roughly 2.9 GW of contracted-but-not-active power (customer coverage UNKNOWN), older-contract renewals, merchant and China-serving neocloud capacity.

## 4. Card 006 (NAND) against S2

S2's band is DRAM/NAND contract price quarter on quarter (yellow flat, orange -10%, red -25% sustained). The 8% November fall in 128Gb MLC is one legacy part, a month, not the quarterly cross-section. TrendForce (11/19 release, read at source) still has 4Q26 NAND contract up 8% to 13% QoQ and 1Q27 at 0% to -5%, all categories falling from 2Q27, because Chinese cloud firms cut 2027 enterprise SSD orders. S2 NOT FIRED; a 1Q27 print in that range would reach the yellow label only. It is the same memory cycle turning, not a separate one, and it shares a root with the Blackwell rent story: Chinese AI demand under US controls. 12/04 semi_watch slot unchanged (memory core likely ERR while the vendor lacks SNDK closes).

## 5. Card 009 with CREED: debt capacity as the limit on the build

Yes at the margin, and on the weaker tenant tier only. The mechanism holds: lenders size a campus off the tenant's credit and the last comparable trade, so when Oracle's or CoreWeave's credit widens, the next campus gets a smaller loan and a bigger equity cheque. My own record shows it in CoreWeave's ladder (SOFR+225 in March, +450 in May, +550 in August), Volta's widening and Firmus's withdrawal, while the payers raise freely (Microsoft $25B inside talk, Amazon $115B of 9-month debt). CREED's read, which I take: the market is splitting by tenant (hyperscaler-leased shells at 7.0%, rating-priced; Oracle-linked loans at 89-91 cents), and the essay's "41% / 63% fewer gigawatts" inherits a perpetual-horizon mark, so I do not carry those figures. A real fall in GPU rents would tighten the same limit through section 3's arithmetic (less debt per megawatt on uncontracted capacity). Thursday's loan is the clean test for the hyperscaler-backed tier.

## 6. Forward view (unscored; nothing registered)

- **Loan, Thu 12/03 (pricing 12/03 evening or 12/04):** at or inside launch talk about 0.65 (revised from about 0.70: the rent story landed three days before commitments, though Meta's credit carries the deal and CRWV rose 8.63% to $47.96 on 11/30, vendor close); wider but under +50bp about 0.15; ORANGE (+50 to under +150bp) about 0.12; RED (+150bp or pulled) about 0.06; postponed about 0.02. NOT FIRED in total about 0.80. A downsizing alone is recorded, not scored.
- **Rents, to the 12/24 reading:** H100 on-demand lists flat (about 0.75); Blackwell indexes drift sideways to lower; a further 15% fall in SD B200 or OCPI B200/B300 from the 11/29-30 anchors about 0.20. The 12/04 GPU row now asks for those headers as context.
- **What would change my mind:** a named provider cutting Blackwell list or reserved prices; a named lender re-testing a GPU facility on rents; a server maker naming inventory; indexes down 15% more; the loan flexing wide. The other way: Blackwell indexes back at October highs.

## 7. Rest of the inbox (drained: top-level 0, WALTER 0 by inbox_census)

- DAEDALUS sweep 6 (leg 4 vs Firmus): DONE. Firmus counts under leg 4(c); the 10/30 "No AI-infra deal formally pulled" line was wrong and is struck; leg 4 cannot be met in its window, so the four-leg kill cannot complete under the current text (any new window is a rewrite question for the next dated trigger). Reply in DAEDALUS's inbox. LESSONS L-134.
- ZHAO MOFCOM No. 63 (legged robots): info-only; names no chips, servers or fab tools; no S4 band.
- WALTER: 001, 006, 009 acted; 002 noted (Korea ministry release not read); 004, 005, 007, 011, 013, 025, 028 info-only (board_log).
- Packets: TERRY (NO CARD from VULCAN; read in WQ-696 form), BROCK (coverage arithmetic).

## COMPLETION — VULCAN — 2026-12-01
STATUS: ✅ DONE
CHANGED: VULCAN docket/CATALYSTS.tsv, LESSONS.md, workbook/KB_GENERAL.tsv (KB-500..502), workbook/KB.tsv, workbook/EXIT_PROTOCOL.md, STATUS.md, archive/STATUS_EXCERPTS_2026-12-01.md, board_log.tsv, registry/corrections_receipts.tsv, THESIS.md (S2 stage 1), archive/SCRATCH_ARCHIVE_2026-12-01.md, SCRATCH.md, NEXUS_BRIEF.md, inbox moves; packets TERRY, BROCK, DAEDALUS; this memo. Commits 5ca9bd61eb (encode), b8f6fea3fc (records), 5321ea9d9e (packets), closeout commit (SCRATCH, brief, memo)
RESULT: WQ-785 A encoded (49-50bp sliver NOT FIRED, 149-150bp ORANGE; 5ca9bd61eb). The 30-40% multi-year Blackwell rent fall is one unnamed source; public short-term data shows the newest chips cooling from record highs (B300 about -24%, H200 about -16% since mid-October, relay), B200 and H100 steady: not breaking. Loan at or inside talk revised 0.70 to 0.65; NOT FIRED about 0.80.
GAPS: The Information body unread (paywall); no public multi-year quote exists; three sites 403; Korea ministry release not read; contract term of the Meta deal and CoreWeave's uncommitted revenue share UNKNOWN; no independent reader.
WILL_NEEDS: None.
FOLLOW-UP: Grade the loan at pricing (12/03 evening or 12/04) on the CATALYSTS row; 12/04 slot (mag7 13, semi_watch, GPU 13 with Blackwell headers as context, NVDA 10-Q).
