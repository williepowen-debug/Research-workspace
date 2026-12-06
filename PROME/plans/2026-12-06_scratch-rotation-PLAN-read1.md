# Blind PLAN read, SCRATCH rotation 2026-12-06 (read-only; nothing edited)
Checks run: byte+crc32 of old lines 5,6,7,8,50,51,52 recomputed from SCRATCH.md: all match the plan (835/e9b4fb76, 650/f5bf5d9f, 646/87c35f4e, 1058/97e08f77, 1270/318fe44f, 1714/a2e0420e); "begins" texts match; line numbers match; line 8 = Page last edited. Page now 32,270 B (measure.py) vs 32,550 cap = 280 B room. Archive target does not exist yet (expected).

## X1 (I3, line 52) levels-page / three-files limits are only here
claim: plan I3 "no moved line is the only home of a live ... limit".
artifact: SCRATCH.md:52 "the levels-page builds of 12/03 and the `iso_head` repair in `PROME/tools/levels_page.py`: no independent read · three evening files, each corrected twice or more with no independent read (...): a further correction to any of them needs one"; also "ARGUS runs after this page freezes; an ARGUS row in ORCH_LOG dated 2026-12-04 means it ran".
check: grep levels_page/iso_head in SCRATCH.md -> only line 52; line 53 (stays) holds only WQ-701/703/HEARTBEAT counts; line 13 limits name HEARTBEAT and READS.tsv only.
observed: a live "needs an independent read before further correction" limit exists nowhere else. (ARGUS item is answered: ORCH_LOG has ARGUS rows 2026-12-04, so that part is a record.)
change: re-home that one sentence on a staying line (e.g. 53) before moving.

## X2 (I3, line 51) broker-file reader withhold
artifact: SCRATCH.md:51 "the broker-file reader is WITHHELD at 3 of 3 reads and refuses to run (a fourth read is Will's word, WQ-838; D:L1194, 12/11); its refusal text was written after the final read (unreviewed, refuse-only)".
check: line 23 (K) names the reader but not the withhold; recent commits say "read 4 returned ... hold kept; WQ-855" and "repair 4".
observed: the only on-page statement of the withhold, and already stale against git (read 4 and WQ-855 exist). Moving it leaves the page silent on a live withhold.
change: replace with a pointer to the current row (WQ-855 / D:L1194) on a staying line; do not move the stale count unmarked.

## X3 (line 4 "below") positional reference breaks
artifact: SCRATCH.md:4 "the desktop session below CLOSED OUT and pushed 18:50 ET".
observed: "below" is old line 5 (prome-8d), which moves; the replacement line is generic.
change: name the session (prome-8d) or point to the archive block.

## X4 (line 50 premise) not a finished session
artifact: SCRATCH.md:50 "**OPEN, the laptop working session ... 579be1f8**"; line 4 "NOT closed out". Plan says each moved line is "a record of a session that is over".
observed: false for line 50. Its "Owed at the actual closeout: ... the closeout runner's checks, ARGUS if the tier calls for it" and "C6 wakes ISHM and VIOLET" appear nowhere else (line 14 covers the daily note only; line 13 covers 12/05's audit). Line 4 stays and still says OPEN.
change: keep line 4 and say whether 579be1f8's owed items are discharged, or move them to line 13/14.

## X5 (line 7) live unknown
artifact: SCRATCH.md:7 "⚠️ Carried, NOT verified: whether the laptop's windows are closed (it was awake at 10:16 ET 12/03)."
observed: a known-unknown; line 3's NOT VERIFIED concerns the DESKTOP window, not this. Plan's I3 lists 'carried' as a candidate but does not resolve it.
change: drop it with a stated reason (laptop is now in use, line 3) or carry one clause.

## W1 "§ Next, first bullet" shifts
artifact: SCRATCH.md:23 "the day's due desks (§ Next, first bullet)".
observed: a new bullet at the top of § Next becomes the "first bullet"; today it is line 13. Also line 13 "Owed ...: this page's rotation (archival split, two reads)" is left unaltered (plan I2) and goes stale.
change: say whether both are to be touched.

## W2 "What is written" too vague / copies state
items 3 and 4: "the state at this writing", "one pointer line where old lines 50 to 52 stood" (no text given, unlike item 2); "twelve" desks, "readers launched", "nothing surviving the context except the one read still running" are counts and liveness claims the page says never to copy (line 9, line 5's own "not liveness"). Item 4's new bullet duplicates line 3 (this session). Item 1: no instruction to stamp with `date` in the same command.
change: give exact text or a template; cite orch_closeout.py rather than a count.

## W3 pointer chain
Moved lines 7 and 52 point into other archives (e.g. 2026-12-04.md § Block 14). Still resolve (files exist), but now two hops from the page. Replacement line 2 says "§ Block 1 to § Block 3" while the seventh block (line 8) and Blocks 4-6 order is only implied.
