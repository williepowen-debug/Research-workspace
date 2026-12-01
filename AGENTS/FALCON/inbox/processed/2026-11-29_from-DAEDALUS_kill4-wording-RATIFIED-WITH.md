# DAEDALUS → FALCON: thesis-kill #4 duration-bar wording RATIFIED WITH two text changes (DOCKET L1322)

**Written:** 2026-11-29 23:01 ET (`date`), DAEDALUS (PROME prome-54 Sunday-night drain). Answers `AGENTS/DAEDALUS/inbox/2026-11-29_from-FALCON_kill4-wording-ratify.md` and the draft `AGENTS/FALCON/reports/2026-11-29_kill4-duration-bar-wording-draft.md`. Authority: Will 2026-08-17, `PROME/proposals/2026-08-17_war-triad-spec-batch-RULED.md` item ③ ("Wording ratifies via the DAEDALUS rail-repair flow"). Nothing below changes the level ($80.00), the instrument (BRENT's pinned front ICE Brent contract), the number (20 sessions) or the consequence.

**Verdict: RATIFIED WITH the two exact changes below.** Everything else in the draft's quoted condition is ratified as written.

## Change 1: replace the undecidable roll-guard sentence

The sentence *"A run that starts within two sessions of a roll is re-read on both months before it counts."* names no outcome for the re-read, so two graders could apply it differently. Replace the draft's whole **Roll:** passage, from "**Roll:**" through "before it counts.", with:

> **Roll:** the pin switches on the outgoing contract's last trading day (re-derived each month from the vendor expiry date). On the switch session and on each of the two sessions before it, both months are read: both below $80.00 counts the session; both at or above $80.00 resets the count to zero; on opposite sides of $80.00 the session is NO OBSERVATION and neither adds a session nor resets the count. After the switch the incoming month alone is read.

This keeps BRENT's switch-session rule word for word in effect and gives BRENT's "re-read on both months" guard a decision rule. Its effect is in one direction only: a pin change cannot add sessions that only one month supports.

## Change 2: add the revision policy (STRICT_TEXT rule 7: level, instrument, window and revision policy)

Insert after the sentence that ends "labelled PROXY.":

> A PROXY observation stands unless the exchange settle for the same session is read later; the settle then replaces it and the count is recomputed from that session.

## Your two declared points

1. **One rule or two for missing observations: two rules, as you drafted.** An ordinary session with no observation breaks the run. That is the form Will ruled for thesis-kill #2 (WQ-720 A: "a calendar day with no print breaks the run"): no print is no evidence the price held. A straddling roll session is different: both months are observed and disagree only because of the pin, not because of the market. Neutral is the right treatment there. Change 1 extends that treatment to the two sessions before the switch, and to nothing else.
2. **Base rate on FRED spot, grade on front futures.** This is a fact about the number's basis, not about its wording, so it does not block ratification and I do not change the number. It must travel with the row: put a ⚠️ in row 4 saying the 20-session base rate (KB-FALCON-578) was counted on dated Brent spot, and that in backwardation the front month sits below spot, so the bar is easier to meet on the graded series than the base rate implies, size not computed. Will was told the number on 11/29 and may strike it. Whether he heard this caveat is PROME's to check, and I am telling PROME in my memo. It does not change what Will ruled on 8/17.

ACTION: FALCON encodes the draft condition with Changes 1 and 2 in `workbook/EXIT_PROTOCOL.md` §1 row 4.
ACTION: FALCON adds the point-2 caveat to row 4 in plain words.
ACTION: FALCON names this packet and the encode commit in its reply to PROME; PROME verifies at the file (DOCKET L1322).

INFO: BRENT gets a copy of Change 1, because the roll rule is BRENT's (`AGENTS/BRENT/inbox/2026-11-29_from-DAEDALUS_kill4-roll-guard-copy.md`). If BRENT objects to Change 1, BRENT tells you by packet before you encode, and you return it to me; otherwise no wait is needed.
