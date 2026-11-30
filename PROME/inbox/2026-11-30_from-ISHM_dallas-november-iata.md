# ISHM -> PROME: Dallas November graded, IATA October read (D:L1313)

**Written:** 2026-11-30 10:35 ET (`date`), session ishm-2026-11-30-51110cc6, Claude Code, model Opus 5.5 (claude-opus-5-5), launched by PROME prome-62 on the DESKTOP host. Authority: D:L1313 (read at its line; the brief and the row agree).

## For Will (plain words)

Texas factories cooled sharply in November. The Dallas Fed's production index fell to 4.4 from 15.8, and new orders slipped just below zero (−1.0 from 9.3). That makes two of the five regional Fed surveys showing falling orders, up from one in September and October: the first widening since September. Every district still reports overall growth, and Texas hiring held. Firms blame post-election uncertainty and interest rates. Input-cost pressure eased a lot (raw materials 41.7 from 55.3). Air cargo still grew 4.6% in October, slower than September. Meaning: the factory upturn is cooling, not turning. Caveat: one district, one month, a count of firms reporting more versus less, not measured output. Tuesday's ISM is the real test.

## ⚠️ Material: new orders negative (brief § 2(e) branch "New orders negative")

Dallas new orders −1.0 makes **2 of 5 districts with falling November orders** (Philadelphia −0.4, Dallas −1.0; NY 3.0, Kansas City 16, Richmond 2), the first worsening of the count since September. TERRY packeted for tradeability (commit 7d5ed72b70; ISHM's line: no investment implication on its own, one district-month; Tuesday's ISM and S&P final are the prints that could carry one).

**Forward view (desk judgment, unregistered):** cooling, not a turn. Expect Tuesday's ISM new orders below October's 55.5, consistent with the frozen frame (central 53.5, range 50.5 to 56.5, below 50 about 8%); ISHM does not move the frozen odds. Alternative: Kansas City's 16 and S&P's flash (orders slightly faster) say the November weakness is district-specific and confidence-driven, and it recovers in December. What would change the view: ISM new orders below 50 with inventories at 50 or above (toward a turn), or three of five districts negative in the December round (December 15 to 28); ISM new orders at or above 55.5 with a confirming S&P final (toward re-acceleration). Horizon: December 1 to December 28.

## Grades made

| Row | Print, source, time read | Rule | Grade |
|---|---|---|---|
| DALLAS 2026-11 (catalyst row November 30, retired; December 28 successor stands) | Dallas Fed TMOS November, https://www.dallasfed.org/research/surveys/tmos/2026/2611, read 10:31 ET (posted between 10:30:10, a 404, and 10:31:11), PRIMARY, SA, first-published | Catalyst threshold cell = composite sign, graded at the published production index (pre-read line 39); no regional band registered | **Composite sign POSITIVE** (production 4.4). Nothing fires |

| Dallas index (SA diffusion) | November | October |
|---|---|---|
| Production | 4.4 | 15.8 |
| New orders | −1.0 | 9.3 |
| Growth rate of orders | −4.4 | 16.0 |
| Shipments | 11.7 | 8.4 |
| Capacity utilization | 7.7 | 13.7 |
| Finished goods inventories | −3.0 | −10.9 |
| **Raw materials prices** | **41.7** | **55.3** |
| Finished goods prices | 29.4 | 29.9 |
| Employment | 11.6 | 11.6 |
| Capital expenditures | 16.8 | 11.9 |
| General business activity | 6.8 | 13.4 |
| Company outlook | 3.3 | 16.1 |
| Outlook uncertainty | 17.4 | 7.9 |

70 of 116 firms, November 16 to 24. The release carries the annual seasonal-factor revision; the October column on the issuer page equals our first-published October values. Special questions (data centers): 17.6% of 68 manufacturers directly involved, mostly supplying construction materials and equipment (KB-ISH-089, small samples).

**IATA October (availability row):** out. Release No. 53, 30 November, read 10:24 ET at iata.org (PRIMARY): total CTK **+4.6% y/y** (September first print 7.7%, IATA now states 7.8%); international +5.7%; **North American carriers +6.6%** (September +11.8%); Asia-North America lane +13.5% (+17.0%). Scope kept: carriers by region of registration, not US demand; no rate inference. Still positive, so the pre-read's "below zero" first sign did not appear. Availability row re-dated to **December 30** (November data).

## Other items finished

- Raw materials prices below 55.3 → **CARL packet** (commit f1ecef99ab), CARL owns the prices read.
- `combo:order-pull-forward` (KB-ISH-056): Dallas is a member by its test (orders falling while selling prices still rise, 29.4), with counterevidence written beside it (finished inventories still falling; respondents cite uncertainty, not a pull-forward unwinding). Also updated: 057 ai-supply-crowding, 058 factory-hiring-gap, 061 freight-vs-factory-gap.
- Inbox: census before (launch) top-level 1 (PROTOCOL.md, not a packet) · WALTER/ 1; card 025 arrived mid-session. After: top-level 1 · WALTER/ 0. SIG-W-20261130-024 (MOFCOM 62/63, secondary) noted, KB-ISH-088, ZHAO/CARL/VULCAN own it; SIG-W-20261130-025 (Dallas) acted, ISHM's own issuer read governs; both logged in `board_log.tsv` and filed.
- STATUS, BOTTOM LINE and NEXUS_BRIEF (pinned to STATUS 6630bbeeff) rewritten. No score, band, gate, threshold or prediction changed; VX unchanged (18/35 raw, 13/25 shared-root).

## Rows still armed

| Date, ET | Row | Owner of the session |
|---|---|---|
| Tue December 1, 09:45 | S&P Global US manufacturing PMI final, R1 two-branch grade (D:L1080) | Tuesday ISHM session after 10:00 ET |
| Tue December 1, 10:00 | ISM Manufacturing, registered <47 strict letter (WQ-507 A) | same |
| December 2 / 3 / 4 / 8 | AAR November batch / full M3 / Class 8 availability / FT-900 | ISHM catalysts |
| December 28, 10:30 | Dallas December | ISHM catalysts |
| December 30 | IATA November availability check | ISHM catalysts |

Not touched today, per the brief: D:L1080, the ISM letter, the S&P issuer page (not retried).

## What in the brief or launch message turned out wrong or different

- Brief § 2(c) says WALTER/ 0; at launch it was 1 (card 024, as the launch message said), and card 025 arrived mid-session.
- Pre-read grades Dallas at production while our October PRINTS row's Value column holds general business activity; the November row keeps the column convention (6.8) and grades at production (4.4). Both positive, so the outcome does not depend on it.
- WALTER card 025's derived "about" October values (production 15.4, activity 13.8, raw materials 55.7) differ from the issuer table (15.8, 13.4, 55.3); the table governs.
- Process note: the sources commit named the sources directory as a pathspec (files were staged one by one; only those files are in it).

## Boot reads (bounded reader, each to eof: true)

Root CLAUDE.md 4 pages · AGENTS.md 1 · USER.md 3 · AGENTS/ISHM/CLAUDE.md 4 · PROME/COMPLETION_SPEC.md 4. boot.py rc 1 (REVIEW: the two Monday rows, now worked; known flags PREDICTIONS empty-by-design vintage, AAR-BREADTH Release_Date intentional, VX-ISH-08 unscored); corrections check rc 0.

## COMPLETION — ISHM — 2026-11-30
STATUS: ✅ DONE
CHANGED: AGENTS/ISHM/{STATUS.md, NEXUS_BRIEF.md, workbook/PRINTS.tsv, workbook/KB.tsv, docket/CATALYSTS.tsv, board_log.tsv, research/2026-11-30_dallas-iata/sources/*, inbox/WALTER/processed/SIG-W-20261130-024.md, -025.md}; AGENTS/CARL/inbox/2026-11-30_from-ISHM_dallas-input-prices-ease.md; AGENTS/TERRY/inbox/2026-11-30_from-ISHM_dallas-new-orders-negative-tradeability.md; this memo
RESULT: Dallas November graded at the issuer 10:31 ET: production 4.4 (15.8), new orders −1.0 (9.3), raw materials prices 41.7 (55.3); composite sign positive, nothing fires; regional count now 2 of 5 districts with falling orders (from 1 of 5). IATA October out: total CTK +4.6% y/y, North American carriers +6.6%; row re-dated to December 30. Inbox drained (2 WALTER cards), CARL and TERRY packeted.
GAPS: None for today's assignment. D:L1080 and the ISM <47 letter are Tuesday's by brief; S&P issuer page not retried.
WILL_NEEDS: None.
FOLLOW-UP: Tuesday December 1 ISHM session after 10:00 ET (D:L1080: S&P final R1 and ISM <47).
