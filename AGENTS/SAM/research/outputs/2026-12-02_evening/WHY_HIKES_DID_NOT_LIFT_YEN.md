# Why the Bank of Japan's rate rises have not lifted the yen (PROME assignment item 3)

**Written:** 2026-12-02 19:05 EST (`date`), SAM, on PROME's 19:03 ET message (Will approved a TERRY BOJ-hold card ask at 18:32 ET). Research only, $0. n = 3 rate rises (12/19/2025, 6/16/2026, 9/18/2026) plus the 4/28 hold.

**⚠️ CORRECTION 2026-12-05 (`date` 21:42 EST), SAM, on CATO's finding RC05-2 relayed by PROME (`inbox/processed/2026-12-05_from-PROME_cato-rc05-2-yen-note-pre-pricing-coverage.md`).** The note claimed pre-pricing for all three rises; its own table records it for two. Corrected in place at § Why item 1 and § The yes/no; original wording, verbatim, for the record: item 1 read *"Each rise was fully priced, so the decision itself carried no news (June ~99%, September 98% as recorded then; …)"* and the yes/no read *"… with the rise near-fully priced beforehand (98–99% as recorded) …"*. **What stands, unchanged:** all three sampled rises were followed by a weaker yen at 5, 10 and 20 sessions (the measured table); the 12/18 view, its falsifiers (a 50bp move or guidance that pulls the next rise forward; US two-year yields falling, FOMC 12/9) and its horizon. **What is narrowed:** two of the three have recorded near-full pre-pricing; the December 2025 case's pricing is not established in this work (no dated source in SAM's files; none fetched, per the ask). **What it is:** pre-pricing and the wider US–Japan rate gap are SAM's explanation of three cases, ranked by evidence below, not an established single cause.

**Bases.** USD/JPY = SAM's WQ-162 completed London-labelled sessions (`workbook/USDJPY.tsv`; decisions land late Tokyo morning, inside the same-labelled session). JGB yields = MOF `jgbcme.csv` Tokyo close (`workbook/JGB_YIELDS.tsv`). US yields, fed funds, 10Y TIPS = FRED DGS2, DGS10, DFF, DFII10 (pulled 12/2 by 19:05 ET; US close, so the hike-day US print comes after the decision). Japan CPI = `workbook/CPI.tsv` (national core). Day-before = last session before the decision.

## The three rate rises

| | 12/19/2025 (0.50→0.75%) | 6/16/2026 (0.75→1.00%) | 9/18/2026 (1.00→1.25%) |
|---|---|---|---|
| Priced beforehand (as recorded then) | not in SAM's ledgers | ~99% (TIMELINE 6/16, press) | 98% (BOJ_OIS.tsv banner, converged venues) |
| Dissents | — | 1, for a HOLD (Asada) | 2, both for a HOLD (Asada, Sato) |
| USD/JPY day before → decision day | 155.495 → 155.586 (**+0.06%**) | 160.323 → 160.408 (**+0.05%**) | 155.942 → 156.855 (**+0.59%**) |
| +5 sessions | +0.62% | +0.77% | +0.80% |
| +10 sessions | +0.73% | +1.42% | +1.21% |
| +20 sessions | +1.72% | +1.19% | +1.31% |
| 2Y gap (UST − JGB) on the day | −0.8bp | −2.5bp | **+10.9bp** (wider) |
| 10Y gap on the day | −0.9bp | **−10.6bp** (narrower) | **+8.2bp** (wider) |

**The yen was weaker after every rise, at every horizon** (a positive number = a weaker yen). Even in June, when the 10Y gap narrowed by 10.6bp on the day, USD/JPY was 0.77% higher five sessions later.

**The 4/28 hold, for contrast:** a hold with three dissents for a hike. USD/JPY 159.576 → 159.357 (**−0.14%, the yen slightly stronger**), because the dissents signalled the June rise. Pricing at the meeting is not in SAM's ledgers (~70% on 4/6, archive). MOF bought yen two days later.

## Over the year (12/18/2025 → 11/30/2026)

| Measure | Dec 2025 | Now | Change |
|---|---|---|---|
| BOJ policy rate | 0.50% → 0.75% | 1.25% | +50bp in 2026 |
| JGB 2Y | 1.077% | 1.804% | +73bp |
| UST 2Y | 3.49% | 4.74% | **+125bp** |
| 2Y gap | 2.41 | 2.94 | **+52bp wider** |
| JGB 10Y / UST 10Y | 1.98% / 4.16% | 2.71% / 4.93% | +73 / +77bp |
| 10Y gap | 2.18 | 2.22 | +4bp |
| Fed funds (effective) | 3.64% | 3.89% | +25bp |
| BOJ rate minus national core CPI | 0.75 − 2.4 = **−1.65** (Dec 2025) | 1.25 − 2.2 = **−0.95** (Oct 2026) | still negative |
| 10Y real: JGB minus core CPI / US TIPS | −0.42 / 1.88 | +0.51 / 2.88 | +93 / +100bp: the real gap did not narrow |
| USD/JPY | 155.495 | 160.715 (12/1) | +3.4% |

## Why (SAM's reading, ranked by evidence)

1. **Pre-pricing (corrected 2026-12-05, CATO RC05-2):** two of the three rises had recorded near-full pricing beforehand (June ~99%, September 98% as recorded then); the December 2025 case's pricing is not established in this work. Where it was priced, the decision itself carried little news. Totan's December 2026 figure is 95, an incremental 25bp equivalent, not a probability, and venues are 95–96 per ORACLE 11/30. Measured: decision-day moves of +0.05% to +0.59%, none yen-positive (all three cases).
2. **US rates rose faster.** Japan's 2Y rose 73bp; the US 2Y rose 125bp. The gap the carry trade earns widened by 52bp over a year in which Japan raised rates twice. Measured.
3. **Japan's policy rate stays below inflation.** −0.95 now, after two rises. Holding yen still loses to Japanese prices. Measured (crude: core CPI, not expectations).
4. **The rises came with dovish signals.** Both 2026 rises drew dissents for a hold, and June's guidance was "not imminent" (ING via TIMELINE). The market reads a slow path, not a tightening cycle. Reported.
5. **Other drags, not measured here:** the unfunded food-tax cut (fiscal), the energy import bill (Brent $111 in April), and structural outflows (retail NISA, corporate FDI). Plausible, untested in this note.

Notably, **speculators are record LONG the yen (+139,718, CFTC 11/24) and it fell anyway**: the selling is not coming from the futures crowd.

## The yes/no (PROME's sentence)

**No: a 12/18 rise should not be expected to strengthen the yen beyond the day, because all three rises since December 2025 were followed by a weaker yen at 5, 10 and 20 sessions (+0.6% to +1.7%) with two of the three near-fully priced beforehand as recorded (June ~99%, September 98%; December 2025 not established in this work), as December is now (Totan 95 incremental equivalent; venues 95–96 per ORACLE 11/30); that would be wrong if the BOJ adds news beyond the 25bp (a 50bp move, or guidance that pulls the next rise forward: Totan's March figure is 57 and January's 8, incremental equivalents), or if US two-year yields fall at the same time (FOMC 12/9).**

## For the hold case (TERRY's card)

- A hold is the only December outcome with news in it (Totan's December figure is 95, an incremental 25bp equivalent, not a probability; venues 95–96 per ORACLE 11/30). It is not in the 2026 sample as a surprise: April's hold carried hawkish dissents and moved the yen −0.14% (stronger).
- So the *kind* of hold matters: **a hawkish hold** (dissents for a hike, January signalled) may barely move the yen, as in April; **a dovish hold** (no hike dissents, no timing) is the yen-weak tail, onto a record long-yen speculative position, with MOF's April precedent of an operation two days later.
- SAM judgement, untested: a hawkish hold is the more likely hold (the board is split toward a hike), so the dovish hold is a tail inside a ~15% tail.

## What was not reached

- December 2025 pre-meeting pricing (not in SAM's ledgers).
- Expected-inflation real rates (used realized core CPI).
- Flow data for the outflow hypothesis (MOF balance-of-payments direct and portfolio investment, NISA flows).
- Intraday reaction around each decision (sessions only).
