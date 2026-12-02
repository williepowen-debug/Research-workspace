# Pre-registration addendum: Collier, Canadian vs other absentee owners (WQ-787 lead 2, the Collier leg)
**Written:** 2026-12-02 08:38 ET (`date`), before any Collier rate in this session was computed · **Session:** DEWEY spawned by PROME `prome-f5` (laptop) for DOCKET line 1349 · **Parent:** `research/2026-12-01_out-of-state-comparison/PREREG.md` (commit `95407aec0a`). Everything there holds unless changed below; this file only fills in what Collier's deed-based data forces.

## What was done before this was written (disclosed)
- Downloaded once each, 08:36–08:37 ET: Collier `int_sales_csv.zip` (sha256 `8ade5dff…092a`), `int_parcels_csv.zip` (`46dcf1d4…7d10`), `int_values_rp_history_csv.zip` (`52c52463…5fee4`). Each link redirects to Google Drive; the two larger files passed Drive's "too large to scan" page by its own download button. No refusal, no retry.
- Read column headers and counted field values with no rates: grantee address type (U 319,041 / F 5,137 deeds dated 2017–2026), grantee state, qualified flag, latest sale date 2026-11-24, roll type (2026 CERTIFIED).

## Why Collier differs from Lee and Charlotte
Collier publishes no prior-year owner rolls. Its sales file carries the **buyer's mailing address on every deed**, so the owner at any date is the buyer on the parcel's latest deed before that date (the 11/30 method). Its value history carries homestead exemption by tax year for 2022–2026 only.

## Definitions (Collier)
- **Parcels:** current use codes 1–8 (DOR 001–008), as 11/30 and as Lee. Condo = 4, house = 1. Current use code applied to past periods (11/30 limit).
- **Period y:** October 1 of y−1 to September 30 of y, the same calendar windows as Lee and Charlotte. Periods ending September 2017 to September 2026.
- **Owner group at the start of period y:** from the latest deed (any deed, qualified or not) dated before October 1 of y−1.
  - CAN: foreign address (type F) matching the 11/30 Canadian pattern (province code plus postal code, or CANADA).
  - FOR: other foreign address.
  - USOOS: US address with `GranteeState` one of the 50 states or DC, other than FL.
  - FL: `GranteeState` = FL. FLNH / FLHM split by homestead (below).
  - UNK: blank or territory or military state code. Residual, in no group.
- **Homestead (for FLNH and NONHM only):** `HmstdExemptAmount` > 0 in the value history for tax year y−1 (as Lee uses roll y−1). Available for tax years 2022–2026, so **FLNH and NONHM exist only for periods ending September 2023 to 2026**. Earlier periods: NOT AVAILABLE, never estimated.
- **Exit:** a parcel in the group's starting stock with at least one qualified deed (`Qualified` = Y, amount at least $10,000) dated inside the period. Counted once per parcel. Rate = exits ÷ starting stock.
- **Bases and verdict rule:** identical to the parent. Main base = mean of the five periods ending September 2020–2024; post-boom base = periods ending September 2023 and 2024. D = (CAN ÷ USOOS rate) ÷ base mean of that ratio; L_US = USOOS rate ÷ its base mean. Canadian-specific: D ≥ 1.30 and L_US ≤ 1.15. Absentee-wide: D < 1.15. Mixed otherwise.
- **Excess:** simple and base-adjusted, as the parent, with ±1.96 × √(CAN exits).
- **Rival test:** expected CAN exits at the USOOS rate of the same site ZIP × use group × just-value tercile (tax-year y−1 just value where the value history has it, else the 2026 value), with the parent's fallbacks. No storm-damage field exists in Collier's files; that test is not run.
- **Companies sensitivity:** the parent's entity pattern applied to the deed's first grantee line.

## Checks reported beside the result (not used to change it)
1. **Reproduction:** a calendar-year Canadian count with the 11/30 definitions should reproduce the 11/30 Collier table (2025: 3,947 held, 259 sales), allowing for deeds recorded since 11/28.
2. **Calibration:** for parcels whose current owner is still the latest deed's buyer, the current mailing-address group (parcels file) against the deed's group. A deed address is fixed when recorded; an out-of-state buyer who gives the Florida property as the address is classed FL. The size of that leak for USOOS is reported; it biases the comparison group, and the report says in which direction.

## Reading across
Collier is reported on its own; agreement with Lee and Charlotte is stated, not assumed. Nothing is read across to Broward, Palm Beach, Pinellas, Sarasota or Manatee.
