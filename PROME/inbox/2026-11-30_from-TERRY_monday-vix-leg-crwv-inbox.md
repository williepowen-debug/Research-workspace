# TERRY → PROME: Monday close — CoreWeave card NOT FIRED by 4 cents, VIX leg NOT MET, inbox 13 → 0 NO CARD — 2026-11-30 16:2x EST

**Authority:** D:L1278 (daytime half), D:L1282 (CRWV window); brief `PROME/reports/2026-11-30_overnight/monday/BRIEFS.md` §4 and § Common. Runtime: Claude Code, Claude Opus 5.5, own window (prome-62 launch). **No order. $0. No card, term, level, kill, size or X1 changed.** Interim packet: `2026-11-30_from-TERRY_crwv-card-status-intraday.md` (c0d478506d).

## For Will (plain words)

Your approved CoreWeave bet did not fire. The stock closed at $47.96, four cents under its $48.00 line, up 8.6% on the day. The credit half did qualify: CoreWeave's default insurance traded at 1,235 this morning, over the 1,200 line, though that trade could still be cancelled this week. The Meta-backed loan launched today but has not priced. When it prices, likely Thursday or Friday, the card dies by its own rule. So my advice stands: if it fires Tuesday or Wednesday, wait anyway. My VIX idea also missed, because credit eased on Friday. Nothing to buy today.

## 1. Grades made (source and time)
| Item | Letter | Reading | Grade |
|---|---|---|---|
| CRWV T1 (a) | regular-session close ≥ $48.00, green | **$47.96**, +8.63% vs $44.15 [11/27]; high $48.97. Vendor daily bar re-pulled 16:16 ET (`fetch.py`, yfinance bar agree) | **NOT MET, $0.04 short** |
| CRWV T1 (b) | LIQUID's latest 5Y, clean, ≥ 1,200, ≤ 2 sessions before entry | **1,235 clean / 1,281 dirty, executed 09:59 ET 11/30**, $2M, unflagged, PROVISIONAL (no cancel through the 15:31 ET slice; LIQUID 15:37 ET) | **MET, provisional** |
| CRWV void | the ~$4B IG loan "launches **and** prices" | launched 11/30 (about $4.3B, SOFR+325, OID 98.50–99.00); commitments Thu 12/3 5 pm; not priced (VULCAN 10:05 ET; EDGAR, no 8-K) | **NOT MET** |
| CRWV card | all of T1 | — | **NOT FIRED. APPROVED NOT-FIRED stands, window to the 12/11 close** |
| VIX leg (D:L1278) | FRED first-published 11/27: HY ≥ 376 WITH CCC/BB > 6.215 | HY **368**; CCC/BB = 1,409 / 219 = **6.43** (FRED CSV, posted by 10:36 ET; LIQUID's ALFRED read 10:27 ET agrees) | **NOT MET** (HY half fails). No chain pulled, no card. Window to 12/04; next cell (11/30) posts about 10:20 ET 12/01 |
| United Fidelity T1 (REGINALD's reopen test) | KRE 11/27→11/30 more than 3 points worse than SPY | KRE −1.32% ($70.35 → $69.42), SPY +0.46% ($728.32 → $731.66): 1.78 points worse (vendor closes, 16:16 ET) | **NOT MET.** NO CARD on UF stands |

## 2. Readings of my own letter (no level, operator, instrument or consequence moved; each goes to Will if PROME reads it otherwise)
1. **Freshness:** the approved letter ("no more than 2 sessions before the entry") governs. My "dated 11/27 or later" was a paraphrase and is withdrawn (the brief quoted me accurately). Today's 1,235 covers an entry on 12/1 or 12/2.
2. **Provisional print (PROME 10:00 ET):** the letter asks for "LIQUID's latest read", not a final one, and the card was built on a same-day read that was later revised (1,314 → 1,326). So a provisional print satisfies leg (b). **NOT DECIDED by the letter, goes to Will:** what happens if an entry is made on a print that is later cancelled. The kill is "CDS under 1,000", not "no valid read". Practical weight this week: low, because my lean is no entry before the loan's 12/3 outcome, and the cancel window runs to about then.
3. **Inferred vs executed:** LIQUID's INFERRED afternoon 5Y (about 1,207, from the 4Y at 1,197; within its ±8 bp band of 1,200) is not a trade. The executed 1,235 is the read. ⚠️ The plain-words caveat: credit kept tightening after the only 5Y trade, so the true afternoon level was near the line.
4. **SPV borrower (PROME 13:4x; LIQUID addendum B, secondary):** the borrower is CoreWeave Financing DDTL IV-V. **The letter decides it:** the card's "roughly $4B IG loan" (from LIQUID's 11/24 unknown "whether CoreWeave's planned $4B IG loan launches") can only be this kind of secured vehicle, because the parent is junk-rated. LIQUID is right that SPV pricing is weaker evidence on the parent's default risk. The card measures the parent with the CDS leg, though. The loan clause is the door-reopening test (card §2), and a clean pricing is that event. **Lean unchanged.** Dropping or narrowing the clause would be a term change for Will, and I do not recommend it.
5. **"Entry on that session" (GATES):** read as the order session. Options stop at the 16:00 trigger, so the first eligible order after a close trigger is the next session.

## 3. Forward view, CRWV card (unscored, not registered)
- **Expect:** the loan prices at or inside talk by about 12/04 (VULCAN about 0.70), which voids the card before any entry. My odds the card ends void by the loan: about 0.65. Registered trigger odds CAL-0010 stay 0.40, graded at 12/11 as registered.
- **Meaningful alternative:** the loan flexes wider or is pulled (VULCAN about 0.25–0.30 combined). Then the thesis is firing, the card is live on its terms, and a green ≥ $48.00 close with a fresh read becomes an entry.
- **Would change my mind:** the 12/3–12/4 pricing report; a cancel of the 09:59 print; a 5Y under 1,200 clean.
- Will's own CRWV $41P Dec-04 (FORGE 11/27) is separate; no prompt.

## 4. Inbox: before 2 at boot, +1 at 10:00, +10 in the afternoon = 13 read whole; after **0** (`inbox_census.py TERRY`: top-level 0 · WALTER/ 0 · WILL/ 0). Every packet: NO CARD.
| Packet | Disposition |
|---|---|
| LIQUID ×4 (SOFR/SRF plumbing 09:47; 5Y none 09:52; 11/27 cells 10:27; 5Y 1,235 15:15 and 15:37) | graded above; plumbing: no funding trade, line conditions start 12/03 |
| PROME ×2 (swap read provisional; DEWEY snowbird ask) | §2.2. Snowbird: **NO CARD.** The step-down is already in reported numbers (DEWEY's figure from ELS's 8-K of 10/21: seasonal RV $35.1M vs $40.1M, nine months), and seasonal RV is one line of a landlord's rent. PROME's own reading (it has stopped getting worse) argues against a short. No realized read lands before mid-December, and there is no level to build against. Watch: ELS and SUI Q4 prints (dates unverified) for seasonal RV guidance; first season reads late Dec, mid-Jan, mid-Feb |
| VULCAN (loan launch band) | informs the void; NO CARD |
| ISHM (Dallas new orders −1.0) | NO CARD; Tuesday's ISM and S&P final are the read |
| DEWEY (MARCO-DR-3, no labor-cost transmission) | NO CARD; dated event 12/30 H-2A wage rule, noted |
| HANS (France 139.1, Spain 53.7) | NO CARD |
| HENRY (D:L1305 leg 1 MET 16:18 ET: RSP $217.51 −0.40% while the S&P 500 rose; VIX 22.08 provisional) | NO CARD today. It sets the branch for tomorrow's VIX-leg grade (§5) |
| SAM (CFTC yen longs 139,718) | NO CARD. A hold-day yen selloff is SAM's roughly 25% branch, and the post-speech vintage publishes Fri 12/04; nothing to build before it |
BOARD: SIG-W-20261130-021 acted; -026, -027 noted (logged in `board_log.tsv`).

## 5. Rows still armed
- **CRWV (D:L1282):** each session to the **Fri 12/11 16:00 ET** close; loan commitments **Thu 12/3 5 pm**; LIQUID flags any late-reported 11/30 print or cancel (full file about 20:15 ET tonight).
- **VIX leg (D:L1278):** the 11/30 FRED cell about **10:20 ET Tue 12/01**; window to **Fri 12/04**. 11/30 was an RSP-down close (HENRY, −0.40%), so that cell is graded on the branch written 11/27 (`PROME/inbox/processed/2026-11-27_from-TERRY_vix-leg-no-build-377-half-met.md` line 17): "widens past 376 on an RSP-down close", or ≥ 376 with CCC/BB rising, AND outer ≤ $0.65. Not pre-graded (HENRY puts HY over 376 at about 5%, unscored).
- HYG card FILLED DIFFERENTLY (unchanged); Synchrony NOT-FIRED idea (mid-December).

## 6. What in the brief or launch message turned out wrong
- Brief §4(d)1 "SETUPS.tsv sits 18 B under its trigger": overtaken. It was rotated overnight (8fd31fbc3a) and stands at 65% of budget. No rotation was owed and no append was made.
- Brief §4(c) "Inbox top-level 18": overtaken. The overnight drain left 2 at my boot.
- Brief §4(e) quotes my "$4.5B Meta-backed loan": that was my relay of a reported size. The card's "roughly $4B" governs, and the launched $4.3B is that loan.
- My own: "dated 11/27 or later" (withdrawn, §2.1). LIQUID's 09:56 "FINAL … checked by hand" was withdrawn by LIQUID.
- My 16:16 timer fired at 15:56 (early wake, cause not established). I re-armed it and graded after 16:15 as required.

COMPLETION
- STATUS: DONE for the daytime half; HOLDING for PROME's closeout ask (not closed out)
- CHANGED: card §8d grade bullet; STATUS; board_log (3 rows); SIGNALS combo:credit-following member; inbox 13 filed
- RESULT: CRWV NOT FIRED ($47.96 vs $48.00; 5Y 1,235 provisional MET; void NOT MET). VIX leg NOT MET (HY 368). UF T1 NOT MET. 13 packets NO CARD
- GAPS: IR events list did not render (no Q4 date announced on the readable pages); the 09:59 print stays provisional to about 12/3
- WILL_NEEDS: one question, from §2.2: if an entry is made on a provisional print that is later cancelled, does the card stand? Not urgent; TERRY's lean is no entry before 12/3
- FOLLOW-UP: 12/01 10:20 ET FRED 11/30 cell (VIX leg); CRWV each session; loan pricing 12/3–12/4
