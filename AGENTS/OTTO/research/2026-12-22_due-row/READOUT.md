# OTTO s067 readout, Tue 2026-12-22: due row (DOCKET line 560)

Written 2026-12-22 (stamps per action in `RUN_LOG.txt`). Hosts: assets.equifax.com, data.sec.gov, www.sec.gov, efts.sec.gov (one failed try), www.courtlistener.com (feeds and API with the token), storage.courtlistener.com. Not contacted: veritaglobal.net, PACER, Omni, Kroll, NYSCEF, Law360, CME.

## 1. OTTO-10: NOT GRADED, edition NOT FOUND

`originations-credit-trends-dec-2026.pdf` 404 at 08:15:13 ET; `-december-2026.pdf` 404 at 08:15:14 ET. One request each. Not found on a dated search; that is not proof the edition is absent. Status NEEDS_VERIFY, 1% current, as-made 65%, unchanged. Next look Tue 12/29 (weekly rule), both names.

## 2. Bridgecrest: NOT FILED, and the whole family is missing

| Check | Result | Script |
|---|---|---|
| BLAST 2023-1, 2024-1 | Latest 10-D filed 11/16 (October) | `edgar_list.py` |
| Habit of those two trusts | 71 of 71 10-Ds (37 and 34) on the payment date: the 15th or next business day; the five the script lists as off by one follow a federal holiday (Martin Luther King Day 2024, Presidents' Day 2025 and 2026) | `habit.py` |
| SEC daily form index, 12/10 to 12/21 | 0 Bridgecrest or Carvana-trust 10-Ds, 0 NT 10-D, 0 Bridgecrest 8-Ks. Control 11/16: 13 Bridgecrest trusts. Santander lines 48 on 12/15 against 50 on 11/16 | `sibling_check.py` |
| Carvana Auto Receivables Trusts | 19 filed 11/13; at the 12/22 feeds the latest is still 11/13 on all 19. Payment date the 10th (2021-P2 servicer report, 11/10/2026) | `carvana_trusts.py`, `RUN_LOG.txt` |
| December filings of 2021-P2 in earlier years | 12/20/2021, 12/15/2022, 12/15/2023, 12/13/2024, 12/15/2025. The 2/21/2025 filing is an amendment (10-D/A) of the November 2024 report | `precedent.py` |

**Deadline:** 15 days after the payment date. Bridgecrest 12/15, so about 12/30. Carvana trusts 12/10, so 12/25, a federal holiday, moved to about Mon 12/28 (OTTO's reading of the SEC's next-business-day rule, not checked at the rule text).

**Ungraded:** the CARVANA tier and the turn rule's any-deal-month leg.

**Limits.** The cause is UNKNOWN. Whether noteholders were paid, and whether investors have the reports privately, was not checked. The habit count is for the two panel trusts; the other 11 were checked for October and November only through the index. The full-text search service failed its control (0 hits for November, then HTTP 500) and was not used.

**Outlook, unscored, to 12/30:** about 85% all 32 file with nothing unusual; about 10% a restated figure or changed method; about 5% a missed deadline or a late notice. The alternative to a clerical cause is a data or accounting change that both trust families share. An NT 10-D, an 8-K, or nothing by 12/30 would change OTTO's mind; ordinary filings end the question. Turn rule not firing when they do file: about 90%, unchanged from 12/17.

## 3. US v. Chu

Feeds at 08:15 ET: nothing newer than 12/16 on any of the three docket ids. New since 12/17's read: **ECF 217 is readable** (4 pages; storage.courtlistener.com `gov.uscourts.nysd.654892.217.0.pdf`; uploaded 12/16).

- Chu moved for a second trial delay, for an unspecified period (ECF 216, not public). Reasons as the government reports them: missing or thin returns from Axar Capital Management, CRB Securities, JPMorgan and the Tricolor trustee, 54 million loan records still to come, and "personal medical reasons" the government says it was not told about.
- The government opposes. Its duty to produce witness statements and a preliminary witness list fell on 12/16.
- "There doesn't seem to be a dispute that there was a fraud" (the judge, 12/9 transcript, as quoted). The contest is what Chu knew and when.
- The SEC civil case and the trustee's suit against Chu are stayed until the criminal case ends.
- The 12/16 entry: deadlines set or reset, motions terminated. **So the motion was probably decided, and which way is not public.** 1/25/2027 stands as last set.

**Outlook, unscored:** 60% trial that week, 25% adjourned, 15% plea (was 65/20/15): a live delay motion raises adjournment; the judge's earlier grant (7/7) came with a finding that discovery was adequate, which cuts the other way now. **OTTO-33:** unchanged. Axar and CRB Securities are named as subpoena recipients, not accused of anything; the ruled reading does not count that.

## 4. First Brands and the calendar

WINTERKORN's run: `docket/WINTERKORN_MEMORY.md` § LAST RUN. OTTO's own read of the feed: the McHenry sale order was signed 12/18 (Dkt 4269); the November operating report was filed 12/18 with $2,401,495 disbursed (Dkt 4270).
