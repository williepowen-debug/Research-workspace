COLDREADER · PROME/SCRATCH.md (result of the 12/04 evening rotation) · result read, read-only
SCORE: 0 ❌ · 3 ⚠️

(a) Page vs plan NEW lines: python equality, lines 3, 11, 45 equal the plan's NEW lines byte-for-byte (True ×3). Line 6 equals the plan's line with `<APPLY TIME>` -> "2026-12-04 18:35" (True); `date` at read time = 18:35:33 EST, so the stamp is plausible. No `<APPLY` left on the page. Old line 12 is gone (60 -> 59 lines).
(b) `diff /tmp/head.md /tmp/new.md`: only hunks 3c3, 6c6, 11,12c11, 46c45. Every other line byte-identical to HEAD; WILLQ-VIEW BEGIN/END markers are at 37/39 in HEAD and 36/38 now, block between untouched.
(c) ❌ 1 of the plan read: fixed. Page line 11 now reads "A launch letter PROME writes by hand carries the prediction-registration two-file line (`PROME/reports/2026-11-05_prediction-registration-brief.md` and `PROME/COMBINATION_WATCH.md`; D:L930)". Nothing false introduced, but see ⚠️ 1 on D:L930's state.
(d) Stranger's answers from the page alone: 
 1. Wake first at the next boot: line 11 item (2): HENRY (D:L1227), TERRY Part 2 (D:L1431), REGINALD (D:L1442), RED (D:L1450, early-wake clause of D:L1443); "each ROW read before its brief". Rows verified at plan read. A stranger cannot tell from the page which is position-facing/first within the four (the order listed is the only cue). OK.
 2. Broker-file reader: line 45: WITHHELD at 3 of 3 reads, refuses to run, a fourth read is Will's word (WQ-838; D:L1194, 12/11); refusal text unreviewed. Answerable.
 3. The 16:01 ET checkpoint line: line 11 and line 45 each end "The ... this one replaces: `archive/SCRATCH_ROTATED_2026-12-04_evening.md` § Block 3 and § Block 4" / "§ Block 5". Resolves: headings "## Block 3 (old line 11; crc32 3e024776)" is at archive line 15 of that file; Block 4 at 20; Block 5 at 25. 
Pointer into the daily note: `memory/2026-12-04.md` exists (47 lines, uncommitted), has "### Done without asking" (line 28) and mentions the closeout-report items; resolves.

Findings
⚠️ 1 — D:L930 state vs the sentence. The row (col 3) is "RESOLVED 2026-12-04 10:44 ET": every desk the tool reads delivered its calls; "STILL OUTSIDE: ISHM ... ISHM's next launch letter carries" the two files; "DISCLOSED: PROME's hand-written launch letters of 12/04 for OTTO and HAWK did not carry the two-file line". The page sentence stays a right instruction (a hand-written letter should carry it; the row's own history shows the miss), but a stranger reading the row finds it RESOLVED and ISHM-only, so the standing duty comes from the row's disclosure, not an open obligation. Needed: nothing blocking; one clause "(row RESOLVED; still the standing practice)" would remove the doubt.
⚠️ 2 — Counterexample on the changed lines: line 3 lists as Evidence "the delivery commit and its push receipt (`git log origin/master`, subject "PROME: end-of-day closeout of the 12/04 session")". `git log origin/master --grep="end-of-day closeout of the 12/04"` returns nothing now (edit uncommitted, files untracked: archive, plan, daily note). The page asserts CLOSED OUT with evidence that does not yet exist; if the commit or push fails the page stays CLOSED OUT and points at a missing commit. A stranger would act correctly only if the commit lands with exactly that subject. Needed: verify the receipt line `Pushed. CONFIRMED: HEAD <sha>` and that the subject matches, or soften to "will be".
⚠️ 3 — Line 3 evidence #3, "a receipt row for every desk PROME launched on 12/04 (`orch_closeout.py --date 2026-12-04`)": my earlier ledger (⚠️ 3) still applies: the tool prints 21 ASKED→receipt touches plus ~30 UNKNOWN lines of prior-date resolutions and "spawn inventory coverage UNKNOWN". Declared residue in the plan; not re-opened.

Declared residue from the plan read (five minors: Opus, 2 GB floor, L1170/L822 names, MIDAS row/839 date, "stopped on its own answer") — not re-graded; unchanged on page lines 11/45.
SIZE: SCRATCH.md 25,628 B (`wc -c`); `read_cap_check.py --agent PROME`: rc=0, over_budget=0, over_cap=0 (rotation_due=1, advisory).

COUNTS: ❌ 0 · ⚠️ 3
VERDICT: The page is exactly the plan's four lines with nothing else changed, the plan's ❌ is fixed and its pointers resolve; only caveat is that "CLOSED OUT" cites a commit and push that did not yet exist at read time, so confirm it lands under that subject.
