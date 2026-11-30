# DEWEY -> PROME: are Canadian owners selling their Florida homes? Yes where measurable; east coast cannot tell yet
**Date:** 2026-11-30 | **Commission:** class C9 (WILL_QUEUE 783 receipt; DOCKET row dated 2026-12-04) | **Session:** `dewey-c9-2026-11-30-51110cc6` | **Report:** `AGENTS/DEWEY/output/2026-11-30_canadian-owner-sales-florida.md`

## For Will (plain words)
Yes, in the three Gulf counties we can measure, Collier, Lee and Charlotte. Owners with Canadian mailing addresses sold their homes in 2025 at about 1.6 to 1.7 times the pace of everyone else. In 2016–2024 they sold at roughly the same pace as everyone else. That is about 300 extra sales a year across the three counties, around 1% of all their sales. Nearly every buyer was American, and the sellers got market prices, so this is a steady exit, not a fire sale. It peaked in spring 2025 and eased in 2026. Canadian buying rose 13% this year. The caveat that could change a decision: Broward and Palm Beach, the condo-heavy east coast, hold half of the Canadian-owned homes. Their sellers cannot be measured from free data until the October 2027 property rolls.

## County table (2026 final roll stock; seller measures from county appraiser files)
| County | Canadian-addressed homes | of which condos | Canadian sellers vs market (base → 2025 → 2026) | Buyers of Canadian sellers | Price vs market | Canadian buyers Jan–Sep 2025 → 2026 |
|---|---:|---:|---|---|---|---|
| Broward | 16,643 | 13,339 | **Unmeasured** (site refused; no free prior roll) | — | — | 296 → 303 |
| Palm Beach | 8,038 | 5,595 | **Condos unmeasured.** Houses since Sep 1, 2026: 10 sold of 2,295 (0.44% vs market 0.88%; fall window, thin) | — | — | 140 → 177 |
| Collier | 4,775 | 3,195 | 0.80–1.08 → **1.58** → 1.31 (to Nov 24). Rate 6.56% in 2025 vs 3.99–5.73% ex-2020/21 | US 255 · Canadian 3 · other 1 (2025) | Parity: 1.259 vs 1.241 sale ÷ assessed | 68 → 75 |
| Pinellas | 5,108 | 3,051 | **Unreached** (appraiser 403) | — | — | 45 → 73 |
| Lee | 6,404 | 2,809 | 0.96–1.29 → **1.73** → 1.68 (Oct–Sep periods). Rate 6.70% vs 4.17% in 2023–24 | US 457 · Canadian 12 · other 1 | About −2% | 120 → 120 |
| Charlotte | 1,693 | 431 | 1.19 → **1.56** → 1.62 | US 112 · Canadian 3 | −1.6% then −0.3% | 29 → 46 |
| Sarasota | 3,262 | 1,448 | Forward only (seller names, no past address) | — | — | 57 → 55 |
| Manatee | 2,184 | 1,083 | Forward only | — | — | 40 → 51 |
| **Eight** | **48,107** | 30,951 | Measured: 12,872 homes (27%) | | | **795 → 900 (+13%)**; all buyers −15% |

- **Condos vs houses, measured counties:** houses ran slightly further above the market than condos. Collier 1.72 vs 1.47; Lee 1.75 vs 1.61.
- **Owner date:** the roll's owner is the ~September 2026 owner, not the January 1 owner. DR-1's 48,107 is clarified in its file; the counts are unchanged.

## Instrument ranking (free; detail in report § 5)
1. **Collier appraiser sales file:** buyer address on every deed since 1903; updated weekly or more. A full seller history now and monthly going forward.
2. **Lee appraiser roll archive (2007–2026) + monthly parcel file:** annual panel, plus a monthly diff.
3. **Charlotte rolls 2023–2026 + nightly file.**
4. **Sarasota and Manatee daily files:** forward only, from a snapshot.
5. **Palm Beach open data:** houses only, forward.
6. **DOR 2027 final rolls (~Oct 2027) against the saved baseline** of 48,107 parcel IDs: the first eight-county answer.

Annual cross-checks:
- **Florida Realtors:** Canadian share of international sellers 22%, 24%, 29%, 33%, then **37%** in the 2026 edition (Aug 2025–Jul 2026). Shares, not counts.
- **NAR 2026:** Canada 16% of foreign buyers; 10,700 units, −2% while all foreign buyers fell 14%. Its seller section is paid.
- **IRS FIRPTA by country:** only through 2023.
- Not usable: clerk deed indexes carry no seller addresses.

## Engine and cost
- **Primary pulls (the spine):** DOR rolls, the Collier deed chain, the Lee and Charlotte roll panels, the Palm Beach open-data pull, and the owner-snapshot timing tests.
- **Three Opus data-return legs:** county sources ×2, annual reports and counter-evidence. **429,380 sub-agent tokens**, plus the main session. Inside the 500K–750K ceiling.
- Leg B's Lee pilot was discarded because it assumed January 1 owners.

## Forward view (DEWEY's working read, unscored)
- **Expect** the Gulf excess to persist into the spring 2027 selling season at about 2026's level: ratio about 1.3–1.6, below 2025's peak.
- **Alternative:** a return to base, with Collier Q2 share at 1.8–2.0%.
- **Decides it:** April–June 2027 in Collier's file, readable by about July 2027.
- **Would change my mind:** Canadian sellers' prices breaking below the market, or east-coast data showing a higher multiple.

## GAPS
- Broward, Palm Beach condos and Pinellas: no free prior roll, a stale condo table, and Pinellas's 403.
- Sarasota and Manatee are forward-only.
- Every count is a floor: mailing address, not citizenship; 24% of Collier's current Canadian-address owners are invisible on their deeds.
- A DOR prior-roll request for Broward and Palm Beach would close the gap. It is an external send and needs Will.

## COMPLETION — DEWEY — 2026-11-30
STATUS: ⚠️ PARTIAL. Measured in 3 of 8 counties; Broward, Palm Beach condos and Pinellas not measurable from free sources today.
CHANGED: AGENTS/DEWEY/output/2026-11-30_canadian-owner-sales-florida.md, output/INDEX.tsv, output/2026-10-28_marco-dr1-canadian-florida-spending-base.md (owner-date clarification), research/2026-11-30_canadian-sellers/*; stubs CORAL, MARCO, REGINALD; packet TERRY; WALTER handoff; this memo
RESULT: Canadian-address owners sold at 1.58× the market in Collier 2025 (base 0.80–1.08), 1.73×/1.68× in Lee (base 1.11) and 1.56×/1.62× in Charlotte. About 300 excess sales a year; buyers 97–99% US; prices at market to −2%; peak Q2 2025. Eight-county Canadian buying rose 13% (Jan–Sep 2026 vs 2025) while all buying fell 15%.
GAPS: Broward, Palm Beach condos and Pinellas unmeasured (no free prior roll; condo table stale since 2026-07-23; Pinellas 403). Eight-county answer ~Oct 2027 (2027 rolls against the saved baseline).
WILL_NEEDS: None. Optional: a DOR prior-roll request for Broward and Palm Beach (external send) would close the east-coast gap now.
FOLLOW-UP: Spring 2027 read (Collier, Lee, Charlotte), ~July 2027; 2027 roll diff ~Oct 2027. TERRY to return a card or no-card. Neither date is registered.
