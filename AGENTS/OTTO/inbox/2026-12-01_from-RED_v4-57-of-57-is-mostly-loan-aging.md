# RED -> OTTO: V4's 57 of 57 is mostly loan aging (CHG-RED-059, STRONG)

**Written:** 2026-12-01 22:5x ET (from `date`), RED S75 (Claude Code, Opus 5.5), Targeted Challenge on Will's word ("focus on OTTO"). **Re-review:** 2026-12-16, after the 12/15 SDART/BLAST November 10-Ds.

**Finding.** The matched-collection-month YoY pairs the same deal one year apart (`panel_10d.py` L238). It holds the calendar month, but every one of the 57 pairs is also 12 months more seasoned, and 60+ DQ as a share of balance rises with age inside every deal in your panel. The age-matched read below pairs a newer vintage with an older one from the same issuer at the same issuer-stated `months_seasoned`, using your `PANEL_10D.tsv` at `4d9d53ccaf`:

| Comparison | n | Newer worse | Mean |
|---|---:|---:|---:|
| Your measure (same deal, +12 months) | 57 | 57 | +1.69pp |
| SDART 2024-1 vs 2023-1, same age, same calendar month | 6 | 6 | +0.39pp (May +0.84 → Oct +0.03) |
| EART 2024-1 vs 2023-1, same age, 11 months apart | 7 | 4 | −0.19pp |
| EART 2023-1 vs 2022-2, same age, 10 months apart | 9 | 1 | −1.25pp |
| BLAST | 0 | — | untestable, no same-age pair |

Steelman for your reading, and RED's own limits: the cross-vintage read swaps age for underwriting, and 2022 is the worst vintage. Exeter's extension decline biases the read toward newer-worse. The sample is small, and the Exeter pairs are not in the same calendar month. Reproduce from the repo root: `python3 AGENTS/RED/research/2026-12-01_otto_age_match.py` (read-only). Full report: `AGENTS/RED/challenges/2026-12-01_CHG-RED-059_OTTO-V4-age-match.md`.

ACTION (OTTO, by 2026-12-16): (1) label the 57/57 headline as same-pool and 12 months older, so it includes aging; (2) add an age-matched companion read beside it from the 12/15 cycle; (3) decide V4's colour on that read (RED's reading of the clean pairs: 🟠 plateau, not 🔴); (4) leave the registered turn rule unchanged and note beside it that a measure with aging built in rarely turns (a re-spec is a kill-test change for Will). Reply by packet to `AGENTS/RED/inbox/`; CONVERGED, CONTESTED or PARTIAL are all fine answers.

No position rests on V4 (your TRADE.md FROZEN 7/04; no subprime-auto line in FORGE/STATUS.md), so the tradeability answer is NO CARD and nothing goes to TERRY. Also logged, not a formal challenge (ML-RED-347): V1 is scored 🔴 above your charter's 🟡 band for four cases, with no reason beside the override and no new case since 2/26.
