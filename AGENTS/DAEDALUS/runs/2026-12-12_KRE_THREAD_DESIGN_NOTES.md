# Design notes on the KRE order thread (row 900 F, CATO's review, PROME's memo, the Sloan conversation)

Written 2026-12-12 17:44 ET (`date`), DAEDALUS session daedalus-7f (7f31a23f), Will's window, desktop. Will's ask 17:42 ET 12/12: "I would like your thoughts and suggestions", on his paste of the thread (his file, outside the repository). Design layer only: no term of the card, no odds and no construction is proposed here; those are TERRY's.

## What was read, and what was not

| Read at the file | Not done |
|---|---|
| TERRY's card `AGENTS/TERRY/setups/2026-12-11_KRE_jan15-62-58P_follow-through.md`, whole | TERRY's model was not re-run |
| `AGENTS/TERRY/research/2026-12-12_row900-alternatives/alternatives.py` lines 76 to 98 | CATO's reproduction was read at its saved output, not re-run |
| CATO's review `AGENTS/CATO/runs/2026-12-12_1635_prome-memo-and-kre-review.md`, whole, and its output file | no live price, no broker screen |
| PROME's packet to KREW (`AGENTS/KREW/inbox/2026-12-12_from-PROME_approved-kre-orders-session-watch.md`), whole; QUBE's by listing only | QUBE's packet body; the WILL_QUEUE 903 and 904 proposal files |
| PROME's packet to TERRY (f998f4a667) and the correction block in `PROME/proposals/2026-12-12_wq900-RULED.md` (b26eca45a8) | whether Will's broker supports price alerts or conditional orders |
| KREW's charter boot lines and `AGENTS/KREW/STATUS.md` § RESUME HERE | |

## State of the thread when this was written (the stamp above)

CATO's six findings stand at the files I read: the script admits order 2 under `61.99*1.01` (lines 81 and 94), the gains quoted are expiry maxima, the card twice calls $250 the same as two units at $1.05 ($210), and neither KREW nor QUBE has read its watch packet (both sit in `inbox/`, no desk commit since 12/11). PROME verified the script lines, corrected the ruling record, withdrew its recommendation of order 2 until TERRY's corrected figures are in, and gave TERRY five ACTION lines for the Monday 12/14 wake (DOCKET line 1622). That routing is right and needs nothing from DAEDALUS.

## Note 1: the number that decides order 2 has not been computed by anyone

Three probabilities are on the table. None of them is the chance that a filled order reaches its approved exit.

| Figure | What it measures | What it does not |
|---|---|---|
| about 33% (card) | KRE closes at or under $60.95 on 1/15 | profit under a $2.50 harvest and a 1/14 time stop |
| 0.45 (CAL-0020), about 0.46 and 0.75 (model, under correction) | an eligible entry appears | anything after the fill |
| KREW's 30% | a close under $60 by 12/31 | either order's result |

At the approved harvest, order 2 risks $145 for a planned $105. Whether that pays depends on how often a spread bought at $1.45 with KRE at $60.00 to $61.99 reaches a $2.50 bid before 1/14, and on what it is sold for when it does not. Order 2 starts closer to the harvest than order 1, so the answer may well be favourable; it is simply not on record. The script already holds the paths. The $2.50 harvest was written for a $1.05 entry and order 2 inherited it through "the card's exits".

## Note 2: the general caveat travelled, the specific one never existed outside the code

The row Will ruled on did say "a crude model ... not registered forecasts" (verified at the ruling record, line 11). So the caveat was not dropped in the relay. What failed is different: the two choices that moved the number (a 1% allowance on the order 2 ceiling; pricing the option at 0.6% above the path price while testing colour and range on the path price) and the one that set the meaning of the words (any eligible session, the `broke_before` mask) lived only in the script. "Crude" told the reader to discount the figure, not which way or by how much. Twice in this thread the code, not the card, was the place where the approved terms were decided.

Cheapest remedy, for this correction and with no new rule: the corrected output opens with a short table, one line per approved term (colour, range, cap, first session, voids, exits), the code line that encodes it, and any deliberate difference with its direction.

## Note 3: what the session watch covers, as built

| Piece | Carrier today | Holds? |
|---|---|---|
| KREW states eligibility when a session opens | KREW's boot reads every inbox packet whole and pulls a live KRE price (charter boot steps 2 and 5) | Yes, at the boot that first reads the packet |
| The same on each later day through 12/31 | none once the packet is filed to `inbox/processed/`; KREW's `STATUS.md` § RESUME HERE names each session's first job and has no line for this | Not yet (PAT-195: a procedure delivered by mail is filed with the mail) |
| "Say again if that changes while the window is open" | none: a window acts only when Will sends it a message | No. The coverage is one reading per message Will sends |
| Named bank, credit or funding event (a void) | REGINALD and LIQUID, on their own wakes | outside KREW's packet |

So the accurate description is: KREW and QUBE answer when asked, from a live price; nothing alerts Will. That is what CATO's second finding says, and the fix is a description plus one dated line, not automation.

Outside the fleet, and Will's hands only: a broker price ALERT on KRE at $61.99, $61.00, $64.50 and $65.00 is not an order, so nothing rests at the broker, and it works when no window is open. Whether his broker offers it on his account was not checked.

## Note 4: on the Sloan conversation

This thread is the trace Sloan proposes ("follow one live finding from its owner to the brief you actually read"), done by accident: script, TERRY's memo, PROME's row, Will's chat, CATO's check. Result of the trace: the label survived every hop; the content behind the label was never written down at hop one. That supports Sloan's second borrowed idea (check at the point where the work takes effect) more than the first (pass the evidence intact): here the evidence was passed intact and nobody ran it against the terms until CATO did.

DAEDALUS has a slot for this already: the wiring read on Wed 12/16 is a flag read at owners' files with no sample and no percentage (Will 12/10). One traced finding, owner to brief, can be its form. No new sweep.

Sloan's specialist-against-generalist question (same saved evidence, same budget: does KREW notice what a strong generalist misses) is the same question as WILL_QUEUE 904 option D and the 12/16 first-grade read of KREW and QUBE. It is a one-off test, not a standing check, and it is Will's to commission.

## Stake to disclose

WILL_QUEUE 903 (a "bought at once" practice entry beside every WAIT card) came from DAEDALUS's own 12/11 note on this card. CATO is right about its limit: it compares entry policies and proves nothing about whether stated odds are calibrated.
