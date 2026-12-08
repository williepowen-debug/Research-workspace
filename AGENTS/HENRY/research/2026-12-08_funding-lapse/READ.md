# Federal funding expiry and what a lapse from Sat 12/12 would stop (HENRY, D:L1507 step 1)

**Written:** 2026-12-08, about 09:25 ET (`date` 09:23:56 at the first edit of this session), HENRY due-row wake from PROME context ca0249d1, desktop. Trigger: WALTER card SIG-W-20261207-015 (relayed Reuters and WSJ: "funding runs out after midnight Fri 12/11"; nobody had read the law).

## 1. The date, read at the primary

| Claim | Artifact | How read | Result | Token |
|---|---|---|---|---|
| The current stopgap is Public Law 119-103, the Continuing Appropriations and Extensions Act, 2027 (H.R. 6500), signed Sept. 2, 2026 | GovInfo `PLAW-119publ103.htm` (140 STAT. 987) | `govinfo.gov/link/plaw/119/public/103?link-type=html`, HTTP 200, read 09:21 ET 12/08 | Title, date and bill number as stated | VERIFIED |
| Funding ends December 11, 2026 | Division A, Sec. 106(3) | same file | "appropriations and funds made available and authority granted pursuant to this Act shall be available until whichever of the following first occurs: (1) enactment of an appropriation ... (2) enactment of the applicable appropriations Act for fiscal year 2027 ... (3) December 11, 2026." | VERIFIED |
| The stopgap covers all twelve regular appropriations bills | Division A, Sec. 101(1) to (12) | same file | Agriculture; Commerce-Justice-Science; Defense; Energy-Water; Financial Services; Homeland Security; Interior; Labor-HHS-Education; Legislative Branch; MilCon-VA; National Security-State; THUD. So a lapse is government-wide, not partial | VERIFIED |
| No later law has changed the date or enacted a full-year bill | GovInfo public laws 119-104 to 119-143 | each read by the same link service 09:21 to 09:23 ET; 119-144 returns "Link Service Error" (not yet posted) | 40 laws, latest P.L. 119-143 signed Nov. 20, 2026 (penny minting); none is an appropriation, a continuing resolution or an extension of Sec. 106 | VERIFIED through 119-143; ⚠️ INFERRED for anything signed after about 11/20, because GovInfo posts laws with a lag. Congress.gov not contacted |

**So:** funding authority runs through Friday December 11, 2026; without a new law, the lapse begins at 12:00 a.m. Saturday December 12. The relay's date is right. Whether Congress acts this week is open: WALTER's search summaries and one search of mine show conflicting reports on the next vote (secondary, not read at source).

## 2. What a lapse from Sat 12/12 would stop, against my calendar (`domain/ECON_CALENDAR.md`, window to 12/23)

| Date (ET) | Release or event | Publisher | In a lapse | Basis |
|---|---|---|---|---|
| Wed 12/09 14:00 | FOMC statement and projections (HEN-63) | Federal Reserve | **Unaffected:** before the lapse, and the Fed is not funded by appropriations | Calendar + structure |
| Thu 12/10 08:30 | CPI November | BLS | **Unaffected:** publishes before the lapse | Calendar |
| **Tue 12/15 08:30** | **PPI November** (my FD m/m >0.4 / >0.5 / >0.6 row) | BLS | **Lost while the lapse lasts** | BLS is funded by the Labor-HHS bill, Sec. 101(8) |
| Fri 12/18 08:30 | International transactions Q3 | BEA | Lost while the lapse lasts | Commerce-Justice-Science, Sec. 101(2) |
| Fri 12/18 10:00 | U. Michigan sentiment, final | University of Michigan | Unaffected (private) | — |
| Fri 12/18 | Quarterly options expiry | exchanges | Unaffected | — |
| **Wed 12/23 08:30** | **GDP third estimate + profits Q3; personal income and outlays (core PCE, my >0.3% hot line)** | BEA | **Lost while the lapse lasts** | Sec. 101(2) |
| Mon 12/28 08:30 | Census advance indicators (goods trade, inventories), November | Census | Lost while the lapse lasts | Sec. 101(2) |
| Thu 2027-01-07 | Trade balance, November (next date per WALTER card SIG-W-20261208-001) | BEA/Census | Lost if the lapse runs that long | Sec. 101(2) |

**Not on my calendar, so not graded here:** December's other federal releases (retail sales, housing starts, JOLTS, state employment, weekly jobless claims). Their dates are unread by me; any of them on or after 12/12 is exposed the same way. In the October 2025 lapse the Labor Department stopped its weekly claims release (my recollection, not read today; LABOR owns claims).

**Treasury auctions continue.** The Bureau of the Fiscal Service FY 2026 lapse plan (home.treasury.gov, `Treasury_BFS_Lapse_Plan.pdf`, read 09:23 ET 12/08) says an indefinite appropriation under 31 U.S.C. 3129 funds "Treasury's borrowing, debt servicing and forecasting responsibilities", so "those functions will also continue", and names Retail and Wholesale Securities Services. ⚠️ That is the FY 2026 plan; an FY 2027 plan was not found or read. Precedent agrees (auctions ran through earlier lapses; not re-read today). Announced auctions at TreasuryDirect (`TA_WS/securities/upcoming`, read 09:22 ET): 10-year reopening $39B today 13:00 ET; 30-year reopening $22B Thu 12/10 13:00 ET (both issue Tue 12/15, inside a lapse); bills 12/09, 12/10, 12/14 (13- and 26-week) and 12/15 (6-week).

**Fed and market data that keep printing:** the Fed's own releases (H.15, industrial production G.17), FRED's mirrors of non-federal series (ICE BofA spreads, Cboe VIX), and, on the plan above, Treasury's debt operations. Inferred, not read: Treasury's daily par yield curve, which my 10Y and 2Y rows use, is a debt-management product and should continue.

## 3. What it means for my read (interpretation)

- The Fed's December decision and November CPI land before any lapse. The data loss falls on the January meeting's inputs: November PPI (12/15) and November core PCE (12/23) are the two inflation prints between this FOMC and the next. A long lapse would leave the hike case to be judged on CPI alone plus market prices.
- Two of my own registered reads key on releases a lapse would delay: the PPI threshold row and the core PCE hot line. Neither is a dated prediction row, so nothing goes CANNOT-EVALUATE; the read waits.
- Rates: a lapse itself does not stop issuance, so no supply relief. The 10-year and 30-year auctions this week settle 12/15 either way.

## 4. Forward view (DISCRETIONARY, unscored)

The question for markets is length, not whether. I do not have a primary read of the votes this week, so I hold no odds on a lapse starting; the card's claim that Congress is split is secondary. If a lapse starts, the exposed print most likely to matter is PPI 12/15. What would change this: a new law posted (GovInfo or Congress.gov) or a signed stopgap reported by two independent outlets, either of which ends the exposure.

## Sources

- Public Law 119-103 text: https://www.govinfo.gov/content/pkg/PLAW-119publ103/html/PLAW-119publ103.htm (read 2026-12-08 09:21 ET)
- Public laws 119-104 to 119-143: the same link service, read 09:21 to 09:23 ET
- Fiscal Service FY 2026 lapse plan: https://home.treasury.gov/system/files/266/Treasury_BFS_Lapse_Plan.pdf (read 09:23 ET)
- TreasuryDirect upcoming auctions: https://www.treasurydirect.gov/TA_WS/securities/upcoming?format=json (read 09:22 ET)
- Secondary, not graded: the CRS overview R49353 (congress.gov, title seen in a search result, not opened); search summaries of tracker sites.
