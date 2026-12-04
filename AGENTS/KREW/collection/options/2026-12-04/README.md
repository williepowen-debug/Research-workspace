# KRE options: who opened the 12/03 puts (OCC open interest, 12/03 close)

Read 2026-12-04 13:07:59 EST (`date`), one plain-curl request to OCC's series search, by hand (not `build.py`, whose vintage rule is still unfixed). Compared line by line with the 12/02-close OCC figures held in `../2026-12-03_2/` (see its CORRECTION.md).

**Vintage:** this file is the 12/03 close: the March 2027 $50 put shows 13,055 open after 13,058 traded on 12/03 (83 before).

**Result (12/03 session):** put open interest 1,784,891 -> 1,936,829 (+129,427, +7.3%) against 303,672 puts traded (OCC volume): about 43% of the day's put volume left new open positions. Calls +37,893.
- Net opened, by expiry: March 2027 +53,538 (of 59,654 traded); January 2027 +28,727 (of 122,090); Dec 18 2026 +17,624 (of 45,994); May 2027 +11,406 (of 11,471).
- Largest opened lines: Mar-27 $60 +23,215; Mar-27 $50 +12,972 (new line); Jan-27 $65 +12,964; Mar-27 $55 +12,052; Jan-27 $55 +10,658; May-27 $65 +10,589; Dec-18 $62 +8,472.
- Largest closed lines: Jan-27 $68 -12,269 (15,034 traded); Jan-27 $66 -8,012.

**What this cannot show:** whether the opener bought or sold the put (open interest counts both sides of a new contract); who traded; whether the Jan $68 closings and the lower, later openings are one account rolling (the shape fits a roll down and out; that is an inference). No open-interest history beyond the folders here, so whether +129k is large for KRE is not measured.
