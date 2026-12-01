<!-- FROZEN 2026-11-28 — AS RECEIVED, a record, not maintained. Pasted by Will into PROME's chat 2026-11-28 23:17 ET ("More data"): output of his own separate assistant session, including the addendum it appended to its report at /home/willi/reports/United Fidelity Bank failure research.md (outside this repository). Text unchanged below. Saved 2026-11-28 23:18 ET by PROME from the session transcript. PROME's check: the addendum section of HOLDCO-AND-HUD-CHECK_2026-11-28.md. -->

❯ '/mnt/c/Users/willi/Downloads/hierarchy.csv''/mnt/c/Users/willi/Downloads/history.csv'  Where do I find the year-end reports you mention?

● Bash(cd /mnt/c/Users/willi/Downloads && wc -l hierarchy.csv history.csv && echo "== hierarchy" && head -c 6000 hierarchy.csv && echo && echo "== history" && head -c…)
  ⎿    37 hierarchy.csv
        4 history.csv
       41 total
     … +44 lines (ctrl+o to expand)
  ⎿  Shell cwd was reset to /home/willi
  ⎿  Allowed by auto mode

● Where the year-end reports are
     Loans                                 1302.5    3591.6    3913.3    3772.7    3607.2    3144.7
     … +33 lines (ctrl+o to expand)
  ⎿  Allowed by auto mode

● These five files give the year-by-year picture, and they sharpen two things: when the debt was raised, and where the reported profits came from. All figures are consolidated for the top holding company, in $M.

  ┌─────────────────────────────────┬───────┬───────┬───────┬───────┬───────┬──────────────┐
  │                                 │ 2021  │ 2022  │ 2023  │ 2024  │ 2025  │ 2026 (9 mo.) │
  ├─────────────────────────────────┼───────┼───────┼───────┼───────┼───────┼──────────────┤
  │ Total assets                    │ 3,160 │ 5,965 │ 6,641 │ 6,642 │ 6,566 │ 6,197        │
  ├─────────────────────────────────┼───────┼───────┼───────┼───────┼───────┼──────────────┤
  │ Real-estate venture investments │ 464   │ 651   │ 842   │ 988   │ 1,031 │ 1,041        │
  ├─────────────────────────────────┼───────┼───────┼───────┼───────┼───────┼──────────────┤
  │ Subordinated notes              │ 127   │ 204   │ 215   │ 216   │ 201   │ 197          │
  ├─────────────────────────────────┼───────┼───────┼───────┼───────┼───────┼──────────────┤
  │ Net interest income             │ 40    │ 59    │ -25   │ -60   │ -52   │ -33          │
  ├─────────────────────────────────┼───────┼───────┼───────┼───────┼───────┼──────────────┤
  │ Income from partnership stakes  │ 10    │ 70    │ 69    │ 99    │ 74    │ 27           │
  ├─────────────────────────────────┼───────┼───────┼───────┼───────┼───────┼──────────────┤
  │ Net income                      │ 29    │ 169   │ 27    │ 20    │ -31   │ -233         │
  ├─────────────────────────────────┼───────┼───────┼───────┼───────┼───────┼──────────────┤
  │ Non-paying loans                │ 4     │ 3     │ 3     │ 15    │ 19    │ 2,159        │
  └─────────────────────────────────┴───────┴───────┴───────┴───────┴───────┴──────────────┘

  The debt
  - About $88M of new subordinated debt was raised in 2022 and 2023, while the loan book was being built. Nothing was added after the Fed's June 2024 bar.
  - Interest on it ran about $16M a year in 2024 and 2025. The bank paid no dividends after 2023 and the top company held almost no cash, so I can't see from these filings how that interest was being funded. That question bears directly on your "owner group ran out of cash" hypothesis.

  The profits
  - Partnership income carried the group. From 2023 to 2025 it reported $241M of "pass through income on LP investments" against -$137M of net interest income, and total net income of only $16M. Without the partnership income it would have shown large losses every year.
  - 2022's record profit was mostly two items: $70M of partnership income and $64M of gains on interest-rate derivatives.
  - 2024 was helped by a one-off: a $45M gain on selling real-estate investments.
  - Derivative marks swing with rates: +$64M in 2022, -$30M in 2025, +$45M in 2026.

  A correction to what I said earlier
  I suggested the bank's "other" income nearly matched the growth in its venture investments, implying the income was mostly booked, not received. The itemized figures refine that. Partnership income from 2022 to September 2026 was about $337M against $577M of growth in the venture book, so at most about 60% of the growth could be accrued income. The rest was
  new money going in. The share that was actually accrued is still unknown.

  What these filings cannot tell us
  - Who holds the subordinated and trust-preferred debt.
  - Which partnerships produced the income, and whether they are the same projects the bank lent against. Your desk's county-record work is still the only route to that.

  The two mid-level parent-only reports (Pedcor Financial Bancorp and Fidelity Federal Bancorp) remain optional; they would show which company owes the debt.

  I can write these holding-company findings up as an addendum to the report so your desk has them in one place, if that's useful.

✻ Cogitated for 45s · done 11:11 PM

❯ yes go ahead and do so

● Update(reports/United Fidelity Bank failure research.md)
  ⎿  Added 2 lines
      1  # One Thrift's Collapse Dominates 2026's Bank Failures
      2
      3 +> **Addendum added 28 November 2026 (end of document).** Later work on the holding-company filings, the 2021 offering circular's notes, a cross-bank screen and HUD property data supersedes four points in the body: the parent's debt (found, and larger than $114M), HOMER's 42% loss figure (reproducible as a floor), the nature of the bank's nonin
        +terest income, and the identity of the bank's real-estate subsidiaries.
      4 +
      5  United Fidelity Bank, fsb did not fail from a slow drift of bad apartment loans. It failed from an abrupt reclassification at a bank regulators had held under formal orders for three years. In the third quarter of 2026, **$2.14B of multifamily loans that the bank had reported as fully current went to nonaccrual in a single quarter**. That came
          with a $362.5M charge-off and a $246.9M quarterly loss. Weeks earlier, on 17 September, the OCC had issued a Prompt Corrective Action directive classing the bank **"critically undercapitalized"** and capping its deposits. Cash fell 72% because about $253M of deposits left, brokered CDs that could no longer be rolled among them, and nothing re
         placed them. The FDIC's estimated **$1.83B cost is 30.9% of assets**. That is about two and a half times Republic First's rate and three times SVB's, and among recent failures only very small banks, most of them fraud cases, have lost that much. First-Citizens took essentially the whole bank, loans included, at a **roughly $2.6B asset discount
          with no deposit premium and no disclosed loss-share**. It left about $0.9B of Cede & Co. brokered deposits with the FDIC. United Fidelity is the outlier of 2026, not a wave signal. Seven failures works out to about 1.7 per 1,000 banks, the highest rate since 2014 but a tenth of 2009–2010, and the FDIC's problem-bank list *fell* from 60 to 39
         this year. Your scepticism about the "one-off" framing is still justified on one point: the common thread across 2025–2026 is governance and supervisory lag, not a sector, and United Fidelity broke the comforting rule that the failures are all tiny. The next hard evidence comes in this order: Monday's trading session (30 November), a First Cit
         izens 8-K by about 3 December, the FDIC bid summary and purchase agreement between mid-December and early January, Q4 call reports on 30 January 2027, the Q4 Quarterly Banking Profile in late February, and the Treasury Inspector General's Material Loss Review, due by about 2 … [+11 chars]
      6
      7  ## A $2.14B book flipped from current to nonaccrual in one quarter, under regulator orders

● Update(reports/United Fidelity Bank failure research.md)
  ⎿  Added 143 lines
      331  | 13 | Read First Citizens' annual report for fair-value marks on acquired United Fidelity loans | Early 2027 |
      332  | 14 | Read the Treasury OIG Material Loss Review: cause, loan classification, affiliate lending, OCC supervision and PCA timing | ~27 May 2027 statutory; may slip |
      333  | Low | Polymarket contracts, Kalshi, Citi's UK unit: little signal for this thread | — |
      334 +
      335 +## Addendum (28 November 2026): the bank was a developer and investor in its owners' projects
      336 +
      337 +This addendum records follow-up work done after the report above. It uses four sources that the original research did not reach: the full text of the parent's 2021 offering circular, the holding company's regulatory filings from 2021 to September 2026, a screen of all US banks on FDIC call-report data, and HUD's list of government-insured ap
          +artment properties. The grading is the same as in the body: documented, inference, or not found.
      338 +
      339 +### What it changes in the report above
      340 +
      341 +| Point in the body | Status now |
      342 +|---|---|
      343 +| "~$114M parent notes and preferred: not found" | Superseded. Holding-company filings show $196.6M of subordinated notes, $61.6M of trust-preferred notes and $69.3M of other borrowings on a consolidated basis at 30 September 2026. |
      344 +| "HOMER: loans must lose ~42%: not reproduced" | Superseded. The figure reproduces as a floor (see below). |
      345 +| Noninterest income described only as "other" | Superseded. The holding company itemizes it: partnership income, derivative gains and development fees. |
      346 +| First Citizens names "Pedcor Homes Corporation" as the real-estate subsidiary | Extended. The bank had five subsidiaries; the 2021 circular describes Village Capital Corporation as the developer. |
      347 +| Credit-protection seller "not named" | Still not named. A candidate is identified (inference). |
      348 +
      349 +### The bank's earnings came from its owners' housing projects, not from lending
      350 +
      351 +**Documented, bank call reports** ([FDIC API](https://api.fdic.gov/banks/financials?filters=CERT%3A29566&fields=REPDTE,INVSUORE,NIM,NONII,IOTNII,NETINC,EQCBHCTR&sort_by=REPDTE&sort_order=ASC&limit=100&format=json)):
      352 +
      353 +- Direct and indirect investments in real-estate ventures rose from $7M (2014) to $425M (2021), $809M (2023) and $1,032M (September 2026). They grew by about $220M after the October 2023 consent order, while loans shrank. They were 166% of tier 1 capital at 30 June 2026.
      354 +- From 2022 to September 2026 the bank's net interest income totalled about -$69M and its "other noninterest income" totalled $584M. Net income over 2022 to June 2026 was $201M.
      355 +- The parent put $173M of capital into the bank over the same period.
      356 +- Unrealized losses on securities were about $167M at 30 September 2026 ($93M held-to-maturity, $74M available-for-sale), so the securities book is not where the main loss sits.
      357 +
      358 +**Documented, holding-company filings (FR Y-9C, Pedcor Financial, LLC, consolidated, $M):**
      359 +
      360 +| | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (9 mo.) |
      361 +|---|---|---|---|---|---|---|
      362 +| Total assets | 3,160 | 5,965 | 6,641 | 6,642 | 6,566 | 6,197 |
      363 +| Real-estate venture investments | 464 | 651 | 842 | 988 | 1,031 | 1,041 |
      364 +| Subordinated notes | 127 | 204 | 215 | 216 | 201 | 197 |
      365 +| Net interest income | 40 | 59 | -25 | -60 | -52 | -33 |
      366 +| "Pass through income on LP investments" | 10 | 70 | 69 | 99 | 74 | 27 |
      367 +| Real-estate development fee income | 12 | n/a | 28 | 20 | 23 | 10 |
      368 +| Change in fair value of derivatives | n/a | 64 | n/a | n/a | -30 | 45 |
      369 +| Net income to parent | 29 | 169 | 27 | 20 | -31 | -233 |
      370 +| Nonaccrual loans | 4 | 3 | 3 | 15 | 19 | 2,159 |
      371 +
      372 +"n/a" means the item was not separately written in that year. 2024 also includes a $45M gain on sale of real-estate investments. The filings were downloaded from the FFIEC National Information Center (RSSD ID 3848931) and are saved in the Windows Downloads folder as `FRY9C_3848931_*.csv` and `FRY9LP_3848931_*.csv`.
      373 +
      374 +- From 2023 to 2025 the group reported $241M of partnership income against -$137M of net interest income, and net income of only $16M. Without the partnership income it would have shown large losses in each year.
      375 +- The derivative gains are on about $1.2B notional of interest-rate contracts, carrying a $154.5M credit exposure at 30 September 2026.
      376 +
      377 +**Inference:** partnership income from 2022 to September 2026 was about $337M against $577M of growth in the venture book, so up to about 60% of that growth could be income that was booked but not received in cash. The actual share is unknown.
      378 +
      379 +### The 2021 offering circular documents the related-party structure
      380 +
      381 +**Documented** ([SEC, Regulation A offering circular, audited statements for 2020](https://www.sec.gov/Archives/edgar/data/910492/000110465921128946/tm2121328d2_partiiandiii.htm)):
      382 +
      383 +- The bank's subsidiary Village Capital Corporation "principally develops and operates multifamily housing complexes" and sells them to, or keeps stakes in, entities "owned and operated by related parties" (Note 1).
      384 +- Development fees "are earned for services performed for related parties" and "are paid from the future cash flows of multifamily and commercial projects". Fees receivable were $40.5M at end-2020, of which $40.1M was due from partnerships developed by Pedcor Investments, LLC. In 2019 all $13.4M of fee income came from related parties (Note
          +24).
      385 +- "In 2020, FFED entered into agreements with PILLC whereas PILLC would guarantee UFB's return of capital in specific limited partnerships." The table lists six investments totalling $19.4M and a 3% fee: BH Village Green (Angola, Indiana, 200 units), BH Grammercy (Denver, Colorado, 156 units), BH Emerson II (Indianapolis, 208 units), BH Nort
          +hlake (Noblesville, 348 units), BH Millstone (Noblesville, 338 units) and Naples SI (Naples, Florida, 188 units). The bank's stakes ranged from 12.49% to 79.99% (Notes 10 and 24).
      386 +- The bank held $403.8M par of Ginnie Mae securities and $63.1M of municipal securities backed by mortgages on projects whose partners "include entities controlled by the Pedigo-Cordingley Group", plus a further $124.8M par. It bought them at par "due to the related party relationship", and the difference from fair value was recorded as a ca
          +pital contribution (Note 9).
      387 +- Direct loans to related parties were $44.1M, related-party deposits $119.4M and standby letters of credit to related parties $24.8M. The bank's parent also held about $36.6M of notes receivable from Pedcor affiliates (Note 24).
      388 +- The circular never mentions credit protection or credit derivatives, and it predates the lending boom: multifamily loans were about $51M at end-2020.
      389 +
      390 +### The parent group's debt and its capacity to help
      391 +
      392 +**Documented, holding-company filings at 30 September 2026:**
      393 +
      394 +- Consolidated subordinated notes $196.6M, trust-preferred notes $61.6M, other borrowed money $69.3M, minority interests $126.6M. The bank itself carried $26.9M of subordinated debt and $105.4M of preferred stock, which sit inside the receivership.
      395 +- About $88M of subordinated debt was added in 2022 and 2023. Interest on subordinated notes was $16.0M in 2024 and $15.8M in 2025.
      396 +- The top company (parent only) held $100,000 of cash. Its owners contributed $8.5M of new equity in the first nine months of 2026, and it passed $6.5M to subsidiaries.
      397 +- Consolidated capital ratios: common equity tier 1 5.00%, total capital 9.04%, leverage 6.07%. These match the bank's own filing and do not explain the OCC's "critically undercapitalized" label.
      398 +- Off balance sheet: $228.6M of "standby letters of credit issued by another party on the bank's behalf". What they secure is not stated.
      399 +
      400 +**Not found:** who holds the subordinated and trust-preferred debt, and how the roughly $16M a year of interest was funded after the bank stopped paying dividends in 2023.
      401 +
      402 +**Documented, organization hierarchy** (FFIEC National Information Center, saved as `hierarchy.csv`):
      403 +
      404 +- Three holding companies sit above the bank: Pedcor Financial, LLC; Pedcor Financial Bancorp; and Fidelity Federal Bancorp.
      405 +- Ten statutory trusts dated 2002 to 2006 issued the trust-preferred debt.
      406 +- Pedcor Assurance Company, of Burlington, Vermont, is a subsidiary of Fidelity Federal Bancorp and therefore a sister company of the bank.
      407 +- The bank's subsidiaries were Village Capital Corporation, Pedcor Capital Corporation, Pedcor Housing Corporation, Pedcor Homes Corporation and Pedcor Community Development Corporation.
      408 +- Pedcor Investments, LLC, the guarantor and developer named in the circular, is not in the regulated group. Neither is Birge & Held.
      409 +
      410 +**Inference:** Pedcor Assurance Company is the leading candidate for the "sister company" that sold the bank credit protection until 2024. No document read confirms this.
      411 +
      412 +### HOMER's 42% loss figure reproduces as a floor
      413 +
      414 +The asset shortfall is between about $2.2B (FDIC cost plus the bank's equity) and $2.6B (First Citizens' discount). After $167M of unrealized securities losses, the remainder must fall on $3.05B of net loans and $1.03B of real-estate ventures.
      415 +
      416 +| If the venture book loses | Loans must lose |
      417 +|---|---|
      418 +| 100% | 33% to 46% |
      419 +| 50% | 50% to 63% |
      420 +| 0% | 67% to 80% |
      421 +
      422 +This is arithmetic on 30 September balances. The bid discount includes the buyer's margin, and balances may have changed before closing, so the true loan loss could be somewhat lower.
      423 +
      424 +### No other bank resembles United Fidelity on public data
      425 +
      426 +A nine-flag screen was run on about 3,000 banks with assets above $200M, using 30 June 2026 call reports (before the collapse) ([FDIC API](https://api.fdic.gov/banks/financials?filters=REPDTE%3A20260630&fields=CERT,ASSET,LNREMULT,NIMY,BRO,INVSUORE,IOTNII&limit=10000&format=json)).
      427 +
      428 +| Measure at 30 June 2026 | United Fidelity | Next closest |
      429 +|---|---|---|
      430 +| Flags tripped (of nine) | 6 | 4 (Texas Exchange Bank, an unrelated model) |
      431 +| Net interest margin | -0.46% | One other bank was negative (Union County Savings Bank, -0.37%) |
      432 +| Real-estate ventures / tier 1 capital | 166% | 35% (NexBank) |
      433 +| Other noninterest income / revenue | 116% | 95% (Cenlar FSB, a mortgage servicer) |
      434 +| Multifamily loan growth, 2019 to 2022 | 110-fold | Not comparable |
      435 +
      436 +- This supports reading United Fidelity as a one-off in mechanism.
      437 +- Banks worth a closer look for other reasons: Haven Savings Bank (multifamily 305% of capital, margin 1.61%, 1.6% of multifamily loans late), OneUnited Bank (594% of capital, 27% brokered), River City Bank (4.7-fold growth, 29% brokered, zero reported lateness) and Hingham Institution for Savings (290% of capital, margin 2.07%).
      438 +- The screen cannot see lien structure or borrower affiliation, and merger histories distort some growth figures (Flagstar, Citizens, City First).
      439 +
      440 +### The government-insured side of the Pedcor business appears to be performing
      441 +
      442 +**Documented** ([HUD insured multifamily properties, public map service](https://services.arcgis.com/VTyQ9soqVukalItT/arcgis/rest/services/HUD_Insured_Multifamily_Properties/FeatureServer/0), data updated October 2026):
      443 +
      444 +- 71 government-insured apartment properties are managed by Pedcor or Birge & Held entities, with $1.65B of original insured loans across 15 states: Texas 22 ($742M), Indiana 16, North Carolina 6, Colorado 6. None is in Florida.
      445 +- None is flagged as in default or on HUD's watch list. Debt coverage is reported for 14 of the 71; the median is 1.18 and three are below 1.0.
      446 +- New insured loans continued each year: $145M (2022), $173M (2023), $87M (2024), $146M (2025), $80M (2026 to date).
      447 +- Pedcor Homes Corporation, a bank subsidiary, manages seven of them. Birge & Held Asset Management manages six, including The Maxwell Apartments in Indianapolis.
      448 +- The list is saved at `/home/willi/research_notes/United Fidelity Bank failure research/pedcor_birge_held_hud_insured_properties.csv`.
      449 +
      450 +**Not done:** HUD's tax-credit database could not be searched by owner (the public service omits owner names and the full download was blocked), so this is the insured subset only.
      451 +
      452 +**Inference:** the bank's own loan book appears to cover a different set of properties from the insured ones, since Northlake, Emerson and Naples are not on this list. The distress is in the financing the bank provided directly.
      453 +
      454 +### The desk's property matches (reported by the researcher's desk, not independently verified)
      455 +
      456 +The desk compared the six guaranteed investments in the circular with its 32-row property file and reported:
      457 +
      458 +| Circular | Desk's sample | Desk's grade |
      459 +|---|---|---|
      460 +| Naples SI, LLC, 188 units | NAPLES 701 OWNER LLC, 188 units, owner care of Pedcor; bank loans of $22.3M and $4.8M in 2023 | Probable |
      461 +| BH Northlake, LLC, 348 units | TB Northlake LLC, Northlake Village, 348 units; bank debt $116.7M against county value of $40.4M | Probable |
      462 +| BH Emerson II, LLC, 208 units | EMERSON OWNER LLC, at Pedcor's address; bank debt $66.8M | Possible |
      463 +| BH Millstone, BH Village Green, BH Grammercy | No match or not in sample | Not matched |
      464 +
      465 +- On these figures, bank debt is about $335,000 a unit at Northlake, $321,000 at Emerson and $144,000 at Naples.
      466 +- The desk's only "BH" entity is "BH Maxwell LLC", which fits Birge & Held's management of The Maxwell Apartments. "BH" very likely means Birge & Held (inference).
      467 +- No recorded mortgage naming the bank as lender on these parcels has been read. A debt total built from recorded mortgages can overstate if earlier mortgages were released or if one mortgage covers several properties.
      468 +
      469 +### Open questions, in order of value
      470 +
      471 +1. **County records for Naples, Northlake and Emerson:** every mortgage with lender, amount and date; any releases or assignments; deed dates and prices (documentary stamps in Florida, sales disclosure forms in Indiana). This tests whether the bank lent against projects in which it also held guaranteed equity.
      472 +2. **Which company owes the $196.6M:** the parent-only filings of Pedcor Financial Bancorp (RSSD 3848940) and Fidelity Federal Bancorp (RSSD 3832293).
      473 +3. **Pedcor Assurance Company:** Vermont captive-insurer records, for any link to the credit protection.
      474 +4. **How holding-company interest was funded** after 2023, and whether trust-preferred interest was deferred.
      475 +5. **The $228.6M of standby letters of credit** issued on the bank's behalf.
      476 +6. **Match the desk's 32-row file against the 71 insured properties.** Any overlap would mean the bank lent on top of a government-insured mortgage.

● The addendum is written and appended to the report at /home/willi/reports/United Fidelity Bank failure research.md. I also added a short note at the top of the report pointing to it and listing the four findings in the body that it supersedes.

  It covers, with sources and the same documented / inference / not found grading as the body:

  - Where the bank's earnings came from: the venture investments, the negative interest income, and the year-by-year holding-company table with partnership income, development fees and derivative gains.
  - The related-party structure in the 2021 circular: the developer subsidiary, the fees owed by Pedcor partnerships, the guarantee quote with the six projects, and the securities bought from the owners at par.
  - The parent group's debt and cash: the $196.6M, $61.6M and $69.3M figures, the $88M raised in 2022–2023, the $100,000 of cash, and the hierarchy including Pedcor Assurance Company.
  - The loss arithmetic that reproduces HOMER's 42% as a floor.
  - The cross-bank screen and the four banks worth a closer look.
  - The 71 government-insured properties.
  - Your desk's three property matches, labeled as the desk's work and not independently verified.
  - Six open questions in order of value, starting with the county records for Naples, Northlake and Emerson.

  Two things I kept clearly marked as inference: that Pedcor Assurance Company sold the credit protection, and that up to about 60% of the venture book's growth was income booked but not received.
