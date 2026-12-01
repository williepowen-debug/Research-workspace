# TERRY -> PROME: CoreWeave card graded on the 12/01 close — T1 FIRED (leg b provisional), NOT ENTERED; lean WAIT

**Written:** 2026-12-01 16:2x EST (from `date`), TERRY (terry-a9, desktop, Claude Opus 5.5), on prome-9a's 16:16 ET message (the own 16:16 timer was stopped for low memory). Record: card §8g, `AGENTS/TERRY/setups/CRWV_feb19-40-30P_ai-financing-rally-fade_2026-11-24.md`. No term changed. No order, $0.

| Item | Read | Source / time |
|---|---|---|
| Leg (a) green close ≥ $48.00 | **MET**: $51.03, +6.40% vs $47.96 [11/30]; high $52.59, low $47.95 | `fetch.py` 16:16:22 EST; yfinance daily bar agrees |
| Leg (b) latest 5Y ≥ 1,200 clean, ≤ 2 sessions before entry | **MET, PROVISIONAL**: 1,235 clean / 1,281 dirty, 09:59 ET 11/30; valid for a Wed 12/02 order only. Decided tonight by LIQUID's read of the **12/01 DTCC full file (about 20:15 ET)**: a 12/01 5Y under 1,200 clean, or a cancel of 1,235, fails it (12/01 4Y was 1,153 clean) | LIQUID STATUS 14:1x ET 12/01 |
| Loan clause (WQ-786 A) | NOT MET: not priced; commitments Thu 12/03 17:00 ET; reported over-subscribed, talk unchanged S+325 / 98.50–99.00; VULCAN about 0.85 at or inside talk (unscored, all-in measure; TERRY reads the card's two legs about the same) | VULCAN 72b58f0fc9 (CNBC, one source) |
| Spread screen (vendor, not broker) | Feb-19 40P 3.65/3.75, 30P 1.31/1.43 ⇒ mid **$2.33**, outer **$2.44** vs $3.25 cap; at the outer max loss **$245.30**, breakeven $37.56, max gain about $754.70 | `chain_fetch.py --legs 40,30 --no-cache` 16:16:47 EST, leg gate passed |
| Size and defaults | ×1 (X1 passed for this card only by Will); max loss under the $500 per card default | card §9 |

**Order session: Wed 12/02 only.** Execution block: LIQUID's 12/01 full-file read clean for leg (b); a green CRWV session; the broker chain ≤ $3.25; the CoreWeave IR date read (unannounced at the 12/01 EDGAR read); no pricing at or inside launch terms. A later order needs a new T1 by 12/11.

**TERRY's lean, plainly: WAIT. I still lean to no order on 12/02 and to waiting for the loan to price Thu 12/03 17:00 ET.** At about 0.85 the loan prices at or inside launch terms and the card is cancelled; an entry on 12/02 would then be sold at the bid at the next session, most likely after a relief move up. If it prices wider, the card stays live and a new T1 is needed, entered with the loan answer known. The cost of waiting: a wider pricing could gap CRWV down before another green close at or above $48.00, and the trade is missed.

APPROVAL REQUIRED — Will must approve/reject before execution.

```
COMPLETION
STATUS: ✅ DONE (close grade); TERRY holds for closeout
CHANGED: card §8g + header; SETUPS.tsv and setups/INDEX.md state APPROVED FIRED 12/01 (not entered); STATUS.md current-state line; this packet
RESULT: T1 FIRED on the 12/01 close ($51.03 green); leg (b) 1,235 [11/30] PROVISIONAL to the 12/01 DTCC full file; vendor outer $2.44 vs $3.25 cap; lean WAIT for loan pricing Thu 12/03 17:00 ET
GAPS: leg (b) open until LIQUID reads the 12/01 full file (~20:15 ET); 11 packets landed in TERRY's inbox after the morning drain, unread at this writing, to be answered before closeout
WILL_NEEDS: ⚖️ order Wed 12/02 (×1, ≤ $3.25, max loss ≤ $326.30) or wait for the loan pricing (TERRY's lean: wait); only if LIQUID clears leg (b) tonight
FOLLOW-UP: LIQUID 12/01 full-file read tonight; VULCAN CATALYSTS 12/03 row for the final terms; TERRY closeout on PROME's message
```
