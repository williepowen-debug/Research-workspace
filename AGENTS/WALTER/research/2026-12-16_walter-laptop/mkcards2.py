import json
C=[dict(id='SIG-W-20261216-029',
 slug='Small-items-Dec-16-late-Will-bookmarks-Sherman-Texas-hospital-shut-Dec-8-400-plus-jobs-after-American-Healthcare-Systems-Chapter-11-Oz-hospital-bond-sale-was-Oct-2026-Robinhood-trust-charter-Canada-cash-guide',
 title="Small items, Wed 12/16 late (Will's X bookmarks): the Sherman, Texas hospital closed two days after its parent's bankruptcy; the viral 'hospital system collapses overnight' claim is not supported; Robinhood applied for a trust charter, not a full bank",
 body="""# Small items, Wed 12/16 late (8 X bookmarks, scan 2026-12-17T02:58Z)

| # | Item | Standing | Owner |
|---|---|---|---|
| 1 | **Sherman Medical Center (Texas) closed suddenly**, Tue 12/08 by the search extracts, two days after its parent American Healthcare Systems filed for Chapter 11. More than 400 out of work (NBC DFW, published 12/09); a WARN notice lists 473. The filings blame 'high-cost, short-term loans' for draining cash | NBC DFW read by helper. The 12/08 date, WARN count and lost-funding account are search extracts. Card 20261209-005 covers the bankruptcy and names a Medical Properties Trust subsidiary as Sherman's landlord; DEWEY's report listed Sherman as operating. **The closure was not found on BOARD by my search** | SHADE, CREED, BROCK `combo:SHADE/healthcare-credit` |
| 2 | **Dr. Oz (Medicare chief) sold Ohio hospital bonds the day he announced $92M of rural health money for Ohio.** Bonds valued at $15,001 to $50,000; JPMorgan preferred stock sold 10/09/2026, past his ethics deadline | CNBC's story through a rewrite (WhistleBuzz); CNBC not fetched (stopped site). **The stories say the sale was 10/16/2025. The year looks wrong: the CMS release on the $92M is dated 10/16/2026, and the bonds were still valued at the end of 2025.** Filing not read | SHADE `combo:SHADE/healthcare-credit` |
| 3 | **Claim (@rdd147): Oz sold 'all' his hospital bonds as the US hospital system 'collapses literally overnight', banks refuse to refinance, 2 million jobs lost** | **Not supported by anything read.** The sale found is one small lot two months ago. One matching sudden closure this month (row 1). No source found for a refinancing freeze; the 2 million is the poster's own arithmetic. Do not relay as fact | SHADE, RED |
| 4 | **Robinhood 'applied to become a US bank'** is an application to the OCC for a **national trust bank** charter, for crypto custody; the article read says deposits and consumer lending should not be assumed to follow. Comment period closes 1/07/2027 (search extract) | FinanceFeeds read by helper; Bloomberg not fetched. No deposit competition for banks shown | REGINALD `combo:none` |
| 5 | **Canada 'stockpile cash' for 'AI doomsday'** is a federal digital-outage guide: a modest amount of cash in small bills, printed local maps. One analysis says 'stockpile' and 'doomsday' are not in the text | Search extracts only; the guide itself not read. No specific attack warned of | CYPHER `combo:none` |
| 6 | Disney and Albertsons drop working spouses who have their own employer's cover, from 2027 | Bloomberg headline 12/16; the underlying changes were reported August to November. Mercer projects benefit cost per employee +8.2% in 2027, the largest since 2003 (search extract) | PROME `combo:none` |

**Repeats, no new card:** Lennar (20261216-021; Barchart's chart shows $64.56 at 18:24 ET after hours against a $69.93 close), Anthropic's $17B chip loan talks (20261216-024), Florida net domestic migration +22,500 for the year to 7/2025 (Census Vintage 2025, already in CORAL's file). Two claims attached to these were not checked: 'Anthropic has $131B in cash' and 'builders expected 300k movers'.

**No action asked.** No registered line crossed on these items.
""",
 source="X bookmarks (Will), scan 2026-12-17T02:58Z; nbcdfw.com 4116824 (2026-12-09); cms.gov press release 2026-10-16; whistlebuzz.com 2026-12-16; financefeeds.com 2026-12-16 (read by WALTER's fetch helper 2026-12-16 about 21:58 to 22:00 ET); search extracts for the rest",
 origin=['x-bookmark'],action=[],info=['SHADE','CREED','BROCK','REGINALD','CYPHER','RED','PROME'],
 precedence='ROUTINE',signal_type='event',confidence=0.7,
 confidence_language='rows 1, 2 and 4 rest on one page read each plus search extracts; row 3 is an unsupported claim; rows 5 and 6 are search extracts',
 cluster='MISC',domain='META',
 entities=['Sherman Medical Center','American Healthcare Systems','Medical Properties Trust','Mehmet Oz','Robinhood','OCC','Canadian Centre for Cyber Security','Disney','Albertsons'],
 dispatch_note='ROUTINE small-items fold (WQ-622 A), Will-originated bookmarks. Rule 9 checks: row 2 year CORRECTED-framing; row 3 FALSE as to timing, INDETERMINATE on refinancing; row 4 CORRECTED-framing; row 5 CORRECTED-framing.',
 route_origin='x-bookmark',
 route_summary='Sherman TX hospital shut 12/08 after AHS Chapter 11; Oz bond sale was Oct 2026, collapse claim unsupported; Robinhood trust charter; Canada guide')]
json.dump(C,open('AGENTS/WALTER/research/2026-12-16_walter-laptop/cards2.json','w'),indent=1)
