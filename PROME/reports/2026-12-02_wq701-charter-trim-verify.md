VERDICT: RULE CHANGE FOUND
rule changes with no named ruling: 1 · reworded rules: 3 · pointers that do not resolve: 0

# WQ-701 A2 charter-trim verification: LABOR, OSPREY, FALCON, AEOLUS

**Verifier:** independent read-only subagent, 2026-12-02. **Question:** did each trim move history out without deleting, weakening, tightening or rewording a rule, threshold, route or authority?
**Method:** I extracted each charter at baseline `4b9e693680` and at every later commit, split each file into sentences, and diffed them with Python `difflib` (scratchpad script, not committed). For every removed sentence I searched the commit's archive file for its first 120 characters (asterisks, backticks and whitespace normalized). Then I read every hunk by hand. Sizes come from `git show <sha>:AGENTS/<NAME>/CLAUDE.md | wc -c`. All sizes are VERIFIED.

**Short answer:** the four trims are close to clean. Every removed sentence was found word for word in the desk's archive file, apart from the three reworded items below. Every pointer resolves. One standing rule moved out of AEOLUS's charter into its history archive and no longer stands in the charter (AEOLUS-T2b below). Each trim commit also carried separately named operator rulings (WQ-719 A, WQ-721 A, WQ-678 A). Those are listed apart from the trim and were not verified.

## Size history (bytes, `wc -c`)

| Desk | Baseline 4b9e693680 | Commits after the baseline (sha bytes) | HEAD |
|---|---|---|---|
| LABOR | 55,603 | d56b476ddf 47,450 (trim) · c7fbbd9a56 47,612 · 1b72f82703 47,819 | 47,819 |
| OSPREY | 55,293 | c28e59fe8d 49,897 (trim: the first commit under 50,000) · d7447add98 49,122 · 0d64dead68 48,825 · ea6e7a51ac 48,860 | 48,860 |
| FALCON | 51,484 (0c45b26627 before the baseline: 51,475) | f522ed5c8b 47,607 (trim) · d39ba740b8 47,738 | 47,738 |
| AEOLUS | 50,695 | cd909ce53c 47,054 (trim) · 536ef2f091 47,411 · cf52b318f9 47,839 · e6f3e66504 48,003 · dee93c0d51 48,512 | 48,512 |

All four charters were over 50,000 B at the baseline, so each desk had a trim to verify. The HEAD figures are for git HEAD; the working-tree copies were not measured.

---

## LABOR: trim commit d56b476ddf (11/19)

The archive is `AGENTS/LABOR/CHARTER_DETAIL.md`. This commit added a section `h1119` that holds the removed text word for word, plus two "superseded text" blocks (`h1119-wq719-superseded`, `h1119-wq678-superseded`). Below, V = `git show d56b476ddf:AGENTS/LABOR/CHARTER_DETAIL.md | grep -F "<phrase>"`.

| # | Old text (operative words) | Class | Where it lives now / surviving text | Verification | Result |
|---|---|---|---|---|---|
| L1 | "*(Tension refreshed 2026-07-24, ECI result folded 2026-07-31; prior tension … resolved …)*" | HISTORY ONLY, moved verbatim | CHARTER_DETAIL § h1119-identity | V "Tension refreshed 2026-07-24" | found · VERIFIED |
| L2 | "*(Origin: SIG-W-20260710-005 + SIG-W-20260717-008 sat undispositioned …)*" | HISTORY ONLY, moved verbatim | § h1119-spawn-1a; the rule "never let a WALTER SIG … sit unseen" stays in the charter | V "SIG-W-20260710-005" | found · VERIFIED |
| L3 | "*(This is the step whose absence let the 7/30 grading card … Scoped spawns are exactly where it gets skipped …)*" | HISTORY ONLY, moved verbatim | § h1119-spawn-1b; the rule "Any card dated ≤ today … outranks the task" stays | V "7/30 grading card and the 7/29 FOMC" | found · VERIFIED |
| L4 | "*Split 2026-09-02 (BD-25) because `STATUS.md` was 53,375 B …*" and "*(The dated 2026-10-02 re-trigger was discharged …)*" | HISTORY ONLY, moved verbatim | § h1119-B1; "Do NOT read STATUS_DETAIL.md at boot" and "Re-measure STATUS.md at every closeout append" stay | V "Split 2026-09-02 (BD-25)" | found · VERIFIED |
| L5 | "*(fixed 2026-08-23: past-due rows previously printed only when …)*" | HISTORY ONLY, moved verbatim | § h1119-B2 | V "past-due rows previously printed" | found · VERIFIED |
| L6 | "The gate was previously specified against output the documented command does not produce. *(Found in the 7/31 boot-doc audit …)*" | HISTORY ONLY, moved verbatim | § h1119-B2; "`--verbose` is MANDATORY" and the re-run instruction stay | V "previously specified against output" | found · VERIFIED |
| L7 | "*Origin: 2026-07-16 claims print (208K w/e 7/11) … This gate exists so boot catches it.*" | HISTORY ONLY, moved verbatim | § h1119-B2a; the FRED-newer-than-STATUS rule stays | V "208K w/e 7/11" | found · VERIFIED |
| L8 | "*(Count corrected 2026-07-31 eve …)*" and "raw as-made Brier is **0.348 (13 rows …)** … 0-for-6 at ≥60% on threshold calls …" | HISTORY ONLY, moved verbatim (a calibration figure; the scoreboard owns the live number) | § h1119-B4; the 15 gates and "resolution procedure named before the confidence" stay | V "raw as-made Brier is" | found · VERIFIED |
| L9 | "*(WQ-193 ④: the ruling stays here …)*" · "*(Realized 2026-09-07: the 9/10 claims card …)*" · "*(Pointer re-aimed 2026-09-07 … **The limit is unchanged and the obligation is NOT retired.**)*" | HISTORY ONLY, moved verbatim | § h1119-B5b; the RULED "keep B5b … Do NOT re-open", the "known limit … still OPEN" sentence and the B5b/B2d split stay (trim line 67) | V "Pointer re-aimed 2026-09-07" | found · VERIFIED |
| L10 | "*(Wired 2026-08-28, DAEDALUS wiring sweep leg ①, …)*" | HISTORY ONLY, moved verbatim | § h1119-B5c | V "DAEDALUS wiring sweep leg" | found · VERIFIED |
| L11 | "*(WQ-193 ①: the "under 250 lines …" rule is deleted …)*" · "One refreshed number in one place while six others carry the old value …" · "*(WQ-214, Will-approved 2026-09-10 …)*" · "*Origin: the 7/16 German-PMI routing note …*" | HISTORY ONLY, moved verbatim | § h1119-C1; the SPINE-TOKEN SWEEP and the UNCONDITIONAL EXIT-RULES VINTAGE SWEEP rules stay intact | V "German-PMI routing note"; V "bought by DAEDALUS F4" | found · VERIFIED |
| L12 | "*(extended from claims prints to quarterly gauges 2026-07-31 …)*" · "(the 9/10 card's docketed term was `(X−200)/4` …)" · "On 7/29 the branch resolved *correctly* …" | HISTORY ONLY, moved verbatim | § h1119-C2a; the card-owed rule, ECI/QCEW/JOLTS list, "never copied forward", and two-card-design rules (a)(b) stay | V "inverting the MA's direction"; V "right bucket, wrong conclusion" | found · VERIFIED |
| L13 | "*(Installed 2026-08-12 from SAM's 8/7 routing alert …)*" | HISTORY ONLY, moved verbatim | § h1119-recipient-paths; the RECIPIENT PATHS rule stays | V "SAM's 8/7 routing alert" | found · VERIFIED |
| L14 | "What bought this (2026-08-28, four hours, five surfaces) … ⛔ PROME's finding, and the reason this is a RULE …" | HISTORY ONLY, moved verbatim | § h1119-output-rules; the rule it explains stays (trim line 151) | V "the ratio is 8.75" | found · VERIFIED |
| L15 | "*(Installed 2026-08-05 after `ISM Services June employment` sat at **47.4** …)*" | HISTORY ONLY, moved verbatim | § h1119-output-rules; "never `[CONF]`" stays | V "ISM Services June employment" | found · VERIFIED |
| L16 | "This boot-loaded pointer replaces the stale duplicate table …" | HISTORY ONLY, moved verbatim | § h1119-key-thresholds | V "Claims 213K / U-3 4.3%" | found · VERIFIED |
| L17 | "Tier-1 is RATIFIED by NEXUS (★8/07) — `BRIEFS_MAP.md` live-rules line, verified 2026-09-29; no ask outstanding. `BRIEFS_MAP.md` is NEXUS's file: **never edit it in place**." | RULE UNCHANGED, REWORDED | New: "**NEXUS_BRIEF (LABOR is Tier-1, ratified by NEXUS in `AGENTS/NEXUS/BRIEFS_MAP.md`, NEXUS's file: never edit it in place; …)**". Meaning identical; only the dates and "no ask outstanding" are gone. Old text kept in § h1119-wq719-superseded | read trim line 81 | VERIFIED |

**LABOR changes attributed to a named ruling, kept apart from the trim** (not verified against the rulings, as instructed; the old text of each is kept in CHARTER_DETAIL's superseded blocks, VERIFIED):

| # | Old → new | Attributed to |
|---|---|---|
| LA1 | Step 5a "NEXUS_BRIEF re-pin is owed on EVERY spawn … or write one explicit line saying you are skipping it … a silent skip is not [acceptable]" → "at closeout, apply C1's brief rule (WQ-719 A, WQ-721 A): rewrite it only when a figure, threshold, or cross-desk send or wait in it changed; otherwise leave it untouched." The declared-skip line requirement is gone | WQ-719 A / WQ-721 A (named in the text and the commit) |
| LA2 | C1 "Refresh NEXUS_BRIEF … at **every** closeout — re-bump the As-of + pin even on a no-change session" · "Keep the **pin = STATUS HEAD**" · "Scoped spawns: … if >7d stale, at minimum re-stamp the ⚠️ banner" → rewrite only on change; correct the pin only when the check reports PIN-UNRESOLVED. **The >7d banner re-stamp and the standing pin-equals-HEAD duty are dropped.** WQ-719 A tells desks to drop "even no-change" and LABOR to re-key its checks; whether the >7d banner duty falls inside that is UNKNOWN | WQ-719 A, WQ-721 A |
| LA3 | ORDERING "the NEXUS brief fold is the session's LAST write-back" → "when the brief is rewritten, that fold is the session's LAST write-back". The rule is narrowed to sessions that write the brief | follows from WQ-719 A (the text names Amendment 10, not WQ-719) · INFERRED |
| LA4 | FILES row "re-pinned at EVERY closeout …" → "Rewritten at closeout only when … changed (C1; WQ-719 A, WQ-721 A)" | WQ-719 A, WQ-721 A |
| LA5 | SIGNALS.md: "COMMIT THE ROW YOURSELF … `git commit AGENTS/SIGNALS.md` … overrides root CLAUDE.md's 'flag it to Prome' … Still NOT yours: editing rows other agents wrote …" → "**Commit your own SIGNALS.md row per root carve-out ②.**" Root carve-out ② carries the same exclusions | WQ-678 A, item A2 (DAEDALUS packet `inbox/processed/2026-11-12_from-DAEDALUS_WQ678-harness-lines.md`) · VERIFIED that the packet prescribes this exact text |
| LA6 | Required exit categories 1–4 (thesis kill · position-specific KELYA · convergence downgrade (trim) · time-based 60-DTE) → "thesis kill (exit all …, 1-2 hard stops) + falsification rails. Trade exits → TERRY." | WQ-678 A, item A8 (same packet, verbatim direction) · VERIFIED |
| LA7 | C5 "cross-agent signal → `outbox/`" → "→ WALTER" | WQ-678 Changelist B, item K57 (optional trims approved under WQ-678 A) · VERIFIED |
| LA8 | FILES `TRADE.md` "Position ideas (KELYA puts)" → "Transmission signal index (§1); no position held" | WQ-678 B, item K54 · VERIFIED |

**Added sentences in d56b476ddf:** every one is a 🔒 pointer to CHARTER_DETAIL (all 15 anchors exist; `b2a-origin`, `b5b-origin` and `b5b-ruled-no-gate` also resolve: VERIFIED), the WQ-719/721 text above, the WQ-678 text above, or "*(Will ruled WQ-719 A and WQ-721 A on 2026-11-18; wording is NEXUS's.)*". I found no new rule without a named ruling.

**LABOR later commits (lighter pass):**

| Commit | Change | Instruction named? |
|---|---|---|
| c7fbbd9a56 | Q2 ECI wedge paragraph replaced by the Q3 result; "AHE now joins U-3 on the do-not-trust list" becomes "AHE is a reported gauge again" | "Will go 12:42 ET" on `reports/2026-11-26_file-sweep.md` (subject) · a state update, not a rule |
| c7fbbd9a56 | boot.py runtime "~6s" → "~100s (103.4 s measured 2026-11-26)" | same · a fact |
| c7fbbd9a56 | Brier headline "0.348, n=13" → pointer to the scoreboard ("0.324" at 11/20) | same · a fact |
| c7fbbd9a56 | T-04 send row "U-3 ≥5.0%" → "EPOP fell ≥0.5pp over 6 months AND ≥0.3pp over 3 months (re-specced 2026-08-07, BD-15; U-3 is never a trigger)" | same. This is a threshold text change, but STATUS.md at the baseline already carried T-04 as EPOP ≥0.5pp/6m AND ≥0.3pp/3m and "T-03/T-04 U-3 bars RETIRED" (`git show 4b9e693680:AGENTS/LABOR/STATUS.md`, lines 44–45). The edit aligns a stale mirror with that · VERIFIED |
| 1b72f82703 | BD-23 summons-gap cover reworded ("BD-23 … was never this gap; Will dropped it 2026-11-26"); BUILD_DEBT "live items only", closed rows move to BUILD_DEBT_CLOSED.md | "Will's three rulings 15:40 ET" (subject) and "Will 2026-11-26" (text) |

---

## OSPREY: trim commits c28e59fe8d (11/18), then d7447add98 (11/19)

c28e59fe8d took the file from 55,293 to 49,897 B. It is the first commit under 50,000 B, so it is the trim. d7447add98 trimmed again, to 49,122 B. The archive is `AGENTS/OSPREY/archive/CLAUDE_HISTORY_2026-11-18.md` (§1–§9 at c28e59fe8d, §10 added at d7447add98). The automated search found every removed sentence of both commits in the archive (VERIFIED). Below, V = `git show <sha>:AGENTS/OSPREY/archive/CLAUDE_HISTORY_2026-11-18.md | grep -F "<phrase>"`.

| # | Old text | Class | Where it lives now / surviving text | Verification | Result |
|---|---|---|---|---|---|
| O1 | "*(C4 own-charter fix 2026-10-15 … No authority, route or threshold moved; PROME verifies.)*" | HISTORY ONLY, moved verbatim | archive §8 | V "C4 own-charter fix 2026-10-15" | found · VERIFIED |
| O2 | EXIT RULES stamp paragraph: "Prior rail amendment / re-read: 2026-10-09 … Kill rail re-derived: 2026-08-15 … **Cite the SECTION, not the line** — a line anchor in a file that edits itself is a dangling pointer …" | HISTORY ONLY, moved verbatim. Residue: "Cite the SECTION, not the line" is a rule-shaped maxim that sat inside a history parenthetical; no copy remains in the charter | archive §1 | V "Cite the SECTION, not the line" | found · VERIFIED |
| O3 | "SUPERSEDED 2026-09-19: *"no vessel-strike incident in Black Sea … for 21+ days"* — the geography half is UNCHANGED (Will's 2026-09-08 ruling governs it …); only the hull-class and attacker-direction halves are added." | HISTORY ONLY, moved verbatim (superseded letter). The charter keeps "the geography half is UNCHANGED"; the live Channel-3 letter with its geography stays (trim line 159) | archive §9 | V "only the hull-class and attacker-direction" | found · VERIFIED |
| O4 | Test-4 direction paragraph ("this ruling makes the falsifier EASIER to trigger … margin ONE DAY …") and Test-3 paragraph ("… `GATES.tsv:9` states … *"Watch-only: NO capital path."*") | HISTORY ONLY, moved verbatim (the argument for a 9/19 self-ruling) | archive §2–§3 | V "margin ONE DAY"; V "Watch-only: NO capital path" | found · VERIFIED |
| O5 | "⛔ **MEASURE THE CLOCK FROM THE LEDGER, NEVER FROM MEMORY** (the §1 preamble already says this …): both figures published that day … NOT ROWS IN `STRIKES.tsv`" | HISTORY ONLY, moved verbatim. The rule survives: "Measure pauses from the ledger's newest in-channel `Date`, not from memory." (trim line 151) | archive §4 | V "MEASURE THE CLOCK FROM THE LEDGER" | found · VERIFIED |
| O6 | Thesis-kill "SUPERSEDED 2026-08-10: *"Full ceasefire/peace deal in force …"*" | HISTORY ONLY, moved verbatim (superseded text) | archive §6 | V "Full ceasefire/peace deal" | found · VERIFIED |
| O7 | §3 "SUPERSEDED 2026-08-15 … "Brent sustains a break >$85 …"" | HISTORY ONLY, moved verbatim (superseded text) | archive §7 | V "Brent sustains a break" | found · VERIFIED |
| O8 | Band re-centre history ("approved-but-sequenced 2026-08-17 … two Will rulings … HAWK's basis-pair audit … Will RULED IT WITHDRAWN 2026-09-08 …") | HISTORY ONLY, moved verbatim. Kept: "**WITHDRAWN by Will 2026-09-08.** **The band is unchanged: ~30%, 25-35% [EST], KB-OSPREY-029 …** OWED-6 closes." | archive §5 | V "approved-but-sequenced" | found · VERIFIED |
| O9 (d7447add98) | OSP-01/02/03 resolution and VOID paths ("No VOID path … GS-claim-only = FAILED regardless …") | HISTORY ONLY, moved verbatim; the predictions are resolved | archive §10, "(all RESOLVED 2026-07-31)"; PREDICTIONS.tsv shows OSP-01 FAILED, OSP-02 CONFIRMED, OSP-03 FAILED, all dated 2026-07-31 | `git show d7447add98:AGENTS/OSPREY/thesis/PREDICTIONS.tsv \| grep ^OSP-0` | VERIFIED |

**OSPREY changes attributed to a named ruling** (d7447add98; the commit subject names none, the text does):

| # | Old → new | Attributed to |
|---|---|---|
| OA1 | Closeout step 14 "Mandatory every session, even no-change — minimum is refreshing the `As of:` stamp + STATUS commit hash" → rewrite only on change; fix the pin only on PIN-UNRESOLVED | WQ-719 A, WQ-721 A (in the text) |
| OA2 | Routing discipline "(refresh `NEXUS_BRIEF.md` every closeout, HAWK reads it at its boot)" → "(`NEXUS_BRIEF.md`, rewritten on change per step 14; HAWK reads it at boot)"; FILES row "Refreshed every session" → "Rewritten at closeout only on a change (14)" | follows from WQ-719 A through step 14 · INFERRED |

**Added sentences:** only pointers ("History moved verbatim → … §N") and the WQ-719/721 text. No new rule without a named ruling.

**OSPREY later commits (lighter pass):**

| Commit | Change | Instruction named? |
|---|---|---|
| 0d64dead68 | memory pointer path fixed; "(Mirror of …)" tags dropped ×4; "none owed as of 2026-10-08" dropped; strike_feed and BOARD paths made cwd-proof; "~501 KB (measured 2026-09-15)" → "measure it with `measure.py`"; SIG provenance dropped; "File-based mail is being overhauled" sentence dropped | "PROME fix-now brief 2026-11-29 (Will 13:29 ET "go")" (commit body). Paths, history and stale status only; no rule moved · VERIFIED |
| ea6e7a51ac | FILES row for strike_feed: "committed `feed/MATCHES_<date>.tsv`, diffed against `STRIKES.tsv`" → "committed `feed/HINTS_<date>.tsv` …; ledger rows within ±1 day sharing a token are HINTS, never absorbed (L1320, 12/01)" | "PROME decision 2026-12-01 on Will's 00:02 ET word" (body) and L1320 · this changes what the tool does, not a research threshold |

---

## FALCON: trim commit f522ed5c8b (11/19)

The archive is `AGENTS/FALCON/archive/CHARTER_HISTORY_2026-11-19.md`, H1–H14, each a BEGIN/END block. All 14 `[H<n>]` markers are in the charter and all 14 sections exist (VERIFIED). Below, V = `git show f522ed5c8b:AGENTS/FALCON/archive/CHARTER_HISTORY_2026-11-19.md | grep -F "<phrase>"`.

| # | Old text | Class | Where it lives now / surviving text | Verification | Result |
|---|---|---|---|---|---|
| F1 | "**Verified working at build time:** at `--days 4` …" | HISTORY ONLY, moved verbatim | H1 | V "Verified working at build time" | found · VERIFIED |
| F2 | "⚠️ **ADDED 2026-09-14 BECAUSE ITS ABSENCE WAS THE DEFECT.** … PROME caught it at the 9/14 closeout …" | HISTORY ONLY, moved verbatim; the ⛔ SCRATCH rule and the 🔴 CARRIED OPEN rule stay | H2 | V "ADDED 2026-09-14" | found · VERIFIED |
| F3 | "Measured on the day it was built: **all five rows were 7 days past their own `Stale_By` …**" | HISTORY ONLY, moved verbatim; "A file-scoped freshness check cannot protect leg-scoped risk … never a widened `Stale_By`" stays | H3 | V "Measured on the day it was built" | found · VERIFIED |
| F4 | "⚠️ **SUPERSEDED … the old rule was `rc 1 = new print(s) at/below the 18/day fresh-leg bar` …**" | HISTORY ONLY, moved verbatim (a retired rule) | H4 | V "18/day fresh-leg bar" | found · VERIFIED |
| F5 | Kharg veto "Historical description follows … **INVERTED codes:** rc 1 … rc 0 = quiet = UNINFORMATIVE … this script can only veto, never fire." | HISTORY ONLY, moved verbatim. The gate it served (GATE-TERRY-006) was retired 2026-08-20, and the live text keeps "a ZERO carries NO information whatsoever" and "NEVER let this series carry an ABSENCE or DURATION claim" (trim line 77) | H5 | V "INVERTED codes" | found · VERIFIED |
| F6 | "✅ **Checked 2026-09-14: `cut -f2 board_log.tsv | sort | uniq -d` returned EMPTY …**" | HISTORY ONLY, moved verbatim | H6 | V "returned EMPTY across 133 rows" | found · VERIFIED |
| F7 | "*(The 7/31 fleet audit found 5-of-5 content-stale briefs had REFRESHED …)*" | HISTORY ONLY, moved verbatim | H7 | V "5-of-5 content-stale" | found · VERIFIED |
| F8 | "(NEXUS schema amendment 11, **which supersedes amendment 10's timestamp comparison**; DAEDALUS packet 2026-10-14)" | RULE UNCHANGED, REWORDED. New: "(NEXUS schema amendment 11; DAEDALUS packet 2026-10-14)". The precedence clause was **deleted, not archived** (it is not in H7). The operative check (the pin must equal STATUS HEAD) stays, so the meaning is identical | none | V "supersedes amendment 10" | SEARCH-NOT-FOUND in archive · VERIFIED deleted |
| F9 | "**Build-phase note:** this scaffold was committed by DAEDALUS … FALCON's own auto-push regime starts at its first live session." | HISTORY ONLY, moved verbatim (the build phase is over) | H8 | V "Build-phase note" | found · VERIFIED |
| F10 | FILES drift notes (KB "66 rows thru 7/30"; STRIKES "31 rows thru 7/30"; backfill DONE; ANALYSIS "said 7/27 was live") | HISTORY ONLY, moved verbatim; every "resolve from the FILE, never from this cell" rule stays | H9–H12 | V "66 rows thru 7/30"; V "founding-mandate backfill" | found · VERIFIED |
| F11 | HAWK legacy scripts: "all five exit `rc=0` … Rejected on scope …" and "*(Historical, 7/27: flagged to HAWK …)*" | HISTORY ONLY, moved verbatim; "Nothing was rebuilt — every FALCON-owned function already has a better live instrument" stays | H13–H14 | V "War Day 148/51" | found · VERIFIED |

**FALCON changes attributed to a named ruling:** Read→write pairing "NEXUS_BRIEF (write 14, mandatory every session)" → "only when a figure, threshold, or cross-desk send or wait in it changed; WQ-719 A"; step 14 "Mandatory every session, even no-change" → rewrite on change (WQ-719 A); ORDERING narrowed to "in a session that writes the brief" and the pin check to "when you commit the brief" (follows from WQ-719 A · INFERRED); the PIN-UNRESOLVED sentence (WQ-721 A); FILES row (WQ-719 A). The WQ-720 named in the commit subject changed `workbook/EXIT_PROTOCOL.md`, not the charter: the charter diff has no kill-#2 change (VERIFIED).

**Added sentences:** the archive header pointer, the [H] markers, and the WQ-719/721 text. No new rule without a named ruling.

**FALCON later commit (lighter pass):**

| Commit | Change | Instruction named? |
|---|---|---|
| d39ba740b8 | Hormuz bands: canonical source "`domain/FRESH_LEG_BASELINE.md`" → "the script's `BAND_EDGES = (10, 14, 18)` … mirrored in FRESH_LEG_BASELINE.md row 2"; the band values are unchanged | "WQ-753 A, Will 11/25: 18 is a judgment and not a finding" (text) |

---

## AEOLUS: trim commit cd909ce53c (11/19)

The archive is `AGENTS/AEOLUS/archive/CHARTER_HISTORY_2026-11-19.md`, §1–§7. Every pointer (§1, §2, §3, §5, §6, §7) resolves. §4 has no pointer in the charter: it holds a deleted first-run note (VERIFIED). The automated search found every removed sentence in the archive. Below, V = `git show cd909ce53c:AGENTS/AEOLUS/archive/CHARTER_HISTORY_2026-11-19.md | grep -F "<phrase>"`.

| # | Old text | Class | Where it lives now / surviving text | Verification | Result |
|---|---|---|---|---|---|
| T1 | Boot step 6c: "**What happened:** the C5 →5 Rhine trigger … 2026-09-10/11/12 … I was dark 9/11→9/18 … **Why the trigger is not at fault** …" | HISTORY ONLY, moved verbatim; the step's four-part procedure and "Never back-fill a score … never let a historical fire silently expire" stay (trim line 43) | §1 | V "I was dark 9/11" | found · VERIFIED |
| T2a | "🔴 **PATH FIXED 2026-08-21 …** It is DEAD from my launch cwd … The guard I built … could not run …" · "it prints an error and the step still LOOKS executed … Guard correctness and guard wiring are independent properties; 8/13 tested the first and never tested the second." | HISTORY ONLY, moved verbatim | §2 | V "PATH FIXED 2026-08-21" | found · VERIFIED |
| **T2b** | "**Anything I add to a closeout must be run from the launch cwd once, before it is written down as a step.**" | **RULE CHANGED OR LOST.** This is a standing "must" about all future closeout steps, and it was moved out with the incident. The charter pointer describes §2 only as "The 8/21 path fix and why its failure was invisible", and no other sentence in the charter says it (no "cwd" anywhere in the trim charter). The text exists word for word in §2, but no longer stands in the charter, so it is lost from the rules. Nothing in the trim names a ruling for it | §2 only | V "must be run from the launch cwd"; search the trim charter for "cwd" | found in archive; SEARCH-NOT-FOUND in the charter · VERIFIED |
| T3 | "⚠️ **Why this exists …** On 2026-08-13 `water/` gained five bodies of work … Nothing disciplines the orchestrator." | HISTORY ONLY, moved verbatim | §3 | V "Nothing disciplines the orchestrator" | found · VERIFIED |
| T4 | "*(On its first run this check found two live gaps — `wildfire/` and `hurricane/` …)*" | HISTORY ONLY, moved verbatim (no pointer left) | §4 | V "two live gaps" | found · VERIFIED |
| T5 | Superseded 8/13 text "sustained below minimum AND Duisburg cutoff", its defect, superseded persistence clause "10 consecutive days", and the 8/27 charter-drift note | HISTORY ONLY, moved verbatim (superseded triggers). The live trigger ("fires when BOTH, on the 3 MOST RECENT COMPLETE days", Kaub 40 / Duisburg-Ruhrort 180, WQ-562) and the AEO-11 note stay | §5 | V "10 consecutive days" | found · VERIFIED |
| T6 | Superseded 25/153 rule line and rows; "Why it was retired … 0 of 26 years"; 10/31 at-encoding read "NOT MET … 57.156 / 52.354 / 41.156 …" | HISTORY ONLY, moved verbatim | §6 | V "daily mean ≤ 25 cm" | found · VERIFIED |
| T7 | "The registered fire of 9/28 → 10/22 stands as graded under it, and nothing is re-graded or back-filled." | RULE UNCHANGED, REWORDED (covered by a general rule). Surviving: "⚠️ **Never back-fill a score from a historical fire, and never let a historical fire silently expire.**" (trim line 43) and "As of 9/28 the trigger FIRED ON ITS LETTER" (trim line 203). The specific "stands as graded under the 25/153 key, nothing re-graded" is now only in §6. The meaning is covered · INFERRED | §6 + trim lines 43, 203 | V "stands as graded under it" | found · VERIFIED |

**AEOLUS changes attributed to a named ruling:** "Writeback `NEXUS_BRIEF.md` — curated cross-agent sync (every closeout)" → rewrite only on change, plus the PIN-UNRESOLVED fix, with the old line archived at §7 (WQ-719 A, WQ-721 A in the text); the three mirror rows "every closeout" → "only when … changed (WQ-719 A)". The WQ-704 work and "Rhine exit C5 5->4" named in the commit subject do not touch the charter: the sentence diff has no such change (VERIFIED).

**Added sentences:** pointers and the WQ-719/721 text only.

**AEOLUS later commits (lighter pass):**

| Commit | Change | Instruction named? |
|---|---|---|
| 536ef2f091 | Adds the HDD row (`regime/`, C3) and the USDA PSD row (`crops/`, C2, ledger only); "Five topic folders" → "plus one ledger-only folder" | "(Will 16:03 ET)" in the subject; KB-AEO-315 in the text |
| cf52b318f9 | Adds "Repeat the listing of both folders before any brief to Will and at closeout (Will 2026-11-23)"; NWS alerts command added to the C1/C4 read; boot mail step 0; WALTER intake anchor "after STATUS / MEMORY / LAST_COMPLETION" → "after STATUS"; boundary rule `outbox/` → the owner's `inbox/`; outbound packets go direct to the recipient's inbox under carve-out ①; `outbox/` = crisis only | "five charter mail/alert edits (Will 16:46 ET)" in the subject; the first line also names Will in the text |
| e6f3e66504 | **Routing recipients changed:** C2 channel "MARCO (CPI bridge)" → "CARL (food CPI)"; the crop-condition, SA corn and Australia wheat rows "→ MARCO/CARL" or "CARL/MARCO" → "→ CARL"; the Panama row "C5 → CARL/MARCO" → "C5 → CARL/HENRY"; the CROSS-AGENT table "Crop/drought → food-CPI signal \| MARCO" → "CARL"; the role line drops the named recipients list "{BRENT, CORAL, MARCO}" for a pointer to `_NETWORK.md`. Also adds an El Niño ownership line | The subject names "Will 18:17 ET". KB-AEO-323 quotes Will as "Okay lets proceed." given on a pasted review, and calls these mirror corrections (CARL holds food CPI; C5 was already repointed from MARCO on 2026-07-31). The El Niño line names KB-AEO-322 (Will's verbatim words, VERIFIED in the KB row). **Residue:** these are route changes made under a general go-ahead, and the KB row says "No … route authority changed". AEOLUS's own packet to PROME says `AGENTS/_NETWORK.md` lines 132 and 222 still route food CPI to MARCO, and root says `_NETWORK.md` wins on disagreement. The content of the pasted review is UNKNOWN |
| dee93c0d51 | Adds an exit rule "European low water ended": Kaub daily mean ≥77 cm on 10 consecutive complete days; "moves no score, and the →5 trigger above is untouched" | "WQ-741 A" with record `PROME/proposals/2026-11-23_wq741-742-743-RULED.md` (text) |

---

## Findings summary

1. **RULE CHANGED OR LOST: AEOLUS, cd909ce53c (T2b).** "Anything I add to a closeout must be run from the launch cwd once, before it is written down as a step." It moved out with the 8/21 path-fix history into archive §2. The charter pointer calls §2 history, the charter has no other copy of the rule, and no ruling is named. Restoring the one sentence to closeout step 2b would cost about 110 B; AEOLUS is at 48,512 B.
2. **Reworded rules (3):** LABOR L17 (the Tier-1 / BRIEFS_MAP line, same meaning); FALCON F8 (the clause "which supersedes amendment 10's timestamp comparison" was deleted, not archived; the operative check is unchanged); AEOLUS T7 (the 9/28 fire "stands as graded" sentence, now covered only by the general never-back-fill rule).
3. **Residue, not counted as rule changes:** OSPREY O2 ("Cite the SECTION, not the line" was a rule-shaped maxim inside a history note; it is now archive-only). LABOR LA2: the >7d banner re-stamp and the standing pin-equals-HEAD duty were dropped under WQ-719 A / WQ-721 A; the rulings are named, but whether they reach that far is UNKNOWN. AEOLUS e6f3e66504: route recipients changed (MARCO → CARL, MARCO → HENRY) under a general "proceed", and `_NETWORK.md` still disagrees.
4. **Pointers:** all resolve (LABOR 15 h1119 anchors plus 3 older anchors; OSPREY §1–§10; FALCON H1–H14; AEOLUS §1–§7). Unresolved: 0.

## Not covered

- I did not verify that the named operator rulings (WQ-719 A, WQ-721 A, WQ-678 A/B, WQ-720, WQ-741 A, WQ-753 A, WQ-562, L1320, the Will timestamps in commit subjects) say what the desks encoded. I only checked the WQ-678 packet text against LABOR's edits, and the WILL_QUEUE row 719 summary.
- I did not read every word of each archive file. I matched each removed sentence by its first 120 characters (normalized) and read the full blocks for LABOR h1119, all of FALCON's archive, and the AEOLUS and OSPREY section headers. An edit after character 120 inside a moved sentence would be missed: UNKNOWN for that tail.
- I did not run a separate check that the unchanged sentences around each hunk are byte-identical; `difflib` treats them as equal, which is enough for this scope.
- I did not check working-tree (uncommitted) copies of the four charters, the other four of the "eight desk charters" in 4b9e693680, or any desk files besides CLAUDE.md and its named archive (except LABOR STATUS for T-04 and OSPREY PREDICTIONS for OSP-01..03).
- I did not test whether the archive files are boot-read. That they are not boot-read is INFERRED from their names and the charters' wording.
