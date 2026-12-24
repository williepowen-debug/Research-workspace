# Check of WALTER's startup table

Read whole: the draft, both manuals, root `CLAUDE.md`, `AGENTS/WALTER/CLAUDE.md`. Working tree, 2026-12-24, about 13:50 ET.

**Short names:** SPEC = `PROME/COMPLETION_SPEC.md` · BOOK = `PROME/ORCHESTRATION_PLAYBOOK.md` · ROOT = root `CLAUDE.md` · CH = `AGENTS/WALTER/CLAUDE.md`. "L18" = line 18.
**VERIFIED** = I read the cited lines. A "NO" also rests on a word search of ROOT and CH plus my whole read of both. **INFERRED** = my interpretation, usually about whether or how a rule applies.
**Test used:** a line in ROOT or CH that only points to a manual does not count as the rule being present.

## Table A: WALTER's 14 rows

| # | WALTER's verdict | Mine | Manual | Charter or root line | Reason |
|---|---|---|---|---|---|
| 1 | Yes | **DISAGREE** (small): PARTLY | SPEC L18 | CH L9 "Report the actual runtime, model, session and tools as [the two manuals] require"; ROOT L13 "identify the actual model/provider when exposed, the runtime, session identity and available operational tools" | Four of the five items are there. Naming the desk is not, and neither is "repository/worktree", which SPEC L18 also requires and the row leaves out. VERIFIED |
| 2 | Partly | AGREE | SPEC L18 | ROOT L13 "when exposed" | Neither file says to mark missing identity UNKNOWN or never to invent a model label. CH uses UNKNOWN for desk state and data only (L15, L31, L63, L90). VERIFIED |
| 3 | Yes | AGREE | SPEC L19 | CH L9 "Explicitly load root CLAUDE.md, AGENTS.md and USER.md, this file"; CH L23 and L47 (LAST_COMPLETION holds duties and approvals); ROOT L13 "Existing approvals retain their scope" | VERIFIED |
| 4 | Yes (root) | AGREE | SPEC L20 | ROOT L13 "do not infer tool availability from the model name" | The principle is there. Which method to select is only a pointer to BOOK. VERIFIED |
| 5 | Partly | AGREE, but more is missing than the row says | SPEC L21 | ROOT L13 "report unavailable capabilities"; CH L13 (receipt lists each gap); CH L9 "having a tool grants no authority" | Missing: the recheck, and "continue only independent authorized work" (Table B, 1). VERIFIED |
| 6 | No | AGREE | SPEC L12 | ROOT L13 names the exception and points to SPEC | None of the three conditions is in ROOT or CH. See Table C, 1. VERIFIED |
| 7 | Yes (root); block form is not | **DISAGREE**: PARTLY | SPEC L31-L40 | ROOT L22 "save the owned result and dated delivery packet"; ROOT L20 "Write to `PROME/inbox/`"; ROOT L79 (commit it yourself) | The row admits a missing part, yet it is absent from the draft's "not fully preserved" list (draft L34). Also missing: the file-name form and the ban on an overwritten status file. CH L138 lists the same field names, but for LAST_COMPLETION, not for the packet. VERIFIED |
| 8 | Partly | AGREE | SPEC L3 (carve-out) | CH L23 "the only current list of duties and approvals"; CH L138 "Rewrite LAST_COMPLETION" | Missing: it stays live until Will says otherwise, and PROME reads its WILL_NEEDS section every boot (confirmed at `PROME/BOOT.md` L53). VERIFIED |
| 9 | Yes | AGREE | SPEC L44; BOOK L71 | CH L23 "Written, committed, published, delivered and consumed are separate facts; prove each one separately"; ROOT L22 | VERIFIED |
| 10 | Yes | AGREE | BOOK L69, L81 | CH L15 "a desk's state is UNKNOWN, never DARK"; CH L90 | VERIFIED |
| 11 | No | AGREE | BOOK L80; SPEC L46 | Nearest: ROOT L13 "technical permissions remain enforced by the receiving runtime" | The ban on switching channels is in neither file. VERIFIED |
| 12 | Partly | AGREE | BOOK L82 | CH L57 "If content is missing, the result is PARTIAL and nothing is graded"; CH L55 "Missing or stale evidence stays explicit" | Those cover BOARD reads and the threshold scan. No general "withhold conclusions that depend on it". VERIFIED |
| 13 | Yes | **DISAGREE**: PARTLY | BOOK L83 | CH L143 "On an authentication or network failure, carry the push and retry next session"; CH L138 (gaps of each duty in the receipt); ROOT L94 (what counts as a push receipt) | A failed push is carried and closeout gaps are listed. "Report the exact incomplete step" and "keep delivery/closeout pending" are not stated, and nothing covers a failed save. VERIFIED; the grade is INFERRED |
| 14 | Partly | AGREE | BOOK L73, L83 | ROOT L22 "distinguish recipient consumption from notification and closeout"; CH L90 | "Do not infer closeout from idle, clean files, or a process exit" is not stated. VERIFIED |

**Total: 11 AGREE, 3 DISAGREE (1, 7, 13), 0 CANNOT TELL.** On this test the "not fully preserved" list is ten rows (1, 2, 5, 6, 7, 8, 11, 12, 13, 14), not seven.

## Table B: rules the table missed

"Binds": YES = addressed to desks or to every session or sender. UNSURE = written mainly for PROME, or conditional, but a desk doing the same act (WALTER spawns helpers under CH Rule 9, L167) could be bound. All "Binds" entries are INFERRED; manual text and presence are VERIFIED unless marked.

### From COMPLETION_SPEC

| # | Manual | Rule | Binds | Present? | Line, or what is missing |
|---|---|---|---|---|---|
| 1 | SPEC L10, L21 | Report missing dependencies and continue only independent, already-authorized work. | YES | PARTLY | CH L13 lists gaps. "Continue only independent authorized work" is absent. |
| 2 | SPEC L12 | A session using the already-loaded exception says so in its boot line. | YES | NO | Belongs with row 6, which names only the three conditions. |
| 3 | SPEC L14 | **A finding sent for a trade assessment states what the evidence implies, over what horizon, what would invalidate it and what is unknown; or that it has no investment implication, and why.** | YES | NO | No equivalent in ROOT or CH. |
| 4 | SPEC L31 | The delivery to PROME is never an overwrite-in-place status file. | YES | PARTLY | ROOT L22 says "dated delivery packet"; the ban is absent. |
| 5 | SPEC L31 | A desk check that tracks a delivery memo must use Git history for "did I deliver it?", and look in both `PROME/inbox/` and `processed/`, newest by commit time, for "is it there now?". | YES, if the desk has such a check | PARTLY | ROOT L106 bans keying a new freshness check on file-modified time. The rest is absent. |
| 6 | SPEC L42, L46 | Both the file and the same block in the final reply are required. | YES | PARTLY | ROOT L22 requires saving and reporting, not the block in the reply. |
| 7 | SPEC L44 | Order: save, finish the Git steps, then send the notice. | YES | PARTLY | CH L173 "commit the packet, then relay to PROME", for dark-desk notices only; ROOT L22 lists save then report, without Git. |
| 8 | SPEC L44 | Before resending a failed notice, check the saved file and any acknowledgment; do not redo the research. | UNSURE | NO | CH L143 covers retrying a push, not a notice. |
| 9 | SPEC L52 | Completion block: at most 10 lines. | YES | NO | See Table C, 2. |
| 10 | SPEC L53 | GAPS must say why. | YES | NO | CH L138 names the field only. See Table C, 3. |
| 11 | SPEC L54 | WILL_NEEDS holds only what truly needs Will's hands, eyes or judgment. | YES | NO | CH L138 names the field only. PROME reads this section from WALTER every boot. |
| 12 | SPEC L55 | STATUS must be honest; BLOCKED means the task cannot proceed without intervention. | YES | PARTLY | CH L13 defines COMPLETE and PARTIAL for a boot, not for a delivery. |
| 13 | SPEC L56 | RESULT contains at least one number. | YES | PARTLY | ROOT L54 "Numbers > narrative" is general. |
| 14 | SPEC L57 | After a major data release the owning desk leaves a short synthesis file. | UNSURE (WALTER rarely owns a release) | NO | |
| 15 | SPEC L78 | A dated prediction's resolution carries its ID, date, owner and source; the owner supplies missing registrations at its next session. | UNSURE | NO | |
| 16 | SPEC L89 | Routed inbox packet: `{date}_from-{SOURCE}_{slug}.md`, 5 lines at most. | UNSURE (written for PROME's routing; called the fleet convention) | NO | CH L168 leaves handoff form to WALTER's own spec. |

### From ORCHESTRATION_PLAYBOOK

| # | Manual | Rule | Binds | Present? | Line, or what is missing |
|---|---|---|---|---|---|
| 17 | BOOK L47, L60 | In a convened forum, participants do not use Git (PROME commits), and follow the blind first phase, declared reading order, one concur or dissent per desk, and no live levels in charters. | YES, when taking part | PARTLY | ROOT L83 limits desks to their own standing-bucket posts. The participation rules are absent. |
| 18 | BOOK L70 | Record the actual identity and model of a started session, observe that it started, and never silently substitute a setting. | UNSURE | NO | |
| 19 | BOOK L76, L92, L243 | **Name the model on every spawn; an omitted model is a defect because the helper inherits the parent's. Never silently inherit a prohibited model.** | UNSURE (L92 says "every spawn"; L243 is written for PROME's desk spawns) | NO | BOOK L92 names `USER.md` as governing model choice; CH L9 loads it, but it is outside the two files in this test. |
| 20 | BOOK L71 | No raw socket guesses. | YES | NO | Separate from row 11. |
| 21 | BOOK L71, L217 | Use a channel only when verified for that exact pair, and check that replies are possible before waiting for one. | YES | PARTLY | ROOT L110 "select a verified available method". Pair and reply direction absent. |
| 22 | BOOK L80 | With messaging unavailable, keep working and save; notification and reading stay unverified until the actual acknowledgment. | YES | PARTLY | CH L23 covers the second half. |
| 23 | BOOK L81 | Do not infer inactivity from a blocked message; do not take over that desk. | YES | PARTLY | CH L15, L90 and L173 (no desk launches). The blocked-message case is absent. |
| 24 | BOOK L82 | An earlier quote does not replace required current evidence. | YES | YES | CH L31 "A failed pull is UNKNOWN, never an old level restated"; ROOT L37. |
| 25 | BOOK L86 | Establish how a chosen mechanism really handles parallel work and file visibility before relying on it; missing evidence does not permit simultaneous owner writes. | YES | PARTLY | ROOT L35; CH L141 "not concurrently active". The first half is absent. |
| 26 | BOOK L95, L267 | A helper's brief states scope, files to read, today's date, output form and deliver-before-idle, and says web tools must be loaded. | UNSURE | NO | |
| 27 | BOOK L97 | Load-bearing findings from a lower-tier agent get a mandatory primary-source check before being routed across desks. | UNSURE | PARTLY | CH L167. See Table C, 5. |
| 28 | BOOK L102 | Never hand to a lower-tier helper: trigger sign-off, regime changes, routing decisions, Will-approvals, HEARTBEAT/DOCKET/GATES writes. | UNSURE | PARTLY | CH L167 limits Rule 9 helpers to verification. No list of what may not be delegated. |
| 29 | BOOK L136 | Never record that a file exists until it has been checked on disk. | YES | YES | CH L23; CH L47 "check the file, commit, figure or condition it names". |
| 30 | BOOK L159 | Deliver as the final action before idling, and report any unavailable delivery step explicitly. | YES | PARTLY | ROOT L22 has the first half. |
| 31 | BOOK L161 | When asked to close out, run the closeout, then list every awaiting-Will, dated and unrouted item in the desk's files. | YES (PROME asks, the desk answers) | PARTLY | CH L138 has WILL_NEEDS, FOLLOW-UP and gaps. No explicit three-part list. |
| 32 | BOOK L178 | Send a cross-domain finding to the desk that owns the domain, not the adjacent one. | YES | PARTLY | CH L112 checks each axis against the REGISTRY domain; the principle is not stated. |
| 33 | BOOK L181 | A commit marked `content-only, owner closeout owed` is a due item at the owner's next boot. | YES | NO | |
| 34 | BOOK L202 | Check free memory before a launch; start none with about 1 to 2 GB free. | UNSURE | NO | |
| 35 | BOOK L202 | An instruction to an open desk stands alone: tell it to reread its files, and name the file. | UNSURE | NO | |
| 36 | BOOK L211-L212 | Commit AND push the content before sending the notice. | YES | PARTLY | CH L173 says commit, then relay with the hash. Push is not named there. |
| 37 | BOOK L213 | Verify a peer's claim at the files before acting. | YES | YES | ROOT L110 "verify peer claims at artifacts". |
| 38 | BOOK L214 | A commit made because of a message names the message and the authorization it acted under. | YES | NO | |
| 39 | BOOK L215, L240 | **Anything needing Will's approval waits for his own word, or his verbatim word in a checkable file; a relayed approval never clears it.** | YES | PARTLY | ROOT L110 says only "preserve the rule on relayed operator words" without stating it. CH L166 requires "a proposal Will has approved" for spec changes. |
| 40 | BOOK L215 | When relaying text for Will's OK, present it from the original file or verify the copy matches. | YES | NO | |
| 41 | BOOK L217 | Never put in a message alone anything a later session or the other machine needs. | YES | YES | ROOT L110 "artifacts carry content"; ROOT L54; CH L165. |
| 42 | BOOK L217 | Never send market signals through session messages. | YES | PARTLY | ROOT L110 "never route signals around WALTER" restrains other desks. CH L116 and L168 require the BOARD route. WALTER's own use of messages for signals is not barred in words. |
| 43 | BOOK L219 | Message only when it unblocks, corrects or was asked for (the manual calls this a norm). | YES | NO | |
| 44 | BOOK L221 | At packet commit, apply messaging rule 6; only established absence permits the DARK path. | YES | YES | ROOT L110; CH L90; CH L173. |
| 45 | BOOK L232, L237 | On being re-tasked, refresh live data and re-read your own STATUS and inbox before acting. | YES when orchestrated; otherwise UNSURE | PARTLY | See Table C, 4. |
| 46 | BOOK L236 | Integrate and COMMIT before moving anything to `processed/`; drain the whole inbox, every sender. | YES when orchestrated; otherwise UNSURE | PARTLY | CH L61 has the drain and "integrate ... Then move". Committing first is not stated. |
| 47 | BOOK L238 | Every delivery re-stamps the STATUS header it wrote under; the last touch runs the full closeout. | YES when orchestrated | PARTLY | CH L122 requires a full closeout at a wrap. No re-stamp at each delivery. |
| 48 | BOOK L239 | Orchestrated-session commit subjects begin `<DESK> (orch):`. | YES when orchestrated | NO | |
| 49 | BOOK L247 | Never let two sessions commit in one desk's folder; uncommitted leftovers are work in progress, not trash. | YES | PARTLY | CH L90 "Dirty work may be stale or inbound: it calls for caution". The two-session ban is absent. |
| 50 | BOOK L268 | Confirm the YEAR of a web-sourced figure at the primary source before relying on it. | YES | NO | CH L63 matches "series, period, release date" for calendar releases only. |
| 51 | BOOK L279 | A paywalled headline is a lead to investigate, not something to route or kill. | YES | PARTLY | CH L154 "never kill on the lede" covers one side. |
| 52 | BOOK L281 | Before test-running another desk's tool, check it for write operations. | YES | NO | |
| 53 | BOOK L278 | Scope research helpers to research only, since they can commit unprompted. | UNSURE | NO | CH L168 tells read-only instances only that they cannot consume or move handoffs. |
| 54 | BOOK L265 | At closeout, scan helpers' output for facts not carried up. | UNSURE | NO | |

**Total: 54 missed rules: 5 YES, 25 PARTLY, 24 NO.** 13 are marked plain UNSURE on whether they bind a desk; two more (45, 46) bind when orchestrated and are otherwise UNSURE.

CH L27 says Will launches WALTER, so 45 to 48 apply only if PROME runs or re-tasks a WALTER session (INFERRED). Lines 260-290 of BOOK are one-line summaries of memory files; I listed only those worded as an instruction a desk could break.

## Table C: wording that changes the meaning

| # | Manual | Charter or root | Difference | Marking |
|---|---|---|---|---|
| 1 | SPEC L12: root and charter may count as read only with all three conditions; a session launched from elsewhere reads all four files explicitly. | CH L9: "Explicitly load root CLAUDE.md, AGENTS.md and USER.md, this file ... and verify they were actually injected." | The charter gives no exception, so it is stricter; but its test is "actually injected", which could be taken as enough from any launch folder. The manual makes the launch folder and runtime decisive. | Texts VERIFIED; second reading INFERRED |
| 2 | SPEC L52: completion block at most 10 lines. SPEC L31: never overwrite in place. | CH L138: rewrite LAST_COMPLETION with the same field names, "never truncate", plus a detailed receipt. | Opposite direction on length and on overwriting. SPEC L3 exempts WALTER's file from the freeze, but does not say whether the 10-line cap applies to it. The charter does not say the dated packet follows different rules. | Texts VERIFIED; conflict INFERRED |
| 3 | SPEC L53: every gap says WHY, in a way someone can act on. SPEC L18: missing identity is UNKNOWN. | CH L13: each gap gets its data date and "one label: NOT READ, WAITING ON WILL, or DEFERRED BY CHOICE". | A fixed label replaces the reason, and none of the three labels means UNKNOWN or "tool unavailable". | Texts VERIFIED; effect INFERRED |
| 4 | BOOK L232, L237: at every re-tasking, refresh live data AND re-read own STATUS and inbox. | CH L31: after more than 15 minutes idle, in US market hours, refresh VIX and the S&P 500; other instruments before quoting. | The charter's trigger is narrower and never mentions re-reading STATUS or inbox. | Texts VERIFIED; applies if re-tasked, INFERRED |
| 5 | BOOK L97: primary-source check of load-bearing findings before cross-desk routing is "mandatory, not judgment-call". | CH L167: four listed triggers "authorize" a verification helper. | Mandatory becomes permitted, and "load-bearing" becomes four types. CHECKLIST may be stricter; I did not check it. | Texts VERIFIED; whether L97 binds WALTER is UNSURE |
| 6 | BOOK L239: an orchestrated session uses commit carve-outs 1, 2 and 3 only. | ROOT L78-L83: five carve-outs. | The always-loaded text is wider. | VERIFIED; applies only if orchestrated |

**Total: 6.** The charter also keeps pointing to these manuals for the content of duties: CH L9 (runtime report) and ROOT L13, L15, L18, L22 and L110. VERIFIED.

## Sections judged coordinator-only

- SPEC L10, wording of the spawn brief: PROME writes it. Its reading duty on the desk is row 3.
- SPEC L23-L27, spawn ledger and lifecycle reconciliation: PROME registers and reconciles.
- SPEC L74-L82, How Prome Uses This: PROME's intake. Exceptions kept: B15, B16.
- SPEC L93-L99, delivery memories: advice to whoever spawns. L99 (update your own STATUS) is met by CH L126.
- BOOK L7-L41, mode split and hybrid sessions: PROME's choice of how to run work.
- BOOK L45-L58, when to hold a forum: Will convenes, PROME proposes. Participation kept as B17.
- BOOK L90-L102, model tiers: mostly PROME; kept as UNSURE in B19, B26, B27, B28.
- BOOK L106-L150, standard Fable session: PROME's session design. The packet template (L119-L126) is what PROME sends. Exception: B29.
- BOOK L138-L144, Codex review lane: a PROME review tool.
- BOOK L163-L175, relay discipline, agent count, triage-first: PROME. The Git part (L170-L172) is in ROOT L72-L101.
- BOOK L185-L190, anti-patterns: PROME's launch mistakes.
- BOOK L194-L202, checklist before spawning: PROME. Exceptions as UNSURE: B34, B35.
- BOOK L223-L249, two-tier model: tiers, ledger, failure path and closeout hook are PROME's. Desk-facing parts kept as B39 and B45-B49. Item 8 (install a consumption log) is a task PROME assigns to desks lacking one.
- BOOK L251-L253, Related: links only.
- BOOK L257-L290, orchestration memories: mostly advice on running helpers. Exceptions: B26, B50-B54.
