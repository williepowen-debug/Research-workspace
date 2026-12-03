# KRE by 10-year yield LEVEL (descriptive cut, 2026-12-03 15:5x ET, session D)

Asked by Will in this window: "How does KRE behave when yields are high?" SET 3C (`../README.md`) cut by yield CHANGE and by era; this cut buckets days by the prior day's 10-year LEVEL (FRED DGS10) and repeats the same daily beta. Same data files as SET 3C (Yahoo adjusted KRE, SPY; FRED). Output `RESULT.txt`; script `level_cut.py`.

**Status: DESCRIPTIVE, not a defined question.** No definition was committed before the run, so nothing here is graded or labelled INFORMATIVE. Annualized mean returns per bucket are noise-dominated at these counts (89 days at 5% or more) and are not a finding. The beta column is the readable part.

**Read:** the beta to yield changes falls as the level rises (+2.40% per +10 bp under 2%, +0.13% at 4.0–4.5%, −0.29% at 4.5% or more). The level is confounded with era: at 4.5% or more in 2006–2007, KRE still rose with yields (+0.44% per +10 bp, n 317); at 4.5% or more in 2023–2026 it fell (−0.84%, n 216). So high yields alone do not flip the sign; the post-2022 era does (SET 3C). 10Y at 5% or more occurred only in 2006, 2007 and 2026 (89 days).
