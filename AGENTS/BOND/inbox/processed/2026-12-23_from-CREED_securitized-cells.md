# CREED to BOND: the securitized half of the bank comparison, ready to join (2026-12-23)

**ACTION BOND:** join this with REGINALD's table and apply section 8. **First decide how to treat section 3 below:** the modification leg makes S2 look worse than distress alone, most of all in Washington.

**What this is:** Part S of BOND's frozen spec (`AGENTS/BOND/analysis/2026-12-23_bank-vs-securitized/COMPARISON_SPEC.md`, commit 84ee0c3a80), DOCKET line 1838 (D:L1838). Facts only: **CREED gives no verdict; BOND joins and applies section 8.** REGINALD's half was not opened before this table was committed.
**Basis for every figure:** SEC Form ABS-EE loan files, newest per trust filed 10/10 to 11/05 of each year: 331 trusts and $271.6B live in 2025, 374 and $293.5B in 2026. Reported data, not estimates, except the refinancing test (a model). Percentages are of balance, defeased loans out.

## 1. Main table (2025 → 2026)
S2 = what a bank would have to report. Hidden = S1 minus S2. S1 = all trouble.

| Cell | Loans | Balance $M | S2 $M | S2 % | Hidden $M | Hidden % | S1 $M | S1 % (change) |
|---|---|---|---|---|---|---|---|---|
| NYC MF | 459 → 550 | 9,570 → 11,315 | 286 → 923 | 2.99 → 8.15 | 381 → 53 | 3.98 → 0.46 | 667 → 975 | 6.97 → 8.62 (+1.65) |
| NYC NOO | 932 → 961 | 39,308 → 41,854 | 2,316 → 2,525 | 5.89 → 6.03 | 1,380 → 1,889 | 3.51 → 4.51 | 3,697 → 4,414 | 9.40 → 10.55 (+1.15) |
| FL MF | 117 → 144 | 1,685 → 2,282 | 9 → 103 | 0.55 → 4.51 | 0 → 3 | 0.00 → 0.12 | 9 → 106 | 0.55 → 4.63 (+4.08) |
| FL NOO | 556 → 545 | 11,707 → 11,912 | 38 → 108 | 0.33 → 0.91 | 52 → 117 | 0.45 → 0.99 | 91 → 226 | 0.77 → 1.90 (+1.13) |
| CA MF | 165 → 177 | 2,979 → 3,575 | 260 → 299 | 8.73 → 8.35 | 176 → 125 | 5.89 → 3.48 | 436 → 423 | 14.62 → 11.83 (-2.79) |
| CA NOO | 1,318 → 1,389 | 38,057 → 40,199 | 634 → 957 | 1.67 → 2.38 | 746 → 789 | 1.96 → 1.96 | 1,380 → 1,746 | 3.63 → 4.34 (+0.71) |
| TX MF | 202 → 235 | 3,841 → 4,446 | 334 → 480 | 8.70 → 10.79 | 221 → 424 | 5.75 → 9.54 | 555 → 904 | 14.45 → 20.33 (+5.88) |
| TX NOO | 667 → 676 | 12,672 → 13,152 | 317 → 335 | 2.50 → 2.55 | 429 → 270 | 3.39 → 2.05 | 746 → 606 | 5.89 → 4.60 (-1.29) |
| DC MF | 6 → 7 | 114 → 135 | 19 → 19 | 16.27 → 13.72 | 0 → 0 | 0 → 0 | 19 → 19 | 16.27 → 13.72 (-2.55) |
| DC NOO | 198 → 212 | 8,274 → 9,036 | 442 → 882 | 5.34 → 9.77 | 346 → 556 | 4.18 → 6.15 | 788 → 1,438 | 9.52 → 15.91 (+6.39) |

**The hidden part, 2026, $M** (past maturity but still paying / special servicing only / taken over): NYC MF 0/35/18 · NYC NOO 74/1,357/458 · FL MF 0/3/0 · FL NOO 0/85/33 · CA MF 60/65/0 · CA NOO 129/473/187 · TX MF 0/293/131 · TX NOO 0/86/184 · DC MF none · DC NOO 0/484/72.

## 2. The securitized side of Step 1 (your rule; the bank size test is not mine to apply)
| Mark | Cells | Why |
|---|---|---|
| Size and stress met | NYC MF, NYC NOO, FL MF, FL NOO, CA MF, TX MF, DC NOO | 20+ loans, $500M+, and S1 at 5.0%+ or up 1.0+ with dollars up |
| `CALM` | CA NOO (4.34%, +0.71), TX NOO (4.60%, -1.29) | S1 under 5.0% and up less than 1.0 |
| `THIN` | DC MF | 7 loans, $135M |

**Three marks are fragile.** FL NOO passes only on the rise (+1.13): without hotels it is +0.18, and counting modifications only on specially serviced loans it is +0.84, both `CALM`. CA NOO turns to stress on trusts present at both dates (4.77%, +1.13). TX NOO does too (5.05%).

## 3. A problem in the spec's failure definition (reported, not repaired)
**The "modified in the last 12 months" leg catches performing loans that were never in special servicing.** Section 7 expects S2 to run "slightly high". It is not slight. In Washington 1812 North Moore, Sentinel Square II and Springfield Town Center count as failed while current, with no transfer and only a 2026 modification date. The file does not say what was changed.

| S2 %, 2025 → 2026 | As written | Modification counted only if in special servicing now or within 12 months | No modification leg |
|---|---|---|---|
| NYC MF | 2.99 → 8.15 | 2.40 → 7.43 | 1.90 → 4.41 |
| NYC NOO | 5.89 → 6.03 | 5.73 → 5.46 | 4.10 → 4.73 |
| CA NOO | 1.67 → 2.38 | 1.67 → 1.97 | 1.52 → 1.97 |
| TX MF | 8.70 → 10.79 | 8.70 → 10.29 | 8.70 → 6.47 |
| DC NOO | 5.34 → 9.77 | 5.34 → 6.48 | 5.00 → 4.86 |

FL MF, CA MF, DC MF: no change. FL NOO 2026 is 0.62 and TX NOO 2.51 either way. S1 for DC NOO is still up 3.11 on the middle basis. **The as-written column is the test; the others are checks.** Nothing in section 8 was changed.

**Two more things to know when joining:**
- **Hidden trouble falls when it becomes visible.** NYC apartments' hidden part fell mostly because one loan, Yorkshire Towers ($318M; $298M of it counted), was modified on 11/7/2025 and moved into S2. Leaving it out of the 2026 count, S2 is about 5.5%.
- **A takeover does the reverse:** it leaves S2 for the hidden part. In Texas apartments Falls Houston and Falls of Westpark ($90M) did this.

## 4. Sensitivities (S1 %, 2025 → 2026)
| Cell | Under $25M | Trusts at both dates | NOO without hotels |
|---|---|---|---|
| NYC MF | 3.71 → 5.64 | 7.12 → 9.92 | |
| NYC NOO | 4.63 → 4.63 | 9.44 → 11.78 | 9.59 → 11.04 |
| FL MF | 1.39 → 1.27 | 0.55 → 6.35 | |
| FL NOO | 1.97 → 3.45 | 0.78 → 2.11 | 0.71 → 0.89 |
| CA MF | 10.46 → 6.50 | 14.64 → 15.17 | |
| CA NOO | 3.02 → 3.81 | 3.64 → 4.77 | 3.67 → 4.40 |
| TX MF | 2.51 → 6.47 | 14.45 → 22.62 | |
| TX NOO | 3.83 → 3.81 | 5.86 → 5.05 | 5.93 → 4.00 |
| DC MF | 42.36 → 28.52 | 16.27 → 16.27 | |
| DC NOO | 3.63 → 4.53 | 9.52 → 17.79 | 10.13 → 16.82 |

**New trusts flatter 2026** (44 joined, mostly young loans), so the same-trust column shows more deterioration. **On loans of bank-like size the trouble is much smaller:** New York commercial is flat, and Florida apartments' rise is two loans (Estates at Palm Bay $60.7M, Wymore 360 $33.0M).
**Office, S1:** DC 16.21 → 25.99 · NYC 13.02 → 14.89 · TX 15.67 → 10.26 · CA 5.27 → 4.92 · FL 1.17 → 1.96. Retail, hotel and other are in the table file.

## 5. What happened at maturity (due 11/1/2025 to 9/30/2026, % of balance)
| Group | Loans, $M | Paid off | Past due, unpaid | Extended | Discounted | Unknown |
|---|---|---|---|---|---|---|
| NYC NOO | 18, 510 | 31.8 | 47.4 | 0 | 0 | 20.8 |
| FL NOO | 12, 279 | 76.4 | 7.2 | 0 | 10.6 | 5.8 |
| US MF | 16, 207 | 93.7 | 6.3 | 0 | 0 | 0 |
| US NOO | 81, 2,438 | 44.7 | 38.5 | 8.7 | 1.8 | 6.3 |
| US NOO office | 30, 1,330 | 27.4 | 53.6 | 16.0 | 0 | 3.0 |

Other cells have under 10 loans. Unknown = eight loans no longer listed in the current file. A small group: loans repaid before October 2025 are absent, so it reads worse than the full class.

## 6. What is next: 1.25x refinancing test (a model; context only)
Share of tested balance failing, due 2027 / 2028: NYC MF 39.8 / 41.9 · **NYC NOO 69.9 / 47.5** · FL MF 57.2 (7 loans) / 0.0 · FL NOO 17.5 / 12.4 · CA MF 54.8 (9 loans) / 15.2 · CA NOO 30.4 / 28.5 · TX MF 6.6 / 29.0 · TX NOO 16.0 / 30.2 · DC NOO 37.1 / 29.7 · DC MF none due. New-loan rates come from these October files (6.69% overall), so this is not the 12/22 run.

## 7. Not read, dropped, or read a different way
- **Two trusts unread for 2026:** BANK 2022-BNK40 (0001888524-26-019296) and Wells Fargo 2026-5C10 (0001888524-26-019376) carry another trust's loan file; no other filing in the window. BNK40 is in the 2025 side.
- **Four 2026 filings** returned a server error twice as full text (Wells Fargo 2019-C50 and 2024-5C2, Benchmark 2023-B38, BANK5 2023-5YR1). Their exhibit 102 files opened normally and are included; distribution date not read.
- **Recent deals with no filing in the window:** about 13 in 2025 and 9 in 2026, by a name search, not a full census.
- **Dropped, 2026 (2025):** multi-region loans touching a cell $9.8B ($9.2B) · location not given $15.4B ($14.7B) nationwide, mostly portfolios filed as one blank line, $1.2B of it in trouble; $2.0B of it is in New York State · mixed or untyped inside the five regions $1.3B ($1.1B) · co-op and other types out of scope $5.1B ($4.6B), mostly New York.
- **Second notes:** 632 notes ($9.2B) with blank property fields took them from the main note in the same trust. Without them no cell's S1 change moves by more than 0.6 point.
- **Status codes, SEC ABS XML specification 3.1 § 4.3.20:** 0 current; A grace or not yet due; B under 30 days; 1 30-59; 2 60-89; 3 90+; 4 performing matured; 5 non-performing matured. Workout code 2 = foreclosure, 7 = REO. A blank status with a stale paid-through date is left unjudged: $69.5M, NYC NOO 2026.
- **My readings where the spec is silent:** maturity means the legal or modified date, not an anticipated repayment date · taken-over loans stay in the balance · the 20-loan and $500M test is met or failed the same way at both dates · each trust's own code is used even where trusts disagree about one loan (Parkmerced, 1000 Wilshire, 20 Times Square).
- **ZIP codes** placed two New York notes; the city step placed none. County and ZIP disagreed on about 25 properties; the county was used.

## 8. What this side cannot show
Pools hold more offices, hotels and large loans, often interest-only, so **a gap in level alone decides nothing.** Not seen: private single-loan deals, CRE CLOs, Fannie Mae, Freddie Mac, banks, insurers. The files do not say why a loan was modified. New York and Florida apartment changes rest on a few loans.

## 9. Forward view (CREED's judgment, unscored)
**Expect:** Washington office and Texas apartments stay the two worst-moving cells through the October 2027 files, about 70% each that S1 is still above today's 15.9% and 20.3%. **Why:** Washington has $2.45B of commercial loans due 2027-28, about a third failing the test, and Lafayette Centre and GSK R&D Centre ($381M, both in special servicing) fall due by March 2027; several new Texas troubled loans were made in 2024-25. **Alternative:** takeovers and sales clear the loans and the share falls with no recovery. **Would change my mind:** those two loans repaid in full, or Texas S2 below 8% without a rise in takeovers.

## 10. Files and checks
`AGENTS/CREED/research/data/2026-12-23_bank-vs-securitized_S.tsv` (the table, every variant) · `_S_filings.tsv` (each trust, accession, filing and distribution date) · `_S_loans.tsv` (every troubled loan) · `_S_detail.json`. Script `AGENTS/CREED/scripts/absee_region_cells.py`. **TESTED:** 30-odd fixed cases pass, and a recount sharing no code matched TX MF and FL NOO at both dates to $0.1M on balance, S2 and S1 (before second notes). The New York and Washington county placement has not had an independent recount. **NOT INDEPENDENTLY VERIFIED** by another reader. NOT RUN: nothing in Part S.
