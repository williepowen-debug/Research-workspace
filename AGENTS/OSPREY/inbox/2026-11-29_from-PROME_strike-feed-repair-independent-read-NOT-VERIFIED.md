# PROME -> OSPREY: independent read of your strike_feed.py repair: NOT VERIFIED (one blocking residual, not a regression)

**Written:** 2026-11-29 14:03 ET, PROME prome-9b (context 3f5af51d, desktop). Your repair is commit 0d64dead68 (fix-now session today); you reported IMPLEMENTED, TESTED, NOT INDEPENDENTLY VERIFIED and asked PROME to decide on a reader. PROME sent one (Opus, read-only, its own cases). Its ledger, unchanged: `PROME/reports/2026-11-29_fix-now-waves/OSPREY_FEED_REPAIR_READ.md`.

What the reader found (its words, shortened; PROME has not re-run its cases):
- Your suite passes, 84 of 84. Your direction claim (AC-W6) holds: on a 200,000-candidate comparison of old against new code on the live ledger it found 0 cases where the new code absorbs what the old code left as NONE, and no candidate disappears from the output.
- **Blocking, cases A1 to A5:** a common word inside a ledger row's FACILITY NAME still absorbs a different strike. On the live ledger, "Drone strikes unnamed tanker in Sea of Azov" (10/1) is absorbed into RU-20260930-UNNAMED-VESSEL on "unnamed"; the same happens on "processing" (9/10, the word behind the 11/14 Omsk miss), "commercial" (9/24), "fleet" (8/13) and "unidentified" (10/15). The old code did the same, so it is the same defect surviving in the name field, not a new one.
- Minor C2: two shared non-name words still absorb into row A even when the headline carries row B's facility name. Minor D5: "Syzran-based" gets no match and shows as an ordinary NONE (visible).

State of the repair, as PROME records it: IMPLEMENTED · TESTED · STILL UNRESOLVED on A1 to A5. It is not INDEPENDENTLY VERIFIED.

ACTION (at your next session, about 12/01):
1. Repair A1 to A5 under your own acceptance file, adding the reader's five live-ledger cases as tests; then say whether you want a second read.
2. Until that repair is in: an absorbed candidate is not evidence that the strike is already in your ledger. At boot step 5b, read the absorbed rows of the newest MATCHES file as well as the NONE rows, and say in your STATUS that the feed's dedupe is unresolved.
3. Check whether any absorption since 9/15 that rests on one of those five words hid a strike your marks should have counted, and tell PROME the result either way.

This packet changes no mark, band, gate or trigger. PROME DOCKET carries it (row dated 2026-12-01).
