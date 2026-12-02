# Independent read — LIQUID script batch (536fd7b98c..fada8e60c2), read-only, 2026-12-02 ~15:00 ET
Snippets: .../scratchpad/liquid-batch-snippets/ (cmp.py = old-vs-new marker comparison, cx.py = counterexamples, live_boot.txt)

## Verdict
0 blocking (❌). 6 advisories (⚠️). No threshold, operator, band edge or marker changed in any classifier. BIZD unchanged.

## Self-tests (repo root, .venv)
| Command | rc | Exercises new code? |
|---|---|---|
| boot.py --selftest | 0 | YES: A4/A3/A1/A2/A6/A8/B4/C1/C2 rows call cls_*, ytd_range, w3_from_frame, _today_ny, add_srf_usage(total=). Would not pass without the new functions (they do not exist in the old file). |
| dtcc_cds_probe.py --selftest | 0 | YES: live_trades, level (8 new cases). |
| cftc_tff_rates.py --selftest | 0 | YES: history_years, YY.format, DEFAULT_CONTRACTS (new --selftest flag). |
| unittest test_alert_srf_repair | 0 (20 tests OK) | NO. It drives the legacy six-argument path (no `total=`), so it passes with or without the new SRF code. The new total path is covered only by boot.py selftest B4. |

## Old rule vs new rule (markers; levels and operators taken from the two sides of the diff)
Method: old inline rule transcribed from the "-" lines; new = the cls_* function in fada8e60c2; boundary grid per line (L-1, L-1e-9, L, L+1e-9, L+1, plus 0, -5, 1000, NaN). Result 0 marker diffs. Old PRICE_SPECS lambdas were imported from `git show 536fd7b98c:...boot.py` and compared with the new ones: 0 diffs.
| # | Row | Old rule (printed marker) | New rule | Verdict |
|---|---|---|---|---|
| 1 | CCC-BB gap | g<400 🔴; g<500 🟠; else 🟢 | same (cls_gap) | SAME |
| 2 | IG OAS | >110 🔴; >94 🟠; else 🟢 | same (cls_ig) | SAME |
| 3 | HY-IG basis | >250 🟠; <180 🟡; else 🟢 | same (cls_basis) | SAME |
| 4 | SOFR-IORB | spr>0 🟠 else 🟢 (spr rounded bp) | same (cls_sofr_iorb); ⚪ override on stale IORB kept | SAME |
| 5 | 10Y | >4.50 🟠 else 🟢 | same | SAME |
| 6 | 30Y | >5.00 🟠; <4.90 🟠; else 🟢 | same | SAME |
| 7 | Reserves | t<2.8 🟠; t<2.9 🟡; else 🟢 | same | SAME |
| 8 | RRP | >5 🟡 else 🟢 | same | SAME |
| 9 | APO | >130 🟡 else 🟠 | same | SAME |
| 10 | BIZD | >12.50 🟡 else 🟢 | same (direction untouched; note says UNREGISTERED) | SAME |
| 11 | VIX | >25 🟠; >20 🟡; else 🟢 | same | SAME |
| 12 | USD/JPY | >160 🔴 else 🟢 | same | SAME |
| 13 | SRF usage (not in the six, but touched) | marker 🔴 if (Treasury leg + MBS leg) > 50 | 🔴 if RPONTTLD total > 50; line $50B and operator unchanged | DIFFERENT IN QUANTITY GRADED (authorised as item 18 / B4; total >= legs, so it can only turn red sooner). See ⚠️1. |
Summary: 13 rows, 12 SAME, 1 DIFFERENT (SRF: the graded quantity, not the line).
Display-only changes: VIX no "$"; Reserves asof now "week ending Wed <date>".

## Acceptance conditions, checked by me
A1 value+date+distance: MET on the 9 rows visible live; Reserves/RRP/BIZD/VIX/SRF are green and hidden in the collapsed view, checked by reading cls_* and asof args (Reserves asof "week ending Wed "+d, RRP d, price rows asof from the price fetch). A2 computed ranges: MET (live IG 2026 high 99 [11-25] low 73 [01-22] 241 obs; basis 278/181). A3: MET for class notes (live scan; selftest scan). A4: MET (table above, plus my own old-code comparison). A5: MET (BIZD marker unchanged). A6: MET. A7: MET. A8: MET. B1-B3: MET by read and snippet (CX8). B4: MET with ⚠️1. B5: MET (CX9). B6: MET by read (default string; I did not run cftc live, as instructed). B7: MET (rc 0, "30 series, 0 fetch errors"). C1: MET (CX6). C2: MET (CX7).

## Live boot (once, rc 0, 5.1 s, 0 fetch errors)
Printed class rows all carry value, "(obs date)" and signed distances: CCC-BB +747bp/+647bp; IG +1bp vs 94, -15bp vs 110, high/low computed; basis +6bp/+76bp with range; APO −$7.05; SOFR-IORB +12bp with "above 0 on 20 of the last 28"; 10Y +0.43pp; 30Y +0.31pp/+0.41pp "5 of the last 5 closes above 5.00"; USD/JPY +0.81. No old judgment phrase printed. Reserves, RRP, BIZD, VIX, SRF rows were green and collapsed: not seen live (I ran once, no --verbose, as told). Nothing looks wrong against its own number. IG 95 vs line 94 gives 🟠 and the computed 2026 high 99 beside it, which is now consistent (the old text "94 range-high" is gone).

## Counterexamples (mine, not in ACCEPTANCE.md)
| # | Case | Result | Grade |
|---|---|---|---|
| CX1 | ytd_range empty / one row (first session of January) / newest value = the high (tie) | None → " · range unavailable"; "2027 high 85 [d] / low 85 [d], 1 obs"; tie names the FIRST date reached | OK (N obs printed discloses the thin range) |
| CX2 | basis tail with hy_d None → year "" | would label ALL obs " high ..." with no year; unreachable, since diff_dated returns N/A before classify when a leg is missing | ⚠️ latent |
| CX3 | NaN into cls_ig/jpy/vix/10y/reserves | 🟢 with "+nanbp"; APO 🟠 | Same as OLD code (NaN compares False). Not a regression. FRED "." is skipped, so NaN is unlikely from FRED; yfinance NaN price is not guarded. ⚠️2 pre-existing, unchanged |
| CX4 | SRF: all legs failed, total ok | graded 🟢 on total, legs "unavailable" | by design; OK |
| CX4b | total date None | UNGRADEABLE ⚪ | fails closed |
| CX4c | legs 50+10 vs total 40 | prints $40.00B 🟢; no leg-vs-total consistency check | ⚠️1 |
| CX4d | NaN total | PARTIAL 🟠 "unavailable (None)" | fails closed; cosmetic text |
| CX5 | above_zero_rate empty / one tie | (0,0) → note reads "above 0 on 0 of the last 0" | ⚠️3 cosmetic: prints a zero base, not "unavailable" |
| CX6 | _today_ny with bad zone | (None, reason); gate then prints 🔴 GATE-LIQ-076 INSTRUMENT-FAULT "UNGRADEABLE — cannot establish today's America/New_York date (...)… An unread leg is UNMEASURED, never NOT MET" | fails closed. OK |
| CX7 | w3_from_frame NaN row, missing ^MOVE column | NaN row dropped; missing column raises TypeError, caught by build_gate076 as "MOVE/VIX fetch TypeError" fault | OK, fails closed |
| CX8a | dtcc: file with only cancels | 0 live trades, no crash | OK |
| CX8b | dtcc: contract maturing TODAY (effective 2026-01-01, expiry 2026-12-02) | prints "cpn 100 … ~par 121bp (approx)" — T is measured effective→expiry, not today→expiry, so a contract expiring today is converted | ⚠️4: B2 says "less than 0.125 years to maturity"; the code tests term, not remaining life. Irrelevant for same-day NEWT prints; wrong only for back-dated effective dates |
| CX8c | dtcc: expiry == effective; empty effective date | "MATURED, not converted"; "NOT CONVERTED (ValueError…)" and the list continues | OK |
| CX8d | dtcc: duplicate empty Dissemination Identifier | two trades collapse to one | ⚠️5 trivial, unrealistic |
| CX9 | history_years Jan 1 2027; since 2027-02-01 in Dec 2026; since 2027-01-01 | [2026,2027]; [2025,2026]; [2026,2027] | OK. 2027 file missing in early January prints "2027 FAILED" loudly |

## Advisories
⚠️1 SRF: graded quantity moved from T+MBS to RPONTTLD. It is the authorised item 18, but it is the one row whose marker can differ from the old code on identical inputs, and the total is not cross-checked against the legs shown (CX4c). Also test_alert_srf_repair does not cover the new path.
⚠️2 NaN price/level → 🟢 default is pre-existing and unchanged (old code identical); the batch did not add a guard.
⚪→⚠️3 above_zero_rate prints "0 of the last 0" when empty instead of "unavailable".
⚠️4 dtcc short-dated test measures contract term, not remaining life (CX8b).
⚠️5 boot.py's W1 call `load_rows()` now downloads two history zips (prior + current year) and the guard `"FAILED" in src_h` faults W1 if EITHER fails, including the prior-year file the 8-date window rarely needs. Larger failure surface than before; fails loud, not reassuring.
⚠️6 `fred_pairs` pulls for the ranges and the SOFR base rate do not increment ERRORS, so a failed range pull prints "range unavailable" while the summary still says 0 fetch errors. Fails toward unknown on the row; the summary count understates.

## Not checked
dtcc_cds_probe.py and cftc_tff_rates.py live (told not to); the real CME market-name string and CFTC 2027 file; BROCK packet and STATUS §1 edits (outside the three-script diff); whether any downstream consumer parses the Reserves asof text; verbose/green rows live; thresholds' correctness; rest of the files.
