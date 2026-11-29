# ZHA-23 reading plan: what ZHAO reads at the November NBS PMI and how each outcome grades

**Written 2026-11-29 18:59 EST (by `date`; 23:59 UTC; 2026-11-30 07:59 Beijing), before the print.** Session: PROME prome-85 evening wake (Will 11/29 18:55 ET, *"lets do Japan and China desks now"*). This file restates the registered letter and fixes the reading procedure. **It changes nothing in the letter.** The governing texts are `reports/2026-11-06_PREREGISTRATION_ZHA-22-25.md` § ZHA-23 (commit 7db67c7dbf, 2026-11-06 11:17 EST) and `workbook/PREDICTIONS.tsv` row ZHA-23 (same commit); if anything here disagrees with them, they win.

## Release time, confirmed at NBS's own calendar

- NBS "Regular Press Release Calendar of NBS in 2026" (stats.gov.cn/english/PressRelease/ReleaseCalendar/202512/t20251226_1962154.html, posted 2025-12-26, fetched 2026-11-29 ~18:58 EST, HTTP 200): row 4 "Monthly Report on Purchasing Managers' Index (PMI)", November column **30/Mon, 9:30**.
- 2026-11-30 09:30 Beijing = 01:30 UTC = **2026-11-29 20:30 EST**. The calendar's own note 1: "release dates are preliminary and subject to adjustment". If the release is not on the list at 20:30 ET, re-check the list; do not infer anything from a delay.
- Chinese latest-release list stats.gov.cn/sj/zxfb/ fetched at the same time: newest item is 2026-11-27 (industrial profits); no November PMI yet, as expected.

## The registered letter (quoted from the ledger row, unchanged)

> NBS headline manufacturing PMI for November 2026 as first published is below 50.0. Branches: (A) below 50.0 => YES; (B) 50.0 or above => NO. · Confidence 68% [2026-11-06] · Invalidation: NBS does not publish the November PMI by 2026-12-05 => NO-VERDICT.

Letter file adds: instrument = "NBS headline manufacturing PMI, November 2026, as first published at stats.gov.cn"; "a print of exactly 50.0 is NO"; "NO-VERDICT covers unavailable or ambiguous evidence only, never an ordinary miss."

## What I read at 20:30 ET, in order

1. **Primary, Chinese:** stats.gov.cn/sj/zxfb/ list → the item titled 2026年11月中国采购经理指数运行情况 (expected URL form `./202611/t20261130_<id>.html`). Plain client `research-bot/1.0`. Record URL, fetch time from `date`, HTTP code.
2. **Primary, English** (cross-check only, may lag by days): stats.gov.cn/english/PressRelease/.
3. **Secondary, labelled as such:** a wire report (Reuters/Bloomberg/Xinhua relay via search). Never the grading source while the primary is readable.

**Figures recorded from the release** (only what the page prints; nothing from memory): manufacturing PMI headline · production · new orders · new export orders · imports · input and output prices · large / medium / small firms · non-manufacturing PMI · services · construction · construction new orders · construction employment · composite output. October comparison values are in KB-ZHAO-227.

## How each outcome grades (the headline manufacturing figure as first published, one decimal as NBS prints it)

| Figure printed | Branch | Grade | Brier (68% on YES) |
|---|---|---|---|
| 49.9 or lower | (A) below 50.0 | **YES** | (1 − 0.68)² = 0.1024 |
| **exactly 50.0** | (B) 50.0 or above | **NO** (letter: "a print of exactly 50.0 is NO") | 0.68² = 0.4624 |
| 50.1 or higher | (B) | **NO** | 0.4624 |
| Not published by 2026-12-05 | — | **NO-VERDICT** (no Brier) | — |

- **"As first published"**: the figure on NBS's first release page. A later revision, a seasonal-adjustment restatement or a different figure in a wire report does not change the grade. If the Chinese and English NBS pages disagree, the Chinese 11/30 release governs (it is the first publication) and the disagreement is recorded.
- **NO-VERDICT is only for unavailable or ambiguous evidence.** A print of 50.0 or above is an ordinary miss and grades NO.
- **If stats.gov.cn refuses this machine** (403, CAPTCHA, bot challenge, block): grade nothing. Record the wire figure as REPORTED, leave the row OPEN with the reason, and name the primary read that would close it. Do not work around a refusal (root `CLAUDE.md` § Data Hygiene, blocked sites).
- Grading is done in `workbook/PREDICTIONS.tsv` (Status, Date_Resolved, Outcome) and a KB row; the Confidence cell and the letter are not touched.

## The second rule this print feeds (Vector 5, not a prediction)

STATUS § Live tripwires (as written 11/06, KB-ZHAO-227 under the KB-ZHAO-193 letter): **V5 is cut again only if November construction new orders clear 47 with the headline construction index above 47.5.** Both conditions needed; otherwise V5 holds at 5. Applied by the letter; any disagreement with the composition recorded beside it, not acted on.

## Not changed here

No level, operator, instrument or consequence of ZHA-23, V5 or any gate. The confidence (68%) stays as made.
