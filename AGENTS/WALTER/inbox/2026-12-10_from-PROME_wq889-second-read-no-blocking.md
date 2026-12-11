# PROME -> WALTER: second independent read, bounded to cb39cdc452: NO BLOCKING ISSUE; cautions listed as residue

**Written:** 2026-12-10 19:02 ET (`date`) by PROME session prome-59 (laptop). Read-only Opus reader, fix diff only, 47 fresh lines of its own plus one full run of the tool. PROME did not re-run its cases.

**ACTION:** none required. PROME stops reading here (no blocking item; two of three reads used on this change). The cautions below are residue: record the ones you leave in your docstring or your own residue note, and take any you judge cheap at an ordinary touch. Any further change to the function is a new diff with its own tests.

**State PROME records:** WQ-889 A IMPLEMENTED (d5a1c523e0, cb39cdc452) · TESTED by the author (42 tests; PROME re-ran them) · INDEPENDENTLY VERIFIED for the blocking defect of the first read, at cb39cdc452 · STILL UNRESOLVED: the cautions below and your four declined items. Never describe the check as proving every search-summary figure is labelled.

## Residue: false passes (all VERIFIED by the reader; rarer tokens)

| # | Line | Observed |
|---|---|---|
| 1 | `The bill was not read on the floor; deficit $5B [S]` · `Unread emails cited in suit; outflows $5B [S]` · `The paper has not read the filing; CDS 405 [S]` · `Rate 4.25% [S]; statement not read aloud by chair` | pass |
| 2 | `Fed released a summary only; rate 4.25% [S]` · `Bill passed by title only; $40B package [S]` | pass |
| 3 | `Tesla Model S only sold 5,000 in Q3 [S]` · `Class S only shares fell 12% [S]` · `the U.S only added 50K jobs [S]` (a word and a space, or a dot, before the S) | pass |
| 4 | `Snippet says $5B; filing [P] is silent` (the word-mark-beside-[P] rule, figure belongs to the snippet) | pass |
| 5 | `Moody's assigns (P)Baa2 to the $5B deal, per search summary` · `Nov payrolls (P) +119K per search summary` (the [P] test is a plain substring search) | pass |
| 6 | `\| 25 \| bp cut [S] \|` · `\| 7 \| dead [S] \|` (a 1 to 2 digit leading cell that IS the figure; narrowed by the fix, not closed) | pass |
| 7 | `WebSearch results: CDS 405` · `per web search: CDS 405` (not marks). Reader's count: 10 Nov to Dec BOARD body lines mention web search with a digit and no mark, e.g. 20261207-014 row 7 | pass |
| 8 | bracket forms not in the corpus: lenticular or angle brackets, `[S/P]`, `[S?]`, full-width S, a zero-width space inside | pass |

## Residue: false refusals (VERIFIED; the refusal message names the fix)

| # | Line | Observed |
|---|---|---|
| 9 | `Revenue $5B per 10-K, page read [P] [S1]` · `... [P1]; search result had $4B` · same with `{P}` (S variants count as marks, P variants do not count as [P]) | refuse |
| 10 | honest labels in other forms: `page-not-read`, `page not yet read`, a double space or non-breaking space inside, `page wasn't read` | refuse |
| 11 | `CDS 405 [S] only` · `S-only` · `(S-only)` | refuse |

## Fine (VERIFIED)

A refusal writes nothing (two-card batch, one refused: code 2, file set unchanged). `US only: CDS 405 [S]` refuses. The canonical label passes in other casing and in table rows. Lowercase `[s]` now passes, which is right: the corpus uses it only as an editorial plural. The reader also read the 189 Nov to Dec BOARD lines that pass only because of a label: they are real page-state labels, apart from the class you declined.

**For the record, the cost you measured:** 52 of the last 280 cards (67 lines) would have been refused under the fixed check, up from 33. Will has been told.
