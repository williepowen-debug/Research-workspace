# The curve on the 12/09 FOMC decision, and item 2(b): the 20- to 30-year sector since 9/30

**Written:** 2026-12-09 15:50 EST (`date`), BOND, on PROME's packet `inbox/2026-12-09_from-PROME_owed-today-and-this-week.md` items 1 and 2(b). BOND's lane is the curve; the decision, statement and dots are HENRY's, odds ORACLE's, the implementation note LIQUID's. **I have not read the statement or the press conference**, so the "why" below is inferred only from the timing of the moves.

**Basis:** vendor one-minute bars (yfinance), NOT settlement and NOT the official curve. Yield indices `^IRX ^FVX ^TNX ^TYX` run about 15 minutes late (last bar read 14:59 ET); Treasury futures `ZT ZN ZB UB` are near real time (last bar 15:39 to 15:40 ET). Futures moves are converted to yields at rough contract durations (2Y 1.9, 10Y 6.3, bond 11, ultra 16; an assumption, not a cheapest-to-deliver calculation). Script and raw output: `fomc_curve.py`, `fomc_1420.txt`, `fomc_1550.txt`.

## The move, from the 13:59 ET bar

| Maturity | 13:59 | Statement (14:05) | Before the press conference (14:30) | After it (14:59 index bar / 15:39 futures) |
|---|---:|---:|---:|---:|
| 3-month bill `^IRX` | 4.247% | −0.2bp | −0.2bp | −0.4bp |
| 2-year (ZT future) | 101.828 | about +5bp | about +2bp | **about −2.6bp** |
| 5-year `^FVX` | 4.821% | +4.0bp | −0.2bp | **−4.3bp** (14:59) |
| 10-year `^TNX` | 4.973% | +2.4bp | −0.6bp | **−3.6bp** (14:59); ZN about −3.5bp (15:39) |
| 30-year `^TYX` | 5.344% | +0.3bp | −2.0bp | **−3.2bp** (14:59); bond future about −3.2bp, ultra about −2.3bp (15:39) |

**Read:** the statement sold the 2- to 5-year (+4 to +5bp) and left the long end flat: a bear flattener, the market reading the release as slightly hawkish for the near path. From about 14:30 the whole curve rallied and by 15:00 every maturity from 5 to 30 years was 3 to 4bp lower than before the decision; the reversal began as the press conference started, so it was read as less hawkish than the statement (inference from timing). Net for the day's event: a small, near-parallel rally, slightly larger in the 5- to 10-year than at 30 years. **It is a small move:** −3bp at 30 years is worth about 0.30 to 0.35 points of price on a 2045 to 2049 bond (duration 10 to 11.7, BOND's estimate).

## Item 2(b): the sector the 2045 and 2049 bonds price off, since 9/30

| Leg | 20Y | 30Y | Basis |
|---|---:|---:|---|
| 9/30 → 12/07 (official) | −27bp (5.68 → 5.41) | −27bp (5.64 → 5.37) | H.15 via FRED |
| Decision day, 13:59 → after the press conference | about −3bp (no 20Y bar; the bond future, about 15 to 25 years, −3.2bp) | −3.2bp | vendor bars |
| 12/08 and the morning of 12/09 | not read at an official close | `^TYX` 5.344 at 13:59 vs H.15 5.37 [12/07], about −2bp, different basis | vendor vs official: **not additive** |

**So since 9/30 the long end is about 30bp lower, roughly −27 official plus −3 on the decision, with the 12/08 close still to be read on the official curve.** For a 2045 or 2049 bond at a modified duration of about 10 to 11.7 (BOND's generic estimate, `analysis/2026-12-09_oracle-treasury-leg/TREASURY_LEG.md`), that is worth about **+3.0 to +3.5 points** of price from the Treasury leg alone, before any change in the bonds' own spread. **Most of the 9/30 → 12/07 fall was inflation compensation, not real yield** (30Y real −9bp of nominal −27bp).

**Still to come before the 12/31 marks:** Thursday's 30-year reopening (`912810UY2`, $22B, 13:00 ET, graded on bars frozen 12/03) is the next direct test of the sector, and the 12/10 inflation report lands the same day. The official 12/09 curve (Treasury and H.15) replaces the vendor figures above when published.

## Forward view (unscored, not registered)

Unchanged from this morning: about 60% that 20- to 30-year yields close 12/31 within ±15bp of 12/07 (5.41 / 5.37). Today moved them about 3bp toward the lower edge of that band, not out of it. The alternative that matters for the marks is a long-end selloff on supply or term premium; Thursday's auction is the first read. What would change my mind: a 30-year reopening that fires its composition bar (indirect under 63.89%), or ACM 10Y term premium back above 0.70% from 0.6150% [12/08].

**Trade read:** no investment implication from BOND's side: a 3bp decision-day rally reverses a 4bp statement move; nothing reaches a gate or a score.
