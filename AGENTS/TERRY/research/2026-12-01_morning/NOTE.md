# TERRY — Tue 2026-12-01 morning (D:L1344, PROME prome-9a; own window, desktop)

Clock: stamps from `date` / the boot card's WALL CLOCK line. TERRY on Claude Code, Claude Opus 5.5. No order, $0.

## 1. Encode (FIRST, done)
WQ-786 A and WQ-784 A written on the CoreWeave card: commit `6a5c28efb2`, wording order fix `8e9ed915ff` (PROME's note). PROME verified at the diff and mirrored GATES (PROME `227a4e99dc`). Card §2, §6, §8e, §8f.

## 2. CoreWeave card (IDEA-CRWV-AIFIN-NOV24) — intraday, not a grade
| Item | Read | Source / time |
|---|---|---|
| CRWV | $48.85 +1.86% (09:39); $48.95 / $48.91 (chain tool spot 09:39–09:40) | `fetch.py`, chain_fetch spot; vendor, intraday. The close is the test |
| Leg (b) entry read | 5Y **1,235 clean / 1,281 dirty**, executed 09:59 ET 11/30: **STANDS**, no cancel or correction in the 11/30 full file or the 12/01 slices to 09:31 ET | LIQUID packet `099af3d024` (DTCC) |
| New | 4Y 1,153 clean / 1,200 dirty, 08:28 ET 12/01 (−44 bp vs 1,197 on 11/30). No 12/01 5Y through 09:31. LIQUID infers a 5Y near 1,163 (NOT a print) | LIQUID |
| Loan | talk unchanged SOFR+325 at 98.50–99.00, no flex reported (Bloomberg 12/01, search summary only); commitments Thu 12/03 17:00 | LIQUID relay; web search |
| Earnings date | NOT announced. EDGAR primary (submissions JSON, read 09:4x): no 8-K since 11/15, only Form 4s 11/24 and 144s 11/20. IR events and news pages render nothing (JavaScript). FY25 Q4 precedent: announced 2/05, reported 2/26, both after this card's 2/05 time stop | EDGAR; IR fetch; IR 2/05/2026 release |
| Option chain | vendor quotes blank (bid/ask 0.00, DEAD) at 09:39–09:40, opening minutes; re-pull at the close | `chain_fetch.py` exit 2 |

**Letter readings (no term moved):**
- "LIQUID's **latest** CoreWeave 5Y read" governs entry. A 4Y trade or an inferred 5Y is not a 5Y read (same reading as 11/30, when the inferred 1,207 was set aside). So 1,235 [11/30] is the entry read unless a 5Y prints before the order; if one prints under 1,200 clean, leg (b) fails for that entry. That is the letter, not a new choice.
- If today closes green at or above $48.00, T1 fires on today's close; the first eligible order session is Wed 12/02 (reading (4) of 11/30). The 11/30 read is dated 2 sessions before 12/02: valid by count, if still the latest 5Y.
- WQ-784 A save rule: unaffected by a lower later read; it applies only if the entry read is cancelled or corrected under 1,200.

**TERRY's lean (moves no term; the order is Will's):** if it fires today, **do not order on 12/02; wait for the loan to price (12/03–12/04).** Under WQ-786 A a pricing at or inside launch terms cancels a card not yet entered and exits one that is. VULCAN puts that at about 0.65 (unscored). Entering on 12/02 therefore means about a two-in-three chance of selling at the bid two days later, probably after a relief move up. Waiting costs nothing if the loan prices at talk (the card is cancelled either way). If it prices wider, the card stays live, and an entry after that is a better-informed one, though it needs another green ≥ $48.00 close and a fresh 5Y ≥ 1,200 by 12/11. Plus: the thesis leg is weakening this morning (4Y −44 bp). Against waiting: a wider pricing could gap the stock down before a second trigger, and the trade is missed.

**Context, not a leg:** CoreWeave projected out of the Nasdaq-100 on 11/30 market value (relays; Nasdaq announces ~12/11, effective 12/21). A deletion means index selling into ~12/18, which helps the puts if held. Projection only.

## 3. Inbox (10 packets + LIQUID's 12/01) and BOARD — each card or no card
| Packet | Read | Reason | Changes on |
|---|---|---|---|
| BROCK 11/30, CRWV loan is contract credit | NO CARD; input | A clean 12/03 pricing says nothing about parent credit (SPV ring-fence). Supports the 786 A narrowing: the card's cancel is a narrow, defined event | A flex ≥ +50 bp or a pull (VULCAN band) |
| VULCAN 12/01, GPU rental story | NO CARD; input | One unnamed source; public short-term indexes show cooling, not a break; Meta take-or-pay loan's debt service unchanged. Its loan odds feed the §2 lean | A named provider cutting Blackwell reserved prices; indexes −15% more |
| LIQUID 12/01, 5Y stands; 4Y 1,153 | INPUT, no card | §2 above | A 12/01 or 12/02 5Y print |
| BOND 11/30, long end = path, not term premium | NO CARD | No duration card open; BOND's base is flattening into 12/9; no construction edge on a view BOND itself calls path-driven | 5s30s > 63 bp on its own with fed funds flat; a reopening fire 12/8 or 12/10 |
| DEWEY 11/30, Canadian owner sales 1.6–1.7x | NO CARD | ~300 extra sales a year in three counties, ~1.1% of sales, at market prices; no listed instrument isolates it | Canadian sellers discounting by more than a few percent, or Broward/Palm Beach condo data at the same multiple |
| ORACLE 11/30, Iran pause odds and BoJ | NO CARD | Iran: a $20K-liquidity flicker that reverted; oil legs did not move. BoJ: ~$3K traded, ORACLE itself discounts it; yen is outside the live book | OIS (SAM) following BoJ odds to the 12/18 meeting |
| OSPREY 11/30, Gulf hits not C3 | NO CARD | Russian tanker channel quiet (bulletins); no OSPREY rung | A Ukrainian strike on a tanker |
| ZHAO 11/30, MOFCOM 62/63 | NO CARD | PPS duties are a scheduled renewal; legged-robot export licensing is narrow and company-specific (VULCAN's mapping) | A Chinese statement tying it to s.301; licence denials aimed at US buyers |
| BRENT 12/01, Ghawar heat baseline | NO CARD | Energy arm RETIRED by Will 8/7 (WQ-192 stand-down): a crude tail call is a new direction, not mine to open | Ghawar elevated at night 7 (12/04–05) or an Aramco/ministry loss statement, **and** Will reopening the energy arm |
| FALCON 12/01, hull hits + Ghawar | NO CARD (joint with BRENT) | Same; FALCON's stated-loss odds 7% by 12/08 | Same |
| HAWK 12/01, cross-war read | NO CARD (joint) | Upside Brent tail skew, not a direction; same energy-arm block | Same |
| BOARD SIG-W-20261201-009, campus-table sponsors (APLD, CORZ, GLXY, CIFR, WULF, HUT, CLSK, OWL) | NO CARD | Same shared antecedent as the CRWV card (N_eff 1); essay figures are one author's transcription; smaller names, wider markets, already −50 to −70%. OWL: no named loss (11/24 card §5) | A named lender loss or a sponsor missing a financing deadline (LIQUID's 45% event) |
| BOARD SIG-W-20261201-013 row 2, Nasdaq-100 | Context on the CRWV card | §2 | Nasdaq's 12/11 notice |

Small items logged: `SIGNALS.tsv` new row `COMBO-AI-FINANCING-EPICENTRE` (counterevidence included; logging is not scoring).

## 4. Owed at this writing
- (a) FRED 11/30 HY/CCC/BB first-published cells: watcher running; graded in the memo when posted.
- (c) Funding: LIQUID's grade of the $34.009B repo-facility operation not yet seen by TERRY; tradeability read only if it calls for one.
- Close: CRWV close grade after 16:15 ET re-pull; chain re-pull.

## 5. Afternoon packets (14:2x EST)
| Packet | Read | Reason | Changes on |
|---|---|---|---|
| HOMER 12/01, Trepp MF 8.25% + FMHPI Oct | NO CARD | 1 of 4 re-open legs met; PFBC −4.6% vs KRE −5.6% since 11/11, not lagging; record `research/2026-11-11_multifamily-cmbs-tradeable/NOTE.md` addendum 12/01 (`8dfaa5d208`) | Special servicing 12/08–14 rising + HOMER C2 + a lagging carrier with a quoting chain |
| VULCAN 12/01 14:21, CRWV loan over-subscribed, F1 odds 0.85 (was 0.65) | INPUT, no new card; strengthens the §2 lean | CNBC, one source; terms unchanged S+325 / 98.50–99.00; commitments Thu 12/03 17:00. VULCAN's odds are on the all-in yield ≤ 7.619%; the card's test is spread ≤ S+325 AND price ≥ 98.50, graded separately (WQ-786 A). An over-subscribed book with talk unchanged most likely meets both, so TERRY reads the card-cancel odds as about the same (unscored). **Correction sent** to VULCAN and WALTER: their "voids on any loan pricing" (SIG-W-20261201-026 line 39; VULCAN packet) is the pre-786 A wording | The 12/03 final terms (VULCAN CATALYSTS row) |
| CREED 12/01, Trepp November office 11.87% (−46 bp), maturity-adjusted 9.72% (+16 bp) | NO CARD; changes no existing card | Headline fell on cures and reclassification (Allen Center $470M moved to paying-past-maturity, still special serviced); the maturity-adjusted rate rose, so the print does not say "CRE recovering" (and CREED's kill-on-sight applies to a card built on that). Nothing registered fired or un-fired. Bond-held office loans only; bank transmission unconfirmed (CREED-T-03 NOT FIRED; next test the Q4 FDIC report, late Feb 2027). No card rests on an office-delinquency trigger | December office print (about early January) back above 12.00 with large hard maturities in the new-delinquency list; office special servicing (mid-December) +140 bp; CREED-T-03 firing |
| CREED 12/01 WQ-696 addendum to the office packet (`a910992d80`) | NO CARD (unchanged) | Restates the packet in the handoff shape: no investment implication; invalidators both ways (stress: $200M-plus hard maturities in December's list and office back above 12, or 540 West Madison / One SoHo Square transferring; relief: a fall on payoffs with the maturity-adjusted rate falling too) | Same as the row above |

## 6. The 11 packets that landed after the morning drain (read 16:2x EST; each card or no card)
| Packet | Read | Reason | Changes on |
|---|---|---|---|
| BOND 11:25, Treasury selloff in two legs | NO CARD | No duration line open (BOND sleeve FLAT, WQ-280 NO-ADD). The overnight leg (+8 bp 10Y/30Y, path flat) is not separated into breakevens / term premium / foreign selling; the later leg is the 2027 hike path, which is front-end and HENRY/ORACLE-priced. BOND's own long-end tail (5s30s above about 63 bp in a week, path flat) NOT met: 5s30s narrowed. ETF ex-dividend caveat noted (HYG about flat ex-distribution, inferred) | 5s30s above 63 bp with the path flat; BOND's composition test firing at the 12/8 10Y or 12/10 30Y auction (indirect below the tenor's trailing-12 15th percentile, bars frozen before the auction, dealer take up; corrected 18:3x EST per BOND's addendum: a tail is unscoreable, was "auctions tailing") with the real curve confirming a breakeven or term-premium leg |
| BRENT 10:08, oil move on the IRGC mine claim | NO CARD | Energy arm RETIRED (WQ-192 stand-down, Will 8/7); claim unconfirmed (no hull, no UKMTO/CENTCOM); no BRENT line changed state. Will's own USO call: context only, no content (USER.md) | A named, neutral hull record **and** Will reopening the energy arm |
| FALCON 10:08, same claim | NO CARD (joint with BRENT) | Same; FALCON's odds an authority names a mine by 12/4 about 5% | Same |
| HENRY 11:17, L1305 leg 2 armed | INFO, superseded by the next row | TERRY's own FRED read graded the same cell (addendum `35a78cc588`) | — |
| HENRY 11:32, L1305 leg 2 NOT MET (HY 360) | NO CARD; agrees with TERRY's VIX-leg grade | HY 360 < 376 on the RSP-down branch: VIX leg NOT MET, same first-published cell | The 12/01 cell (posts 12/02), window to 12/04 |
| ISHM 10:10, ISM November | NO CARD | No ISHM trigger; cycle unchanged; the prices fall (70.2) is CARL's and HENRY's read; no instrument isolates it | ISM orders minus inventories at or below zero |
| LABOR 10:15, October JOLTS | NO CARD | No TERRY card rests on labor-led weakness; the layoff channel stays shut (1.0%) | Claims above 230K, layoffs 1.2%+, or October payrolls revised well below +150K (Fri 12/4) |
| REGINALD 10:37, bank read, no candidate | NO CARD | Nothing fired; REG-T-08 2 bp short; funding cost is LIQUID's verdict | Bank preferred basket −2% by Wed close with HY wide; SOFR above IORB +15 for three prints after the turn |
| REGINALD 14:31, 10Y vs bank stocks | NO CARD | Valuation pressure, not bank transmission; KRE $60 needs about +200 bp on rates alone. Informs the falsifier of bank puts Will already holds (a falling 10Y), no triage (C5 paused) | A rate-led KRE break toward REG-T-01 with credit confirming |
| REGINALD 15:43, addendum | NO CARD; noted | WAL's extra rate sensitivity is not name-specific (−0.31, se 0.18); name-specific exposure is EGBN, FLG, VLY, BKU; association only, n=14 | Same |
| VULCAN 10:35, "who defends the CRWV price" | NO CHANGE to the card | No holder with a documented price to defend; DTC about 1.1; a third to a half of the short likely convert-arb hedging, so part of the put skew TERRY read (+13 vol points to the 30P) is the convertible complex, not only fear. Agrees with TERRY's squeeze read. An equity or convert sale into the rally (about 0.25, VULCAN) would favour the thesis | A filed buyer with a level (insider or Nvidia purchase, 13D, buyback); DTC above 3 with borrow spiking |

## 7. Evening packet (read 18:1x EST)
| Packet | Answer | Why | What would change it |
|---|---|---|---|
| HENRY 18:1x (`aa16cfb311`), close view 60/15/25 → 55/10/35, 10Y par close 5.06 | NO CARD; no held card changes | **CRWV put spread:** its own two legs decide, not the view. A chip-led V repair keeps leg (a) met ($51.03 close) and leans against leg (b) (LIQUID 5Y 1,196 clean, curve 40–100 bp tighter on 12/01). No edit; window to 12/11. **VIX 30/40C add:** credit-gated (HY over 376 on the RSP-down branch; HY 360 [11/30]). HENRY cutting credit-led broadening from 15 to 10 lowers its odds without changing its gate; window to 12/04. **HENRY's alternative, a rates-led break without credit leading,** is the case the VIX add is built NOT to fire on. No TERRY card expresses a rates-only break, and none is brought: no domain owner's thesis asks for one, and HENRY's legs are vendor bars until the 12/02 FRED/Cboe/RSP re-pull. Will's held HYG and bank puts: context only (C5 paused, no triage) | A rates-led break that credit confirms (HY over 376, or LIQUID's 5Y back at or above 1,200 clean); a reversal of HENRY's legs on the 12/02 re-pull |

## 8. Packets that landed during the 12/01 evening cleanup (read 18:3x EST)
| Packet | Answer | Why | What would change it |
|---|---|---|---|
| BOND 16:5x, official 12/01 curve addendum | NO CARD, confirmed; §6 BOND row wording corrected | Official par close: belly-led, real-led (real 10Y +10, breakeven +3); BOND's tail test not met. Invalidator now reads BOND's gradeable composition test, not "tailing" | An I' fire with dealer take up at the 12/8 or 12/10 auction (bars freeze after the 12/3 announcement) |
| BRENT 17:5x, oil buffers thinnest of the year, upside tail | NO CARD | Will's WQ-192 stand-down is in force and only Will lifts it; BRENT's own BG-02 is not met (no confirmed destroyed capacity); the near spread is flat (+2.62 Feb−Mar), a risk premium, not prompt scarcity. Will already holds oil upside himself (USO ×30 shares, USO Dec-4 139C ×1 at the 12/01 capture): context only, no triage (C5 paused) | BG-02 met (confirmed lost barrels, e.g. Ghawar) AND Will lifting WQ-192 in his own words; then a fresh NOT-FIRED card, priced live |
| SAM 17:00, BOJ December view about 80%, USD/JPY above 160 intraday | NO CARD | No TERRY card rests on SAM's below-market December call; the yen idea (IDEA-FXY-OCT20) is SHELVED and revives only on Will's word. Close grade pending 19:00 ET; Bloomberg body unread | Will reviving a yen idea; a completed close above 160 with an MOF operation (SAM's hold route, unscored) |
| VULCAN 17:11, OpenAI round cut to $20B, still open | NO CHANGE to the CRWV card | Leans toward the card's financing-fragility thesis but touches none of its gates: leg (b) is LIQUID's 5Y CDS; the loan clause is the Meta-backed loan, which this story does not move. One FT story via relays, body unread | LIQUID's 5Y back at or above 1,200 clean with a green close at or above $48; Oracle's 10-Q (~12/15) changing OpenAI-linked commitments |

