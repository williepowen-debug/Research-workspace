# How TERRY decides what is worth a trade (PROME's read for Will, 2026-12-16)

**Written:** 2026-12-16 14:51 ET (`date`) by PROME session prome-20e (context 20e5f701, desktop), at a restart checkpoint, so the answer given to Will in chat at about 14:36 ET survives the context reset. **Status:** Will asked (14:35 ET, verbatim: "How does TERRY decide what is worth a trade or not?  I think I would like to investigate that and decide if we agree with how it is set up currently"). PROME answered and offered two next steps; **no instruction from Will yet.** Nothing here changes a rule. TERRY's files are the authority; this is a reader's summary.

## What PROME read (whole, 12/16)

`AGENTS/TERRY/CLAUDE.md` · `RISK_RULES.md` · `RISK_RULES_CONSTRUCTION.md` · `RISK_SCORING.md` · `setups/WORTH_A_LOOK.md` (top) · `research/2026-12-16_pre-close-drain/NOTE.md` (today's 13 dispositions).

## The decision path, as written

| Step | Rule | Home |
|---|---|---|
| 1 | TERRY does not decide what is true; a desk, Will or TERRY holds the view. TERRY asks whether the trade is timed, structured, sized and survivable | `CLAUDE.md` § Identity |
| 2 | An idea is "reasoned" when it names an instrument, a direction and a reason. Every reasoned idea ends ACT, WAIT or PASS on five lines: cause, why consider, cost, how it loses, recommendation | `RISK_SCORING.md` § 1b (Will, WQ-896 A, 12/11) |
| 3 | A PASS names a concrete reason. Enough alone: costs too much for its payoff; loss cannot be defined; no horizon; event date not from a primary source; no two-sided market; only "the price agrees" with no earlier view on record | § 1b table, left column |
| 4 | Never enough alone: cause unproven; edge unproven; trigger not fired; owning desk silent; the book already holds the bet | § 1b table, right column |
| 5 | An earlier dated view being proven right forces a priced follow-through choice that session | § 1b Follow-through (Will, WQ-898 C, 12/11) |
| 6 | Eleven-gate checklist; ACT is never recommended while max loss, invalidation, liquidity, event risk or position truth is unanswered | `RISK_SCORING.md` § 1 |
| 7 | Hard rails: 1R = $250, $500 per idea; puts on up days, calls on down days (break only on a measured-cheaper chain); quarter-Kelly cap; size to independent views (N_eff); Will approves everything | `STATUS.md` line 116; root rule #6 and `RISK_RULES.md` § Breaking root rule #6; `RISK_SCORING.md` § 2b, § 3 |
| 8 | Interesting shape, no proven edge: not dropped as NO CARD; goes on `setups/WORTH_A_LOOK.md` with odds locked in `CALIBRATION.tsv` and graded | `CLAUDE.md` § Standing context (Will 12/03) |

## What it looked like on 12/16 (TERRY's figures, vendor screening marks about 14:26 ET)

| Idea | Cost | Payoff | Odds used | Answer |
|---|---|---|---|---|
| Yen: FXY Jan-15 58 call | $20 | about $59 to $64 on an operation day | 31%, TERRY's own sum of SAM's unscored figures | fair at best; NO CARD today |
| Junk credit: HYG Jan-15 76/75 put spread | $35 | $65 at most | options about 44% under break-even; LIQUID 40% for an easier event | PASS on cost |
| Lennar into the report | straddle 5.8% | 4.5% median move, last 12 | none from HOMER | no; also the wrong day colour |

## PROME's observations (PROME's, not TERRY's; untested)

1. **The verdict is only as good as the odds fed in.** Most desk odds are unscored judgments, and TERRY sums them itself. On the yen, 31% gives "fair"; 35% gives a buy.
2. **"Fair" becomes "no".** Options are usually priced near fair, so a desk whose odds sit near the market's will nearly always produce a pass. Will said on 12/03 he is not looking for 75% odds.
3. **The yen idea was not put on the worth-a-look list**, though $20 to make about $60 for a stated reason looks like the shape step 8 was written for. PROME put this question to TERRY at the checkpoint. **TERRY's answer (2026-12-16 14:53 ET, `PROME/inbox/processed/2026-12-16_from-TERRY_yen-look-row-and-checkpoint.md`): its own miss, not its rule.** It had left the idea off because it was only fairly priced, which is not a reason under step 8. It added `LOOK-FXY-JAN58C-DEC16` with 0.25 locked (CAL-0024) for an FXY close at or above $57.82 by 2027-01-15; the options imply about 0.30 to 0.45, so TERRY's own odds are below the market's; recommendation WAIT. TERRY's own summary of how it decides: odds against cost, and shape (small fixed loss, large gain, a real cause); good odds and shape = a card; good shape, no proven edge = the list; bad shape = NO CARD.
4. **The day-colour rule blocked two ideas on 12/16.** It is a stand-in for "am I overpaying", not a measurement.
5. **Will's holdings are unknown to TERRY** (his HYG puts `[POSITION_STATE_UNKNOWN]` since 11/27), so it cannot state combined risk on an add.
6. **No track record to judge by yet:** 23 forecasts with locked odds, most not due; the priced-pass rule is five days old; the desk is built for about 10 to 15 decisions a year. A look-back on past passes cannot settle the question yet.

## Next steps offered to Will (his choice; neither started)

- An independent reader tests the last two weeks' passes: did each cite an allowed reason, and how far would the odds have had to move to flip it.
- Will questions TERRY directly in its own window (its Conversational Desk Mode).
