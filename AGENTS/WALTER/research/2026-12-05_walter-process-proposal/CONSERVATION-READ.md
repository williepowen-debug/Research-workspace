# Conservation read: WALTER charter in force against CHARTER-DRAFT.md (WQ-849 items A, C, G)

Read: OLD `AGENTS/WALTER/CLAUDE.md`, 26,730 B, git blob e0afde4cacc27922260bffd268861947b1bff082; NEW `AGENTS/WALTER/research/2026-12-05_walter-process-proposal/CHARTER-DRAFT.md`, 36,453 B, git blob 33e9cf04e9f3d8573def259e887bb244b9691c64 (body between the two markers). Taken from the same command as `date -u`: 2026-12-05T17:51:33Z. Reader: an independent subagent with no part in the design; read-only except this file. No website contacted.

## Defects, most serious first

| # | Where in OLD | Old wording | New wording | Class | Why it matters |
|---|---|---|---|---|---|
| 1 | Step 6b (declared change 4) | "Read design/THRESHOLD_SCAN.md WHOLE first (its § Registry loading holds the per-desk rules), then all four threshold families" | "Read design/THRESHOLD_SCAN.md whole first (its section "Registry loading" holds the per-desk rules), then all four threshold families whole. ... A family's fired log is read whole when one of its lines is within 5% or fires (table above)." | CONTRADICTION | The section the step tells the reader to follow still makes each fired log part of loading its family at boot (THRESHOLD_SCAN § Registry loading: REGINALD "Suppression: read WALTER registry/FALSIFICATION_FIRED_LOG.tsv and REG_THRESHOLDS_FIRED_LOG.tsv"; CREED "Read CREED_T_FIRED_LOG.tsv there"; HANS "Read HANS_T_FIRED_LOG.tsv there"), so 6b says to read the logs at boot and not to read them in the same step; THRESHOLD_SCAN is not in CUTOVER.md's dependents list. |
| 2 | Step 7 (against declared change 3) | "Read FILTER_SPEC Boot Context and execute its scoped position/catalyst/trailing-48h ledger reads." | "Read the Boot Context of FILTER_SPEC and execute its scoped reads of positions, catalysts and the trailing 48 hours of ledgers." | CONTRADICTION | FILTER_SPEC § "Boot Context: What WALTER Loads" (read "At session start (charter step 7)") has a row reading `AGENTS/WALTER/design/ROUTING_TABLE.md` ("Know default routing"), so core step 7 still reads ROUTING_TABLE at boot, which contradicts change 3 and the at-use table; FILTER_SPEC is not in CUTOVER.md's dependents list. |
| 3 | Runtime and boot receipt (against declared change 7) | "Boot COMPLETE requires all reads AND operations; else PARTIAL with exact gaps/data dates." | "The core steps are 0, 0.5, 1, 2, 3, 6 (safety-net section), 6b, 6c, 7, 7d, 7g, 7i, 7e, 7f, 7j, 9 and 9a. A boot is COMPLETE when every core step ran, reads and operations both." | UNDECLARED CHANGE | The header operations with no step number (load root CLAUDE.md/AGENTS.md/USER.md and required memory, "Verify injection", report runtime/model/session/tools, and run `boot_basis_check.py` and `reads_check.py`) are not in the core list, so skipping them no longer makes a boot PARTIAL; change 7 says "Everything else that runs at boot today stays core". |
| 4 | Step 8 and step 13 (declared change 6) | Step 8: "Refresh REGISTRY Status/Updated/Focus ... Discover directories; compare REGISTRY/ROSTER. A recognized live desk ... add the missing mirror row"; step 13: "Refresh REGISTRY Status/Updated/Focus BEFORE step 12(b)." | Step 8: "Registry refresh, owed by closeout (it runs there as step 13)."; step 13: "Refresh REGISTRY Status, Updated and Focus (step 8's procedure) BEFORE step 12(b)." | UNDECLARED CHANGE | The old step 13 repeats only the Status/Updated/Focus refresh, not the directory discovery and the REGISTRY-to-ROSTER comparison, so change 6's premise ("it already repeats there as step 13") holds for only half of step 8; read literally, step 13 lets a closeout refresh three columns and skip the scan that finds new desks (BP §8: it "caught TERRY 2026-06-21"). |
| 5 | Step 6c and the THRESHOLD_SCAN STATE RULE (declared change 4) | "apply sustain/calendar/exits/suppression" | Same text at 6c, but the fired log is read only "when one of its lines is within 5% or fires" (6b) / "within 5% or has fired" (table) | CONTRADICTION | An exit-carrying row still in its fired state, whose instrument now sits more than 5% back on the un-fired side before its registered exit is met (for example a 3-consecutive-close exit), meets neither trigger, so its fired log is never read and the boot reports the row un-fired, contrary to the STATE RULE ("report the STATE, not the last event") that 6c is told to apply. |
| 6 | Step 10.8 | "(default/servicing/foreclosure/receivership/REO/note-sale/distressed-modification/below-loan sale/payoff; not anonymous/aggregate loans)" | "(default, servicing transfer, foreclosure, receivership, REO, note sale, distressed modification, sale below the loan, payoff; not anonymous or aggregate loans)" | WRONG EXPANSION | The owner of the event definition, SIGNAL_FORMAT_SPEC v0.23, says "transfer to special servicing" and "a sale or discounted payoff below the loan balance"; the new text makes any servicing transfer and any payoff a named-case event, so routine payoffs would get a `case:` entry and a CREED INFO line. |
| 7 | Rule 10, Exemptions | "ACTION: CARL/RED handoffs+rows; PROME fail-safe-only scanner rejects ACTION" | "On ACTION: CARL and RED get handoffs and rows; PROME's scanner is fail-safe-only and rejects ACTION" | WRONG EXPANSION | BOARD_CONSUMPTION_SPEC §3.5.8(a) gives PROME "YES, but FAIL-SAFE ONLY" for the ACTION handoff rule ("the handoff is belt-and-braces"; "CARL and RED receive ACTION handoffs; PROME is fail-safe-only"), so "fail-safe-only" describes PROME's handoff, not its scanner, and the new wording reads as if an `action: [PROME]` line gets no handoff. |
| 8 | Step 9b and Rule 13, against the at-use table | 9b: "Re-read before each doorbell/dark claim." | Table: "Each of these is read WHOLE at the trigger named, once per session unless it changes." / 9b: "Read the view again before each doorbell or dark claim." | CONTRADICTION | For `PROME/state/ORCH_INFLIGHT.md`, the table says once per session and 9b says before each doorbell. The ROUTING_CARVEOUTS row ("each recipient line") also conflicts with "once per session", so a reader following the table can skip the re-read the old text requires. |
| 9 | Step 9b and header "Use step 9b" (declared changes 5 and 7) | "Report states and oldest ACTION age/BASIS." (a boot step; boot order "8–9b") | Same sentence, but 9b now runs only "before the first doorbell or dark claim" | UNDECLARED CHANGE | Change 5 declares only that the ORCH_INFLIGHT read leaves boot. In practice the boot report of fleet states and of the oldest unconsumed ACTION's age and basis also disappears whenever no doorbell is considered, which the table does not say. |
| 10 | Dependent files (Rule 8, "edit owner then dependents") | n/a | Changes 1, 3 and 4 | CONTRADICTION | These still say boot after the draft lands, and none is in CUTOVER.md's dependents list (which names BOOT_PROTOCOL, SPEC_OWNERSHIP, STATUS and READS.tsv): `design/ROUTING_TABLE.md` lines 17–18 ("BOOT — read whole first" / "BOOT — read whole second") and line 118 ("Read it as part of boot step 6"); `anchors/IRAN_WAR.md` line 21 ("✅ BOOT"); THRESHOLD_SCAN's header ("Boot includes the four registered owner families") and § Registry loading; FILTER_SPEC Boot Context. |
| 11 | Runtime and boot receipt | "Commands are written from the repository root (`python3 AGENTS/WALTER/tools/…`); other desk-relative file references resolve under AGENTS/WALTER." | "other file references in this file are relative to AGENTS/WALTER." | UNDECLARED CHANGE | Dropping "desk-relative" makes every non-command path resolve under AGENTS/WALTER, which literally breaks the draft's own `PROME/state/ORCH_INFLIGHT.md`, `PROME/COMPLETION_SPEC.md`, `PROME/DOCKET.tsv`, `AGENTS/HENRY/domain/ECON_CALENDAR.md`, `MESSAGING/CROSS_SESSION_MESSAGING.md`, `docs/AUTO_MEMORY.md` and `scripts/safe-push.sh`. |
| 12 | Reads at the moment of use (new section) | none | "A card's dispatch note names the reads done for it." | ADDED | This is a new per-card obligation that is neither in the old text nor in the declared table. |
| 13 | Step 10.5 (declared change 8) | change 8: "a title-skim batch is declared as its carded and folded items plus one aggregate row" | "N is the number of carded, folded and duplicate items plus ONE aggregate NO-ACTION item, and the source text states how many titles were read." | ADDED | Counting duplicate items and requiring the source text to state the number of titles read both go beyond change 8 as declared. |
| 14 | Step 1 (declared change 1) | "Read STATUS.md and anchors/IRAN_WAR.md WHOLE." | "Check the STATUS line that carries the Iran anchor's verified-as-of date: re-verify Iran ... when that date is more than 7 days old" | BROKEN PATH | No such line exists in STATUS.md today (grep for "verified-as-of" or "verified as of": 0 hits) and the draft gives no fallback if it is missing at the first boot after cut-over. Step 1 also checks only the verified-as-of date, not the next-sweep date that change 1 says the line carries. |
| 15 | Rule 4 and step 12(a) | Rule 4: "Refresh registry at boot from owner headers under step 8"; 12(a): no Iran line | Rule 4: "from owner headers under step 8, by closeout at the latest"; 12(a): "... and the line carrying the Iran anchor's verified-as-of and next-sweep dates" | UNDECLARED CHANGE | Both follow from changes 6 and 1, but the "Where in the draft" column of the declared table names only step 8 and "step 1, Iran guard", so its claim to list every change is incomplete. |
| 16 | Iran pre-dispatch guard against the at-use table (declared change 1) | "when Iran-cluster framing depends on current war-state, check anchor verified-as-of/trigger" | Guard: "When an Iran-cluster card's framing depends on the current state of the war, read anchors/IRAN_WAR.md whole"; table: "`anchors/IRAN_WAR.md` — any Iran-cluster card" | CONTRADICTION | The guard keeps the old condition while the table and change 1 say "any Iran card", so two places in the new text disagree on when the anchor must be read. |
| 17 | Step 6b against the at-use table | n/a | 6b: "within 5% or fires"; table: "within 5% or has fired" | CONTRADICTION | "Has fired" (a fired state, past or present) and "fires" (crossing now) trigger the read on different sets of rows. |
| 18 | Step 12(a) | "Refresh BOARD/today dispatch/kill/helper counts" | "Refresh the BOARD and today's dispatch, kill and helper counts" | UNVERIFIED EXPANSION | The old phrase most plausibly means STATUS's BOARD/today counts; the new text creates a separate action, "refresh the BOARD", on an append-only BOARD. STATUS.md has no "BOARD/today" heading to settle it. |
| 19 | Step 10 (retired-steps table, declared change 9) | "10. Retired (COP); stable ID." | "10 \| COP \| same as step 5 \| none" | ADDED | The old text names no successor for step 10, and BOOT_PROTOCOL § Charter cut 2026-11-12 line 18 gives COP as a whole a "BOARD/delivery successor", so "none" is a new and conflicting fact. |
| 20 | Runtime and boot receipt | "Run ... and the read-cap check; current-byte basis, attestation and execution differ." | "These measure three different things: whether boot-defining files changed since they were reviewed, whether the read list is attested, and nothing about whether the boot was executed." | UNDECLARED CHANGE | Mapping three tools to "three different things" leaves the read-cap check described as measuring "nothing about whether the boot was executed" instead of the byte budget. The meaning survives, but the sentence now mis-describes one tool. |

## Expansion checks (item 1 of the brief)

| Shorthand | New text | Verdict and where checked |
|---|---|---|
| "RED/REG" (6c) | "the RED and REGINALD rows" | VERIFIED: the family names in THRESHOLD_SCAN § Registry loading are RED, REGINALD, CREED and HANS. |
| "pull-complete recipients (currently CARL, RED, PROME, TERRY)" | Kept unchanged | VERIFIED: BOARD_CONSUMPTION_SPEC §3.5.9 and §3.5.8(a). |
| "PROME fail-safe-only scanner rejects ACTION" | "PROME's scanner is fail-safe-only" | WRONG (defect 7): §3.5.8(a) table and its "Current disposition" line. |
| "leg 3b" | Kept unexpanded | Conserved. Leg 3b is the cadence leg in BOARD_CONSUMPTION_SPEC §3.5.7. |
| "Rule 9 permits verification helpers" | Kept verbatim | Conserved. |
| "Route-as stub/backstops missing routes under CHECKLIST 2.8b" | "verifies every Route-as stub, backstops any missing route under CHECKLIST 2.8b" | Conserved, unexpanded. "Route-as" is not defined in CHECKLIST 2.8b or BOOT_PROTOCOL §7d (2.8b step 4 describes DEWEY's create-only copies and the backfill), so the term could not be verified. |
| "X1 FIRE also requires BROCK wrapper-leads" | "BROCK's wrapper-leads" | VERIFIED as conserved: BROCK STATUS reads "X1 = wrapper-leads-DOWN AND HY >280 sustained". |
| "Main DEWEY delivers" | "The main DEWEY session delivers." | VERIFIED: BOOT_PROTOCOL §7d (July 19 amendment). |
| "corrected∪correcting recipients" | "the union of the corrected card's and the correcting card's recipients" | VERIFIED: BOARD_CONSUMPTION_SPEC §3.6 item 4, v0.34. |
| "HISTORY is grep-on-demand" | "the anchor's HISTORY" | VERIFIED: `anchors/IRAN_WAR_HISTORY.md` exists, and the IRAN_WAR.md file table lists it as grep-on-demand. |
| "position/catalyst/trailing-48h ledger reads" | "reads of positions, catalysts and the trailing 48 hours of ledgers" | VERIFIED against FILTER_SPEC Boot Context, but see defect 2: that table also reads ROUTING_TABLE. |
| "servicing", "below-loan sale/payoff" (10.8) | "servicing transfer", "sale below the loan, payoff" | WRONG (defect 6): SIGNAL_FORMAT_SPEC v0.23 distress-event definition. |
| "cross-agent reads belong to the READER" | "belongs to the READER's budget" | Plausible from READ_CAP usage. Not verified at a file. |
| "not inbound path commits" | "not on commits that merely touch the desk's path" | Plausible. Not verified at a file. |
| "BOARD/today ... counts" (12(a)) | "Refresh the BOARD and today's ..." | UNVERIFIED (defect 18). |

## Specific questions in the brief

- **Push rule (step 16).** The file supports the new reading. BOARD_CONSUMPTION_SPEC §7 says verbatim: "Foreign uncommitted work holds no WALTER push (Will, November 6, 2026, 17:01 ET). Root's dirty-tree protections on pulls and non-ff recovery are unchanged." The new "Another desk's uncommitted work does NOT hold a WALTER push" is conserved.
- **Boot order, boot verdict and at-use table.** The boot order line, the core list and the individual steps agree on 4, 6, 8 and 9b. Contradictions remain: defects 1 (6b against the THRESHOLD_SCAN loading rules), 2 (step 7 against FILTER_SPEC), 8 (once per session against each doorbell), 16 and 17 (trigger wording). The one boot item made non-boot beyond changes 1 to 7 is the set of header operations in defect 3. The boot readiness report (defect 9) goes beyond what change 5 says.
- **Retired steps.** Steps 5, 7b, 7c, 7e(f) and 10 are all present.
  - The table heading carries "never revive one by deleting its row".
  - 7e(f) keeps "revive only on Will's word" and WQ-204.
  - 7c keeps its successor, step 7e.
  - 5 keeps `[[project_walter_cop_direction]]` and its BOARD/delivery successor.
  - 7b keeps October 31, 2026 and "normal per-signal precedence".
  - Every `[→ BP §…]` pointer is kept.
  - Only the "none" for step 10 is new (defect 19).
- **Closeout ordering.** "Step 13 comes before step 12(b)" and the order "→ 13 → 12(a to f) → 14 → 15 → 16, then check again" are conserved. Sub-steps 12(b) to 12(f), 14, 15 and 16 are conserved. Defects are at 12(a) (15 and 18) and 13 (4).
- **Paths (ls).** All of these exist:
  - Under AGENTS/WALTER: `registry/FALSIFICATION_FIRED_LOG.tsv`, `registry/REG_THRESHOLDS_FIRED_LOG.tsv`, `anchors/IRAN_WAR.md`, `anchors/IRAN_WAR_GUARDS.md`, `design/ROUTING_CARVEOUTS.md`.
  - Elsewhere: `PROME/state/ORCH_INFLIGHT.md`, `AGENTS/HENRY/domain/ECON_CALENDAR.md`, `AGENTS/CREED/registry/CREED_T_FIRED_LOG.tsv`, `AGENTS/HANS/registry/HANS_T_FIRED_LOG.tsv`.
  - Every tool and script the draft names.
  - `design/ROUTING_OVERLAYS.md` has the heading `## Safety Net Auto-Upgrades` at line 149.
  - The only missing referent is the STATUS line in defect 14. `X_BOOKMARKS_ACCEPTANCE.md` lives at `design/`, the same unqualified form as in the old text, so this is not a new defect.

## Coverage

| Section of OLD | Items checked | Conserved or declared | Defects (numbers above) |
|---|---|---|---|
| Header: Domain, Telegram retirement | 6 | 6 | none |
| Runtime and boot receipt | 18 | 14 | 3, 9, 11, 20 |
| IDENTITY | 9 | 9 | none |
| RUN MODE: Full WALTER, Iran guard, Resumption refresh | 23 | 22 | 16 |
| SPAWN PROTOCOL intro | 3 | 3 | none |
| Boot steps 0, 0.5, 1, 2, 3 | 25 | 24 | 14 |
| Boot steps 4, 6, 6b, 6c | 26 | 23 | 1, 5, 17 |
| Boot steps 7, 7d, 7g, 7i | 33 | 32 | 2 |
| Boot step 7e, (a) to (h) | 48 | 48 | none |
| Boot steps 7f, 7h, 7j | 32 | 32 | none |
| Boot steps 8, 9, 9a, 9b, On demand | 32 | 29 | 4, 8 (9 counted above) |
| Retired steps 5, 7b, 7c, 7e(f), 10 | 17 | 16 | 19 |
| Execute 10.5, 10.6, 10.7, 10.8, 11 | 29 | 27 | 6, 13 |
| Closeout tiers, order, 12(a) to (f), 13, 14, 15, 16 | 63 | 61 | 15, 18 (4 counted above) |
| SPEC OWNERSHIP | 3 | 3 | none |
| EMBEDDED AUTO-MEMORY (4 bullets, 6 wikilinks) | 10 | 10 | none |
| RULES 1 to 13 | 50 | 48 | 7, 15 (Rule 4) |
| Dependents of the declared changes (outside the charter) | 6 files | n/a | 10, 12 |

Every dated ruling (WQ-598 A, WQ-681 A, WQ-684 A, WQ-809 D, WQ-377a, WQ-369, WQ-204, WQ-622 A, CATO N14-1, N1 PROME read 3, Will 2026-10-16, 2026-11-23 14:28 ET, November 6 2026, October 27 2026, October 31 2026, 2026-10-21, December 14) is conserved. So is every threshold or operator: strictly above 280, exactly 280, below 20M, within 5% one-sided, more than 7, 12, 14 and 30 days, 1 day, 15 minutes, 9:30 to 16:15 ET, 5 or more, 3 or more, more than two missed weekday runs, rc=1, rc 2, 100 lines. Spec versions v0.37 and v0.4 are conserved and match their files.

Not checked:
- Whether the approved WQ-849 item C text covers putting steps 4 and 9b outside the core. CUTOVER.md says the approved text "names only 7h and step 8", and judging that is outside this read.
- Whether `PROME/tools/reads_check.py` or `boot_basis_check.py` would pass against the draft. I did not run tools against a draft that is not in force.
- Item F (step 7 companions), which the draft declares unchanged.
- Whether "Route-as stub" is defined anywhere outside CHECKLIST 2.8b and BOOT_PROTOCOL §7d. I searched only design/*.md.

## Re-read of the v2 diff

Read: `git diff 48b57c45f9 b2298de6f3 -- CHARTER-DRAFT.md` only, each hunk checked against OLD `AGENTS/WALTER/CLAUDE.md` (blob e0afde4cacc27922260bffd268861947b1bff082). The draft is now 34,105 B, git blob 22c16272cc9cf7e006bc3d982d9aafb069c1ffef, taken from the same command as `date -u`: 2026-12-05T17:57:09Z. It matches the blob at b2298de6f3.

**Traces of the withdrawn at-use scheme.** None found. I searched the body for "moment of use", "table above", "table below", "first recipient line", "once per session", "next-sweep", "safety-net section", "first doorbell" and "owed by closeout": no hits. These places now read as the charter in force:
- the boot order line;
- steps 1, 4, 6, 6b, 9b and 10.7;
- step 12(a): the Iran line is gone, and "BOARD/today counts" is the old shorthand;
- the Iran guard;
- the header's "desk-relative" path sentence.

**Fixes to earlier defects.**

| Earlier defect | v2 status |
|---|---|
| 3 | Fixed. The verdict names "the loads, the verification, the runtime report and the three checks below". Fresh counterexample: none found. Every requirement of the OLD header is covered. |
| 6 | Fixed. The text now reads "transfer to special servicing" and "a sale or discounted payoff below the loan balance", word for word as in SIGNAL_FORMAT_SPEC v0.23. Fresh counterexample: none. "Distressed modification" is the old wording, conserved. |
| 7 | Fixed. "PROME's ACTION handoff is fail-safe only, because PROME's own scanner rejects a card that puts PROME on the ACTION line" agrees with BOARD_CONSUMPTION_SPEC §3.5.8(a): the scanner's exit 1 is the real remedy and the handoff is belt-and-braces. Fresh counterexample: none. |
| 20 | Fixed. "A current-byte basis, an attestation and an execution are three different things; a pass on one is not a pass on another" keeps the old meaning. Like the old text, it does not name which tool measures what. |
| 4 | Partly fixed. See v2 defects 2 and 3 below. |
| 13, 11, 19 | Fixed. 10.5 matches declared row 3; the path sentence is the old one; step 10's row no longer asserts a successor. |

**Defects in the v2 diff**

| # | Where in OLD (step or rule) | Old wording | New wording | Class | Why it matters |
|---|---|---|---|---|---|
| v2-1 | Step 13 against Tier 1 LIGHT (counterexample to the defect 4 fix, declared row 2) | Step 8 is a boot step under "Boot COMPLETE requires all reads AND operations"; step 13: "Refresh REGISTRY Status/Updated/Focus BEFORE step 12(b)." | Verdict: "8 (if deferred, it runs whole at closeout step 13)"; step 13: "If step 8 did not run at boot, run the whole of step 8 here." | CONTRADICTION | The Tier 1 detail the draft points to (BOOT_PROTOCOL § Charter cut 2026-11-12) defers the full registry work at a LIGHT closeout ("warranted registry additions only ... Defer full lead/network/registry/MEMORY narratives"). A session that defers step 8 at boot and then closes LIGHT, the default for routing and midday sessions, therefore never runs step 8 whole, and the scan for new desks can slip until a Tier 2 (up to three breadcrumbs). The old text ran it at every boot. |
| v2-2 | Rule 4 against the new verdict and step 13 | "Refresh registry at boot from owner headers under step 8; no fabricated freshness." | Rule 4 restored as "Refresh the registry at boot from owner headers under step 8"; verdict: "8 (if deferred, it runs whole at closeout step 13) ... neither makes a boot PARTIAL" | CONTRADICTION | Rule 4 still requires the refresh at boot while the verdict and step 13 allow deferring it to closeout, so two places in the new text disagree. Rule 4 needs to follow declared row 2, or the row needs narrowing. |
| v2-3 | Runtime and boot receipt, boot verdict | "Boot COMPLETE requires all reads AND operations" | "A boot is COMPLETE when ... every boot step ran ... Two steps are outside the core: 7h ... and 8 ..." | CONTRADICTION | Minor. "Every boot step ran" literally includes 7h and 8, and "the core" is now used without being defined in the body (only the declared table defines it). The next sentence resolves this, but a reader has to reconcile the two. |

Not checked in this re-read: anything outside the diff hunks, including the other files changed in b2298de6f3 (CUTOVER.md, PROPOSAL.md, PROME files). The cross-file dependents of the withdrawn item A (old defect 10) are moot now that the boot reads are restored, so I did not re-test them.
