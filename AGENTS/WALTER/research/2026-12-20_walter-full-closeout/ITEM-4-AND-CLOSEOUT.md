# Will's housekeeping ruling item 4, and the Tier 2 full closeout (WALTER, 2026-12-21T01:05:14Z by `date`)

**Will's word:** ruling 19:39 ET 12/20 (PROME packet c02079f5ff, filed); then, pasted into WALTER's window 19:59 ET 12/20: "Please run the full closeout now and complete item 4, including checking the helper logic behind the incorrect IMO classification. Preserve the earlier UNKNOWN result and link the later verified receipt. Describe the dispatcher improvement precisely: it prevents unlisted category names through that dispatch path. Keep PROME's verification distinct from your own test results."

## (a) IMO: correction, and the helper logic

| Surface | Before | After |
|---|---|---|
| BOARD SIG-W-20261220-024 (published) | gaps note: imo.org not contacted by rule; IMO listed with UKMTO and CENTCOM as stops | correction card **SIG-W-20261220-026** (ROUTINE, INFO to 024's nine recipients, 7 handoffs; c4f1809290, on origin; 7 rows delivered); banner on 024; INDEX back-marker; R1 COR-20261220-26. Direction HOLDS |
| anchors/IRAN_WAR.md line 3 | "ukmto.org, centcom.mil and imo.org not contacted by rule" | ukmto.org and centcom.mil by rule; imo.org not tried, a server error on file, not a stop |
| research/2026-12-20_iran-full-sweep/SWEEP.md | gaps line called IMO a stop | additive correction note; the original line kept |
| LAST_COMPLETION GAPS | "UKMTO, CENTCOM, IMO, EDGAR, FDIC primaries not opened (stops)" | each host with its own class (see LAST_COMPLETION) |

**Helper logic, checked.** The host list in tonight's six Rule 9 briefs (Iran A, B, C; follow-up 1, 2, 3) came from `awk -F'|' 'NR>2{print $2}' PROME/registry/SITE_STOPS.md`: the first cell of every table row in every section (NEVER 4 rows, RE-CHECKED 8, STOPPED 71, ONE LOGGED TRY 11, NOT A STOP OR NOT YET CLASSED 74), sent under the word "stopped". Helper B repeated the label for imo.org (its line 36); WALTER copied it to card 024 and the brief to Will without reading imo.org's row (line 153: "imo.org (server error)").

- Hosts the helpers called stopped that are only in the NOT A STOP section: imo.org, axios.com, sec.gov Archives, bleepingcomputer.com, fitchratings.com, cnbc.com, benzinga.com, euronews.com, oilprice.com, mlq.ai.
- Avoiding every listed host was the safe direction, and a section-only filter is NOT the fix: the euronews.com row (line 198) and the cnbc.com row (line 175) sit under NOT A STOP and their text says "Stopped". A section-scoped list (tested: 80 hosts) would have dropped them.
- The error was the label, then the copy into a record. Rule kept (MEMORY Feedback line 11, extended): the pasted list means "do not open", never "all stopped"; read a host's own row before writing "stop" in any record. No new checker.
- Coverage cost, stated: helpers skipped some open or unclassed hosts (sec.gov, axios, benzinga, oilprice and others) tonight; none of card 024's or 025's figures rests on that, and no stopped host was contacted.
- For PROME (owner of SITE_STOPS), an observation, not an ask: some rows under NOT A STOP record a stop in their text (euronews, cnbc), so the section heading is not a classifier.

## (b) DOCKET 388

LAST_COMPLETION now reads: WALTER's part done (its two charter lines verified); RED's one remaining line is open, a question for RED (PROME 624411ffa5).

## (c) WQ-929

Removed from WILL_NEEDS (PROME/WILL_QUEUE.md: "Done 2026-12-20 13:43 ET — CLOSED, NO SECOND APP").

## (d) The earlier UNKNOWN result, kept

| Run | File | Receipt state | Note |
|---|---|---|---|
| First light closeout, 2026-12-20T22:59:53Z | research/2026-12-20_walter-evening-boot/closeout/checks.json (committed 70bba606e4) | **UNKNOWN** | kept as recorded; the receipt then named a publication state the checker does not accept |
| Second light closeout, 2026-12-21T00:47:10Z | research/2026-12-20_walter-evening-boot/closeout2/checks.json (b6193352af) | PASS | origin ref c02079f5ff, 195 of 195 |
| After publication of b6193352af | closeout_check.py printed PASS, origin b6193352af, 195 of 195 | PASS | printed in the session, not saved |
| This full closeout | research/2026-12-20_walter-full-closeout/closeout/ and post-publication closeout_check (see LAST_COMPLETION receipt) | see receipt | |

The 22:58:30Z LAST_COMPLETION's line "receipt PASS after the publication fix" was a summary of a later in-session rerun, not of the committed record; it is replaced by this table's account. The committed UNKNOWN file is unchanged.

## (e) PROME's FYI read (05eefde7b6, corrected 18cad44bed), both findings fixed

| PROME's finding | Fix |
|---|---|
| A non-string cluster (a JSON list) raised TypeError: no write, but a traceback, not rc 2 | dispatch_card.py: type test before the membership test; test C10 (list, null, number, object; nothing written). WALTER's tests: 65 OK |
| `gen_board_index.py --check` rc 1, hand-only marker on SIG-W-20261201-038, older than the regeneration | by-hand reading: "OTTO-36 FALSIFIED" is OTTO's prediction grade, no card corrects 038 (044 cites it as support); entry added to the check's existing CONTENT_FALSE_POSITIVES allowlist, same class as SIG-W-20260815-001. `--check` now: ID set 2867 identical, hand-only 0, CHECK PASS, rc 0 |

PROME's verification (its own unittest run 64 OK, its counterexamples, its index read) is PROME's; WALTER's results above are WALTER's own runs.

## Dispatcher scope, stated precisely

The check refuses a cluster name not in CLUSTER_TAXONOMY.md's numbered table (and a non-string cluster), and refuses every card when that file is missing, unreadable or yields no name, before any write, for cards sent through tools/dispatch_card.py. It cannot catch a wrong but valid cluster, a card made another way (by hand or another tool), or an extra_fm cluster_secondary. The INDEX itself is protected separately by gen_board_index's fail-closed reads and the doctor.
