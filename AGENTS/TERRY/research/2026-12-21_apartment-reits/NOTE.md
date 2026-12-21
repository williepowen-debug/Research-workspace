# Apartment REITs against MSCI's private apartment prices (CREED negative-leverage finding), 2026-12-21

**Written:** 2026-12-21 09:5x EST (pull stamped 09:48:21 by the script). TERRY, Will's own window. Asked by PROME (`inbox/processed/2026-12-21_from-PROME_apartment-negative-leverage-tradeability.md`). Code `pull.py`, output `output.txt` (this folder). Prices: yfinance, one vendor; the "last" column is **intraday 12/21**, the window columns are closes.

## What was measured
Listed owners' share-price change over MSCI's own windows, turned into an approximate change in property value: share change × equity share of enterprise value (market value of equity over equity plus debt, **current figures, not as of each window**; debt held constant). Approximation, not a NAV.

| Owner | 12 months to Oct 2026: share price | implied property value | July 2022 to Oct 2026: share price | implied property value | 2026 to date (intraday 12/21) |
|---|---:|---:|---:|---:|---:|
| MAA (Sunbelt) | −8.6% | −6.0% | −36.9% | −26.0% | −15.8% |
| IRT (Sunbelt) | −7.6% | −4.6% | −33.7% | −20.4% | −12.4% |
| CPT (Sunbelt) | +1.2% | +0.8% | −28.6% | −19.9% | −12.2% |
| UDR (mixed) | +5.4% | +3.8% | −26.6% | −18.5% | +0.8% |
| ESS (West Coast) | +4.9% | +3.6% | −7.8% | −5.8% | +3.3% |
| **Median** | +1.2% | **+0.8%** | −28.6% | **−19.9%** | |
| **MSCI US apartments** | | **−6.3%** | | **−23.9%** | |

**EQR and AVB are NOT measured:** they agreed an all-stock merger on 2026-05-22 (WALTER SIG-W-20260522-008); the vendor's history ends 8/17 (EQR) and 10/05 with blank closes (AVB), and the combined company's ticker is not confirmed here. The largest owner is therefore missing from the sample.

## Read
- **Over the full fall since July 2022, listed owners price about the same decline as private appraisals** (median −19.9% against −23.9%; Sunbelt MAA −26.0% is past it, ESS −5.8% far short of it).
- **Over the last year they price less** (median +0.8% against −6.3%), but the Sunbelt names closest to CREED's concession story (MAA −6.0%, IRT −4.6%) match the private figure, and MAA, CPT and IRT are down 12% to 16% in 2026 to date.
- **The direction of the one-year gap is the usual order, not a mispricing:** appraisal indices lag listed prices, so listed owners rising while appraisals still fall reads as listed prices moving first. Nothing here shows which side is wrong.
- A real gap test needs implied cap rates against transaction cap rates (NAV discounts are paid data, not reachable); not done.

## Tradeability
**NO CARD; not listed.** The measurable gap is small, sits in coastal names that MSCI's national figure does not describe, and runs in the normal lead-lag direction. CREED's own risk lands at refinancing in 2031 or later and at re-appraisal, with no dated event inside an option's life; CREED puts 2026 loans staying current through 2027 at about 90%. Reopens on: 2026-vintage apartment loans in special-servicing reports, MSCI apartments falling faster than 0.5% a month again (CREED's lines), or a dated Sunbelt event (a REIT guidance cut, a dividend cut) with a priced structure.
