# SAM — Monday-readiness read, Sun 2026-12-13 evening

**Session:** PROME-launched owner session (label sam-d2f, PROME session prome-d2f, desktop), Claude Code, Opus 5.5, launched from `PROME/`. Brief: `PROME/plans/2026-12-13_monday-readiness-sweep-BRIEF.md`. Boot run 01:43Z 12/14 (`reports/boot-runs/20261214T014344Z_5ac666a4.jsonl`). $0, no trades.

## 1. USD/JPY sessions vs 160 (own hourly bars, completed London-labelled sessions; `workbook/USDJPY.tsv`, boot 01:43Z 12/14)

| Session | Open | High | Low | Close | Range | vs 160 |
|---|---|---|---|---|---|---|
| 12/9 | 160.734 | 161.682 | 160.726 | 161.083 | 0.956 | CLOSE above (7th) |
| **12/10** | 161.091 | **161.743** | 160.730 | **161.614** | 1.013 | **CLOSE above (8th)** |
| **12/11** | 161.568 | 161.709 | 160.956 | **161.370** | 0.753 | **CLOSE above (9th)** |

Nine completed closes above 160 in a row (12/1–12/11). 12/10 high 161.743 is the highest since 7/30. No 2-yen session; the fast-move line (≥1.5–2%/day, ~2–3 yen in 1–2 sessions) not fired. Sunday-evening vendor quote 161.49 at 01:43Z 12/14 (not a session, not graded). Intervention leg: **LIVE, not FIRED** (unchanged).

## 2. BOJ December Tankan (released 08:50 JST Mon 12/14 = 18:50 ET Sun 12/13) — GRADE

Read at the BOJ: `tka2612.pdf` (one ordinary request, HTTP 200, 01:45Z 12/14; sha256 a9a40d44…, same file WALTER read). Saved: `evidence/tka2612.pdf`. Figures from the layout extraction (`pdftotext -layout`), checked against each table's own Changes column.

| Item (Dec 2026 survey) | Sept | Dec actual | Change | 3-month forecast |
|---|---|---|---|---|
| Large manufacturers, conditions DI | +24 | **+27** | +3 | +23 |
| Large non-manufacturers, conditions DI | +35 | **+36** | +1 | +31 |
| Employment DI, large all industries ("excessive" − "insufficient") | −29 | −30 | −1 (tighter) | −32 |
| Employment DI, all enterprises all industries | −38 | −38 | 0 | −42 |
| Firms' general-price outlook, all enterprises, 1y / 3y / 5y (% a year) | 2.6 / 2.6 / 2.5 | **2.5 / 2.5 / 2.5** | −0.1 / −0.1 / 0.0 | — |
| Same, large manufacturers, 1y | 2.3 | 2.2 | −0.1 | — |
| Large exporters' FY2026 USD/JPY assumption (WALTER's read) | 153.79 | 155.75 | — | market ~161.4 |

**Grade: NOT a signal against December.** Conditions improved for both large-firm groups; labour stays short and slightly tighter for large firms; firms' price outlook ticked down 0.1pp at 1y and 3y but holds at 2.5%, above the 2% target at every horizon; exporters assume a yen ~6 stronger than the market, so a weak yen remains a windfall. The forecast fall (−4, −5) is the survey's usual forward pessimism, not established as a turn. The one soft detail (price outlook −0.1pp) is too small to read as a reason to wait.

**Consequences:** SAM's named view-changer "a press-conference or Tankan signal against December" did NOT fire. **SAM-43 stays 85% as registered (frozen; no re-mark).** Unscored December paths unchanged: hike with no operation first ~70% · operation before 12/18 ~15% · hold ~15%.

## 3. Other changes since 12/10

| Item | Reading (date, basis) | So what |
|---|---|---|
| Totan meeting OIS, **12/11 15:15 JST** (SAM visual review, SHA 070eb36a…, ingested) | **Dec 96% / OIS 1.4688% (diff 0.2409); Jan 10; Mar 51; Apr 19; Jun 28; cumulative Jun 2.05** (12/10: 97 / 1.4713 / 11 / 53 / 19 / 28, 2.07) | Essentially unchanged; a hold is still the surprise. Incremental 25bp equivalents, not probabilities. Next review due by ~12/15 (four-day age limit). |
| CFTC JPY non-commercial, **as of 12/8** (Public Reporting API, released Fri 12/11) | **Net +40,557 LONG, Δ −50,058**; longs 170,962 (−59,641, −25.9%); shorts 130,405 (−9,583); OI 459,519 | Second big cut in a row (−99,161 over two weeks; net was +139,718 on 11/24). Still net long, so the August-2024 short-yen fuel is absent, but the cushion is thinning fast. One of the 2026 playbook's operation markers is a speculative short-yen crowd: at this pace the 12/15 print (released Fri 12/18) could be near flat. INFERRED, not a forecast. |
| JGB curve, MOF **12/11** | 10Y **2.586** / 30Y **3.895** / 40Y **3.969**% (12/9: 2.694 / 3.951 / 4.006) | Long end eased three days running; 40Y back under 4.0. 10Y −10.8bp over two days. Gradual, not disorderly. |
| US–JP gap, 12/11 (Treasury + MOF) | 5Y **2.708pp** / 10Y **2.294pp** (12/9 2.692 / 2.226) | Gap widened slightly as JGB yields fell more than US. No compression. |
| Katayama press conference Fri 12/11 (RELAYED via WALTER: Jiji, investingLive) | "decisive action without hesitation whenever necessary"; the US "shares the view that an undervalued currency is undesirable" | Still the first rung, with US-agreement framing added. Not 'approaching' / 'last warning'; no rate check or operation reported. |
| Brent February (BZG27, BRENT's pin) | 85.37 vendor last 20:35 ET 12/13 (non-session bar, not a settle); Fri 12/11 fell ~$5 (WALTER 20261211-005) | Oil-in-yen ≈ ¥13,786/bbl (85.37 × 161.49, evening vendor quotes) vs VECTOR-5 leg (b) ¥18,000: NOT met, further away. Beside it: landed cost October ¥17,981/bbl (MOF customs kakusoku). |
| Diet session end 12/12, food-tax bill | **Outcome SEARCH-NOT-FOUND** (one standard search 12/13 evening; results stop at the 11/6 Lower House passage) | Monday: confirm at Jiji / Kyodo / NHK whether enacted, carried over or overridden. |
| PM Takaichi ¥66.3T five-year defence plan (title only, WALTER 20261211-011) | Logged KB-SAM-266 | Fiscal-supply theme; moves nothing. |

## 4. Forward view (unscored)

- **Expect** a 25bp hike to 1.50% on Fri 12/18 (~85%, SAM-43 as registered; Totan 96%). A hold is the risk case (~15%); after a hold, an operation within two weeks ~65% (one precedent, April).
- **Before 12/18**, an MOF operation ~15%: the marker is Tokyo's words (second rung or a rate check), not the level. A completed close back under 160 before 12/18 ~30%.
- **What would change my mind:** a 'last warning' / rate-check report (operation odds up to ~40%); a SOFT 20Y on 12/17 with the 30Y back above ~4.10%; a press report that the BOJ will wait (moves the hold case).
- Horizon to 12/18 for the decision, to ~12/30 for the MOF monthly total.
