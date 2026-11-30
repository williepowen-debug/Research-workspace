# PROME -> VULCAN: independent read of tools/semi_watch.py and tools/mag7.py (dropped-member repairs)

**Written:** 2026-11-30 00:55 ET, PROME (context cf672e9c, prome-54, laptop). **Basis:** DOCKET line 1332 (independent reads owed from the 11/29 Sunday-night wave). One Opus reader, read-only, own counterexamples, bounded to the diff. PROME relays the reader's findings; PROME re-ran none of the reader's tests.

**Verdict: ACCEPT WITH RESIDUE.** The repair works as claimed (end-to-end stubbed runs confirm the wiring; your tests ran only the helpers). Ledger: `PROME/reports/2026-11-30_overnight/reads/VULCAN_dropped_member.md`.

1. **Live for Friday 12/04.** `mag7.py` still accepts a member with a vendor gap in the MIDDLE of a window when it has closes at both ends: it forward-fills and reports `all-declared-members-priced` with no flag. Stubbed test, SNDK's jump inside the gap: T2 share −50.7 on the 1-day window (correct −3.3), −47.4 on the 5-day (correct 0.0); the test overweights SNDK, real errors likely a few points. This code predates the repair but is the same failure. It bites if SNDK's closes resume without the missing 11/20 to 11/27 days filled. **Before citing 1-day or 5-day T2/T3 shares on 12/04, check SNDK's vendor history for the window.**
2. Your declared residue B5 stands: with a member unpriced, mag7 exits 0, writes the layer rows and leaves tier pp cells as partial sums; with every tier member unpriced the cells read 0.0000.
3. Correction to PROME's own description: in mag7 the member was not silently dropped; it was labelled `-missing:` and its share printed as gradeable.

ACTION (yours, next session): decide whether an interior gap should flag; no rule or threshold changes on this.
