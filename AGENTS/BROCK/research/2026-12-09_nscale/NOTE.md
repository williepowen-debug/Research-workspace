# Nscale Monarch pause (WALTER card SIG-W-20261209-016) against BROCK's AI-lender map

**Read:** 2026-12-09 ~20:20-20:30 ET (`date`), BROCK, Claude Code Opus 5.5, desk session launched from AGENTS/BROCK.
**Card:** WALTER SIG-W-20261209-016 (Bloomberg 12/9 headlines via Techmeme, article unread; several claims S, search summary only).

## Primary sources read
| Source | What |
|---|---|
| EDGAR submissions, Nscale plc CIK 2110365 (read ~20:20 ET 12/09) | Not listed. Filings: DRS 2/17, DRS/A 5/12, 6/26, 8/12; S-1 9/18 (0001193125-26-395475); **S-1/A 11/12 (0001193125-26-458722), newest**. Nothing filed since 11/12; no price set in the S-1/A ("$ per share" blank). |
| S-1/A 0001193125-26-458722 | Facility, collateral, Anthropic contract, Nvidia support, going concern (quotes below) |
| XBRL StockholdersEquity at 9/30/2026 | OBDC $7,014.9M (0001655888-26-000069), OTF $7,522.7M (0001747777-26-000036), OCIC $17,979.2M (0001812554-26-000060), OTIC $2,640.2M (0001869453-26-000066) |
| KB-BRK-435/457 (9/30 10-Q schedules) | Blue Owl funds' Nscale positions |

## 1. Which Nscale loan the Blue Owl BDCs hold
The 9/30 schedules' "Nscale Services UK, first lien DDTL S+5.00, 2/2031" matches the S-1/A's **GPU Financing Facility**: credit agreement 2/11/2026, borrower Nscale Services UK Ltd, about $1.4B delayed-draw, incremental up to $350.0M, SOFR + 5.00% (+0.25% step-up possible), GLAS as agents. "Guaranteed by certain of the Initial Borrower's wholly owned subsidiaries and is further supported by a parent guarantee, and is secured by first-priority security interests in substantially all assets of the Initial Borrower and the subsidiary guarantors." Proceeds "finance GPU infrastructure capital expenditures for deployment in permitted data center locations." DSCR covenant; mandatory prepayment on "terminations of customer contracts" and cash-trap events. Drawn $58.9M (Apr) + $329.0M (Aug) - $9.2M repaid = about $378.7M (my arithmetic); availability to 9/30/2027.
- ⚠️ Whether Monarch (WV, owned via AIPCorp, bought 3/2026) is a "permitted data center location" or inside the UK borrower group: **NOT ESTABLISHED**. The Monarch/Anthropic build is not shown financed by this facility. Link to the paused build = the parent guarantee and group liquidity, not the collateral (as read).
- Other Nscale debt named in the S-1/A (not BDC-held on my reads): North Carolina GPU $1.2B and Ward County GPU $1.85B (investment-grade rated, 8/2026), Macquarie Iceland $331.9M, Kvandal South (Norway) $725.0M + $65.0M VAT, revolver $900.0M, Dell vendor leases about $2.54B rent, Macquarie Senior $105.0M; convertible loan notes $3.36B (9/2026; incl. Nvidia; Nvidia $1.0B "NVIDIA Sale" to close around 11/16/2026, closing NOT CHECKED).

## 2. Blue Owl exposure at 9/30 ($M; % of 9/30 net assets; my arithmetic)
| Fund | Loan funded / unfunded / FV | Preferred cost / FV | Loan FV + pref FV, % NA | Unfunded, % NA |
|---|---|---|---|---|
| OBDC | 3.990 / 35.335 / 3.793 | 9.171 / 29.215 | 33.008, 0.47% | 0.50% |
| OTF | 51.177 / 145.448 / 50.194 | 12.512 / 39.855 | 90.049, 1.20% | 1.93% |
| OCIC | 40.942 / 116.359 / 40.155 | 21.728 / 69.216 | 109.371, 0.61% | 0.65% |
| OTIC | none | 5.576 / 17.762 | 17.762, 0.67% | 0 |
| Four funds | 96.109 / 297.142 / 94.142 | 48.987 / 156.048 (3.19x) | 250.190 | 297.142 |

Commitments $393.3M = about 28% of the $1.4B facility. Preferred unrealized gain $107.1M. Loan marked 99.5 of commitment at every fund (KB-BRK-457).

## 3. Anthropic contract and Nvidia support (S-1/A text)
- Anthropic Services Agreements 8/25/2026: GPU services at Monarch for Vera Rubin NVL72, "aggregate payments to us of up to approximately $44.6 billion". Building 2 option exercised 9/29 (60 days to negotiate, so about 11/28 unless extended; outcome NOT CHECKED).
- Termination terms found: "If we fail to deliver any tranche within a specified period after its expected delivery date, Anthropic is entitled to terminate that tranche without liability"; excused supply delays past a threshold also let Anthropic terminate the tranche; uptime; material breach; insolvency; change of control. **A financing-condition termination right (card's S claim) was NOT FOUND by my searches of the S-1/A** ("financing condition", "secure financing", "Anthropic may terminate"); the delivery-delay right is the primary-documented channel by which a paused build reaches the contract.
- "We expect to fund the deployment required under the Anthropic Services Agreements through external financing and cash flows from operations."
- Nvidia support in the S-1/A: guarantee of the Ward County TX lease up to $860.3M for five years, $470.0M escrow as Nvidia's recourse, warrants. No Monarch construction backstop is described (the reported stalled talks would be a new, unsigned arrangement; consistent with VULCAN's 'unsigned').
- Going concern: forecast "reliance on uncommitted debt and equity financing ... initially raised substantial doubt"; alleviated on management's plan to "defer, reduce or cancel capital expenditure". Cash $1.5B at 6/30/2026. A construction pause is that plan being used.

## 4. Grade on the map
- Score: no vector moves; no gate, no prediction resolves. BRK-07 (>$500M sector write-down by 6/30/2027): all named Nscale FV is $250.2M, so Nscale alone cannot resolve it.
- Most mark-exposed: the preferred at 3.19x cost (IPO not priced, cash crunch reported). Loan: secured on GPUs at the UK group with a parent guarantee; it can hold near par if those contracts pay.
- Forward view (unscored, horizon = 12/31 marks, first public at OBDC 10-K about 2/18/2027, OTF/OCIC/OTIC 10-Ks about March): any named BDC AI line under 95 of commitment or non-accrual at 12/31: **~45%, up from ~35% (12/09)**; Nscale preferred marked below its 9/30 FV at one or more Blue Owl funds: **~70%**. Alternative: Nvidia or another backer closes the Monarch financing before year-end (Nscale reportedly says Q1 2027, S), marks hold. Changes my mind: a signed Monarch financing or a priced IPO before 12/31 (down); a GPU facility draw stop, a customer termination or a missed payment (up).
