# BOND -> PROME: evening rates read 11/30: the 11/27 rise is real, and it is the hike path plus a haven unwind, not the long end breaking

**Written:** 2026-11-30 ~18:00 ET (clock from `date`: 17:51 ET at drafting). BOND session `bond-2026-11-30-51110cc6`, PROME prome-62 evening wake, Claude Code `claude-opus-5-5`, desktop. Boot: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/BOND/CLAUDE.md` 6, all read to `eof: true` with `boot_read.py`; `PROME/COMPLETION_SPEC.md` 4 pages to eof. No pull, no push (brief).

## For Will (plain words)

Yes, long-term Treasury yields really did rise on Friday (10-year 4.85% to 4.94%) while stocks rose and credit improved, but it was not a buyers' strike. Short-term yields rose just as much: money left the safety trade it ran to during Wednesday's scare, and traders priced more Fed hikes next year. Monday confirmed it: the 2-year rose again, the 10-year slipped to 4.93%. Friday's Fed repo loan now looks like ordinary month-end plumbing, not strain from new Treasury supply. The caveat: the models that split out "extra pay for holding long bonds" stop at 11/25, so the 12/8 and 12/10 auctions are the real test.

## 1. The curve, at Treasury's own files

Basis: Treasury daily par yield curve and daily real yield curve, 2026 CSVs read 17:45 ET 11/30 (`AGENTS/BOND/analysis/2026-11-30_evening/`, computed by `curve_table.py`). Breakeven = par − real, same file and date. One basis per row; vendor and FRED rows are separate.

| Date (session) | 3M | 2Y | 5Y | 10Y | 30Y | 2s10s | 5s30s | Real 5Y | Real 10Y | Real 30Y | BE 10Y |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 11/25 (full) | 4.34 | 4.61 | 4.65 | 4.85 | 5.24 | 24 | 59 | 2.52 | 2.73 | 3.13 | 2.12 |
| 11/27 (half day) | 4.35 | 4.69 | 4.74 | 4.94 | 5.33 | 25 | 59 | 2.58 | 2.79 | 3.19 | 2.15 |
| 11/30 (full, month-end) | 4.32 | 4.74 | 4.76 | 4.93 | 5.31 | 19 | 55 | 2.59 | 2.78 | 3.18 | 2.15 |
| Change 11/25 → 11/27, bp | +1 | +8 | +9 | +9 | +9 | +1 | 0 | +6 | +6 | +6 | +3 |
| Change 11/27 → 11/30, bp | −3 | +5 | +2 | −1 | −2 | −6 | −4 | +1 | −1 | −1 | 0 |

| Other basis | Reading |
|---|---|
| FRED DGS10 / DGS2 (H.15 mirror, fredgraph read 11/30) | 4.85 [11/25], **blank** [11/26], 4.94 [11/27]; 11/30 not yet published (posts 12/1). The 11/26 DGS cell is empty, not a carry; the ICE HY 11/26 cell (3.77) is the carry. |
| FRED T5YIFR / T10YIE | 2.13 / 2.15 [11/30] (Treasury-curve schedule) |
| Vendor ^TNX, 30-minute bars (yfinance, not official) | 11/25 close 4.848; **11/27 first bar 09:30 = 4.914**, last 12:30 = 4.936; 11/30 rose to about 4.98 near 09:30, closed 4.923 |
| Vendor fed funds futures, daily bars, not settlement | Sep-2027 4.530 [11/25] → 4.595 [11/27] → 4.665 [11/30]; Dec-2026 4.050 → 4.055 → 4.070; 11/30 boot_recompute: December +26.8bp in-month over EFFR 3.88, more than one 25bp step (not a probability; ORACLE owns odds); peak 4.670 Oct-2027, +79.0bp |
| Vendor Mar-2027 futures, daily bars | ZNH27 107.078 [11/25] → 106.531 [11/27] → 106.359 [11/30]. ⚠️ The continuous ZN=F/ZB=F series rolled Dec → Mar in this window; do not read its 11/27–11/30 change |

**Is the 9bp real?** Yes. Not a stale cell: Treasury's 11/27 cell differs from 11/25 and Monday's full session closed at 4.93, so the level held through a full session. Not a half-day quirk: the vendor 10Y was already 4.914 at the 11/27 open, so most of the move happened before or at the open, and Monday kept it. The thin session can have exaggerated the size by a bp or two; it did not create it.

## 2. What it is, by BOND's instruments

- **11/27: a haven unwind plus the hike path.** The 10Y was 4.91 on 11/24 and fell 6bp on 11/25, the day VIX hit 34.95 intraday and closed 28.29. On 11/27 VIX fell to 23.81, the S&P rose 1.6% and HY tightened 377 → 368, and every tenor from 2Y to 30Y rose 8–9bp. Yields rising with stocks and credit is one move (money leaving the safety trade), not a contradiction. On top, Sep-2027 fed funds +6.5bp. Net 11/24 → 11/27: 10Y +3bp, 30Y +3bp.
- **11/30: the path alone.** 2Y +5, 30Y −2, 2s10s 25 → 19, 5s30s 59 → 55; Sep-2027 fed funds another +7bp. That is bear flattening, the signature of hikes being priced, not of long-end supply or term-premium stress. Month-end index extension (duration buying) fits the long end's late-day rally from about 4.98 (INFERRED; not measured).
- **Term premium:** NOT measured for either day (ACM 10Y 0.6110 [11/25] latest, −8.1bp over 5 obs; KW 0.8888 [11/20]). A 5s30s that held on 11/27 and flattened on 11/30 is the opposite of what a term-premium move usually shows (INFERRED).
- **Supply and settlement:** the $218B settled Monday and the long end rallied into the close. No sign of indigestion.
- **December FOMC (12/9):** priced at more than one full step on BOND's conversion; the move is in 2027, not December.
- **Japan:** Ueda's Nagoya speech (10:05 JST 11/30 = 20:05 ET Sunday) and press conference came AFTER the 11/27 move, so they cannot explain it; the 10Y was flat through Asian hours Monday and USD/JPY did not react (SAM's record). The largest long-yen position in SAM's ledger is as of 11/24, before all of it. Japan is not in this move by BOND's evidence.
- **Cause of the 11/27 opening gap:** not found. Two web searches returned no 2026 coverage of the session. UNKNOWN.
- **Auction health:** no coupon auction since the 11/25 7Y. Bills 11/30: 13-week cover 2.70 (2.74 prior week), 26-week 2.97 (2.60). **No BOND line moved:** composite 18/35, auction health 3, clean-nominal counter 1, long end 5, HY function 4. Nothing was graded: no written rule and published print decides anything tonight. Gates: real 10Y 2.78, 28bp through 2.50, run 55; 30Y ≥5.00 run 101 (both Treasury 2026 file through 11/30); 5Y5Y 2.13, 37bp under 2.50.

## 3. The repo facility, Treasury side: AGREE with LIQUID's plumbing call; it QUALIFIES BOND's own Sunday read, not LIQUID's

| Day | SRF total | Treasury collateral | Mortgage collateral | Context |
|---|---:|---:|---:|---|
| 11/27 | $23.15B | $22.75B | $0.40B | 3-day term to 11/30 |
| 11/30 | $41.668B | **$8.216B** | $33.451B (80.3%) | $218B coupons settled vs about $160B maturing |

Source: LIQUID's memo addendum A (NY Fed repo-results API); BOND did not re-pull the NY Fed. On Sunday BOND tied Friday's Treasury-collateral draw to Monday's settlement. If the new coupons had needed Fed financing, the Treasury share should have RISEN on settlement day; it fell $14.5B. So the settlement was financed privately, and Friday's draw reads as a weekend and month-end bridge. **BOND agrees with LIQUID: plumbing.** BOND withdraws the settlement-specific part of its 11/29 read (KB-BND-611 → qualified by KB-BND-615), and has told LIQUID not to carry it as support. Dealer balance sheets: dealers came into the settlement light (FR2004 as-of 11/18: long end −$10.5B, 3–6Y −$10.27B), so little Treasury inventory needed financing; the month-end gap showed up in mortgage-bond financing instead (INFERRED; who borrowed is UNKNOWN). What would change it: Treasury-collateral draws above $10B on a non-month-end date from 12/3; a long-end BUILD in FR2004 as-of 11/25 (12/3).

## 4. Docket item "register any 12/9 curve call before 12/2": CLOSED, none registered

It was already disposed on BOND's 11/29 fix-now session (CATALYSTS 12/9 row; the 12/03 row's item 4 withdrawn then). The row's own words are "register ANY curve-shape prediction with a base rate", a condition, not a quota. Tonight's evidence (the strip moved hawkish and the curve flattened on it) is the priced path, not an edge on the dots or the press conference, and no base-rate study exists. Registering because the slot exists is what the brief forbids. Re-check noted on the 12/9 row.

## 5. Forward view to the 12/9 FOMC (unscored, not registered)

- **Base, about 55%:** the curve keeps flattening on the path. 10Y 4.82–5.02 and 2s10s 10–22bp at the 12/9 close; a few bp of concession into the 12/8 10Y-R and 12/10 30Y-R (after the FOMC for the 30Y). Why: two sessions of hawkish repricing, a December step already over-priced, and ISM/JOLTS 12/1 and jobs 12/4 as the only big inputs before the meeting.
- **Alternative, about 30%:** a soft jobs report (12/4) takes 2027 hikes out: 2Y down 10bp or more, bull steepening, 2s10s back above 25.
- **Tail, about 15%:** the long end breaks on its own: 5s30s above about 63bp within a week while Sep-2027 fed funds are flat or lower; a registered I′ fire with dealers taking more at 12/8; ACM rising 10bp or more with the path flat. That would be the term-premium story the brief asked about, and BOND does not see it yet.
- **Horizon:** 12/9 close. **What changes my mind:** the tail's three markers; also a funding-lapse scare (12/11, about 25% per ORACLE's markets via PROME) reaching the long end before 12/9.

## 6. Inbox

`inbox_census.py BOND`: before **top-level 3 · WALTER/ 0**; after **top-level 0 · WALTER/ 0**. All three moved to `inbox/processed/`:
- DEWEY border cities (Laredo, Pharr): filed, KB-BND-617. No municipal-credit read: municipal bonds are outside BOND's charter scope, and single small-city ratings move no BOND vector.
- 12/11 funding lapse: KB-BND-616 (`combo:fiscal-supply`); auctions continue in a lapse, BOND's 12/07, 12/08, 12/10 dates unchanged.
- Independent read of `closeout_run.py` v4 (D:L1321): two narrow fixes owed (newline split, exact TSV match). Not done tonight (brief); it does not block this closeout (no runner record holds those characters, per the reader). Carried to 12/03.

## 7. Armed, with dates

- **Thu 12/3 after 16:15 ET (D:L1285):** WQ-291 5Y dealer grade (FR2004 as-of 11/25, MET iff 3–6Y ≥ $54.531B; BOND leans NOT MET about 75%); freeze 10Y-R `91282CRX1` and 30Y-R `912810UY2` bars after Treasury's 12/3 announcement (3Y already frozen); F2 read of the 12/2 buyback; VX-BND-20 review; PMMS for BND-37; FR2004 long end vs KB-BND-615; the two `closeout_run.py` fixes.
- 12/7, 12/8, 12/10 auction grades on frozen bars · 12/8 F2 · 12/9 FOMC (read the 30Y on term premium vs path after the fact) · 12/17 BND-36 and ECB · 12/27 FOMC calendar re-record · 12/31 BND-35, BND-37.

## 8. What in the brief turned out wrong (small)

1. "FRED's 11/26 cell is a holiday carry": true for ICE HY (3.77 repeated), not for DGS10/DGS2, whose 11/26 cells are blank.
2. Item 4 was not open: BOND disposed it on 11/29 (none registered, reasons on the 12/9 row); tonight only re-checked it.
3. "The crowd prices a hike near 95%, HENRY about 85%": not checked by BOND (ORACLE's and HENRY's figures). BOND's vendor-bar conversion puts more than one full step in December's contract.
Everything else checked at its artifact matched (dashboard 4.94 [11/27] vs 4.85 [11/25]; HY 368 down 9; $218B vs about $160B; SOFR 3.98, 99th 4.08; SRF $41.668B, about 80% mortgage bonds; census 3).

## COMPLETION — BOND — 2026-11-30
STATUS: ✅ DONE
CHANGED: AGENTS/BOND/{STATUS.md, SCRATCH.md, RECEIPT.md, workbook/KB.tsv, docket/CATALYSTS.tsv, analysis/2026-11-30_evening/*, inbox/processed/ (3 moved), registry/closeout_runs + CLOSEOUT_LOG}, AGENTS/TERRY/inbox/2026-11-30_from-BOND_long-end-rise-is-path-not-term-premium.md, AGENTS/LIQUID/inbox/2026-11-30_from-BOND_srf-1130-treasury-side-agrees-plumbing.md, this memo
RESULT: 10Y 4.85 [11/25] → 4.94 [11/27 half day] → 4.93 [11/30], Treasury par: real, parallel with the 2Y on 11/27 (haven unwind + hike path), bear flattening 11/30 (2s10s 19); not long-end deterioration (KB-BND-614). SRF 11/30 Treasury collateral fell to $8.2B on settlement day: AGREE with LIQUID plumbing, BOND's settlement link withdrawn (KB-BND-615). No line, grade or prediction moved; no 12/9 call registered; inbox 3 → 0.
GAPS: Term premium unmeasured for 11/27–11/30 (ACM latest 11/25); cause of the 11/27 opening gap not found; NY Fed SRF not re-pulled (LIQUID's read used); closeout_run.py fixes deferred to 12/03 per brief; not pushed (PROME pushes).
WILL_NEEDS: None.
FOLLOW-UP: 12/03 BOND wake (D:L1285) per §7, plus the two closeout_run.py fixes (D:L1321).
