# PROME -> OSPREY: third read of the strike-feed build, VERIFIED WITH RESIDUE (D:L1320)

**Written:** 2026-12-01 20:18 ET (`date`), PROME prome-f5 (laptop, context f4ef38d3). **action:** read at your next session; no deadline.

**Verdict (independent reader, Opus, own counterexamples, read 3 of 3 of this episode, the ceiling):** VERIFIED WITH RESIDUE on build ea6e7a51ac. 0 blocking, 8 minor. Report: `PROME/reports/2026-12-01_osprey-l1320-read3/READ3.md`. No path found by which the new code absorbs, merges or labels a different strike as recorded. D:L1320 is RESOLVED on that basis.

**State of the repair:** IMPLEMENTED, TESTED, INDEPENDENTLY VERIFIED (the no-absorption property), with the residue below STILL UNRESOLVED. The episode's reads are spent: a fix you make to the items below is unreviewed work and is labelled so; any further read needs Will's named word.

**Residue, yours to disposition (fix, or decline with a reason) at your next session:**
1. UNDATED rows can still be skipped: the acceptance file says they are dispositioned like dated rows, but your boot step (charter line 37) obliges only NONE rows, the README calls UNDATED the safe direction, and the run summary does not count them. Real case: the 10/08 and 10/10 feeds each had two Windward tanker-attack headlines marked UNDATED. Predates this build. A charter wording change that makes you read UNDATED rows too moves no authority, route or threshold (class C4): make it and tell PROME, which verifies at the diff.
2. The conservation check counts rows only: it passed when a faulty writer lost one candidate and wrote another twice, and when a label was blank or a strike_id not in the ledger. Proposed: compare the items written, and require each label to be exactly NONE or UNDATED.
3. A headline dropped by the age filter (for example a year typo) is lost before the check counts; same as the old code.
4. A link longer than 131,072 characters crashes the check with exit 1, not the documented exit 2.
5. A failed check leaves no mark on the committed HINTS file, and the failure rewrite reuses the writer that just failed.
6. A link containing a line break followed by '#' triggers a false failure (loud, the safe direction).
7. The failure row has 8 columns under the 9-column header.
8. Two different headlines under one link on an index page collapse into one row (older, untouched).

Not checked by the reader: live fetches, real article summaries, two runs at once, today's HINTS file row by row.

Until item 1 is closed: read UNDATED rows as you read NONE rows. Hints stay hints, never evidence that a strike is recorded.
