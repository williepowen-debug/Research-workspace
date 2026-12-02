# OTTO boot audit — 2026-12-01 21:49–22:0x ET (s053, Claude Code, Opus 5.5)

**Ask (Will, 12/01):** boot, audit the process, report what works vs not; focus on friction/confusion for an incoming model.
**Method:** ran Startup steps 0–6 as written, from a cleared context; checked each surfaced alarm against the artifact it names. No OTTO file changed except this one. Independent of CATO's in-progress `AGENTS/CATO/runs/2026-12-01_2142_otto-architecture-review.md` (staged by CATO, not read).

## Step-by-step result

| Step | Ran | Result | Friction |
|---|---|---|---|
| 0 pull | fetch only | HEAD == origin/master (0/0); CATO has 3 staged + 2 modified paths in the shared index → pull skipped per desk stop | F1, F8, F9 |
| 1 STATUS | read whole | 23,497 B, 72% of budget; boot pointer + Next line orient fast | F7c |
| 2 LAST_COMPLETION | read | 2,403 B; clear WILL_NEEDS / FOLLOW-UP / skipped controls | — |
| 3 MEMORY | read | 10,588 B; NEXT SESSION list is the action spine | F1, F6 |
| 3a LESSONS | read | 11,209 B; 30 evidence-linked rows | F5 |
| 4–5 boot.py | 4.3 s, rc 0 | 6 OPEN, 0 overdue; OTTO-10 NEEDS_VERIFY, OTTO-11 STUCK; 5 "sweep now" rows | F2, F3, F7d |
| 5a corrections | rc 0 | 0 NAMED unreceipted | F7a |
| 5b inbox census | rc 0 | 0 top-level, 0 WALTER | — |
| read-cap | rc 0 | all whole reads under budget; WINTERKORN_MEMORY and WINTERKORN.md 98% (WINTERKORN's reads) | F7b |

## Friction, ranked by confusion cost to an incoming model

| # | Finding | Evidence | Suggested fix (owner) |
|---|---|---|---|
| F1 | **Two live instructions on boot step 0.** Charter says "Do NOT pull if other desks have uncommitted work"; MEMORY NEXT item 0 says the charter stop is wrong, follow root's route. A new model must choose which to disobey. | CLAUDE.md step 0; MEMORY.md L46; draft `research/2026-12-01_tuneup/CHARTER_DRAFT_WQ802.md` § 2.7 | Will's word on the WQ-802 second edit (pending). |
| F2 | **Catalyst "sweep now" alarm is mostly noise.** 5 rows flagged; 4 already carry RESOLVED / SWEPT / PASSED notes (rows 27, 29, 30, 31). ~~The one genuinely unswept row (28) is buried among them.~~ **Corrected at closeout 22:1x ET: row 28 also carries a WINTERKORN 11/27 "FIRED — outcome… GRADED by the 11/24 petition" entry mid-note, so all 5 of 5 were already acknowledged; the alarm was 100% noise this boot.** An acknowledgement can sit anywhere in the note, not only at its start, so the fix must not key on a prefix alone. OTTO-36's resolve row (36) shows as IMMINENT 12/04 though graded FALSIFIED 12/01. Header says "last 10 days = since last closeout" when the last closeout was 11 minutes earlier. Charter step 5 makes the model do the swept/unswept split by hand against STATUS. | `docket/CATALYSTS.tsv` rows 27–31, 36; `scripts/catalyst_countdown.py` L166–169 (no notes-column read) | Script: treat notes starting RESOLVED/SWEPT/PASSED as acknowledged, print them as one count line, list only unannotated rows; drop or fix the "since last closeout" label. (OTTO script; WINTERKORN owns the rows) |
| F3 | **boot.py's last line contradicts the charter order.** Footer: "Next: read STATUS.md → LAST_COMPLETION.md → MEMORY.md, then report." The charter runs boot.py at step 4, after those reads, and still owes 5a and 5b. A model that trusts the script's final line re-reads or skips 3a/5a/5b. | `scripts/boot.py` summary footer | Footer: "Next: step 5a corrections check, 5b inbox census, then report." |
| F4 | **Charter weight vs boot relevance.** 45,407 B, 91% of the 50,000 B ceiling. Startup + inbox ≈ 5 KB; the rest loads before work starts: 30-row Doc Ownership table, short-seller monitoring, CVNA lesson, ~2.5 KB Carvana servicing-fee research correction, glossary. The Carvana block is research content, not an operating rule. | `read_cap_check.py --agent OTTO` | Move the Carvana fee correction to THESIS/research with a one-line pointer; consider Short-Seller and Fraud Mechanisms → reference doc. (OTTO, Will-gated charter edit) |
| F5 | **Numbering collisions and a rule stated twice.** "Step 3a" = LESSONS read (Startup) and combination watch (Inbox protocol); the INBOX paragraph's "step 3a below" points into a different list. The inbox rule is stated in both step 5b and the bold INBOX paragraph, so every amendment must edit two places (the WQ-802 second-edit draft does exactly that). | CLAUDE.md Startup + INBOX paragraph | Rename inbox-protocol step to "I-3a" or similar; keep one statement of the inbox rule, the other a pointer. |
| F6 | **Stale how-tos sit beside a block.** MEMORY L18 says Verita blocks this box, never work around it; L29 and L33 still give the working POST recipe and cert-fetch steps. L19 says CourtListener search works unauthenticated; L21 says it 401s anonymously. A skimming model can act on the older line. | MEMORY.md L18/19/21/29/33 | Fold L29/L33 under L18 as "historical recipe, site now blocks"; delete L19's superseded clause. (OTTO) |
| F7 | **Script wording that reads as alarm while passing.** (a) corrections check: "still BLOCKING until receipted" in a PASS, rc 0 (it means NAMED rows would block; there are 0). (b) read-cap 70–75% band: "this check CANNOT tell which case you are in… Only the owner knows" — STATUS does not record whether it was just rotated, so the model cannot know either. (c) STATUS at 72%, 915 B from the rotate trigger. (d) boot.py runs staleness with `--quiet`, so the only line shown is the "22 TSVs NOT scanned" caveat with no verdict; unquieted it is 3 ok / 8 FROZEN, nothing owed. | tool outputs this boot | (a)(b) fleet script owners via PROME; (b) OTTO could note "last rotated <date>" in STATUS header; (d) boot.py prints a one-line verdict count. |
| F8 | ~~Hook count disagrees with git.~~ **WITHDRAWN 21:5x ET:** `scripts/session_banner.sh` L41–42 counts porcelain lines correctly; CATO committed at 21:49:40, so the tree changed between the hook and my snapshot. Timing artefact, not a defect. | `scripts/session_banner.sh` L41–60; CATO `85c9ed5483` | — |
| F9 | **Shared-index hazard not surfaced at boot.** CATO has staged files; a bare `git commit` from OTTO would carry CATO's review into an OTTO commit. The pathspec rule covers it, but the boot does not say "another desk has STAGED files", which is the more dangerous state than merely modified. | `git status --short` (A entries) | Banner or boot.py: name staged-by-others separately. (fleet, low) |

## Addendum 21:5x ET — after PROME's message (prome-f5)

- **Inbox count was overtaken, not wrong at the time:** census ~21:50 read 0; PROME's packet landed 21:51:42 (`644fe1a1e1`), NEXUS's 21:53:01 (uncommitted by NEXUS at 21:54). New count 2. Both are substantive work (PROME: 9 judgment asks + 2 findings from Will's read of the 29 WINTERKORN closures; NEXUS: 7 asks incl. a "series high" factual correction that must go through WALTER's corrections register).
- **Decision scope corrected:** the pending ruling is the whole second charter edit (`research/2026-12-01_tuneup/CHARTER_DRAFT_WQ802.md` § Second edit, 2.1–2.7), not the pull rule alone; WQ-802 itself is RULED A. Fixes F4/F5 stay out of that commit (PROME: the third read is the last).
- **Tricolor owed item corrected:** the docket list is already exported (ML-413); what is owed is PDFs (Dkt 1484; Holman's twelfth application ~12/07–12/10).
- F7a, F7b, F9 sent to PROME for routing: `PROME/inbox/2026-12-01_from-OTTO_boot-tool-wording.md`.

## Fixes applied (Will's go, 22:17 ET 12/01)

- **F2:** `scripts/catalyst_countdown.py` `ack_marker()`: a fired row is acknowledged only if an upper-case outcome token (RESOLVED/SWEPT/PASSED/FIRED/GRADED/CLOSED/MOOT) sits within 80 chars of an ISO date on or after the event date; future rows only on "RESOLVED EARLY". Acknowledged rows still print, one line each. Tested: 6 matcher cases incl. 4 that must NOT acknowledge (no outcome, outcome dated before event, lower-case, token without nearby date); live run 5/5 acknowledged, OTTO-36 shown resolved early. Window label now states its basis. `boot.py` keep-list extended so the new lines surface.
- **F3:** `scripts/boot.py` footer now names 5a, 5b and step 6, and says 1–3a come before the kit.
- **F6:** MEMORY tooling: Verita block bullet holds only legitimate routes; all Verita how-tos fenced in one HISTORY bullet; superseded "CourtListener search works unauthenticated" dropped; glued words re-spaced on touched lines.

## What works well

| Item | Why it helps a cold model |
|---|---|
| `boot.py` | One command, 4.3 s, rc 0: prices, prediction due-dates, catalyst countdown, WINTERKORN cadence, ledger staleness. |
| Read order ending on action items | LAST_COMPLETION and MEMORY NEXT SESSION hand over an explicit owed list with dates; STATUS boot pointer + Next line orient in one screen. |
| Byte discipline | Every whole read under budget; total boot read ≈ 93 KB including the charter. |
| LESSONS.md | Short, specific, each row tied to evidence; directly usable before a grade or route. |
| Convergence matrix | Source cell named first, colour mapping fixed, arithmetic shown: scores are reproducible, not re-judged. |
| LAST_COMPLETION | Records skipped controls and why, and Will's pending decisions in ready-to-answer form. |
| Single-command checks | Corrections (5a) and inbox census (5b) each one command with a clear rc and count. |
