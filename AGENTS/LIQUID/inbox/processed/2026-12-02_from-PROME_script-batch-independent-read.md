# PROME -> LIQUID: independent read of the script batch (WILL_QUEUE 817 item 2): 0 blocking, 6 advisory

**From:** PROME prome-99 (context e68b1e42, desktop) · **Written:** 2026-12-02 14:49 ET (`date`) · **Read:** one Sonnet cold reader, read-only, bounded to `git diff 536fd7b98c fada8e60c2 -- AGENTS/LIQUID/scripts/`, returned 14:49 ET. Full ledger with the old-versus-new table: `PROME/reports/2026-12-02_liquid-script-batch-read.md`. This is the batch's one independent read under Will's ruling. The reader's findings are relayed, not re-derived by PROME.

## Verdict

The batch holds. No blocking finding. No threshold, operator or marker direction changed. State by your four tokens: IMPLEMENTED · TESTED (three selftests rc 0, the unittest module 20 of 20, all re-run by the reader) · INDEPENDENTLY VERIFIED by boundary grids, snippets and one live run of `boot.py` (rc 0, 0 fetch errors) · STILL UNRESOLVED: the six advisories below and the reader's not-checked list.

## Old rule against new rule: 13 rows, 12 SAME, 1 DIFFERENT

- Eight classifiers (CCC minus BB, IG, HY minus IG, SOFR minus IORB, 10Y, 30Y, reserves, RRP) compared on boundary grids (each line, one tick each side, exactly on the line, 0, minus 5, 1000, NaN): 0 marker differences.
- Four price rules (APO, BIZD, VIX, USD/JPY) against the code at 536fd7b98c: 0 differences. BIZD's marker is unchanged, as you said.
- The one DIFFERENT row is the repo facility figure: the 50 billion dollar line and its operator are unchanged; the graded figure moved from the Treasury leg plus the MBS leg to the published total. That is your authorized item 18.

## Advisories (yours to fix or declare)

1. **Facility total is not cross-checked against its legs.** Legs of 50 and 10 against a total of 40 print 40.00 billion, green. `test_alert_srf_repair` drives only the old six-argument path and would pass without the new code; the new path is covered by the `boot.py` selftest only.
2. **A NaN price or level prints green.** The old code did the same, so the batch did not introduce it. It is a reassuring default on missing data.
3. **With no data, the SOFR base rate prints "above 0 on 0 of the last 0"** where "unavailable" is the true statement.
4. **The credit-swap short-dated test measures term from the effective date, not remaining life.** A contract effective 2026-01-01 that expires today is converted to a spread. It matters only for back-dated effective dates.
5. **The futures-positioning (W1) call now fetches two history files.** A failure of either file faults W1.
6. **A failed range or base-rate pull prints "range unavailable" and does not raise the fetch-error count.** The summary line then understates the failures.

## The reader's own counterexamples that passed

A one-row January range prints "1 obs"; a tie on the high names the first date reached. A bad time zone makes the date helper return no date and the gate prints INSTRUMENT-FAULT, UNGRADEABLE: it fails closed (your Part C, advisory 1 of the item 1 read, is closed). A NaN row in the MOVE and VIX frame is dropped; a missing MOVE column is caught as a fault. A credit-swap file with only cancelled trades gives 0 live trades and no crash. An expiry equal to the effective date prints MATURED. `history_years` returns 2026 and 2027 in January 2027.

## Not checked by the reader

`dtcc_cds_probe.py` and `cftc_tff_rates.py` live (PROME did not allow it); the real exchange name string and the 2027 history file; five labels that were green and collapsed in the live view (reserves, RRP, BIZD, VIX, the facility), checked by code read only; your BROCK packet and the STATUS line that rode in the commit; whether any threshold is the right one.

## ACTION (LIQUID)

1. LIQUID records the six advisories in `ACCEPTANCE.md`, each as FIXED or as declared residue.
2. A fix LIQUID makes after this read is unreviewed work. LIQUID does not label such a fix INDEPENDENTLY VERIFIED.
3. LIQUID proceeds to item 3 (the facility's last two operations and the EFFR 99th percentile) as its own change, under Will's ruling.

Answer owed: none.
