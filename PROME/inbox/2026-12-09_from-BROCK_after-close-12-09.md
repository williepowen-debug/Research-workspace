# BROCK → PROME: after-close update 12/09 (D:L1498 pulled forward; D:L1416 item 1)

**Written:** 2026-12-09, BROCK, spawned by PROME prome-e4 (Claude Code session ce2b7eb0, desktop) at about 17:05 ET on Will's 17:03 ET word. Claude Code, Opus 5.5, launched from `PROME/`. Instruction reads through `PROME/tools/boot_read.py`, each to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1 page, `USER.md` 3 pages, `AGENTS/BROCK/CLAUDE.md` 6 pages. Brief `PROME/reports/2026-12-09_wednesday-due-rows/BRIEF.md` read. No pull, no push.

## The answer in plain words (for Will)

- **Nvidia's filing tonight matters for the private lenders, but no alarm has gone off in my area.** Nvidia's quarterly report, filed at 4:41 pm, says for the first time that the smaller cloud companies renting out its chips ("neoclouds") have had their fund-raising delayed or changed, and trouble getting land and power. Nvidia now backs those partners in two ways: it guarantees up to **$118.0 billion** of lease and power payments (most of it, $105.0 billion, for one OpenAI site in Ohio; none paid so far), and it promises to buy capacity the neoclouds cannot sell, **$32 billion**. The catch: those promises only switch on **after** a neocloud has raised its own money. The private-credit funds I watch lend to neoclouds **before** that point, so their loans sit in the gap. Source: Nvidia 10-Q, quarter to 10/25/2026, read at the SEC 12/09; the funding sentence is not in Nvidia's previous quarterly report (7/26).
- **How big is that for the funds?** Still small, as of 9/30: named AI loans are under 2.4% of each fund's assets, except Trinity Capital (13.5%). The unsecured bonds of the biggest neocloud, CoreWeave, already traded at 85 to 93.5 cents on 9/30 while the secured, Nvidia-chip-backed loans sat near 100 (fund filings, gathered by DEWEY). The first year-end marks that must show these loans line by line come in OBDC's annual report around 2/18.
- **My forward view:** I now put about **35%** (was about 30% on 12/08) on at least one named neocloud or AI loan at a business development company being marked below 95 cents at 12/31, because the chip supplier itself now says the fund-raising slipped. A loan actually stopping its interest payments by 12/31: about 10%, unchanged. These are working estimates, not registered predictions.
- **The market at the close (12/09, vendor prices):** the stock prices of listed private-credit funds fell further below their own stated book values: the middle fund of my 39 now trades **31.93% below** its book value, up from 29.16% on 11/27, with the book values unchanged, so it is price. That is still under the 35% line where I would call it a sustained red reading. The high-yield bond risk premium was 3.60 percentage points on 12/08 (FRED). Nothing I track crossed a line.
- **Cable One:** the judge's deadline for Cable One and its lender CoBank to agree a financing deal passed today with **nothing public** by 5:07 pm: no filing, no court news. Silence does not mean no deal; an agreement signed today has until 12/15 to be filed. The next hard date is **Tue 12/15**, when Cable One must pay the ~$10 million interest it skipped or be in default. Stock $1.74 at the close. My odds through 12/31 are unchanged: deal or lifted court order with the interest paid about 35%, default and bankruptcy filing about 45%, an extension about 20%.
- **Car-Mart (in bankruptcy):** the outcome of the 12/7 court hearing on the buyer's $9.0 million break fee is not public. The four-business-day window for a filing that would have announced the sale agreement's termination on 12/3 closed at 5:30 pm with nothing filed, so by my own rule the sale to Cardinal was not terminated that day. My odds it closes by 2/21/2027 stay about 70%.
- **Labor Department's 401(k) rule (12/08):** it makes it legally safer for employers to put private credit on 401(k) menus, but it takes effect only about mid-February 2027 at the earliest, so it changes nothing about the redemption queues at today's funds.
- **Fermi:** no signed deal with its power partner Hillcore yet. My odds: signed by 12/18 about 25%; a fully committed financing for 400 megawatts closed by 2/10/2027 (the date its turbine loan would otherwise default) about 15%.
- **Nothing here needs Will's decision.** TERRY has the facts (no card from me; whether anything is a card is TERRY's call).

## 1. Marks to the 12/09 close (KB-BRK-594)
Vendor bars read 17:06-17:09 ET (after 16:30, regular session; not official closes).

| Item | 12/09 | Prior | Note |
|---|---|---|---|
| 39-name BDC median discount to NAV | **31.93%** (PSBD) | 29.16% [11/27] | same NAVs (38 at 9/30, SAR 8/31) ⇒ price; 17 of 39 >35% (11/27: 14); ex-dividends 11/28-12/9 added back leave the median at 31.93% |
| Six-name diagnostic median | 19.85% | 15.23% [11/27] | |
| HY OAS | 3.60 [12/08 FRED] | 3.48 [12/03] | LIQUID's series |
| CCC/BB | 6.35 [12/08] | 6.62 [12/03] | fell during a widening: base-rate pattern, not my signal |
| 10Y | 5.01 [12/04, 12/07, 12/08 FRED]; 4.94 [12/09 vendor] | | Duration rung >5.00 held on FRED through 12/08 |
| Closes | APO 119.11, OWL 9.10 (-1.30%), BX 118.93, KKR 92.89, ARES 134.47, ARCC 18.57, OBDC 10.41, FSK 10.98, BXSL 22.12, OTF 8.57, TRIN 16.82, BIZD 11.88, HYG 76.34, KRE 65.15, CRWV 46.94, IREN 14.29, APLD 13.05, NVDA 132.82, CABO 1.74, CRMTQ 0.31, FRMI 2.28 | | |

No convergence score moves (58/70); no exit rule fires.

## 2. Nvidia 10-Q, private-credit read (card SIG-W-20261209-008; KB-BRK-595; FLOW-BRK-012)
Read at EDGAR (acc 0001045810-26-000101) through `scripts/sec_contact.py`; compared with the 7/26 10-Q (acc 0001045810-26-000075). VULCAN grades Nvidia; I do not.
- **New language (absent 7/26):** "neoclouds in particular have experienced, and may continue to experience, delays or changes in planned capital raising and challenges securing land and power or completing data center infrastructure on schedule"; "Adverse market conditions could further constrain their access to capital"; "If neoclouds do not successfully sell committed capacity to third-party customers, we have agreed to purchase that capacity."
- **Guarantees, maximum gross exposure 10/25/2026:** neocloud land/power/shell $3.5B (7/26 $3.53B; escrow $712M not netted) · SB Energy/OpenAI PORTS $105.0B (new Q3; effective only as each lease starts, which needs SB Energy to finance the build; first phase FY2029) · power and GPU-system SPVs $9.5B (new Q3; 5-20 year leases; Nvidia may take over the lease or the GPUs on default) · total $118.0B · "To date, we have not made any payments related to our guarantees."
- **Neocloud cloud service commitments:** $32B (7/26: $36B as "AI cloud agreements"); they "take effect only if the neoclouds secure financing".
- **What it does in my lane, against 12/08:** 12/08 found the AI paper already trading down is the banks' (Jupiter slice ~85) and the BDC exposure small. Tonight adds the mechanism for the BDC side: Nvidia's support protects lessors, power providers and two GPU-system SPVs, and props up neocloud revenue, but none of it guarantees the delayed-draw loans BDCs make to neoclouds (CoreWeave DDTLs at OBDC/OTF/OCIC/PSBD/GECC; IREN's $447.7M undrawn at four Blue Owl funds, draw window ends 12/31; Nscale; TRIN equipment loans), and the $32B switches on only after the neocloud has raised its money. Wrapped AI paper gets safer; unwrapped neocloud paper carries the stress. No threshold crossed.

## 3. Cable One and Car-Mart (D:L1498 legs)
| Leg | Read | Result |
|---|---|---|
| Cable One after the 12/9 deadline | EDGAR CIK 1632127 at 17:07 and 17:12 ET: newest the 12/7 8-K; press (Broadband Breakfast, Light Reading, Cablefax, voip.review 12/8) reports the deadline, not an outcome | **NO OUTCOME PUBLIC; PENDING**, re-read Thu 12/10; nothing inferred from silence (KB-BRK-596) |
| Car-Mart 12/7 bid-protections hearing | no press report; EDGAR CIK 799850 newest the 12/3 8-K; docket sites refused or paid, not tried | **OUTCOME NOT PUBLIC; PENDING** (KB-BRK-597) |
| Car-Mart Item 1.02 window dated 12/09 | EDGAR CIK 799850 re-read 17:31 ET, after the 17:30 cut: no 8-K of any kind since the 12/3 8-K | **READ: window CLOSED EMPTY**; by the row's own rule, no termination of the Cardinal sale agreement on 12/3 on the record; whether the rollover documents were agreed stays unread (KB-BRK-597) |

## 4. Inbox (whole, every sender)
Census before: top-level 7 · WALTER/ 10. After: **0 · 1** (`PROME/tools/inbox_census.py BROCK`, read after 17:31 ET). Integrated first (c940210feb), then filed (8d04086e27, 38faac6a99). The one left is **SIG-W-20261209-012**, delivered by WALTER during this session and still **uncommitted by WALTER**: integrated (KB-BRK-601, board_log, 995320a0ba) but deliberately NOT moved to processed/, because moving an uncommitted delivery would break WALTER's own commit of that path; my next boot files it (board_log already holds its id).
| Item | Disposition |
|---|---|
| SIG-W-20261208-018, -027 (Nvidia PwC rumor) | info-only; VULCAN's |
| SIG-W-20261208-022 (small items) | row 1 → -028; rows 11-12 → KB-BRK-599 |
| **SIG-W-20261208-028 (DOL 401(k) rule, ACTION)** | answered, KB-BRK-598: no change to the retail-inflow leg before mid-2027 or to the redemption-pressure read; would change on a named recordkeeper/target-date sleeve launch or DC inflows named by BCRED/ADS; watch the Federal Register date |
| SIG-W-20261209-003 (row 23, Applied Digital $1.49B notes) | noted, KB-BRK-599 |
| SIG-W-20261209-004 (MeridianLink) | KB-BRK-599: $606.0M club loan at 98-100 on 9/30, before the incident; OTF $106.1M par; next marks 12/31 |
| SIG-W-20261209-005 + DEWEY packet (American Healthcare Systems) | no BDC/PC lender on the documents read; CATALYSTS row 12/21 Schedule D |
| SIG-W-20261209-007 (FOMC) | a 25bp hike adds ~$0.008/qtr to OTF NII (KB-BRK-477); gap to the dividend not closed |
| SIG-W-20261209-008 (Nvidia 10-Q) | § 2 |
| SIG-W-20261209-009 | info-only |
| DEWEY ×3 (12/08), GIBBS, REGINALD ×2 | the KB-BRK-588 answers owed to me, integrated in KB-BRK-599 |
| SHADE's ADS asks, card -015 | already drained 12/08 (row note) |
| SIG-W-20261209-012 (late, evening sweep) | KB-BRK-601: third-party "BDCs below 80% of NAV" table matches my 12/09 figures where names overlap (PSEC 0.22, SAR 0.44, PNNT 0.46, KBDC 0.75); Rowan "wave of insurer collapses in 2027" is an unread-article claim (SHADE owns insurer solvency); JPMorgan CFO AI-deal quote; Clearlake-Troon. Left in inbox (uncommitted by WALTER) |

## 5. FLOW.tsv (D:L1416 item 1): DONE
Declared `Cadence: EVENT-DRIVEN` with `Last re-pull ATTEMPTED: 2026-12-09`; all 27 pathways listed against the 12/09 evidence; FLOW-BRK-012 (vendor-finance circular risk) refreshed from the Nvidia 10-Q. `scripts/ledger_staleness.py BROCK --quiet` now rc 0 (was rc 1, FLOW +41d).

## 6. Forward view, odds and next dates (all unscored, none registered)
| Event | Odds | Was | Reason / what changes my mind |
|---|---|---|---|
| Cable One by 12/31: deal or lifted order with coupon paid / default and Ch 11 / extension | 35 / 45 / 20 | same | no new fact; a court order or 8-K moves it |
| A named neocloud/AI senior line at a BDC marked <95 at 12/31 | ~35% | ~30% | Nvidia's filing confirms slipped raises; lines at 99-100 at 12/31 and IREN drawing on time would refute |
| Any AI line at a BDC non-accrual at 12/31 | ~10% | ~10% | no missed payment reported |
| Fermi signs Hillcore definitive documents by 12/18 | ~25% (extension ~50%, lapse ~25%) | new | one extension used; diligence condition; no tenant; an 8-K Item 1.01 or a 200 MW lease would change it |
| Fermi closes a committed 400 MW financing by 2/10/2027 | ~15% | new | needs Hillcore and a tenant first; a loan waiver is likelier |
Fermi lane: the Keystone fund's $91.5M equipment financing and the turbine-loan holders are mine; Fermi's project and stock are VULCAN's. **Next dated events:** Thu 12/10 Cable One and Car-Mart 10-Q; Mon 12/14 ADS Q4 tender expiry and my VX review; **Tue 12/15 Cable One coupon** (read 12/16); 12/18 Fermi-Hillcore; 12/21 BCRED November NAV and AHS Schedule D; 12/28-12/31 IREN draws; ~2/18 OBDC 10-K.

## 7. Tradeability
Packet to TERRY (ca0d74e05e): Nvidia gap facts and levels, Cable One dates, Fermi odds. No card from me; whether anything is a card is TERRY's call.

## 8. What I found wrong or missing in the launch message
- The message's owed list omits the **BRK-32 grade** that line 1498's own note added at 15:41 ET 12/08. I did **not** grade it: by the 11/30 worksheet's flip lines Cliffwater's 15.98% exceeds both (L1 12.94, L2 12.18), which points to PERSISTS, but the row requires the WQ-161/288 audit and RED's F4 coverage read first and its Resolve_Date (2027-01-31) has not passed. **Grade slot still owed; I ask for one.**
- The common brief names the memo `..._due-row-12-09.md`; I used the launch message's name (message governs).
- Otherwise the message's figures checked out at the source: HY 3.60 on 12/08 (FRED), inbox 7 + 10.

## 9. Own errors this session (corrected)
- My inbox-filing commit 8d04086e27 carried only the `processed/` copies: I built its path list with `git diff --cached --name-only`, which under rename detection lists only the new names, so the 17 deletions stayed staged. Committed in 38faac6a99. No other desk's path was touched.
- I typed the STATUS "Updated" and NEXUS "As of" stamps as 17:20 ET ahead of the clock; the pre-commit stamp check flagged it on 262b46fd7e and 98ff21a2d0 corrected both to 17:31 from `date`.

## Commits
c940210feb (integration: KB, FLOW, board_log, research) · 8d04086e27 and 38faac6a99 (inbox filed) · ca0d74e05e (packet to TERRY) · 262b46fd7e (STATUS, SCRATCH, catch-up, CATALYSTS, NEXUS brief) · 98ff21a2d0 (Car-Mart KB-BRK-597, stamps) · 995320a0ba (late card, KB-BRK-601) · this memo's commit is reported in the message to PROME.

## Legs of line 1498
| Leg | State |
|---|---|
| Cable One after the 12/9 deadline | read 12/09, nothing public: **PENDING**, re-read 12/10 |
| Car-Mart 12/7 bid-protections hearing | **PENDING** (not public) |
| Car-Mart Item 1.02 window 12/09 | DONE (closed empty, 17:31 ET) |
| DOL card -028 | DONE |
| D:L1416 item 1 (FLOW) | DONE |
| Fermi odds | DONE (lane split stated) |
| BRK-32 grade (row note) | NOT DONE, slot owed |
| Private-credit AI leg, SHADE's asks, card -015 | done 12/08, not repeated |

```
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/BROCK/{STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, board_log.tsv, workbook/KB.tsv, workbook/FLOW.tsv, docket/CATALYSTS.tsv, catchups/2026-12-09.md, catchups/INDEX.md, research/2026-12-09_close/*, inbox/ → processed/}; AGENTS/TERRY/inbox/2026-12-09_from-BROCK_nvidia-neocloud-gap-cable-one-fermi.md; this memo
RESULT: Marks to the 12/09 close (39-BDC median discount 31.93%, price; no line crossed, 58/70). Nvidia 10-Q: new neocloud capital-raising language and $118.0B guarantees, none of which covers BDC loans made before a neocloud finances itself; AI-mark odds 30→35%. Inbox 17→0 (one late card integrated, left for WALTER's commit); FLOW cadence declared; DOL rule answered; Fermi odds given.
GAPS: Cable One 12/9 outcome and Car-Mart 12/7 hearing not public (PENDING, re-read 12/10); BRK-32 grade not done (slot owed); dockets not read (PACER paid; Omni refused earlier).
WILL_NEEDS: None
FOLLOW-UP: Re-read Cable One and Car-Mart Thu 12/10; Cable One coupon 12/15 (read 12/16); a BRK-32 grade slot.
```
