# Pre-registration: Canadian-addressed owners vs other absentee owners, sale rates, Lee and Charlotte (Collier deferred)
**Written:** 2026-11-30 22:53 ET (before any rate in this session was computed) · **Session:** `dewey-oos-2026-11-30-70978bf5` · **Commission:** WQ-787 lead 2 (Will 22:28 ET 11/30), DOCKET row dated 2026-12-02.
**Question:** is the 2025–2026 rise in sales by Canadian-addressed owners in Southwest Florida Canadian-specific, or did every out-of-state second-home owner sell more?

## What was done before this was written (disclosed)
- Re-downloaded the 11/30 inputs. Lee rolls 2019–2026 and sales 2019–2026, and Charlotte rolls 2023–2026, are byte-identical (sha256) to the 11/30 inputs. Charlotte `sales.zip` has changed (it is a nightly file). Hashes are saved beside the run output.
- Read the column headers of the Lee and Charlotte rolls (names only, no counts).
- Reproduced the outside reader's Lee figures from the saved 11/30 `lee_turnover.json`. Those figures are all-non-homestead (NONHM) and Canadian rates; no out-of-state rate exists in that file.
- **Collier refused the download at 22:52 ET (HTTP 429, "Today's download limit for this file has been reached ... A tool that keeps asking today loses access").** The 11/30 session had already used today's one download per file. Per the commission, Collier stops here. **The Collier comparison is not run in this session.** If a later session runs it, the definitions below apply, using the grantee mailing address on the previous deed in place of the roll owner.

## Method held fixed from 11/30 (`research/2026-11-30_canadian-sellers/lee_panel.py`, `lee_turnover.py`, `charlotte_load.py`)
- **Parcels:** residential DOR land-use codes 001–008 (house 001, mobile 002, condo 004, co-op 005, other 003/006/007/008).
- **Owner snapshot:** the roll's owner is the owner at about mid-September of the roll year (tested 11/30). So **period y = sales dated October of y−1 to September of y**, with the owner and their mailing address taken from roll y−1.
- **A sale (exit):** the parcel is on both rolls; the owner names on roll y−1 and roll y share no surname-like token (same stop-list); and there is a qualified sale (code 01 or 02, at least $10,000) dated in the period.
- **Rate** = exits ÷ parcels held by the group on roll y−1. Counts (stock and sales) are reported beside every rate.
- **Periods:** Lee, periods ending September 2020 to September 2026 (seven). Charlotte, periods ending September 2024, 2025, 2026 (three; rolls start 2023).

## Groups (owner's mailing address on roll y−1, field `State`)
| Code | Definition |
|---|---|
| CAN | `State` = `CANADA` (identical to 11/30) |
| FOR | Any other non-empty `State` value that is not a US state, DC, territory or military code (identical to 11/30) |
| USOOS | `State` is one of the 50 states or DC, **other than FL** — the fair comparison group |
| FLNH | `State` = `FL` and no homestead value on roll y−1 (`HomesteadJust` / `HomesteadJustValue` = 0) |
| FLHM | `State` = `FL` with homestead |
| UNK / USTER | Empty `State` (UNK), or a US territory or military code (USTER). Reported as residuals; in no group above |
| NONHM | All non-homestead parcels (any address) — reproduces the outside reader's comparison |

- **Companies:** primary results keep every owner, as 11/30 did, so the Canadian figures are the 11/30 figures. **Sensitivity run:** drop owners whose name matches an entity pattern (`LLC`, `L L C`, `INC`, `CORP`, `CORPORATION`, `COMPANY`, `CO`, `LTD`, `LP`, `LLP`, `PLLC`, `PA`, `HOLDINGS`, `PROPERTIES`, `PROPERTY`, `INVESTMENTS`, `INVESTMENT`, `ASSOCIATION`, `ASSN`, `BANK`, `PARTNERS`, `PARTNERSHIP`, `ENTERPRISES`, `GROUP`, `FUND`, `ULC`, `REALTY`, `VENTURES`, `CAPITAL`, `MANAGEMENT`, `MGMT`, `HOMES`, `CHURCH`) from every group.
- **Trusts** (`TR`, `TRUST`, `TRUSTEE`, `TRS`) stay with individuals: retirees commonly hold a second home in a revocable trust.
- **PO boxes** stay in the group their state puts them in; their share is reported, not excluded.

## Outputs
1. Per county and period: stock, qualified exits and rate for CAN, FOR, USOOS, FLNH, FLHM, NONHM, ALL; for all parcels, condos (004) and houses (001).
2. USOOS split by origin state: NY, OH, MI, IL, MN (named in the commission) plus any other state holding at least 4% of Lee's USOOS stock on the 2024 roll (chosen mechanically); and USOOS split into Midwest + Northeast (census regions) vs South + West.
3. **Excess counts**, per period: (a) simple: CAN sales − CAN stock × USOOS rate; (b) base-adjusted: CAN sales − CAN stock × USOOS rate × R_b, where R_b is the base-period mean of CAN rate ÷ USOOS rate. Rough 95% band ±1.96 × √(CAN sales).
4. **Rival test (buildings and tiers):** expected Canadian sales if Canadian parcels sold at the USOOS rate of their own stratum. Strata = site ZIP × use group (condo / house / other) × just-value tercile (county-wide terciles on roll y−1). Strata with no USOOS parcels fall back to ZIP × use group. Also, if the roll's `DisasterCode` field is populated after Helene and Milton (2025 roll), rates split by damaged / not damaged. If it is not populated, say so.

## Bases
- Lee: mean of the five periods ending September 2020–2024 (as 11/30). Sensitivity: the two post-boom periods ending September 2023 and 2024.
- Charlotte: the single period ending September 2024.

## Verdict rule (applied to each county; the 2025 period first, then 2026)
- Let **D = (CAN ÷ USOOS rate in the period) ÷ R_b**, and **L_US = USOOS rate in the period ÷ its base mean**.
- **Canadian-specific:** D ≥ 1.30 and L_US ≤ 1.15.
- **Absentee-wide:** D < 1.15 (out-of-state owners rose nearly in step with Canadians).
- **Mixed:** anything else.
- The stratified test (output 4) can move the reading toward "absentee-wide via composition" if the stratum-standardised Canadian excess is less than half the unstratified excess; the report says so if it does.
- Lee and Charlotte are reported separately; agreement across them is stated, not assumed. Nothing is read across to Broward, Palm Beach, Pinellas, Sarasota or Manatee.
