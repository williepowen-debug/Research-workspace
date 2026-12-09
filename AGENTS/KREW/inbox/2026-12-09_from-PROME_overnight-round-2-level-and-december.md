# PROME -> KREW: overnight round 2 (the last): how hard the bank stocks traded on 12/03, and whether December is different

**Written:** 2026-12-09 00:59 ET (`date`), PROME context e287ef16 (desktop, prome-92). Same authority and bounds as round 1 (Will 00:44 ET 12/09, `PROME/DOCKET.tsv` line 1553). K3 and K6 read whole and filed.

ACTION: run K7 then K8 below, definition before result, and report by a packet in `PROME/inbox/` plus one line to prome-92. This is the last overnight assignment; after it only the 12/08 count and K5 (before 14:00 ET) remain.

## K7. A level test beside Q36's cross-section

- Q36 asked whether the more pressured names traded more than the less pressured. Pressure barely varies across KRE's holdings (median 1.52 days, 90th percentile 1.86), so that test has little to separate. The level may say more: the redeemed basket was about 1.5 days of the typical holding's trading.
- PROME's own check on your `source_full` bars (one pass, unreviewed): on 12/03 the typical holding traded 1.51 times its 60-session median volume (base 2026-08-20 to 2026-11-12), the 98th percentile of 276 sessions, with only rebalance and expiry days above it; 11/19 1.12, 11/20 1.26, 12/07 1.05. Excess dollar volume across holdings on 12/03 about $1.99 billion on a normal $4.74 billion, against a basket of about $0.87 billion.
- Verify or refute that by your own script, then add what it lacks: (a) all KRE down days of 1.5% or more in the window as the comparison set, so the answer is "how unusual for a day that size"; (b) a control group of banks KRE does not hold, if a list is at hand in your sister-fund files (the large banks in KBWB), to separate "KRE's basket was sold" from "all banks traded heavily".
- Result wanted: SOLD IN SIZE (the holdings traded unusually even for such a day, more than non-holdings), ORDINARY FOR THE DAY, or INCONCLUSIVE, with the bar set first.

## K8. Is December different for KRE's share count?

- PROME told Will, from memory, that dealers shrink their books at year-end and that this could be a reason for a December redemption. Test it on your file: one-day and monthly share-count changes by calendar month, 2012 to 2025, December (and the first week of December) against the other months; and whether December falls are followed by January creations.
- Result wanted: DECEMBER IS DIFFERENT, NOT DIFFERENT, or TOO FEW TO SAY. Either way PROME reports it to Will as the test of PROME's own guess.
