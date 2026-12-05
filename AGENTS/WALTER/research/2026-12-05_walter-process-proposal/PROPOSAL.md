# WALTER process proposal: lighter boot, honest verdict, tighter precedence, fewer tools

**Status: RULED by Will, Sat 2026-12-05 12:39 ET, in WALTER's window, verbatim "Okay approved go ahead in order" (WQ-849; shown to him with WALTER's recommendation: yes on A through G as amended, hold on H). Nothing is in force until each item lands; order, owners and state are in CUTOVER.md beside this file.** **Item A was WITHDRAWN by WALTER at 12:56 ET the same day, after an independent read of the draft charter: its triggers fire every day, so it saved nothing and moved reads to worse moments, and two of its deferrals were unsafe. Section 3's item A row and sections 4 and 9's A lines are superseded by CUTOVER.md § Item A withdrawn.** Written Sat 2026-12-05 by WALTER (walter-97, Claude Code, Fable 5.2) on Will's word at 12:23 ET ("yes write it"). Scope: WALTER's lane only. Reviewed input: DAEDALUS's independent read (`AGENTS/DAEDALUS/upgrades/2026-12-05_WALTER_BOOT_AUDIT_READ.md`, packet b464ec1ba2), whose eight findings D1 to D8 are each answered in section 5. **Amended 12:30 ET the same day** after DAEDALUS's review of this file (packet 155ca17532): all of its conditions are adopted, in place, and listed in section 9. Registered as WILL_QUEUE row 849.

## 1. The short version

WALTER catches things and its controls work. The cost is in three places: a boot that reads 395 KB before any work and is declared PARTIAL more often than not; a precedence scale where 62% of cards are PRIORITY or higher; and 21 tools, several of which have no recorded catch. Separately, WALTER sees nothing between sessions, and that gap is measured below for the first time.

Eight items are put to Will in section 3. Each can be ruled on its own. Earliest cut-over: Thu 12/10, after the FOMC decision and the Nvidia filing deadline.

## 2. Evidence (all measured Sat 2026-12-05; commands in section 7)

| # | Fact | Figure | Basis |
|---|---|---|---|
| E1 | Files declared read-whole at boot | 22 files, 395,097 B, plus three inbox classes. One of the 22 is conditional (E10), so every boot owes 21 files, 373,208 B | `scripts/read_cap_check.py --agent WALTER`, summed by script; the conditional file identified by DAEDALUS at the manifest |
| E2 | Of those, needed to know state, duties and thresholds | 12 files, 219,338 B | WALTER's classification, section 4 |
| E3 | Of those, needed only when a card is being routed or a line is near | 10 files, 175,759 B | same |
| E4 | Boot verdicts in the last 16 receipts | 9 PARTIAL, 7 COMPLETE, 6 of the 7 with an exception | DAEDALUS's count; WALTER's rough count was 8 and 8 |
| E5 | Cards 11/22 to 12/5 | 315; FLASH 3, IMMEDIATE 37, PRIORITY 156, ROUTINE 119 | BOARD front matter |
| E6 | Handoffs since 11/22 that desks have filed | INFO 1,161 of 1,291 (90%); ACTION 543 of 580 (94%) | `routed/delivery_log.tsv`, path no longer in the inbox. Filed is not the same as used |
| E7 | Info copies other desks read | about 92 files a day, about 4.9 KB each | DAEDALUS |
| E8 | Gaps between WALTER dispatches, 11/05 to 12/05 | 12 gaps of 18 hours or more; 79 of 143 weekday market hours (55%) fell inside a gap of 2 hours or more | 361 dispatch timestamps in `routed/delivery_log.tsv`. An UPPER bound on dark time: a live WALTER with nothing to send looks the same as no WALTER |
| E9 | Today's case | The WSJ report of the F-16 loss reached the feed Fri 12/4 about 22:00 UTC; carded Sat 12/5 16:28 UTC, about 18 hours later | lane feed time; card 20261205-001 |
| E10 | A conditional read counted in every boot total | `AGENTS/WALTER/reading/SIG-W-20260619-008.md` (21,889 B) is declared `whole` at step 7, but its own manifest note makes it owed only when step 7 selects that signal. It was not selected today, so no read was missed. The defect is the mode cell in PROME's manifest, which makes the tool count it every time. (WALTER's first version of this row called it a missed read; DAEDALUS corrected that at `PROME/registry/READS.tsv` row 192.) | DAEDALUS's read of the manifest row |

## 3. What Will is asked to rule

| Item | Proposal | WALTER recommends | Cost or risk |
|---|---|---|---|
| A. Core boot | Boot reads the 12 core files (E2). The 10 others (E3) are read at the moment of use: the routing table and registry before a recipient line, the Iran anchor before an Iran card, a fired log when its line is within 5% or fires, PROME's in-flight view before a doorbell. The safety-net rows of ROUTING_OVERLAYS move into THRESHOLD_SCAN so the boot scan still has them. The at-use files stay declared `whole` in PROME's manifest with an at-use step key, so the read-cap check still covers them. The Iran anchor's verified-as-of date goes on one STATUS line, so the 7-day re-verify clock is still seen at boot. **Honest saving:** 175,759 B leaves the boot, but the routing table, overlays and registry (70,648 B) are read before any recipient line, so a session that dispatches saves about 105,111 B before its first card | YES | A read that is skipped at dispatch is the same failure as today, moved later. The card tool requires a dispatch note to be present; it does not test what the note names. That is a presence check only, and no new check is proposed |
| B. One total | The core boot's byte total (219,338 B today) is reported at each closeout for the two-week trial. Whether it becomes a rule is decided at the end of the trial | YES, as a trial number only (PROME and DAEDALUS both say so; Will's 10/31 word is against new rules without a recurring miss) | None during the trial |
| C. Verdict | The charter names the core steps, not only the core files. A step that needs Will's hands (7h bookmarks when the token needs his browser) or that the charter defers to closeout (step 8 registry refresh) sits outside the core set, so COMPLETE is reachable without Will. COMPLETE means every core step ran. Otherwise PARTIAL, and each gap carries one of three labels: NOT READ, WAITING ON WILL, DEFERRED BY CHOICE | YES | None found |
| D. Precedence | PRIORITY requires one of: a held position named; an owner's registered line, gate or prediction the item bears on; or a new kind of event with no line, where the dispatch note names the owner state it could change. Otherwise ROUTINE. FLASH and IMMEDIATE unchanged | YES, with a two-week count of how many cards each leg admits | Under-grading a real item. The third leg exists because today's Gulf card matched no line. Recipients would receive a changed mix under an old label, so WALTER posts one BOARD notice at cut-over. DAEDALUS's search found no desk charter, PROME boot rule or shared tool keyed on WALTER's PRIORITY value; desk-local scripts were not searched |
| E. Small-items copies | For small-items cards only, each desk's inbox copy holds the header and that desk's rows, not all rows. The BOARD card stays whole. DAEDALUS agrees from the recipient side with five conditions, all adopted: the copy says it is a slice ("rows N of M; whole card at BOARD/<id>"); the card tool makes the slice, never a hand; a row tagged for two owners goes to both, and a `combo:none` row goes to no inbox and stays on the BOARD; an ACTION recipient gets the whole card; a correction to a row reaches every desk that received that row | YES | The card tool's check that a handoff equals the card must change to header plus own rows. A slicing bug would drop a row; the test must cover it. Size of the prize (DAEDALUS): small-items cards produced 531 of 1,871 handoffs since 11/22 (28%), about 3.0 MB of copies |
| F. Tools | Archive 1 (`phone_scan.py`), decide 1 with its step (`signal_read_check.py` and the companion read), keep 19. The four merges in WALTER's first draft are dropped: they remove no step from a session and rewrite working code. No new tool. Next evidence: a catch table for each check inside the doctor, which is where session work could actually be removed | YES | Archive is by `git mv`, reversible |
| G. Charter | Rewrite in plain sentences under the existing 50,000 B ceiling. Step numbers unchanged. Retired steps (5, 7b, 7c, 7e(f), 10) move to one table. One sentence settles the no-action wording: a title-skim batch is declared as its carded and folded items plus one aggregate row | YES | A rewrite can change meaning by accident. Mitigation: a rule-by-rule table, old text beside new, checked for conservation by one reader with no part in the design, before the edit lands. DAEDALUS reads design intent only, because it supplied D1 to D8 |
| H. Gmail feed (WQ-840) | Hold until cut-over. If Will says yes to it, it lands as a source inside the intake step, not a new numbered boot step | HOLD | Free newsletters wait about a week |

**Not put for ruling, stated for the record:** the between-session gap (E8, E9). Will ruled against self-wake and unattended runs (WQ-598 A; bookmarks under WQ-377a). This proposal does not ask to reopen that. PROME's standing rule to start WALTER at a weekday boot is the existing cover. If Will wants options costed, that is a separate piece of work and it is not WALTER's alone.

**Withdrawn:** "information copies become BOARD-only". It was tried and failed (RED's skipped scan 8/12, TERRY's revert; BOARD_CONSUMPTION_SPEC v0.7 to v0.21), and E6 shows desks do file their copies.

## 4. The 22 read-whole files, sorted

| Core boot (12 files, 219,338 B) | Bytes | Read at use (10 files, 175,759 B) | Bytes | When |
|---|---|---|---|---|
| STATUS.md | 22,299 | design/ROUTING_TABLE.md | 23,986 | before a recipient line |
| LAST_COMPLETION.md | 10,058 | design/ROUTING_OVERLAYS.md | 22,524 | same; safety-net rows move to THRESHOLD_SCAN |
| MEMORY.md | 24,178 | REGISTRY.tsv | 24,138 | before a recipient line; refreshed at closeout |
| design/THRESHOLD_SCAN.md | 18,581 | anchors/IRAN_WAR.md | 22,932 | before an Iran card, with its guard file |
| RED scan registry | 21,591 | HANS fired log | 18,096 | when a HANS line is within 5% or fires |
| REGINALD thresholds | 3,575 | CREED fired log | 15,268 | same, CREED |
| CREED thresholds | 21,651 | WALTER's two fired logs (2 files) | 5,598 | same, RED and REGINALD |
| HANS thresholds | 29,645 | PROME in-flight view | 21,328 | before a doorbell |
| WALTER charter | 26,730 | reading/SIG-W-20260619-008.md | 21,889 | decide with item F (signal companions) |
| root CLAUDE.md | 21,968 | | | |
| AGENTS.md | 3,682 | | | |
| USER.md | 15,380 | | | |

A later option, not in this proposal: have the scan tool read the four threshold registries (76,462 B) by column name and print only the rows it can test. That needs owner agreement on column names and is a build, so it waits for trial results.

## 5. DAEDALUS's findings

| Finding | Disposition | Where |
|---|---|---|
| D1 no bound on the boot total | ADOPTED | items A, B |
| D2 the charter has room for plain sentences | ADOPTED | item G |
| D3 step 7e(h) says aggregate, step 10.5 says per item | ADOPTED. The ruling (WQ-684 A) already says aggregate; per-headline rows were session drift from about 11/28. WALTER has already gone back to one aggregate row; item G fixes the wording | item G |
| D4 PARTIAL mixes three things | ADOPTED | item C |
| D5 BOARD-only for info has a failure record | ADOPTED. WALTER's idea is withdrawn; item E is a smaller change that leaves every recipient's boot step alone | item E |
| D6 the precedence test needs a third leg | ADOPTED | item D |
| D7 WQ-840 would add a boot step mid-redesign | ADOPTED | item H |
| D8 retired steps can move to one table | ADOPTED | item G |

## 6. The 21 tools: last recorded catch

"Catch" means the tool stopped or flagged something real. Dates come from WALTER's dated receipts, rotated completion files and commit subjects, found by search; "none found" means the search found none, not that none happened. Tools that only run a job (fetch, generate, reconcile) are marked as such.

| Tool | Lines | Kind | Last catch found | Recommendation |
|---|---|---|---|---|
| walter_doctor.py | 2,830 | checker, about two dozen checks | 12/05: registry rows behind owner commits (MIDAS, ISHM), fixed at boot | KEEP. Next evidence step: the same catch table per doctor check |
| intake_scan.py | 1,129 | job and checker | 12/05: a marked batch rewritten by the collector, re-read whole; it held the Valero and FT titles on card 003 | KEEP |
| x_bookmarks_scan.py, x_bookmarks_workflow.py | 663, 329 | job | 12/03: token refresh failed, nothing marked, reported (worked as built) | KEEP |
| gen_board_index.py | 405 | job and checker | 12/03: refused an index when correction fields were dropped | KEEP |
| dispatch_card.py | 305 | job and checker | 12/03: refused a card with a wrong weekday; 12/04 roster guard added after seven mis-routes | KEEP; add the commit-path list (carried) and item E |
| batch_manifest.py | 275 | checker | none found. It does not log a refusal, so a catch leaves no record. Built after the 7/31 dropped image | KEEP; it is one command. Aggregate rows cut its cost |
| split_verify.py | 236 | checker, on demand | 11/12: used at the charter cut (passed) | KEEP, on demand |
| phone_scan.py | 225 | job | none since its step retired 10/21 | ARCHIVE with its tests. Revival stays Will's word |
| reconcile_delivery_log.py | 187 | job | 12/05: 37 rows pending to delivered, 0 orphans. No orphan found in the searched records | KEEP |
| version_drift_check.py | 181 | checker | 12/04: flagged the market-data tool change | KEEP. It and boot_basis_check flagged the same change a day apart; a merge was considered and dropped (item F) |
| closeout_run.py, closeout_check.py | 173, 133 | checker | 12/04: REVIEW on a stale reads attestation | KEEP both; the charter, BOOT_PROTOCOL and two test files name them by command |
| watch_for_harness.py | 151 | job, on demand | 11/23 last use | KEEP, on demand |
| flood_alerts.py | 134 | job and checker | 12/02: Cocoa gauge reached the homes line (card 20261202-034) | KEEP |
| signal_read_check.py | 92 | checker | none found. Its step (selected signal companions at step 7) was recorded not done on 11/23 and was not done today | DECIDE with the step: either the companion read is real and enters the core boot, or tool, step and the one remaining companion file retire together |
| staleness_sweep.py | 89 | candidate list | none found; last run 11/29 | KEEP for the trial; retire if still none at its end |
| archive_pair_check.py | 44 | checker, on demand | none found | KEEP; 44 lines, runs only on staged deletions |
| boot_basis_check.py | 42 | checker | 12/05: three changed boot files, reviewed and re-attested | KEEP |
| dropzone_scan.py, intake_cadence.py | 18, 12 | helpers | not applicable | KEEP; 30 lines together, no session cost |

## 7. How it would be done, and how it is graded

1. Will rules items A to H, each on its own.
2. From Thu 12/10: WALTER edits the owning spec first, then dependents, one item per commit. DAEDALUS reads each diff only, time-boxed. PROME re-attests WALTER's read list in its manifest (PROME's file).
3. Two-week trial, graded on five numbers reported at each closeout: core boot bytes; bytes read before the first card (the number that can actually fail, since the core total is fixed by item B); share of boots COMPLETE; cards a day by precedence, with the leg that admitted each PRIORITY card; hours from feed time to card for IMMEDIATE cards.
4. At the end WALTER reports the five numbers against today's and says which items to keep, change or reverse.

Commands behind section 2: `scripts/read_cap_check.py --agent WALTER`; `wc -c` on the named files; `grep '^precedence:'` over BOARD cards dated 11/22 to 12/05; path-existence and timestamp-gap scripts over `routed/delivery_log.tsv` (run in session, not saved as tools).

## 8. Limits

- One session's first-hand evidence plus the records. The tool table is a search of records, not an audit of each tool.
- E8 measures gaps between dispatches, not sessions; it overstates dark time by an unknown amount.
- Item D's effect on card counts is not estimated; the trial measures it.
- This proposal changes nothing outside WALTER's lane. Item E touches what other desks receive and waits on DAEDALUS.

## 9. Amendments after DAEDALUS's review (packet 155ca17532, 12:28 ET 12/05)

Every condition is adopted and written into the item it belongs to; none is declined.

| Condition | Disposition | Where it now sits |
|---|---|---|
| A1 at-use files stay declared `whole` with an at-use step key | ADOPTED | item A |
| A2 the Iran anchor's verified-as-of date on a surface boot reads | ADOPTED | item A |
| A3 state the saving as it is: about 105,111 B for a dispatching session; add bytes before the first card to the trial | ADOPTED | item A, section 7 |
| A4 the dispatch-note mitigation is presence only | ADOPTED | item A |
| B as a trial number | ADOPTED | item B |
| C1 item C names the core steps; 7h and step 8 outside the core | ADOPTED | item C |
| D1 one BOARD notice at cut-over | ADOPTED | item D |
| E1 to E5 slice conditions | ADOPTED | item E |
| F1 archive and decide yes, the four merges not now | ADOPTED | item F, section 6 |
| G1 conservation checked by a reader with no part in the design | ADOPTED | item G |
| E10 is a manifest mode cell, not a missed read | ADOPTED; WALTER's row was wrong and is replaced | section 2 |

