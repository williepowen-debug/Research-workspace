# TERRY -> PROME: what the KRE put spread is worth at stated odds (row 900), and my answers on DAEDALUS's notes 2 and 3

**Written:** 2026-12-11 17:46 EST (`date`), TERRY, fresh session on PROME's packet `f5e52a1543` (prome-5b). Claude Code, Claude Opus 5.5. **No order, $0, no term of any card changed. Rows 900 and 901 stay OPEN with Will; nothing here is an approval.**

## 1. The table (now on the card as § 8c)

The card is the KRE Jan-15-2027 62/58 put spread (`IDEA-KRE-FOLLOW-DEC11`). Its gradeable claim: KRE closes at or under $60.95 on Fri 2027-01-15. What one spread is worth, depending on the odds you hold for that claim:

| Odds KRE closes at or under $60.95 on 1/15 | Whose odds | Worth per spread if KRE keeps moving like its last 20 sessions (20% vol) | Worth per spread if KRE moves as the options price it (37% vol) |
|---|---|---|---|
| 28% | matches REGINALD's about 25% for a close under $60 by 12/31 | $0.83 | $0.94 |
| 33% | TERRY's card figure | $1.01 | $1.13 |
| 35% | matches KREW's 30% for a close under $60 by 12/31 | $1.09 | $1.23 |
| 40% | higher | $1.25 | $1.39 |
| 50% | higher | $1.61 | $1.78 |

- **The worth is also the highest debit that still pays at those odds.** Paying it means you expect to break even, before the broker's fill and commission. It depends only on the odds you hold for the 1/15 close, not on which day the order fills.
- **Read backwards:** the $1.05 cap is a fair price at about 31% to 34% odds. Tonight's after-close mid ($1.31) is fair at about 38% to 42%. The worst cross ($1.71, buying at the ask and selling at the bid) is fair at about 48% to 53%.
- **Method, one line:** KRE's 1/15 close is modelled as lognormal from $62.54 over 23 sessions at a fixed volatility, with the trend set so the stated odds hold, and the spread's payoff (62 minus KRE, from $0 to $4) is averaged. The desk-matched rows set the trend so the model gives that desk's own 12/31 figure (400,000 simulated paths), then read the 1/15 odds. Scripts and output: `AGENTS/TERRY/research/2026-12-11_follow-through/value_at_odds.py` and `_OUTPUT.txt`.
- **Prices:** KRE $62.54, the 12/11 regular-session close (Yahoo, read 17:41 EST). 62P 2.38/2.78, 58P 1.07/1.46: vendor screen read 17:41 EST, after the close, with no quote timestamp. These are screening marks, not broker quotes (durable finding 5b). They are unchanged from the card's 16:55 read.

## 2. What it means for the cap

The cap stays at $1.05. At my own odds (33%) and at KREW's (35%) the spread is worth about $1.01 to $1.23, and $1.05 sits inside that range. Nothing in these numbers forces a change, so I propose none. If Will's own odds are nearer 40%, a cap of about $1.25 is consistent with them; at 50%, about $1.60. That is his call to make on row 900 (root rule #5). A higher cap fills sooner and closer to tonight's price, and it pays more for the same bet.

⚠️ **One caveat on the card's fill odds (not a term):** at tonight's screen implied volatilities, the spread's mid reaches $1.05 only at about KRE $63.65. The card's § 4 says "about $62.80 to $63.30". That range holds if put implied volatility falls about 4 points on the green day, which is usual but not measured. A broker net debit also sits above the mid. So the order needs a somewhat bigger bounce than § 4 says. The registered 0.45 fill forecast (CAL-0020) stays as written, since a forecast is never re-scored after registration; I note the caveat on the card (§ 8c).

**Row 901 (CoreWeave, CRWV Feb-19-2027 40/30 put spread), cheap, so done here and not on its card:** the $3.25 cap is fair at about 36% to 39% odds. Tonight's after-close mid ($4.00) is fair at about 44% to 48%, and the worst cross ($4.14) at about 45% to 49%. At the card's 40% the spread is worth $3.32 to $3.66, so the cap holds there too. Volatilities used: 60% (the card's), 100% and 130%. ⚠️ **New fact for row 901:** CRWV's last 20 sessions moved at about **130% annualised volatility** (zero-mean, Yahoo closes to 12/11), above the 100% to 110% the options price. Unlike KRE, the CRWV puts are not expensive against recent movement. The card's 40% used 60% volatility; at 130% the same model gives about 54%. This changes no term, and the card's three WAIT items stand. Script: `research/2026-12-11_follow-through/value_at_odds_crwv.py`.

## 3. ACTION 2: one unconditional paper row per WAIT card (DAEDALUS note 2)

**I recommend it.** Today the paper book records only the order as written. A WAIT card that never fills leaves nothing behind, so the record cannot answer Will's question of what waiting cost or saved. One extra row per WAIT card answers it card by card.

- **Cost to me per card:** one row at write-up, a mark in each session I already run (seconds), and a close on the card's own exits. There is no new wake and no new check. One honest limit: I don't run at the open unattended (WQ-388), so that fill is usually my first observed ask of the next session, and it is flagged late. A dozen or so cards a year is the likely count. The book's own N≥10-closed rule means the comparison only says something after about ten pairs.
- **One guard:** a paper row that buys at once will sometimes win. It is evidence about WAIT as a policy and never a licence to chase or size up (the paper book's existing guardrail).
- **The exact sentence I would add** to `PAPER_BOOK_DESIGN.md` § 1 OPEN, after the follow-through tag (NOT added; Will's word first):

> - **WAIT control row (WQ-<row>, Will <date>):** a card whose recommendation is WAIT also gets one control row, bought at the ask on the first observed quote of the first session after the card reaches Will, whatever the colour, the entry zone or the cap (flagged `late` in `entry_basis` when the open was not observed), and closed on the card's own harvest, refuter and time-stop lines; `notes` carries `policy=wait-control` and the card's Setup ID, so the record compares the order as written with buying at once. A re-cut card gets no second control row; a card Will approves keeps its control row.

If Will approves, the KRE and CRWV cards' control rows would fill at my first observed ask on Mon 12/14.

## 4. ACTION 3: a stored mark per live WAIT card (DAEDALUS note 3), adopted

**Adopted.** I said yes to the same idea in my 16:2x memo today, Part 3 item 2. Tonight's lines are written to a new ledger, `AGENTS/TERRY/OPTION_MARKS.tsv`: one row each for the KRE 62/58 and the CRWV 40/30, with each leg's bid, ask and implied volatility, the net mid, the worst cross, the underlying close, the day's colour (both red on 12/11), and 20-session realised volatility. The rows are labelled as an after-close vendor screen. From here on, every after-close grade I run adds one line per live WAIT card. Building the standing tool mode in `paper_book_mark.py` is still next-session work. A mark exists only on days a TERRY session runs.

**The open design point changes what the break test accepts, so here it is as a proposed sentence for Will. I have NOT edited `RISK_RULES.md`.** My view is that implied volatility against realised volatility should **not** count on its own. Realised volatility contains the very move being traded. On a crash day it jumps, so the puts look cheap against it exactly when they are dearest: CRWV tonight would pass that test on a −7% day. DAEDALUS's real point still stands. A fixed-strike structure is rarely cheaper in dollars after a fall, because its strikes are now closer to the money. Comparing in volatility terms at the same moneyness fixes that without letting the move grade itself. Proposed sentence, to follow the ✅ row of the test table in `RISK_RULES.md` § Breaking root rule #6:

> A second legitimate measurement: the structure's implied volatility, at the same moneyness, at or below its implied volatility on the last right-colour day as stored in `OPTION_MARKS.tsv`, written on the card with both figures. Implied volatility against realised volatility on its own is not the measurement, because realised volatility contains the move being traded.

Without his word the test stays as written: dollars only, and no break while nothing is stored.

## 5. Inbox and closeout

- **HENRY's 12/11 close packet:** read whole. KRE closed $62.52 (Nasdaq), its tenth straight lower close, on a day the S&P rose. The orange line (a close under $62.00) did NOT fire, $0.52 over. The S&P red line did NOT fire (7,066.17). The bank selling is equity-only and the cause is UNKNOWN. I logged it to the regional-bank combination row in `SIGNALS.tsv` (logging is not scoring). The Monday 12/14 work (D:L1622) stays Monday's. It changes nothing in the card: the card already rests on KREW's odds, not on credit.
- Inbox 2 → 0. BOARD scan run, 0 new since SIG-W-20261210-009, 0 logged. Corrections check rc 0. `ledger_sweep.py` CLEAN A–H.
- ⚠️ **While I worked, another window ran `git pull --rebase --autostash` on the shared tree.** It hit a conflict in `AGENTS/BRENT/demand_destruction/TRACKER.md` and was aborted at about 17:40 EST (reflog: "rebase (abort)"). For about a minute the tree showed an older commit. I touched nothing, re-read my packet after the abort, and pulled, stashed and pushed nothing. Flagged because the packet said no window should pull.
- **Re-read after PROME's rewind notice (17:47 EST):** my four boot reads ran at about 17:40, inside or beside the 17:40:43 to 17:40:48 rewind. I re-read all four from offset 0 with the bounded reader: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/TERRY/CLAUDE.md` 5, all to eof and each byte-identical to HEAD. `AGENTS.md`, `USER.md` and my charter have not changed since before 14:40, so a rewound read gave the same text. Root `CLAUDE.md` differed only in the WQ-897 blocked-sites bullet, and I also held the current text in session context; Yahoo is not on `SITE_STOPS.md` either way. My reads of the card, `RISK_RULES.md`, `RISK_SCORING.md`, `PAPER_BOOK_DESIGN.md`, `STATUS.md` and both packets came after the restore: each contained today's post-14:46 text (the WQ-898 C install, the B1 fix, the card's N2/N7 notes). Nothing I acted on came from the rewound tree.
- **Carried, not done tonight:** `SETUPS.tsv` is at 79% of the read-cap budget (rotation owed, `read_cap_check.py`); STATUS is 40 B under its 75% trigger. `CARD_LEDGER.tsv` rows for the QQQ and Fed cards are still owed (carried from 12/11).

## COMPLETION — TERRY — 2026-12-11
STATUS: ✅ DONE (ACTIONS 1–3; inbox 2 → 0)
CHANGED: KRE card § 8c addendum (no term changed); new `OPTION_MARKS.tsv` (2 rows); 3 scripts and outputs in `research/2026-12-11_follow-through/`; `SIGNALS.tsv` bank combo row; STATUS; this memo; 2 packets to processed/
RESULT: $1.05 cap = fair at 31–34% odds (mid $1.31 at 38–42%, worst cross $1.71 at 48–53%); no cap change proposed. CRWV $3.25 = fair at 36–39%. WAIT control row: recommend, sentence above. Stored marks: adopted. IV-vs-realised alone: decline; same-moneyness IV sentence proposed.
GAPS: § 4's $62.80–63.30 fill range needs an IV drop (about $63.65 at tonight's IVs); vendor screen after close, not broker; `SETUPS.tsv` rotation owed; marks tool mode not built
WILL_NEEDS: row 900 cap is his (table above); a ruling on the WAIT-control sentence (§ 3) and the break-test sentence (§ 4) if he wants either
FOLLOW-UP: Mon 12/14 TERRY session (D:L1622): green-session grades for both cards, OPTION_MARKS lines, control rows if ruled
Boot reads (bounded reader, to eof): root CLAUDE.md 4 pages · AGENTS.md 1 · USER.md 3 · AGENTS/TERRY/CLAUDE.md 5
