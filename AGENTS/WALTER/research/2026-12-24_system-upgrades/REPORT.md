# System upgrades, 2026-12-24 (Will 15:30 ET, "all approved"; RULING.md)

| # | Upgrade | State | Evidence |
|---|---|---|---|
| 1 | Filing watch | LIVE, charter 7e(g3) | `tools/filing_watch.py`, 48 names, 8 seconds, 9 tests. Built on WALTER's side, so the collector is unchanged. First run: 15 filings, all closed; found the Broadcom/Oracle loan match (card 014) |
| 2 | News searches | MEASURED; patch with PROME | `feed_yield.py`: 43 batches, 6,412 titles |
| 3 | What changed first | LIVE, charter 0.4 | `tools/whats_new.py`, about 15 seconds, about 3 KB, 5 tests |
| 4 | Helper screening | Procedure in BOOT_PROTOCOL; one trial | Batch BM-20261224-05: 127 titles, helper kept 78, dropped 49; all 34 titles WALTER had carded, folded or marked duplicate were kept. 49 seconds, Sonnet |
| 5 | Wake list | LIVE, rule 13 | First list in the PROME packet of today |
| 6 | Did cards matter | LIVE monthly | `tools/card_outcomes.py`; December baseline below |

**2, detail.** Low-yield searches: labor-nfp 117 read, 0 carded, 2 folded; vol-regime 80, 0, 3; cruise-fundamentals 74, 1, 1. Together 271 of 6,412 titles (4.2%). cre-stress had no date limit: 71 of 100 results were older than 7 days on 12/24; the narrower form returned 10, none older. The junk filter removes 45 of 2,893 December titles (1.6%) and none of 1,311 titles WALTER used.
**Method limit.** Manifests before 12/23 did not keep titles, so titles were joined by item number. Batch BM-20261205-04 was numbered in another order; a card-word test caught it, and it and six batches with too few used titles were left out; 11 more could not be joined. A story found by several searches counts only where it was marked used, so a low count is not proof that a search is worthless.

**4, limits.** One batch, a quiet holiday one. The comparison is with WALTER's own choices, which can be wrong too. The helper kept 61% of titles, so the saving is moderate.

**6, December baseline (to 12/24).** 479 cards, 475 with at least one desk record, 637 records marked acted. A fixed random sample of 40 acted notes, sorted by WALTER by hand:

| Result | Count | Sample numbers |
|---|---|---|
| Settled a forecast, score or trade | 1 | 16 |
| Possibly did (grade or branch named, card's part unclear) | 3 | 4, 6, 9 |
| Corrected a record | 4 | 1, 11, 27, 37 |
| Started or answered specific work | 5 | 13, 15, 23, 26, 30 |
| Filed, checked or no change stated | 27 | the rest |

"Acted" is therefore not a measure of effect. WALTER sorted its own work, from the notes only; effects recorded only in a forecast ledger are missed. 1 of 40 is too few for a rate.

**Boot reading.** The page adds a first view. No mandatory read was removed, so the total read is not smaller; background files now come after the incoming items.
