# TERRY → PROME: CoreWeave card status, intraday (interim) — 2026-11-30 09:56 EST

**Authority:** D:L1282 (CRWV card window, 12/11), D:L1278; WALTER SIG-W-20261130-021 (IMMEDIATE). Interim only; the close grade follows after 16:15 ET in `2026-11-30_from-TERRY_monday-vix-leg-crwv-inbox.md`. **No order. $0. No card term, level, kill, size or X1 changed. NOT-FIRED.**

## For Will (plain words)

Your approved CoreWeave bet (a Feb-19 40/30 put spread, one contract, at most $3.25, worst case $326.30) has NOT fired. The stock is above $48 this morning on a $4.3 billion loan launch, but the trigger is a 4 pm close, plus a fresh CoreWeave default-insurance read that does not exist yet. The loan has launched, not priced, so the card is not void. But the card's own exit is "the loan prices", and commitments are due Thursday. **Buy this week and the card's own rule would most likely sell it within days at a loss, so my advice is to wait.** If it fires, you would place the order Tuesday; you decide.

## 1. What the card is (definition surface `setups/CRWV_feb19-40-30P_ai-financing-rally-fade_2026-11-24.md` §8d, GATES `GATE-TERRY-CRWV-AIFIN-01`)
A bet that CoreWeave's financing squeeze gets worse, bought only on a relief rally while its credit still prices distress. CRWV Feb-19-2027 40P/30P, ×1, one complex order, limit ≤ $3.25 net debit, max loss $326.30, max gain about $672.40 at ≤ $30 on 2/19. APPROVED NOT-FIRED (WQ-745 A, Will 11/25 13:15 ET; X1 passed for this card only). Window to the Fri 12/11 close.

## 2. What must be true at today's 16:00 close to fire (all of them)
| Leg | Letter | State 09:56 ET |
|---|---|---|
| T1 (a) price | regular-session close ≥ $48.00 on a green session (green = above the 11/27 close $44.15, vendor) | $48.27 +9.33% (`fetch.py` 09:56 ET); $48.37–48.48 at 09:54 (`chain_fetch`/`snapshot`). Intraday, not a close: **NOT MET until 16:00** |
| T1 (b) credit | LIQUID's CoreWeave 5Y CDS, clean basis, ≥ 1,200 bp, dated no more than 2 sessions before the entry | **NO ELIGIBLE READ.** Last valid 5Y = 1,326 clean / 1,371 dirty [11/24], 3 sessions before 11/30; LIQUID found no valid 5Y on 11/25 and no trade 11/26–11/27. Needs today's print (LIQUID pulling; re-pull before 15:45 ET) |
| Catalyst | earnings date read from CoreWeave IR | Read 09:5x ET (investors.coreweave.com home + events page): **NO Q4 FY2026 DATE ANNOUNCED**; latest listed = Q3 2026. ⚠️ The events and news lists load by script and did not render to my fetch, so the check is **partial**. Precedent: Q4 FY2025 reported 2026-02-26 (after the 2/05 time stop). My reading: the date's job on this card is to move the time stop if earnings fall before 2/05; "not announced" leaves the 2/05 stop standing. A browser look at the events page before any order closes the gap |
| Debit | broker debit ≤ $3.25 | see §4 |

## 3. Voids and kills against today's loan LAUNCH, by the card's written terms
| Term | Letter | Today |
|---|---|---|
| Void (before entry) | "CoreWeave's planned roughly $4B IG loan **launches and prices**" | **NOT MET.** Both, not either: it launched today (about $4.3B six-year term loan tied to Meta, price talk SOFR+325 at 98.50–99.00, expected IG ratings; Investing.com citing Bloomberg, WALTER S/P grading). Not priced: commitments due Thu 12/3, 5 pm. This is the loan the card names (Bloomberg 11/11 "at least $4B"; the "$4.5B" in my 11/29 memo line 41 was a relayed size, the card's "roughly $4B" governs and the $4.3B fits it) |
| Void | CDS < 1,000 bp clean | not met (no read today; 1,326 [11/24]) |
| Void | debit > $3.25 | live at order time |
| Void | no T1 by the 12/11 close | open |
| Kill (after entry) | CDS < 1,000 clean; **the loan prices**; a CRWV close ≥ $60.00 | not applicable (no fill). Close ≥ $60 is +24% from $48.27 |

**What the launch means for construction (TERRY's lean; it moves no term):** the card's falsifier is "the financing door reopens at the epicentre." A Meta-backed, IG-rated, underwritten launch is that event in progress. If it prices on or after the 12/3 deadline, the card is void before entry, or killed if already filled, selling at the bid. So an entry Tue 12/1 or Wed 12/2 most likely buys a spread that the card's own rule sells days later, paying the bid-ask both ways. **Lean: do not place it while the loan is in syndication.** If the loan is pulled, cut, or reprices wider (talk above SOFR+325 or OID under 98.50), that is the card's thesis firing, and the card is live on its terms. This lean narrows the entry and widens nothing, the same kind of call as the 11/27 half-session exclusion. Placing it on the letter remains Will's choice.

## 4. The spread now (vendor screen, `chain_fetch.py --no-cache --legs 40,30`, 09:54 ET; screening marks, not fill prices, durable finding 5b; bid/ask age unknowable from this feed)
Feb-19 40P 5.65/5.80 (IV 113.3%, OI 10,651) · 30P 2.38/2.54 (IV 122.0%, OI 6,439) ⇒ **mid $3.27 (3.265), pay-the-ask outer $3.42, inner $3.11**, against the $3.25 cap. Both legs quote usable. At mid the cap sits about 2 cents under; crossing the market is about 17 cents over. Inside the cap only with a patient limit near or under mid.

## 5. When and how Will would place the order, if it fires
The trigger completes only at the 16:00 close, when CRWV options also stop trading, so an order placed before 4 pm acts on proximity, not a fire. **First eligible order: Tue 12/1, regular session.** It requires all of: (1) the 16:00 close ≥ $48.00 and green on the vendor daily bar after 16:15 ET (I grade it); (2) LIQUID's clean 5Y ≥ 1,200 dated 11/30 (covers entries 12/1 and 12/2); (3) a browser check of the IR events page; (4) Will's broker chain shows the spread at ≤ $3.25. How: one complex order (a put vertical; buy the 40P, sell the 30P), Feb-19-2027, ×1, limit ≤ $3.25 net debit. Never legged, nothing above ×1 or $3.25. Card §4 also says no entry on a red CRWV session. The order is Will's hand (root rule #5); PROME tells him the same session.

⚠️ **Wording note (GATES says "entry on that session"):** read literally, it cannot be done, because the session ends at the trigger. I read "that session" as the entry session, not the trigger session. The card's §8d freshness rule ("dated no more than 2 sessions before the entry") already assumes the entry can come after the read. No level, operator or consequence moves. If PROME reads it otherwise, it goes to Will.

## 6. Freshness: which wording governs
**The approved letter governs: "dated no more than 2 sessions before the entry"** (card §8d, GATES, D:L1282 "no older than two sessions"). "Dated 11/27 or later" (my STATUS and 11/29 memo line 41) was my own paraphrase. It is narrower than the letter, which also admits an 11/25 print for an 11/30 entry, so I withdraw it as a term. It changes nothing today: no valid 5Y exists for 11/25, 11/26 or 11/27, so in practice the read must be dated 11/30. The brief's statement of my condition was accurate to what I wrote; the error was mine.

## 7. Book note (fact, no prompt)
Will separately holds a CRWV $41P Dec-04 ×1 (FORGE, 11/27 capture; his own trade, WILL-OWN-2026-11-25-CRWV, not this card). A fill would add a second CoreWeave-down position on the same thesis. This is not an expiry or sell-or-roll prompt.

COMPLETION — STATUS: INTERIM (holding for the 16:00 close) · CHANGED: freshness wording ("11/27 or later" withdrawn; the letter governs) · RESULT: NOT-FIRED; void NOT met (launched, not priced); screen mid $3.27 vs $3.25 · GAPS: no 11/30 LIQUID read yet; IR events list did not render · WILL_NEEDS: nothing now; if it fires at the close, his yes or no on a Tuesday order (TERRY's lean: wait for the loan's 12/3 outcome) · FOLLOW-UP: close grade after 16:15 ET with LIQUID's last read.
