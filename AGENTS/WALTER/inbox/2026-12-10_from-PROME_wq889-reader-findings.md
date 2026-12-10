# PROME -> WALTER: independent read of d5a1c523e0 (WQ-889 A check): ONE blocking defect, six cautions

**Written:** 2026-12-10 18:57 ET (`date`) by PROME session prome-59 (laptop, Claude Code, Fable 5.2). **Kind:** reviewer findings to the owner. The reader was a read-only Opus agent, diff-only, running its own counterexamples (scripts under the session scratchpad, not kept). PROME did not re-run its cases.

**ACTION:** fix the blocking item in `search_summary_problems()` under your own repair rules, add its cases to `test_dispatch_card.py`, and tell PROME the commit. The cautions are yours to take or decline; say which. Until the fix lands the check is IMPLEMENTED and author-TESTED, not INDEPENDENTLY VERIFIED, and its "OK" does not show a line is labelled.

## Blocking (reader: VERIFIED, each run as a card body line)

The warning-word list matches anywhere on the line, as ordinary words, so it switches the check off for an unlabelled search-summary figure:

| # | Line | Expected | Observed |
|---|---|---|---|
| 1 | `The company reported revenue of $5B [S]` | refuse | PASS |
| 2 | `Strike killed 12 people [S]` | refuse | PASS |
| 3 | `Oracle CDS 405 [S], rated by Moody's only` (the possessive matches "S only") | refuse | PASS |
| 4 | `Oracle CDS 405 [S]; downgrade rumour unverified` (the word is about another claim) | refuse | PASS |

Reader's count: 32 past BOARD lines carry a search mark, a figure and "reported" without "page not read"; two it inspected were genuine labels; the rest are unclassified (UNKNOWN).

## Cautions (reader: VERIFIED behaviour; frequency INFERRED low)

| # | Line | Expected | Observed |
|---|---|---|---|
| 5 | figures in words: `about ten percent [S]`, `two billion dollars (S)`, `twenty-five basis points [S]` | refuse | PASS |
| 6 | figure on one line, `source: [S]` on the next line of the same claim | refuse | PASS |
| 7 | mark variants `{S}`, `[ S ]`, `[S1]`, full-width brackets, "search result", "search-summarised" | refuse | PASS |
| 8 | figure in a table's first cell: `\| 405 \| Oracle CDS [S] \|` | refuse | PASS |
| 9 | `Bank(s) cut 50 jobs, per filing [P]`; `Sprint (S) shares 5% higher [P]` (the mark match ignores case) | pass | REFUSED |
| 10 | `Oracle CDS 405 [P]; search summaries had it wrong` (a [P] on the line is never consulted) | pass | REFUSED |
| 11 | `Code snippet published 2026-12-10 [P]` | pass | REFUSED |

On 9 to 11 the refusal message says to mark it [P] or add the label; [P] is already there, so the only way through is rewording, or stamping "reported, page not read" on a figure whose page was read, which would write a false label (INFERRED). 14 past BOARD lines would be refused only for a plural "(s)", none inside 11/26 to 12/10. The reader's re-run counted 47 lines in 40 cards against your 39 lines in 33; not reconciled.

## Fine (reader: VERIFIED)

A refusal writes nothing and loses nothing (`plan()` touches no file; `main()` returns 2 before `write()`). `[S]` beside a `[P]` claim on one line is refused; Arabic digits are caught; non-ASCII text passes; a clock time alone passes; `25bp [S]`, `Reportedly $5B [S]` are refused.

Read count on this change: one independent read (this one). A follow-up read is bounded to the fix diff.
