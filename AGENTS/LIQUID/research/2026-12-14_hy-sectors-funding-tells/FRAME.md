# FRAME — written BEFORE computing (Question A, Question B), LIQUID session liquid-95f

**Written:** 2026-12-14 17:14 EST, before any 11/27-window figure was pulled. Only the boot sweep's LEVELS for 12/11 (HY 380, CCC 1380, IG 99) had been seen; no change since 11/27 had been computed.
**Status:** UNSCORED description. Moves no score, letter, gate, threshold, band, forecast or card term.

## Question A — which part of the junk market is widening since 11/27

**Window.** Base = FRED ICE observation dated 2026-11-27 (if no row for 11/27, the last row before it, named). End = latest FRED row posted at pull time, named by observation date. FRED ICE first-published basis.

**Series.** HY BAMLH0A0HYM2 · BB BAMLH0A1HYBB · B BAMLH0A2HYB · CCC & lower BAMLH0A3HYC · IG BAMLC0A0CM · HY effective yield BAMLH0A0HYM2EY · 5Y Treasury DGS5 (H.15).

**A1 — parallel or decompression** (bp changes Δ and percent changes %Δ over the window):
| Call | Test |
|---|---|
| PARALLEL | abs(ΔCCC − ΔBB) ≤ 25 bp |
| PROPORTIONAL BETA | not PARALLEL, and abs(%ΔCCC − %ΔBB) ≤ 5 percentage points |
| DECOMPRESSION | %ΔCCC − %ΔBB > +5 pp (CCC widening more than its usual multiple of BB) |
| QUALITY-LED (BB-led) | %ΔBB − %ΔCCC > +5 pp |

**A2 — spread or Treasury yield.** Split ΔHY effective yield into ΔHY OAS and Δ(effective yield − OAS) (the index's own Treasury component); DGS5 beside it as a cross-check.
| Call | Test |
|---|---|
| SPREAD-LED | abs(ΔOAS) ≥ 2 × abs(Δ Treasury component) |
| RATE-LED | abs(Δ Treasury component) ≥ 2 × abs(ΔOAS) |
| BOTH | otherwise |

**A3 — sector.** Free sources carry NO ICE sector OAS. Every sector read is a PROXY, named as one; a cut with no proxy is NOT AVAILABLE.
- Benchmark: HYG raw close price return over the same window (proxy for the HY index, price basis, not OAS).
- Financials proxy: preferred-share funds (PFF, PGX; mostly bank and insurer paper) raw-close return; BDC fund BIZD (private-credit lenders) beside it.
- AI-borrower proxy: my own KB-LIQ-073 named basket (CoreWeave / Applied Digital bonds) and CoreWeave 5Y CDS (DTCC public file) where reachable; Oracle-related lines from my own files.
- Energy proxy: oil front month (vendor last, not a settle) and an energy-equity fund (XOP) — equity, flagged as equity.
- A sector proxy LEADS if its window return is ≤ HYG's return − 2.0 percentage points (or, for the CDS, widens by ≥ 1.5× the HY OAS percent change).

**Pattern name (A overall):**
| Name | Test |
|---|---|
| FINANCIALS-LED | financials proxy leads, AI and energy proxies do not |
| AI-BORROWER-LED | AI proxy leads, financials and energy do not |
| ENERGY-LED | energy proxy leads, the other two do not |
| BROAD BETA | no sector proxy leads AND A1 is PARALLEL or PROPORTIONAL BETA |
| MIXED | two or more proxies lead, or A1 is DECOMPRESSION/QUALITY-LED with no single sector leading |
If the sector proxies are unavailable, the pattern is named from the rating buckets only and labelled "bucket-only; sector NOT AVAILABLE".

## Question B — what would print FIRST if this were a real funding problem

Only tells and levels my own files already carry (CREDIT_THRESHOLDS.md, STATUS §2 gates, workbook letters, PREDICTIONS.tsv, CATALYSTS.tsv). Expected order (written now, before reading tonight's values): (1) intraday/daily market tells — SOFR percentiles vs IORB, GC repo, Standing Repo (SRF) take-up, CP/financial spreads; (2) daily FRED credit — IG OAS, HY-IG basis; (3) weekly — H.4.1 reserves (REGINALD owns the bank-specific H.8/H.4.1 reads), CFTC TFF; (4) month/quarter-end and the year-end turn (12/31). Each line: source · next release (ET) · latest reading with observation date · the level that counts (verbatim from my file) · distance. A level I do not already carry is a PROPOSAL line, never set here.
