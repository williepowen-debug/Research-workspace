<!-- AS RECEIVED. Pasted by Will into PROME's chat 2026-11-29 00:24 ET ("more data"): output of his own separate assistant session on the Collier County records he pulled in his browser. Text unchanged below. Saved 2026-11-29 00:28 ET by PROME from the session transcript. PROME's check: NAPLES-CHAIN_2026-11-29.md beside this file. -->

● You're on the right page. Click Official Records (the link in the middle list, or "Search Official Records" in the left menu).

  From there, I'm describing the search form from general knowledge of these systems, so the labels may differ a little:

  1. If a disclaimer or terms page appears, accept it.
  2. Choose a name search (sometimes labelled "Party Name" or "Name Search").
  3. Enter NAPLES 701 OWNER LLC as a business or last name. If nothing comes back, try just NAPLES 701.
  4. Set the date range to 01/01/2019 through today, and leave the document type on "all".
  5. Run the search.

  You should get a list with a document type, recording date and both parties on each row. Based on your desk's notes, I'd expect a deed from around 2020 and two mortgages to United Fidelity Bank from 2023.

  Send me a screenshot of that results list first. That will tell us which documents are worth opening before you spend time on the images.

  Then repeat the search with NAPLES SI LLC, the name from the 2021 circular.

✻ Crunched for 5s · done 11:30 PM

❯ '/mnt/c/Users/willi/Downloads/OfficialRecordsSearch.xlsx'

● Bash(python3 -I - <<'EOF'
      import zipfile,re,html…)
  ⎿  ['xl/worksheets/sheet1.xml', 'docProps/core.xml', 'xl/workbook.xml', 'xl/sharedStrings.xml', 'xl/styles.xml', 'xl/theme/theme1.xml', '_rels/.rels', 'xl/_rels/workbook.xml.rels', '[Content_Types].xml']
     0 | 34 | 35 | 46 | 96 | 97 | 98 | 99 | 110 | 111
     1 | 46342.56983796296 | 36 | 47 | 6648 | 3173 | 1 | 100 | 111
     … +48 lines (ctrl+o to expand)
  ⎿  Allowed by auto mode

● Bash(python3 -I - <<'EOF'
      import zipfile,re,html,datetime…)
  ⎿  ['Party Names', 'Recorded', 'Doc Type', 'Instrument', 'Book', 'Page', '#Pgs', 'Legal Description/Comments', 'Parcel IDs', '']
     49 records
     F:NAPLES 701
     … +95 lines (ctrl+o to expand)
  ⎿  Allowed by auto mode

● This export confirms your desk's Naples match and shows the two-loan structure in the index itself, before opening a single document.

  What the index shows

  - The property moved from the circular's entity to the sample's entity. On 29 June 2023, NAPLES SI LLC deeded the property to NAPLES 701 OWNER LLC (instrument 6422793). Naples SI is the company in which the bank held a 79.99% stake with Pedcor's guarantee.
  - The bank financed the new owner with two mortgages the same day. Instruments 6422794 and 6422797 are both mortgages from Naples 701 Owner LLC to United Fidelity, each with its own assignment and financing statement. That fits your desk's $22.3M and $4.8M loans, and it is a same-bank first and second loan recorded together.
  - A Pedcor company appears on the property. A March 2026 notice of commencement (a construction filing) lists a party beginning "PEDCOR C" alongside the owner.
  - Renovation work has been ongoing. There are about ten notices of commencement from 2024 to October 2026, plus one contractor's lien filed and released in 2024.
  - There are about two dozen judgments and orders from 2025 to 2026. The index doesn't say what they are. My guess is tenant eviction cases with the owner as landlord, but that needs one document opened to check.
  - Nothing has been recorded since the failure. The last entry is 16 November, and there is no release or assignment of either mortgage.

  Why this matters
  If the buyer is Pedcor-controlled, this looks like a project the bank part-owned being sold to a related company, with the bank lending the purchase money. That would turn an equity stake into loans and could have produced partnership income for the bank in 2023. This is still a hypothesis: I have not seen the price, the loan amounts or who signed.

  What to open next, in order

  1. The deed, instrument 6422793 (4 pages). I need the documentary stamp amount and who signed for each side.
  2. The two mortgages, 6422794 and 6422797. The first two pages and the signature page of each are enough: loan amount, maturity date, and whether one is called second or subordinate.
  3. A new search for NAPLES SI LLC, 2019 to today. This should show what Naples SI paid for the property in 2020, and any earlier mortgage and whether it was released in June 2023.
  4. One of the judgments, for example instrument 6898384, just to see what they are.

  Save the pages as PDFs or screenshots in Downloads and tell me when they're there.

✻ Worked for 43s · done 11:41 PM

※ recap: We're testing whether United Fidelity lent against projects it part-owned, starting with the Naples property in Collier County records. Next, open the deed (instrument 6422793) and the two mortgages (6422794, 6422797) and save them to Downloads.

❯ '/mnt/c/Users/willi/Downloads/Instrument 6422793 Not an Official Copy.pdf'

  Read 1 file (ctrl+o to expand)

● Bash(S=/tmp/claude-1000/-home-willi/2bb5043a-f24e-4176-9604-494b5a6b23f3/scratchpad; cd $S/data
      grep -n -iE "hungate|siler|conner" circular.txt | cut -c1-260 | head…)
  ⎿  ---- Naples mentions
     18012:Naples SI, LLC |
     18310:Naples SI, LLC
     … +17 lines (ctrl+o to expand)
  ⎿  Shell cwd was reset to /home/willi
  ⎿  Allowed by auto mode

● The deed confirms the match and ties both sides of the sale to the Pedcor group.

  What the deed shows
  - Price: $30,200,000, stated on the recording stamp and consistent with the $211,400 of documentary tax. That is about $160,600 per unit for 188 units.
  - Seller: Naples SI, LLC, the company from the circular in which the bank held 79.99%. It was signed by Margaret S. Hungate as manager and notarized in Vanderburgh County, Indiana, which is Evansville, the bank's home county.
  - Buyer: Naples 701 Owner, LLC, with the return address "c/o Pedcor Companies, One Pedcor Square, 770 3rd Avenue S.W., Carmel".
  - Who prepared it: "Christin Conner, Esq., Pedcor Financial Bancorp" at the same address. Pedcor Financial Bancorp is one of the bank's holding companies.
  - The property was formerly the Naples 701 condominium.

  What this adds up to
  - The seller was majority-owned by the bank, the buyer is care of Pedcor, and the bank's own holding company drew up the deed. On its face this is a sale between related parties.
  - If your desk's loan figures are right ($22.3M and $4.8M, both recorded the same day), the bank lent $27.1M against a $30.2M price. That is 90% of a price set between related parties.
  - The bank's original stake in Naples SI was $2.8M. A sale at $30.2M could have produced a gain for the selling company, and so partnership income for the bank, funded by the bank's own loans. Whether it did depends on what Naples SI paid and owed, which I don't know yet.

  This is the first documented instance of the circular pattern I described as a hypothesis. One property does not establish that the rest of the loan book worked this way.

  What to open next
  1. The two mortgages, instruments 6422794 and 6422797. The first two or three pages and the signature page of each will do. I need the loan amounts, the maturity dates, whether one is labelled second or subordinate, and who signed for the borrower.
  2. A search for NAPLES SI LLC, 2019 to today. That should show what Naples SI paid in 2020, who financed it, and whether that earlier mortgage was released in June 2023.

✻ Cooked for 24s · done 11:47 PM

❯ '/mnt/c/Users/willi/Downloads/Instrument 6422794 Not an Official Copy.pdf' '/mnt/c/Users/willi/Downloads/Instrument 6422797 Not an Official Copy.pdf'

● Bash(cd /mnt/c/Users/willi/Downloads; which pdftotext pdfinfo 2>&1 | head -3; for f in "Instrument 6422794 Not an Official Copy.pdf" "Instrument 6422797 Not an Offic…)
  ⎿  /usr/bin/pdftotext
     /usr/bin/pdfinfo
     == Instrument 6422794 Not an Official Copy.pdf
     … +14 lines (ctrl+o to expand)
  ⎿  Shell cwd was reset to /home/willi
  ⎿  Allowed by auto mode

  Read 2 files (ctrl+o to expand)

● Both mortgages confirm your desk's figures and add the terms and the signer. The buyer turns out to be a Birge-managed company, with the paperwork on all sides run from Pedcor's offices.

  What the two mortgages show

  ┌───────────────────────────┬──────────────────────────┬───────────────────────────┐
  │                           │ First mortgage (6422794) │ Second mortgage (6422797) │
  ├───────────────────────────┼──────────────────────────┼───────────────────────────┤
  │ Amount                    │ $22,260,000              │ $4,770,000                │
  ├───────────────────────────┼──────────────────────────┼───────────────────────────┤
  │ Note type                 │ Term note                │ Draw note                 │
  ├───────────────────────────┼──────────────────────────┼───────────────────────────┤
  │ Due                       │ 15 July 2033             │ 15 July 2033              │
  ├───────────────────────────┼──────────────────────────┼───────────────────────────┤
  │ Share of the $30.2M price │ 73.7%                    │ 15.8%                     │
  └───────────────────────────┴──────────────────────────┴───────────────────────────┘

  - Combined, the bank lent $27.03M, or 89.5% of the sale price. The buyer's own money was about $3.2M.
  - Who signed for the borrower: "JAB Naples 701, LLC, its Manager", by James S. Birge, Manager, notarized in Hamilton County, Indiana, on 27 June 2023.
  - Who prepared the bank's mortgages: "Michael Bivens, Esq., One Pedcor Square, 770 3rd Ave. SW, Carmel". So the lender's documents were drafted at the Pedcor address, as was the seller's deed.
  - Borrower's mailing address: 532 Dorset Boulevard, Carmel, Indiana. That is not the Pedcor address.
  - Interest: the first mortgage says the secured interest "may include, without limitation, deferred or capitalized interest to the extent provided in the Note". The note itself is not recorded, so I can't say whether interest was actually deferred.

  What this changes
  - The maturity is 2033, not 2028. Your notes say most of the Florida loans come due in 2028; this one does not.
  - The second loan is a draw note, meaning money advanced over time. That fits the renovation filings on the property, though it could also fund other costs.
  - The buyer is a Birge entity, not a Pedcor one. The document does not say how James S. Birge relates to Birge & Held; that needs checking. If the buyer is legally unaffiliated with the bank's owners, a loan to it would not count as insider lending, even though a bank-owned company was the seller and Pedcor staff handled the paperwork. That would explain
    how lending like this stayed out of the insider-loan figures.

  The picture for this one property
  A company 80% owned by the bank sold an apartment complex to a Birge-managed company for $30.2M. The bank financed 89.5% of it with a first and second loan on the same day.

  What's still missing
  1. What Naples SI paid in 2020 and what it owed. Search NAPLES SI LLC from 2019 to today in the same Collier County system. That gives the gain, which is what would have flowed to the bank as partnership income.
  2. Who is behind the buyer. The Indiana Secretary of State business search for Naples 701 Owner, LLC and JAB Naples 701, LLC should show principals, addresses and formation dates.

  Once the Naples SI search is in, I'll add the full Naples chain to the report's addendum in one go.

✻ Brewed for 50s · done 11:48 PM

※ recap: We're researching why United Fidelity Bank failed, currently tracing the Naples property sale it financed between related companies. Next, search NAPLES SI LLC from 2019 to today in the Collier County records and send me the results.

❯ '/mnt/c/Users/willi/Downloads/OfficialRecordsSearch(1).xlsx' I am not sure what I need to find in here?

● Bash(python3 -I - <<'EOF'
      import zipfile,re,html,datetime…)
  ⎿  47 records
     F:NAPLES 701 // F:NAPLES SI LLC // T:PERROW CHAD // T:ROBERTS INDYA | 2024-02-15 | ORDER | 6508685 | bk6330 pg892 | 2pp |   |
     F:NAPLES 701 // F:NAPLES SI LLC // T:BEHARRY RODERICK | 2024-02-13 | JUDG | 6507599 | bk6329 pg1773 | 1pp |   |
     … +45 lines (ctrl+o to expand)
  ⎿  Allowed by auto mode

● You've already found what matters: this list gives the full ownership and loan chain for the property. Three documents in it are worth opening, and only the first page of each.

  What the list shows
  - 29 October 2020: JWC NAPLES 701 LLC sold the property to NAPLES SI LLC. The same day, Naples SI gave United Fidelity two mortgages (a 35-page one and a 36-page one).
  - So in 2020 the bank was on both sides. It held 79.99% of Naples SI's equity, per the circular, and it was also Naples SI's lender, with two loans.
  - 29 June 2023: United Fidelity released both 2020 mortgages, Naples SI deeded the property to the Birge-managed company, and the bank recorded the new first and second mortgages. All of it happened the same day, so the 2023 loans paid off the 2020 loans.
  - The judgments are tenant cases. Each one lists the owner against a named individual, which fits evictions.
  - Renovation ran through 2021 and 2022, with about 30 construction filings.

  What to open

  ┌────────────┬─────────────────────────┬──────────────────────────────────────────────────────────┐
  │ Instrument │       What it is        │                 What I need from page 1                  │
  ├────────────┼─────────────────────────┼──────────────────────────────────────────────────────────┤
  │ 5946039    │ The 2020 deed (4 pages) │ The price, shown as "CONS $..." in the stamp at the top  │
  ├────────────┼─────────────────────────┼──────────────────────────────────────────────────────────┤
  │ 5946040    │ 2020 mortgage           │ The amount, shown as "OBLD $..." in the stamp at the top │
  ├────────────┼─────────────────────────┼──────────────────────────────────────────────────────────┤
  │ 5946042    │ 2020 mortgage           │ The same                                                 │
  └────────────┴─────────────────────────┴──────────────────────────────────────────────────────────┘

  What those three numbers tell us
  - The gain: the 2020 price against the $30.2M sale in 2023. The bank's 80% share of any gain would have been reported as partnership income.
  - How much the bank's exposure grew: the 2020 loans against the $27.03M lent in 2023.

  If the 2020 price is well below $30.2M, the picture is that the bank lent a related buyer the money to pay a higher price to a company the bank mostly owned, and booked its share of the difference as income.

✻ Crunched for 20s · done 12:06 AM

※ recap: We're testing whether United Fidelity lent against projects it part-owned, using the Naples property's county records. Next, open page 1 of instruments 5946039, 5946040 and 5946042 for the 2020 price and loan amounts.

❯ '/mnt/c/Users/willi/Downloads/Instrument 5946039 Not an Official Copy.pdf''/mnt/c/Users/willi/Downloads/Instrument 5946040 Not an Official Copy.pdf''/mnt/c/Users/willi/Downloads/Instrument 5946042 Not an Official Copy.pdf'

  Read 3 files (ctrl+o to expand)

● Update(reports/United Fidelity Bank failure research.md)
  ⎿  Added 35 lines, removed 1 line
      466  - The desk's only "BH" entity is "BH Maxwell LLC", which fits Birge & Held's management of The Maxwell Apartments. "BH" very likely means Birge & Held (inference).
      467  - No recorded mortgage naming the bank as lender on these parcels has been read. A debt total built from recorded mortgages can overstate if earlier mortgages were released or if one mortgage covers several properties.
      468
      469 +### Naples: the recorded chain confirms the bank was on every side (added 29 November 2026)
      470 +
      471 +**Documented, Collier County Official Records** (unofficial copies downloaded from the Clerk's records search; parcel 61841280002, 188 units, formerly the Naples 701 condominium):
      472 +
      473 +| Date recorded | Instrument | What it shows |
      474 +|---|---|---|
      475 +| 29 Oct 2020 | Deed 5946039 | JWC Naples 701 LLC (manager Preston Giuliano Capital Partners LLC, an unrelated seller) to Naples SI, LLC. Price **$24,000,000**. Prepared by "Christin Conner, Esq., Pedcor Bancorp, One Pedcor Square". |
      476 +| 29 Oct 2020 | Mortgage 5946040 | Naples SI to United Fidelity Bank. Secures "obligations under the Reimbursement Agreement" with a face amount of **$21,686,614**. |
      477 +| 29 Oct 2020 | Subordinate mortgage 5946042 | Naples SI to United Fidelity Bank. Secures reimbursement obligations with a face amount of **$4,251,781**. |
      478 +| 29 Jun 2023 | Releases 6422789, 6422790 | United Fidelity releases both 2020 mortgages. |
      479 +| 29 Jun 2023 | Deed 6422793 | Naples SI, LLC to Naples 701 Owner, LLC. Price **$30,200,000**. Prepared by "Christin Conner, Esq., Pedcor Financial Bancorp"; return address "Naples 701 Owner, LLC c/o Pedcor Companies, One Pedcor Square". Signed for the seller by Margaret S. Hungate, Manager, notarized in Vanderburgh County, Indiana. |
      480 +| 29 Jun 2023 | First mortgage 6422794 | Naples 701 Owner to United Fidelity Bank. Term note of **$22,260,000**, due 15 July 2033. |
      481 +| 29 Jun 2023 | Second mortgage 6422797 | Naples 701 Owner to United Fidelity Bank. Draw note of **$4,770,000**, due 15 July 2033. |
      482 +
      483 +- Both 2023 mortgages were "prepared by Michael Bivens, Esq., One Pedcor Square, 770 3rd Ave. SW, Carmel". The borrower signed as "JAB Naples 701, LLC, its Manager", by James S. Birge, Manager, notarized in Hamilton County, Indiana. The borrower's mailing address is 532 Dorset Boulevard, Carmel.
      484 +- The first mortgage states that secured interest "may include, without limitation, deferred or capitalized interest to the extent provided in the Note". The notes are not recorded.
      485 +- The index shows about 30 construction filings in 2021 and 2022 and about ten more from 2024 to 2026, one of which lists a party beginning "PEDCOR C". It also shows roughly two dozen judgments and orders in which the owner is listed against named individuals, consistent with tenant cases.
      486 +- No release or assignment had been recorded after the bank's failure as of the search (last entry 16 November 2026).
      487 +
      488 +**Arithmetic on the documented figures:**
      489 +
      490 +- 2020: bank-secured obligations of $25.94M against a $24.0M purchase price (108%), in addition to the bank's 79.99% equity stake ($2.8M per the circular).
      491 +- 2023: bank loans of $27.03M against a $30.2M price (89.5%); the first mortgage alone is 73.7%. The buyer's own money was about $3.2M.
      492 +- The sale price was 26% above the 2020 price, or about $160,600 a unit. Renovation spending in between is not known, so the seller's gain is not known.
      493 +
      494 +**What this establishes and what it does not:**
      495 +
      496 +- It confirms the desk's Naples match and loan amounts, and the same-bank first-and-second structure. It corrects one point: these loans mature in 2033, not 2028.
      497 +- It shows the bank as majority equity owner and credit provider of the seller, and then as 89.5% lender to the buyer, with Pedcor-address lawyers preparing the seller's deed and the bank's own mortgages.
      498 +- The 2020 mortgages secured a reimbursement agreement, which usually means the bank backed someone else's financing with a letter of credit and did not lend directly. This may relate to the "standby letters of credit issued by another party on the bank's behalf" in the holding-company filings ($328.8M in 2022, $228.6M in 2026). That link is
          + inference.
      499 +- The buyer is managed by a Birge-named individual. The documents do not state his relationship to Birge & Held. If the buyer is legally unaffiliated with the bank's owners, the loans would not be reported as insider credit.
      500 +- It does not show an inflated price: $160,600 a unit is not obviously high for Naples. The Indiana matches, with far higher debt per unit on the desk's figures, are the stronger test.
      501 +- One property does not establish how the rest of the loan book was built.
      502 +
      503  ### Open questions, in order of value
      504
      471 -1. **County records for Naples, Northlake and Emerson:** every mortgage with lender, amount and date; any releases or assignments; deed dates and prices (documentary stamps in Florida, sales disclosure forms in Indiana). This tests whether the bank lent against projects in which it also held guaranteed equity.
      505 +1. **County records for Northlake and Emerson** (Naples is done, above): every mortgage with lender, amount and date; any releases or assignments; deed dates and prices from Indiana sales disclosure forms. This tests whether the Naples pattern repeats, and whether the desk's debt totals double-count released mortgages.
      506  2. **Which company owes the $196.6M:** the parent-only filings of Pedcor Financial Bancorp (RSSD 3848940) and Fidelity Federal Bancorp (RSSD 3832293).
      507  3. **Pedcor Assurance Company:** Vermont captive-insurer records, for any link to the credit protection.
      508  4. **How holding-company interest was funded** after 2023, and whether trust-preferred interest was deferred.

● These three documents complete the Naples chain. The gain turned out to be modest, but the financing is the striking part: the bank funded essentially the whole 2020 purchase and then 89.5% of the 2023 sale.

  The full chain for this property

  ┌─────────────┬─────────────────────────────────────────────────────┬─────────────┐
  │    Date     │                        Event                        │   Amount    │
  ├─────────────┼─────────────────────────────────────────────────────┼─────────────┤
  │ 29 Oct 2020 │ Naples SI buys from an unrelated seller             │ $24,000,000 │
  ├─────────────┼─────────────────────────────────────────────────────┼─────────────┤
  │ 29 Oct 2020 │ Mortgage to United Fidelity                         │ $21,686,614 │
  ├─────────────┼─────────────────────────────────────────────────────┼─────────────┤
  │ 29 Oct 2020 │ Subordinate mortgage to United Fidelity             │ $4,251,781  │
  ├─────────────┼─────────────────────────────────────────────────────┼─────────────┤
  │ 29 Jun 2023 │ Bank releases both 2020 mortgages                   │             │
  ├─────────────┼─────────────────────────────────────────────────────┼─────────────┤
  │ 29 Jun 2023 │ Naples SI sells to Naples 701 Owner (Birge-managed) │ $30,200,000 │
  ├─────────────┼─────────────────────────────────────────────────────┼─────────────┤
  │ 29 Jun 2023 │ First mortgage to United Fidelity                   │ $22,260,000 │
  ├─────────────┼─────────────────────────────────────────────────────┼─────────────┤
  │ 29 Jun 2023 │ Second mortgage to United Fidelity                  │ $4,770,000  │
  └─────────────┴─────────────────────────────────────────────────────┴─────────────┘

  What stands out
  - In 2020 the bank-secured debt was 108% of the purchase price ($25.94M against $24.0M). The bank also held 79.99% of the buyer's equity.
  - The 2020 deed was prepared by "Christin Conner, Esq., Pedcor Bancorp", the same lawyer who prepared the 2023 deed.
  - The 2020 mortgages secure a "Reimbursement Agreement", not a loan. That usually means the bank backed someone else's financing with a letter of credit. It may explain the $228.6M of "standby letters of credit issued by another party on the bank's behalf" in the holding-company filings. That link is my inference.
  - The price rose 26% in under three years, with heavy renovation in between. I don't know what the renovation cost, so I can't put a number on the seller's gain.

  My read on Naples
  - It confirms the structure: the bank as owner and credit provider of the seller, then as 89.5% lender to a Birge-managed buyer, with first and second loans from the same bank both times.
  - It does not show an inflated price. About $160,600 a unit is not obviously high for Naples, though that is my general impression and not a sourced comparison.
  - So Naples shows how the loans were arranged, and it is the Indiana properties that will show whether loans were sized well beyond value. On your desk's figures, Northlake carries more than twice as much debt per unit.

  Done and next
  - I've added the full Naples chain to the report's addendum, with what it establishes and what it doesn't.
  - The next pull is Northlake in Hamilton County, Indiana: every mortgage from TB NORTHLAKE LLC and BH NORTHLAKE LLC, any releases, and the sale price from the Indiana sales disclosure search.
