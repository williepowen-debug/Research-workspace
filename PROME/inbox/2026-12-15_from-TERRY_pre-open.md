# TERRY -> PROME: pre-open, Tue 12/15 (DOCKET line 1655): row 908 B encoded; what each KRE order needs today

**Written:** 2026-12-15 08:57 EST (`date`) · TERRY, spawned by PROME prome-436 · Claude Code, Claude Opus 5.5 (`claude-opus-5-5`) · **NO ORDER. $0. No card term changed.**
**Boot reads, bounded reader, pages to `eof: true`:** root `CLAUDE.md` 4 · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/TERRY/CLAUDE.md` 5. **Missing tools or keys:** none found; the option chain answers but shows no quotes before 09:30 ET.
**Boot steps skipped:** `git pull` (brief § 2). `RISK_SCORING.md`, `CHART_OPTIONS_WORKFLOW.md`, `TRADE_CARD_TEMPLATE.md`, `RISK_RULES_CONSTRUCTION.md`, `TRADE_BOOK.md` not read whole: no new card is being built; they are read before any card. The paper-book mark ran, and I discarded its write: options are not trading yet, so it would have stamped yesterday's quotes as 12/15.

## 1. Five-line read
1. **Row 908 B is ENCODED:** order 2 stays approved for any eligible up day through Thu 12/31. It was noted on the card and in four TERRY records. No level, instrument, price cap or exit moved.
2. **Both orders can be eligible today**, because KRE is indicated up: $61.75 pre-market [08:55 ET, vendor, thin] against $61.55 [12/14 close, vendor daily bar].
3. **The line to beat is $61.55.** That is the highest 12/14 close on record (Nasdaq's display shows $61.52); the broker's own prior-close field governs at the order.
4. **Order 2 is the likelier of the two if KRE holds between $61.56 and $61.99.** Order 1 would need KRE near $62.50 or higher (a model figure, § 3).
5. **No voiding event is named.** REGINALD: none as of 16:17 ET 12/14. LIQUID: none in its 17:21 ET 12/14 packet. I found no newer packet from either desk.

## 2. What must be true, all at the same moment (from the card, §§ 2, 4, 8e)

| Condition | Order 1 | Order 2 |
|---|---|---|
| What is bought | one KRE Jan-15-2027 62/58 put spread (buy the 62 put, sell the 58 put) | one more of the same spread |
| KRE is up on the day | above $61.55 | above $61.55 |
| KRE price range | $61.00 to $64.50, so today $61.56 to $64.50 | $60.00 to $61.99, so today $61.56 to $61.99 |
| A close under $61.99 came first | not needed | **met** by the 12/14 close |
| Price: the 62 put's ask minus the 58 put's bid, or the broker's net | $1.05 or less | $1.45 or less |
| Both options show a live bid and ask on Will's broker | required | required |
| No bank, credit or funding event named by REGINALD or LIQUID | required | required |
| No KRE close at or above $65.00 before a fill | met so far | met so far |
| Most it can lose | $105 | $145 |
| Gain at the planned exit (spread bid $2.50) | $145 | $105 |
| Window | through the 12/31 close | through the 12/31 close |

- **How it is placed:** a Day limit order by Will, during an eligible moment, never left resting from before the open. If KRE turns red or leaves the range, the broker can still fill the order until Will cancels it and the cancel is confirmed.
- **If KRE trades above $61.99:** order 2 is not eligible at that moment. Its approval carries to later up days.
- **If both are eligible at once:** they are independent. Both filled is $250 at most.

## 3. How close, before any live quote

| KRE at | Spread's model mid | Order 2 cap $1.45 | Order 1 cap $1.05 |
|---|---|---|---|
| $61.75 | about $1.23 | under | over |
| $61.99 | about $1.16 | under | over |
| $62.50 | about $1.04 | out of its range | at the cap, before the bid-to-ask gap |
| $63.00 | about $0.92 | out of its range | under, before the gap |

Basis: Black-Scholes at the 12/14 16:04 ET after-close vendor vols (62 put 27.8%, 58 put 32.1%), 31 days, 4% rate. The same vols give $1.28 at $61.53 where the screen's mid was $1.33, so read these about $0.05 low. A live order pays more than the mid: the pair's gap was $0.26 at 09:51 ET and $0.075 at 15:42 ET on 12/14. **These are not quotes.**

## 4. Limits that travel with any "eligible" message today
- The price comes from a vendor screen with no timestamp; **Will's broker is the fill price**. The fall in option prices since 12/11 is unconfirmed on his broker.
- Eligible is not profitable: on the card's model a filled order loses on average. That comes from its assumptions (options priced for more movement than KRE has shown), not from a measured edge either way.
- Why banks have fallen eleven sessions in a row is still UNKNOWN.
- REGINALD's Huntington packet, read first as line 1655 asks: one Huntington preferred (HBANL) closed −3.03% from 11/27 on thin volume. That touches REGINALD's watch line; it is not a named event and voids nothing. A second issue at −3%, an 8-K or an account impact would make REGINALD name one.
- KRE's December ex-dividend date is not confirmed. INFERRED Mon 12/21 from 12/22/2025 and 12/23/2024, about $0.41 to $0.42 a share (vendor dividend history): on that day "up" is harder to meet by that amount.

## 5. Row items and carried notes

| Item | State |
|---|---|
| Line 1655 item (1), in-session read | From about 09:40 ET; a trigger met goes to PROME by message at once |
| Line 1655 item (2), trigger-log rows on the 12/15 close | Needs the close; on PROME's ring |
| Line 1655 item (3), close source | Done 12/14: $61.55 |
| `GATE-TERRY-KRE-FOLLOW-01` | LIVE, approved, not fired. No cell change asked beyond your encode receipt |
| Reader's caution on 899 (one quote counted twice) | Disposed here: row 911 is with Will; until he rules, no TERRY card counts one quote in both terms |
| Reader's note on 903 ("theses" against "antecedents") | Disposed 12/13: the count uses the existing gate's unit, antecedents, because 903 (3) says the gate "applies unchanged"; no text edit |
| Inbox | 1 of 1 drained (the 908 B ruling); BOARD ID check clear; corrections check clear |
| QQQ card | Trigger is a green close of $652.00 to $664.00; 12/14 close $631.80, $20.20 under; graded after the close |

## For Will
Your second KRE order stays approved for any up day through 12/31, and it could come alive this morning. It needs KRE up on the day, above $61.55 but no higher than $61.99, and the spread offered at $1.45 or less on your broker, which risks $145 to make $105 at the planned exit. The first order needs the same spread at $1.05 or less, which probably takes KRE near $62.50 or higher; on the card's model either order loses on average, so a live trigger is permission to act, not a reason to.

## COMPLETION — TERRY — 2026-12-15
STATUS: ⚠️ PARTIAL (pre-open pass done; resident, in-session and after-close legs to come)
CHANGED: KRE card (State line, §§ 8e, 8f, 9b), SETUPS.tsv, CARD_LEDGER.tsv, setups/INDEX.md, TRADE_BOOK.md, STATUS.md, inbox packet to processed/, this packet
RESULT: WQ-908 B encoded, 0 terms changed; order 2 needs KRE $61.56 to $61.99 and a debit of $1.45 or less; order 1 needs KRE $61.56 to $64.50 and $1.05 or less; KRE $61.75 pre-market [08:55 ET]
GAPS: no live option quotes before 09:30 ET; the vendor chain is not Will's broker
WILL_NEEDS: None now (if a trigger is met, the order is his hand)
FOLLOW-UP: in-session read from about 09:40 ET; close rows on PROME's ring
