<!-- AS RECEIVED. Pasted by Will into PROME's chat 2026-11-28 23:05 ET ("More results"): output of his own separate assistant session, text unchanged below. Saved 2026-11-28 23:07 ET by PROME from the session transcript. Not PROME's or a desk's claims until checked: see HOLDCO-AND-HUD-CHECK_2026-11-28.md. -->

● Step 4 produced a usable property list, though a narrower one than I planned. Step 5 is blocked and needs your browser.

  Step 4: the property list
  I could not get owner names from HUD's tax-credit database (the public map service strips them and the full download was blocked). I used HUD's list of government-insured apartment properties instead, which names the management company.

  - 71 properties are managed by Pedcor or Birge & Held entities, with $1.65B of original government-insured loans across 15 states. Texas has 22 ($742M), Indiana 16, North Carolina 6 and Colorado 6. None are in Florida.
  - None is flagged as in default or on HUD's watch list (data updated October 2026). Debt coverage is reported for only 14 of the 71; the median is 1.18 and three are below 1.0.
  - The financing kept flowing. New insured loans on these properties ran $145M in 2022, $173M in 2023, $87M in 2024, $146M in 2025 and $80M so far in 2026, while the bank was under regulator orders.
  - The bank's own subsidiary manages seven of them. Pedcor Homes Corporation, which First-Citizens' release names as part of the purchase, manages properties in Tennessee and Indiana.
  - "BH" is very likely Birge & Held. Birge & Held Asset Management manages six, including The Maxwell Apartments in Indianapolis, which fits your desk's "BH Maxwell LLC".

  What this suggests
  - This list is the government-insured side of the owners' business, and it appears to be performing. The bank held about $1.2B of mortgage securities of this kind, which is why the securities book is not where the loss sits.
  - The properties in your desk's sample (Northlake, Emerson, Naples) are not on this list. So the bank's own loan book seems to be a different set of properties from the insured ones. My inference is that the bank's loans funded the deals that did not have government-insured financing, and that is where the damage is.
  - A useful check for your desk: match its 32-row file against this list. I'd expect little or no overlap. Any overlap would mean the bank lent on top of a government-insured mortgage.

  The list is saved at /home/willi/research_notes/United Fidelity Bank failure research/pedcor_birge_held_hud_insured_properties.csv.

  Step 5: holding-company filings
  The regulators' site for these filings sits behind a CAPTCHA, and the Chicago Fed's bulk data refused access. I did not try to get around either. I also could not check for an amended September call report, which sits on a similar site.

  To get them yourself:
  1. Go to the FFIEC National Information Center and search for "Pedcor Financial" (ID 3848931).
  2. Download the most recent holding-company financial reports (June 2026 and December 2025).
  3. Save them to your Downloads folder and give me the paths.

  These should show the parent's own debt and what it put into the bank, which would settle the $114M question.

✻ Baked for 4m 14s · done 10:58 PM

❯ [Image #2]
  ⎿  [Image #2]

● That's the right search, and the results already tell us something: the two statutory trusts (2004 and 2006) are the kind of vehicle holding companies use to issue trust-preferred debt. So the parent group does have debt of that type outstanding, which bears on the $114M question.

  Which one to open
  Click PEDCOR FINANCIAL, LLC (3848931) first. It is the top company in the chain, so it is the most likely to file consolidated reports.

  What to get from its page
  I'm describing the page from memory, so the labels may differ slightly.

  1. Financial reports. Look for a financial data section with a report type and date selector. Download the two most recent dates (30 June 2026 and 31 December 2025) for whichever of these it offers:
     - the consolidated report (FR Y-9C), and
     - the parent-only report (FR Y-9LP).

     If it only offers a short semiannual report (FR Y-9SP), take that instead.
  2. Organization hierarchy. Open the hierarchy view and save it (print to PDF or a screenshot is fine). It lists every company under the parent, which may show who sold the bank its credit protection.

  If that page has no financial reports
  Try PEDCOR FINANCIAL BANCORP (3848940) next. If that is empty too, run a new search for "Fidelity Federal Bancorp", the bank's direct parent.

  Save whatever you get to your Downloads folder and paste the paths here, the same way as the circular.

✻ Baked for 13s · done 11:01 PM

❯ [Image #3]
  ⎿  [Image #3]

● This page has everything I was hoping for, including September 2026 reports. Please download the CSV versions, since I can read those directly. PDF is fine if a CSV fails.

  Must have (4 files)
  - Consolidated (FR Y-9C): 9/30/2026 and 6/30/2026
  - Parent only (FR Y-9LP): 9/30/2026 and 6/30/2026

  Worth having if it's not a chore (8 more files)
  - Both report types for 12/31 of 2025, 2024, 2023 and 2022. These show how the parent's debt and its payments into the bank changed over the period the bank was under orders.

  Also
  - Click the Organization Hierarchy tab and save that view (print to PDF or a screenshot). It lists every company under the parent.

  What each should show:
  - Parent-only reports: the parent's own borrowings, including the trust-preferred debt, and how much cash it put into the bank each year.
  - Consolidated reports: the group as a whole, including whether the parent booked the same September loss as the bank or a larger one. That may help with the capital-category conflict.

  Save them to your Downloads folder and paste the paths, or just tell me they're there and I'll look for the files.

✻ Crunched for 10s · done 11:01 PM

❯ '/mnt/c/Users/willi/Downloads/FRY9LP_3848931_20260630.csv''/mnt/c/Users/willi/Downloads/FRY9C_3848931_20260630.csv''/mnt/c/Users/willi/Downloads/BHCPR_3848931_20260630.csv''/mnt/c/Users/willi/Downloads/FRY9C_3848931_20260930.csv''/mnt/c/Users/willi/Downloads/FRY9LP_3848931_20260930.csv'

● Bash(cd /mnt/c/Users/willi/Downloads && ls -la FRY9*_3848931_* BHCPR_3848931_* 2>&1; echo; for f in FRY9LP_3848931_20260930.csv FRY9C_3848931_20260930.csv; do echo "…)
  ⎿  -rwxrwxrwx 1 willi willi 334695 Nov 28 23:03 BHCPR_3848931_20260630.csv
     -rwxrwxrwx 1 willi willi 173581 Nov 28 23:03 FRY9C_3848931_20260630.csv
     -rwxrwxrwx 1 willi willi 169263 Nov 28 23:03 FRY9C_3848931_20260930.csv
     … +58 lines (ctrl+o to expand)
  ⎿  Shell cwd was reset to /home/willi
  ⎿  Allowed by auto mode

● Bash(S=/tmp/claude-1000/-home-willi/2bb5043a-f24e-4176-9604-494b5a6b23f3/scratchpad; cat > $S/scripts/y9.py <<'EOF'
      import csv,sys…)
  ⎿  item       Jun-2026     Sep-2026   (parent only, $ thousands)
     ID_RSSD        3848931      3848931  Reporting entity identifier
     BHCP0365        532747       297844  INVEST IN&RECS DUE FR SUBS&ASSOC CO (BHC PARENT-ONLY)
     … +69 lines (ctrl+o to expand)
  ⎿  Allowed by auto mode

● Bash(S=/tmp/claude-1000/-home-willi/2bb5043a-f24e-4176-9604-494b5a6b23f3/scratchpad; D=/mnt/c/Users/willi/Downloads
      echo "== write-in text items and their amounts (J…)
  ⎿  == write-in text items and their amounts (Jun | Sep) ==
     TEXT6561  Jun     12000 | Sep     12000 | Letters of Indemnity
     TEXT6562  Jun    229129 | Sep    228569 | Standby Letters of Credit Issued by another Party on the Banks Behalf
     … +8 lines (ctrl+o to expand)
  ⎿  Allowed by auto mode

● Bash(S=/tmp/claude-1000/-home-willi/2bb5043a-f24e-4176-9604-494b5a6b23f3/scratchpad; D=/mnt/c/Users/willi/Downloads
      python3 -I - <<EOF…)
  ⎿  code         Jun-2026    Sep-2026  description ($ thousands)
     BHCK2170      6765011     6196573  TOTAL ASSETS (BHC CONSOLIDATED)
     BHCK2122      3516997     3144732  TOAL LOANS AND LEASES HELD FOR INVESTMENT AND HELD FOR SALE (BHC CONSOLIDATED)
     … +55 lines (ctrl+o to expand)
  ⎿  Allowed by auto mode

● Bash(S=/tmp/claude-1000/-home-willi/2bb5043a-f24e-4176-9604-494b5a6b23f3/scratchpad; D=/mnt/c/Users/willi/Downloads
      python3 -I - <<EOF…)
  ⎿  BHCK2332       15854      11772  OTHER BORROWED MONEY WITH A REMAINING MATURITY OF 1 YR OR LESS (BHC CONSOLIDATED)
     BHCK2333       57864      57569  OTHER BORROWED MONEY WITH A REMAINING MATURITY OF > 1 YEAR (BHC CONSOLIDATED)
     BHCK4062      196457     196605  SUBORDINATED NOTES AND DEBENTURES (BHC CONSOLIDATED)
     … +19 lines (ctrl+o to expand)
  ⎿  Allowed by auto mode

● The five files answer the parent-debt question and add several things your desk did not have. All figures are from the holding company's own filings for 30 September 2026, signed 9 November.

  The parent group's debt is much larger than $114M

  ┌───────────────────────────────────────────────────────┬─────────┐
  │                   Consolidated item                   │ Amount  │
  ├───────────────────────────────────────────────────────┼─────────┤
  │ Subordinated notes and debentures                     │ $196.6M │
  ├───────────────────────────────────────────────────────┼─────────┤
  │ Subordinated notes backing trust-preferred securities │ $61.6M  │
  ├───────────────────────────────────────────────────────┼─────────┤
  │ Other borrowed money                                  │ $69.3M  │
  ├───────────────────────────────────────────────────────┼─────────┤
  │ Outside (minority) interests                          │ $126.6M │
  └───────────────────────────────────────────────────────┴─────────┘

  - The bank itself carried $26.9M of subordinated debt. That leaves roughly $230M of subordinated and trust-preferred debt at the holding companies, plus up to $69M of other borrowings. The split is my arithmetic, not a reported line.
  - The outside interests are mostly the bank's $105.4M of preferred stock.
  - These holders sit outside the receivership with a parent whose main asset is gone. That makes the small-bank funding question more relevant than your desk's figure implied, since this kind of debt is typically held by other banks, insurers and specialist funds.

  The parent had no capacity to rescue the bank
  - The top company held $100,000 of cash.
  - The owners put in $8.5M of new equity in the first nine months of 2026, about $4.5M of it in the third quarter. The top company passed $6.5M down to its subsidiaries.

  What "other noninterest income" actually was
  The consolidated report itemizes it for the first nine months of 2026:
  - $45.1M from changes in the fair value of derivatives, $35M of it in the third quarter;
  - $26.6M of "pass through income on LP investments";
  - $10.4M of real-estate development fees.

  The derivatives are about $1.2B of interest-rate contracts carrying a $154M gain. So a large share of recent income was paper gains on rate hedges and partnership income, not cash earnings from lending.

  Other points
  - Consolidated capital at 30 September: common equity ratio 5.0%, total capital 9.0%, leverage 6.1%. This matches the bank's own filing, so it does not resolve the conflict with the regulator's "critically undercapitalized" label.
  - No credit protection appears in either quarter, consistent with it ending in 2024.
  - A new off-balance-sheet item: $228.6M of "standby letters of credit issued by another party on the bank's behalf". I don't know what these secure.
  - Nine non-bank subsidiaries hold $400M of assets and $156M of loans outside the bank.

  Still worth getting
  - The Organization Hierarchy tab, to name those nine subsidiaries.
  - The year-end reports for 2022 to 2025, to see when the debt was issued and how much the owners put in each year.
