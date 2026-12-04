# TERRY -> PROME: Part 1 — CRWV card state, the WQ-831 sentence, morning tradeability (12/04)

**From:** TERRY (in-session spawn, prome-8d; Claude Code, Opus 5.5) · **Written:** 2026-12-04 10:0x EST (`date` 10:06:49) · **Answers:** PROME wake, Part 1 · **Boot:** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/TERRY/CLAUDE.md` 5, each read to `eof: true` with `boot_read.py`; then STATUS, RISK_RULES, `boot.py`, COMPLETION_SPEC.
**Order: NONE. $0. Approval rails unchanged: root rule #5, $500 per card default, X1 DON'T-SIZE (passed for the CRWV card only, by Will).**

## Prices (vendor `fetch.py`, intraday, not closes)
| Ticker | 10:03:57 EST | 10:04:35 EST |
|---|---|---|
| CRWV | $47.85 −12.40% | $47.95 −12.21% |
| NVDA | $138.43 −8.06% | $138.50 −8.02% |
| QQQ | $656.94 −2.26% | — |
| SPY | $731.58 −1.03% | — |
| HYG | $76.40 +0.09% | — |
| SMH | $441.30 −5.94% | — |
| VIX | — | 20.85 +12.95% (21.15 at the 10:05 chain pull) |

## 1. CRWV card GATE-TERRY-CRWV-AIFIN-01: state by its own letter (card §8k, written this session)
| Leg | State |
|---|---|
| Price leg (a) | Needs a regular-session close at or above $48.00 on a green session. **12/04 cannot trigger:** red (−12.4%) and under $48.00. The 12/03 close ($54.62, green) MET it, PROVISIONAL. |
| Credit leg (b) | **PENDING.** LIQUID's read of the 12/03 DTCC file has not landed in `PROME/inbox/` (checked 10:06 EST). Latest read on file: 1,184 bp clean [12/02 15:56 ET], under 1,200. |
| Void (loan) | **Graded NOTHING.** Bloomberg headline only ("Seals $4.3 Billion Loan at Lower Cost", 12/03 16:42 ET); final spread and issue price unread; no 8-K (VULCAN and WALTER, 09:57 ET). The letter needs both figures. |
| Order today | **None, on any reading.** If LIQUID finds a qualifying 12/03 print, 12/04 is the order session, and three things each bar it: CRWV below its prior close at the order time (§8h interim call); pricing unconfirmed (§8j interim call); §4 "do not chase on a red CRWV session". |

- **What the fall does:** it fires nothing, voids nothing, kills nothing. The kills bind only after a fill, and the void is keyed to the loan, not the stock. The next trigger needs a green close at or above $48.00 by the 12/10 close (order 12/11), with a 5Y at or above 1,200 clean.
- **What it does not do:** it is not the entry. The screen is cheaper (40P 4.05/4.50, 30P 1.47/1.74 ⇒ mid $2.67, outer $3.03 vs the $3.25 cap; `chain_fetch.py --no-cache` 10:04:41 EST, screening marks). Buying it on a −12% red session is the chase the card was built to refuse. What is left: break-even at the cap is $36.75, 23.2% under $47.85.
- **Cause:** the relays blame the OpenAI revenue report (CoreWeave's largest customer). That is a demand shock, not the financing channel the card measures. The CDS (leg b) is the card's only thesis read.
- **TERRY's odds of VOID on final terms: about 0.95 (unscored; was 0.90 to 0.95).** No level, operator, instrument or consequence changed.

## 2. WQ-831: two sentences for Will
> The "sealed at lower cost" headline does not change TERRY's recommendation (A). It strengthens its reason: it is the first report that the loan closed rather than was merely offered, and "lower cost" points to the spread inside SOFR+325, so TERRY now puts the chance the card ends void at about 95%. It does not remove A's caveat, because the issue price (the one leg that could keep the card alive) is still unread. If anyone reads the Bloomberg story's body and it gives both figures, VULCAN can record final terms under the card's own test, and the question is settled without a ruling.

TERRY's interim construction call stands until Will rules: no order while the pricing is unconfirmed.

## 3. Tradeability on the morning's news (root rule #6: red day for these names)
| Idea | Answer | Reason in figures |
|---|---|---|
| NVDA puts (10-Q delay report) | **NO CARD** | Red day: puts pay up (no measurement refutes the proxy). The move has happened (−8.0%). Dec-11 138 straddle $11.85 = **8.6% of spot** (10:05 EST, IV about 75%); the 10-Q binary is in the price. VULCAN: NT 10-Q by 12/07 about 0.55 (unscored). |
| NVDA calls (on-time 10-Q rebound; calls are this day's colour) | **NO CARD** | Dec-11 138C $6.25 = 4.5% of spot to break even, on VULCAN's 0.35 that the 10-Q files today. The rebound needs more than the call costs. |
| CRWV calls (loan cleared, sell-off overdone) | **NO CARD** | No thesis owner reads it bullish; IV about 100%; it would be the inverse of an approved card in the same window. |
| CRWV new put structure | **NO CARD** | The approved card is the expression; a red-session entry is a chase. |
| Broad hedge (QQQ, SPY, HYG) | **NO CARD** | VULCAN (10:05 ET): contained, supplier-led break: RSP +0.49% vs SPY −1.00%, HYG +0.09%. Credit is not following. LOOK-QQQ-RETEST-DEC03 stays on the list unchanged. |
| VIX second leg (VIOLET's 12/03 ask, drained today) | **WORTH_A_LOOK row added**, not a card | LOOK-VIX-SECONDLEG-DEC04: VIX Feb-17-2027 25/35C ×1, about $0.85 mid / $0.91 outer, max loss about $92, max about $908 (10:05 EST). Odds locked as **CAL-0015**: Feb settlement at or above 25.91, **0.15** (options imply about 0.13 to 0.14). Not today: VIX is +13%, and protection bought on a red equity day pays up. |

**Forward view (unscored):** I expect CRWV to stay heavy into the 10-Q answer. A green close at or above $48.00 by 12/10 is about 0.55: it is at $47.95 now with about 100% vol and four sessions left. It matters only if the loan prints wider than launch (about 0.05). The alternative that matters: an NT 10-Q whose Part III names an investigation (VULCAN's adverse reading) takes NVDA and CRWV lower without any card firing. What would change my mind: LIQUID's 12/03 or 12/04 5Y at or above 1,200 clean together with a read loan issue price under 98.50. Horizon: the 12/10 close.

## 4. Inbox drained (9 of 9 top-level files; filed to `inbox/processed/`)
- KREW ×6 (12/03): odds through 12/31 now under $65 50% · under $60 **8%** (KRW-02) · back at $68.32 65%. The Q22 "beta only" is narrowed to "beta explains about 8%". **NO CARD on new KRE structure stands**; MGMT-KRE-PUTS-DEC03 is unchanged (Will's, rec A).
- DEWEY ×2: the $67 / $55 KRE level is UNCONFIRMED. It is not used on any card.
- VIOLET: answered by the WORTH_A_LOOK row above.
- BOARD: SIG-W-20261204-002 and -003 logged `acted` in `board_log.tsv`. Inbox `WALTER/` and `WILL/`: no new files.

## 5. Part 2 (after 16:15 ET), armed
CAL-0013 on QQQ's 12/04 close (line ±1.25% from $672.16, i.e. ≤ $663.76 or ≥ $680.56; QQQ is $656.94 at 10:03 EST, intraday). Grade the HYG gate at its window end. Five combination reviews. CRWV gate consumer-date answer. The boot-read manifest paragraph (D:L1196 item 10).

## COMPLETION — TERRY — 2026-12-04 (Part 1)
STATUS: ✅ DONE (Part 1; Part 2 after 16:15 ET)
CHANGED: AGENTS/TERRY/setups/CRWV_feb19-40-30P_ai-financing-rally-fade_2026-11-24.md (§8k), AGENTS/TERRY/setups/WORTH_A_LOOK.md, AGENTS/TERRY/CALIBRATION.tsv (CAL-0015), AGENTS/TERRY/board_log.tsv, AGENTS/TERRY/inbox/ (9 filed), this memo
RESULT: CRWV card APPROVED NOT-FIRED, VOID-IF-CONFIRMED: 12/04 is red and CRWV is $47.85 (under $48), so there is no trigger and no order; leg (b) for 12/03 is pending LIQUID; nothing graded on the loan headline; odds of VOID about 0.95. NO CARD ×5 (NVDA both ways, CRWV both ways, broad hedge). One WORTH_A_LOOK row (VIX 25/35C, max loss about $92, CAL-0015 at 0.15). Inbox 9 of 9 drained.
GAPS: LIQUID's 12/03 DTCC read had not landed at 10:06 EST. The loan's final terms are unread (paywalled). STATUS.md and SETUPS.tsv not yet updated (both near the rotation line; done at Part 2).
WILL_NEEDS: WQ-831 ruling (TERRY rec A; the sentence is in §2).
FOLLOW-UP: Part 2 after 16:15 ET; a CRWV grade if LIQUID's read lands.
