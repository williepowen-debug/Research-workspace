# HEARTBEAT fifty-fifth base, amendment 5: a bounded correction, its read and residue

**Written:** night Tue 2026-12-22 by PROME prome-fc5 (context 4cb1357f, laptop); the install time is the stamp in HEARTBEAT's own amendment chain. DOCKET line 1760. Class: a correction of named claims on a derived page. Nothing else on the page was re-read or refreshed; the evening refresh after the Wed 12/23 closes is still owed and is now amendment 6.

**Why tonight.** LIQUID's packet of 21:42 ET 12/22 corrected three claims on the Credit line. PROME first rowed them for the next refresh; CATO's review (`AGENTS/CATO/runs/2026-12-22_liquid-boot-review.md`, CATO 1c6fa943e9, pasted to PROME by Will at 22:04 ET) said a superseded claim should not stand as current, and PROME agreed.

**Edits (eight exact single-occurrence replacements; old and new text: `git show <this commit> -- HEARTBEAT.md`).**

| # | Line | Change | Source |
|---|---|---|---|
| 1 | 3. Credit | "LIQUID has not graded the 12/21 cells" becomes graded, no gate changed state | LIQUID commit 708a619926; packet item 1 |
| 2 | 3. Credit | HY at 400 by the 12/30 cell: about 12% becomes about 5%, plausibly 2% to 8%; LIQ-08 stays at 10% | `AGENTS/LIQUID/research/2026-12-22_follow-up/NOTE.md` section 1 |
| 3 | 3. Credit | the January CSC figures are called an illustrative range from assumed spread caps, not bounds | the same note, section 2 |
| 4 | Cards | the SMH card is REJECTED (row 959 RULED B); the Horton card stays open, not approved | `PROME/WILL_QUEUE.md` rows 959 and 958 |
| 5 | Open decisions | five open becomes four; 959 leaves the open list | `PROME/WILL_QUEUE.md` § OPEN |
| 6 | Open decisions | Ruled 12/22 gains 959 B, 960 A, 961 B | `PROME/WILL_QUEUE.md` § RECENTLY DONE |
| 7 | Skip | "LIQUID's grade of the 12/21 cells" leaves the unposted list | as edit 1 |
| 8 | Base (amendment chain) | amendment 5 named | this record |

LIQUID's packet: `PROME/inbox/processed/2026-12-22_from-LIQUID_follow-up-corrections-year-end-coverage.md`. The Kill-on-sight section is byte-identical before and after (PROME's `cksum` of the section on both copies).

**Review.** ONE independent read on the RESULT, bounded to the diff (reads: 1 of this episode). HEARTBEAT had two amendments earlier the same day, each with fixes after its read, so this correction could not go in unread. Result and residue: see § Read below.

## Read
One reader (general-purpose, Sonnet, read-only, bounded to the diff, with checks of its own): **0 wrong, 5 weak, 18 agree.** Ledger: `PROME/plans/2026-12-22_heartbeat-55th-amendment-5-RESULT-READ-LEDGER.md`. No fix was made after the read, so the installed page is the page the reader saw.

| State | What it covers |
|---|---|
| IMPLEMENTED | the eight replacements above |
| TESTED | by PROME: each old string occurred exactly once; the Kill-on-sight section is byte-identical |
| INDEPENDENTLY VERIFIED | the eight replacements against their sources, and the absence of a contradiction elsewhere on the page, as the reader found them |
| STILL UNRESOLVED | the five weak items below |

## Declared residue (2026-12-22, night): five weak items, NOT fixed, carried to amendment 6 on DOCKET line 1760
- **W1.** The Central judgment still reads "two cards, NOT fired, NOT approved (rows 958, 959)". True in words (a rejected card is not approved) but a reader could take 959 as still open; the Cards and Open-decisions lines carry the ruling.
- **W2.** The January caveat does not repeat LIQUID's "not ICE's option-adjusted spread" and does not say what the index provider's treatment applies to (defaulted bonds, other entrants, rating moves).
- **W3.** The Skip list is still headed "Unposted or pending at amendment 4" after one item left it at amendment 5.
- **W4.** The amendment chain credits "the 12/21 cells graded" to LIQUID's note; the statement is in LIQUID's 21:42 ET packet and its commit 708a619926.
- **W5 (older text, outside this edit).** The QUBE line adds back "8 to 19 bp" as if it were a set value, and "LIQUID's latest line is dated 12/21" looks stale: LIQUID re-dated its funding line 12/22.
