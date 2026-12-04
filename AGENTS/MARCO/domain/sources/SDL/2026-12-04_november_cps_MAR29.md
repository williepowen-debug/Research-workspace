# November 2026 CPS: foreign-born labor force, MAR-29 graded (MARCO s48, 2026-12-04)

**Release:** BLS *The Employment Situation — November 2026*, 2026-12-04 08:30 ET, first print. **Read:** BLS API v2 (10:19 ET, `tools/sdl01_pull.py` and a 10-series component pull) and Table A-7 HTML (`bls.gov/news.release/empsit.t07.htm`, Last Modified 2026-12-04, HTTP 200 on client string `research-bot/1.0`, sha256 `ab1b56c7161049b6`). bls.gov did not refuse this desk.

## The five things that matter

| # | Finding | Figure (BLS, NSA, thousands) | So what |
|---|---|---|---|
| 1 | **`MAR-29` HIT** | Nov-26 32,778 vs Nov-25 32,205 = **+573K YoY**; line 31,955 | Brier **0.0100** at the scored 90% (first call 70% ⇒ 0.0900, reported separately) |
| 2 | **`SDL-01` NORMAL**, second gradable increase | Sep +206K, Nov +573K; 2-yr vs Nov-24 (32,272) +506K | Pre-registered THESIS test met ⇒ **v3.3**: "ongoing outflow" retired |
| 3 | **October partly reverted** | Oct→Nov −343K, largest Oct→Nov fall 2007–2026 (median +161K; prior worst −252K, 2008) | The 90% cap (not 95%) was for exactly this; still 823K above the line |
| 4 | **The fall is a population-estimate move, not participation exit** | Foreign-born population −120K (usual +379K); not in labor force +224K (usual +204K); employed −357K (usual +310K); unemployed +14K (usual −87K). Native population +237K | CPS does not control nativity: weight moved from foreign-born to native-born. Not an identified departure |
| 5 | **Control-break check** | Dec-25→Jan-26 foreign-born +632K (inferred upward break, size unknown) | Removing all of it: Nov YoY ≈ −59K (still HIT); Nov vs Nov-24 ≈ −126K. The stock loss survives only on that unmeasured adjustment |

"Usual" = median Oct→Nov change 2017–2024 (component series pulled 2017–2026; labor-force history 2007–2026).

## Against LABOR's read of the same release (no disagreement on its arithmetic)

LABOR (12/4 memo, seasonally adjusted): unemployed −200K, labor force −178K, so 89% of the unemployment fall is labor-force exit. MARCO's nativity split (not seasonally adjusted, so a different basis): the labor-force fall sits in the foreign-born group in level (−343K vs native −123K, where native usually falls ~304K), the unemployment fall sits in the native-born group (−291K vs usual −137K; foreign-born +14K), and the foreign-born group did not leave participation faster than usual. A reading that "immigrants dropped out in November" is not supported; the survey counted fewer foreign-born people. Packet: `AGENTS/LABOR/inbox/2026-12-04_from-MARCO_november-cps-nativity-split.md`.

## Forward view (unscored, no row registered)

| Horizon | Expected | Meaningful alternative | Would change my mind |
|---|---|---|---|
| December print, 2027-01-08 | `SDL-01` stays NORMAL, roughly 90%: missing needs a Nov→Dec fall over 602K (line 32,176K on Dec-25 32,426K); 0 of 19 Nov→Dec moves 2007–2025 were that large (median −150K) | October-style noise in reverse: a second record fall | A YoY decline of 250K or more |
| January–February 2027 prints (released Feb–Mar 2027) | The cleanest test of "flow ended": from January 2027 the YoY compares two months under 2026-vintage controls, so the 2026 break drops out of the comparison (a 2027 control update may add a new one) | YoY turns negative once the break leaves the base, which would mean the 2026 "recovery" was largely the control artifact | YoY below −250K on that basis reopens "ongoing outflow"; near zero confirms "flow ended, stock loss real but unmeasured" |

## Limits

One survey, monthly sampling noise about 311K (sd of one-month moves, 2007–2026 ex-2020–21). Nativity is uncontrolled. Federal funding lapses after 12/11 could delay the 12/18 state release and the January report (LABOR memo).

## Florida

No Florida figure in this release (CPS nativity is national). Florida's state labor data for November arrive ~12/18 (`VX-2.06`). Nothing shared with CORAL moves.
