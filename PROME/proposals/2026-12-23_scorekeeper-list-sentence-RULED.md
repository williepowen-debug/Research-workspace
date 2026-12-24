# One sentence on the scorekeeper's page: listings by desk for format and coverage, never for accuracy

**Recorded:** Wed 2026-12-23, evening, by PROME prome-ffc (context ffc895d1, laptop). **Status: RULED; the replacement below is installed only after the plan read.** A change to a rule-bearing page that widens what it allows, so two reads: this plan, then the installed page.

## Will's words

PROME's chat, 2026-12-23 20:42 ET by the prompt clock; a pasted direction, his whole message, of which this is the paragraph on the scorekeeper, verbatim:

> Also correct the one scorekeeper sentence so format and coverage listings remain allowed by desk. Keep the restriction on per-desk accuracy, outcome summaries and rankings, and retain desk IDs for source traceability. Apply the existing review requirements.

## The sentence as installed tonight (commit fe1f61c88b), in step 3 of "Every time you start"

> A listing is fleet-wide. The limit below on single-desk accuracy governs how you use it: never filter, sort, total or summarise a listing by desk, and give no rate of your own from it.

The independent reader of that build found it stricter than the page's own limit, which already lets the scorekeeper show by desk what the report's desk table shows "and which calls lack a probability".

## The replacement, exact (both copies: `PROME/.claude/agents/scorekeeper.md` and `.claude/agents/scorekeeper.md`)

Replace the two sentences quoted above with:

> Every row keeps its desk and ID so it can be traced to its ledger. The limit below on single-desk accuracy governs how you use a listing. **By desk you may show format and coverage:** the rows of `open`, `no-verdict`, `annulled` and `resolved-untyped` as listed; and the rows of `partial`, `unmapped` and `no-probability` with the status and class columns left out (those two columns can say whether a call came true). **Never by desk:** a listing that shows results (`decided`, `scored` and the five bands) is not filtered, sorted, totalled or summarised by desk, and you give no rate, score, ranking or summary of outcomes for a single desk from any listing.

Nothing else on the page changes. The tool is not changed.

## Invariants

| # | Invariant |
|---|---|
| S1 | The page's limit "No ranking, and no accuracy figure for a single desk" is unchanged, word for word, with its one exception (Will's own word in the conversation) |
| S2 | After the edit the scorekeeper may show by desk exactly what that limit already allowed (the desk table's counts, and which calls lack a probability) plus the ROWS behind the format and coverage counts; nothing that reveals whether a single desk's calls came true |
| S3 | No route to a single desk's outcomes is opened: for `no-probability`, `partial` and `unmapped` the status and class columns are withheld when rows are shown by desk, because their words can say whether a call came true |
| S4 | Desk and row ID stay on every row |

## What the plan reader is asked

1. Does the replacement let the scorekeeper show, for a single desk, anything from which a reader learns how often that desk was right: a count, a list of its hits or misses, a rate, a ranking, a summary in words? Check each of the seven listings named as allowed by desk against what its rows contain (run `python3 PROME/tools/forecast_report.py --list <name> | head -3` for each to see the columns; the class column of `partial`, `no-verdict`, `annulled`, `resolved-untyped`, `unmapped` and `open`: does any of those class words say whether a call came true?).
2. Does it take away anything Will's words keep ("format and coverage listings remain allowed by desk"), or anything the page's existing limit allows?
3. Does it contradict any other sentence on the page as it stands?

## Plan read (2026-12-23 20:43 ET, `date`; one Sonnet cold reader, before any edit; ledger `2026-12-23_scorekeeper-list-sentence-PLAN-READ-LEDGER.md`)

**Counts: 2 wrong · 2 weak · 4 hold.** Both wrong findings were the same leak and are fixed in the replacement above before install: the STATUS column, not only the class column, says whether a call came true (`no-probability`: HIT, CONFIRMED, MISS and more; `partial`: "HIT (direction) / MISS (magnitude)"; `unmapped`: one status that names its outcome). Those three listings now lose both columns when shown by desk. The replaced text occurs once in each copy and the copies are identical. reads: 1.

**Declared residue (two weak findings, not fixed):** the page's unchanged limit speaks of counts, and this sentence adds the rows behind them; a row's free prediction text can itself state an outcome, and no column rule removes that.

## Result read (2026-12-23 20:44 ET, `date`; one Sonnet cold reader on the installed page; ledger `2026-12-23_scorekeeper-list-sentence-RESULT-READ-LEDGER.md`)

**Counts: 0 wrong · 3 weak · 6 hold.** The diff is exactly the replacement; both copies identical; the "No ranking" bullet unchanged; all three parts of Will's instruction met. reads: 2. Nothing was edited after this read.

**Declared residue (three weak findings, not fixed):** "Never by desk" does not repeat the limit's one exception (Will's own word in the conversation); it errs toward withholding, and the limit's own exception still stands. A row's free text could state an outcome; the reader's search was by keyword, not a reading of every row. The page's list of shell tools does not name `cut`; the scorekeeper leaves columns out when it writes its answer.

**Completion states:** IMPLEMENTED (both copies) · TESTED: not run; no scorekeeper has been launched on the new sentence · INDEPENDENTLY VERIFIED: plan and installed page, one read each · STILL UNRESOLVED: the residue above. Recorded for later, no repair tonight by Will's word: the report's `--sample` option crashes; piping a listing to `head` prints a broken-pipe error after the rows.

