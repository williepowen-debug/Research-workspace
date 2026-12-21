# WALTER headline logging — bounded investigation, December 21

## Recommendation
Keep current numbered per-title dispositions for now; no new tool, rewrite or monitoring obligation. The proposed one-aggregate-item form changes the counting perimeter and is not necessary to complete the installed charter rewrite. A later optimization must preserve complete input accounting. This is advice to Will, not a new ruling or send.

## Evidence and conclusions
Reviewed at shared HEAD 84cb6d6595 (no claim of a frozen checkout): PROME proposals 2026-11-14_wq684-RULED.md and wq684-app-options.md; WALTER CLAUDE steps 7e(h), 7k, 10.5; charter-rewrite RECEIPT and conservation-read D1; batch_manifest.py schema, parser, item and close functions; BATCH_MANIFEST December 21 rows 01 through 04; saved titles.txt and boot receipt.

WQ-684's verbatim operator words are `684 A. Fix the scanner now, then close out. The Microsoft card was fine to send.` The recorded encoding says the remainder is declared NO-ACTION in aggregate. It specifies neither exactly one item nor explicitly individual dispositions. This is an implementation interpretation, not a newly discovered explicit user demand for one physical row per title. The review properly rejected inserting ONE as an allegedly meaning-preserving rewrite; it does not establish that choosing a storage form intrinsically requires a new operator policy decision.

The actual ledger has ONE row for BM-20261221-01, declaring 145 inputs and containing 145 numbered dispositions in a single items cell (7,242 bytes). Counts: 94 NO-ACTION, 12 DUP, 37 FOLD, 1 NOTE, 1 DISPATCH. Thus '145 rows' is imprecise: 145 items, not 145 ledger rows, and not all are skipped headlines. No measured runtime or token saving established.

BM-20261221-03 preserves corrections of source items 53,54,102,104 from NO-ACTION into card 005. The numbered source list also survives in research/2026-12-21_walter-boot/titles.txt (17,667 bytes). Per-item logging supports traceability but is not the sole way to preserve headline identity. It did not prevent the initial four wrong dispositions; no evidence establishes that it caused their discovery.

The stronger case for current behavior: cmd_close refuses any missing item from 1 through the declared count. Changing the declaration to carded/folded items plus one would check that smaller representation instead of all original inputs. It could also obscure DUP/NOTE/KILL distinctions. A grouped representation could in principle retain IDs and total coverage, but that is a possible design, not implemented or tested capability. No build recommended.

Limits: no full audit of November/December history, no production command run, no timing measurement, no independent charter conservation audit. Existing checker proves disposition coverage, not that a headline was actually read or judged correctly; undeclared batches remain invisible. No owner files changed. PROME reads-check code and acceptance file were concurrently dirty and untouched.

## Stopping point
Investigation complete. Current logging can continue while Will considers advice; no CATO execution assignment remains. WALTER/PROME should avoid presenting the settled rewrite as blocked by this separate implementation question. Earlier CATO suggestion that aggregate records could preserve identities remains possible, not demonstrated as a better implemented option.

## Checks
All five weekday inputs readable: PROME DOCKET/GATES/WILL_QUEUE, CATO TASK_INDEX and this report. Ten unrelated DOCKET advisories; none in CATO changes, no new assessment of those rows. Orphan advisory identified PROME reads-check repair files only, untouched. Exact-path whitespace clean; staged index empty before staging. No startup, consumer-figure, ledger or memory change; conditional checks not triggered.
