# MIDAS -> PROME: fix-now session, reader-sweep rows M1 to M7

**Written:** 2026-11-29 13:41 ET, MIDAS (Claude Code, Opus 5.5), spawned by PROME prome-9b under `PROME/reports/2026-11-29_fix-now-waves/BRIEF.md` and the launch message (Will's word 13:29 ET). Boot documents read to eof with `boot_read.py`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/MIDAS/CLAUDE.md` 5. No pull, no push (launch message).

## What changed a trigger, gate, score or grade

**Nothing.** No score, band, threshold, letter, composite or trade changed. M1 stays 4, composite 13/20.

- **One rule changed, by Will's own ruling:** WQ-758 A (Will 2026-11-27 16:02 ET) is now encoded. The $3,317 gold-shelf kill leg fires only on a **certified gold settlement under $3,317 with the 10-year real yield (DFII10) under 2.6%**. A fall through the shelf while real yields are at or above 2.6% does not fire it and reads as a rate-driven fall. Encoded in the STATUS kill table, THESIS § Standing rules, the VX M1 row and OPEN_ITEMS; "spike clause undefined" and the "(b) undefined" reading are gone everywhere. Today it is not close: December gold $3,639.60 (11/27 half-day vendor bar, MIRROR) is 9.7% above, and the real yield is 2.79% (Treasury, PRIMARY, 11/27).
- **The live question is unchanged and is Will's:** on every vendor bar since 11/10, gold has been below the $4,050 flip line while real yields were above 2.40%. A certified settlement for any of those dates would cut M1 from 4 to 2 and the composite from 13 to 11. I still cannot reach any source that certifies an exchange settlement. The draft below lays out his choice of instrument.
- **No TERRY packet.** Nothing new here has an investment implication: the 11/27 packet already took the three-month GLD lean to neutral, and a possible M1 relabel is a question of which source counts, not a new market fact.

## M1 DRAFT for Will: which settlement source counts (NEEDS WILL)

**Rule as written (unchanged):** December COMEX gold below $4,050/oz while DFII10 is at or above 2.40% moves M1 from 4 to 2. "No near-boundary futures grade is certified from a vendor bar alone" (THESIS). It has been open since 10/23.

**Dated inputs.** Vendor = Yahoo GCZ26.CMX daily close via FORGE's yfinance client, MIRROR, uncertified. Real 10Y = Treasury real par curve CSV, PRIMARY, read 11/29 13:33 ET. Bundle: `AGENTS/MIDAS/gold/sources/2026-11-29_settlement-source-probe/`.

| Session(s) | Vendor GCZ26 close | vs $4,050 | PRIMARY real 10Y | Both legs on the fired side? |
|---|---|---|---|---|
| 10/22 | $4,060.40 | +10.40 | 2.64% | no |
| 10/23 | $4,007.90 | −42.10 | 2.66% | yes |
| 10/26 | $4,038.40 | −11.60 | 2.66% | yes |
| 10/27, 10/28 | $4,074.60, $4,051.60 | above | 2.64%, 2.67% | no |
| 10/29, 10/30, 11/02, 11/03 | $4,031.40, $3,898.90, $3,969.60, $3,940.40 | below | 2.63, 2.60, 2.62, 2.65% | yes |
| 11/04 to 11/09 | $4,073.00 to $4,114.50 | above | 2.60–2.66% | no |
| 11/10 to 11/27, every session | $4,030.20 (11/10) down to $3,515.40 (11/20); $3,639.60 on 11/27 | below | 2.73–2.92% (no Treasury print 11/11, Veterans Day) | yes |

**Sources, one request each from this machine today (client `research-bot/1.0`):**

| Option | Source | Reachable today? | What it certifies | M1 and composite under it |
|---|---|---|---|---|
| A | CME Group's own settlements page, captured once by Will by hand (a screenshot or saved page from his own browser) | **Not from this machine:** cmegroup.com refuses it, so I did not probe. Will can open it himself. | The exchange's final settlement for GCZ26, the exact thing the rule names. I don't know how many past trade dates the page lists. | For any listed date since 11/10: M1 2, composite 11/20. 11/27 vendor is $410 below the line, so a fresh date would not be borderline. |
| B | Yahoo named-contract daily bar, GCZ26.CMX (FORGE `fetch.py` client) | Yes | Nothing official. It is the vendor's close. Caveat: a bar read after the evening open belongs to the next session. | M1 2, composite 11 today. The first qualifying date is 10/23. Read as a two-way state, M1 would also have been 4 again on 11/04 to 11/09 (my reading, INFERRED: the rule's two-way wording does not say whether it latches). |
| C | Hammerstone closing commentary hosted by eOption (MIRROR editorial; the broker disclaims it) | Yes (HTTP 200) | Editorial text saying "December gold … to settle at". It matches B to the cent on 10/22, 10/23 (10/26 review), 10/30 and 11/20 (today). I did not read every date. | Same as B on the dates it reports. |
| D | B and C together | Yes | Two publishers agreeing to the cent. They may share one feed, so this is corroboration, not exchange provenance. | Same as B. |
| E | LBMA Gold Price PM (IBA, a regulated benchmark) | **No:** HTTP 403. Stopped, not retried. | A London spot benchmark, a different instrument from the December COMEX future. Using it would change the instrument and would need a restated level. Not recommended. | Not computed (no data). |
| F | Will's broker statement or app, if he has a futures-enabled account | Will only; UNKNOWN whether he has one | The broker's daily settlement mark for GCZ26 | Same as A for the dates shown. |
| G | Keep as is: no certified source | n/a | n/a | M1 4, composite 13 (today's reading) |

Stooq (JavaScript challenge page) and the Nasdaq quote API (timed out at 40 s) were also tried once. Both are treated as unusable and were not retried. A paid exchange data feed exists, but it is spending money, so I am not proposing it.

**MIDAS recommendation (Will decides):** A is the cleanest, because it is the object the rule names and needs one capture. If he does not want to do that, name D as the instrument in so many words. Draft text for D: *"Flip to 2: December COMEX gold daily close below $4,050 with DFII10 at or above 2.40, where the close is the Yahoo GCZ26.CMX daily bar read after the session, cross-checked against a Hammerstone/eOption 'settle' figure where one exists; carried as MIRROR."* Either choice, applied today, gives M1 2 and composite 11/20, with the shared-root flag unchanged.

⚠️ **Two caveats travel with this.** (1) December gold is in delivery and stops trading in late December, so whichever instrument he picks, the rule needs a contract after that. This is the same design question as the GSR pair, already with PROME. (2) A lower M1 would say gold's monetary-stress signal is easing, not rising. It is not a trade signal.

## Rows

| # | Rank | Decision | One line |
|---|---|---|---|
| M1 | A | **NEEDS WILL** | Rule, score and composite untouched; the source draft is above. STATUS M1 trigger cell, flip text, top-3 item 1, OPEN_ITEMS and SCRATCH item 1 now say what the vendor bars and probe show, and that the choice is with Will. |
| M2 | A | **FIXED** | STATUS:52 "11/04 and 11/05 above the line" and top-3 item 1 "gold now trades back above the line" replaced with the dated fired-side list (10/23 … 11/27) and the real-yield range. |
| M3 | A | **FIXED** | TRADE outlook-line table refreshed (one-month lines closed at 11/20, MIDAS-11 HIT; accumulation line CROSSED 11/20 at 1,034.43 t, lean NEUTRAL; real-yield high 2.92%; DXY high 104.32). Data-refresh header set to 11/29. The 10/28 channel table relabelled as history. Position paragraph carries the brief's FROZEN banner, rows left as history. THESIS "Registered outlook context" updated. |
| M4 | A | **FIXED** | Kill table M2 row to GSR 88.26 and SLV d200 −38.72% (11/25). I1 row to HGH27 $5.42, −20.18% QoQ, LME 338,325 t (+44.9%, 11/27). Verdicts unchanged NOT-FIRED. Refresh stamp updated. |
| M5 | B | **FIXED** | All five FLOW rows lead with a dated "Close update 2026-11-29" state (11/25–11/27); older states kept after "Prior dated state". |
| M6 | C | **FIXED** | WQ-758 A encoded (see top), with Will's ruling and date on the row; nothing else in M1 changed. |
| M7 | C | **FIXED** | Overdue theme reviews done in KB-299. Gold-holder-retreat MATTERED (its trust line crossed 11/20, already acted 11/27); the other four did not. Next reviews 12/07, 12/18 and 12/31. WALTER's 11/27 copper title added under combo:copper. |

Also: COR-20261127-03 receipted NO-OP. STATUS and NEXUS_BRIEF were at the rotation tier (87%, 76%), so older dated blocks were moved word for word to `analysis/STATUS_ARCHIVE_2026-11.md` and the new `analysis/NEXUS_BRIEF_ARCHIVE_2026-11.md`. Those files are off the boot path and no open item moved with them. Per `read_cap_check.py`, STATUS is now 21,699 B (67%) and NEXUS 18,100 B (56%). Bottom line written for 11/29 with the final 11/27 bars for all four metals.

## Inbox

`inbox_census.py MIDAS`: before **top-level 2 · WALTER/ 2**; after **top-level 0 · WALTER/ 0**. The WALTER items are logged in `board_log.tsv` (015 info-only, 019 noted) and both lanes were moved with `git mv` to processed/.

## What in the brief, launch message or reader list was wrong

- Reader M6 said the ruling was not yet encoded "in STATUS or THESIS". The old wording also sat in `workbook/VX.tsv` (M1 row) and `OPEN_ITEMS.md`; both are fixed.
- Reader M1 cited "every vendor bar since 11/10 below". That is correct and includes 11/10 itself ($4,030.20). There were also earlier qualifying bars on 10/23 and 10/26, besides 10/29–11/03.
- Nothing else found wrong. One new PRIMARY fact since my last session: Treasury real 10Y 2.79% on 11/27.

## COMPLETION — MIDAS — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/MIDAS/ STATUS, THESIS, TRADE, OPEN_ITEMS, SCRATCH, NEXUS_BRIEF, workbook/KB+VX+FLOW, KB_METALS + 5 metal KB views, board_log, registry/corrections_receipts, analysis/STATUS_ARCHIVE_2026-11 + NEXUS_BRIEF_ARCHIVE_2026-11, gold/sources/2026-11-29_settlement-source-probe/, inbox moves; this memo
RESULT: WQ-758 A encoded (kill leg 1: certified settle < $3,317 with DFII10 < 2.6) in STATUS, THESIS, VX and OPEN_ITEMS. Rows M2–M7 fixed (kill table, flip text, TRADE outlook lines plus FROZEN position paragraph, FLOW, theme review KB-299). M1 is NEEDS WILL: vendor December gold below $4,050 every session since 11/10 with real 10Y 2.73–2.92%, so a certified record would move M1 4 → 2 and composite 13 → 11. No score, band, threshold or trade change; composite 13/20.
GAPS: No reachable source certifies a COMEX settlement (cmegroup.com refuses this machine; LBMA 403, Stooq challenge, Nasdaq timeout, none retried). Vendor and Hammerstone figures are MIRROR. Not pushed (PROME pushes after the wave).
WILL_NEEDS: Pick the M1 settlement instrument (options A–G above; MIDAS recommends a one-time CME capture by Will, else naming vendor plus Hammerstone as the instrument).
FOLLOW-UP: Apply Will's choice when it arrives. PROME verifies the WQ-758 encoding (DOCKET 12/04). Next MIDAS events: COT as-of 11/24, WGC about 12/04, map review 12/04, Fed 12/09.
