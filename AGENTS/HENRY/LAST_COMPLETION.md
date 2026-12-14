# HENRY — 2026-12-14 (Mon) post-close, plus Will's one-driver question (Claude Code, Opus 5.5, desktop; PROME spawn prome-95f, label henry-95f; Will's word to PROME 17:11 ET and DOCKET line 1626)

**Status:** COMPLETE. Boot 17:13 ET; frame committed 17:15 ET before any data; closes read 17:17–17:24 ET; closeout 17:25 ET (`date`). No push (PROME pushes).

## CHANGED
`research/2026-12-14_one-driver/` (FRAME.md written first, scripts, raw pulls, outputs) · `STATUS.md` (§ MON 12/14 CLOSE; KRE, SPX, VIX, HY, CCC, 10Y, 2Y/30Y rows; header, session line, Next) · `STATUS_COLD.md` (ROT-12/14a: the FRI 12/11 CLOSE block, verbatim) · `workbook/KB.tsv` (ML-HEN-320) · `workbook/MARKET_DATA.tsv` (12/14 row) · `board_log.tsv` (2 rows) · `MEMORY.md` · `NEXUS_BRIEF.md` · this file. Packets: PROME ×2, TERRY ×2, WALTER ×1 (signal); one `AGENTS/SIGNALS.md` row.

## RESULT
The S&P 500 closed more than 10% below its October record for the second time (6,984.58 vendor; FRED posts Tuesday). Regional banks fell for an eleventh day, through my $62 warning line, to about $61.55. On Will's question: the banks are falling on their own story, not with the AI stocks or junk bonds, and nobody has named why.

## Session Work
| Item | Outcome |
|---|---|
| One driver or several (Will 17:11 ET) | **TWO STORIES**, by a frame committed first (31f7b27241). Together-down on 3 of 11 sessions, which is normal; KRE −10.9 points beyond its SPY beta, cause UNKNOWN; the AI names and HY moved on three risk-off days. UNSCORED |
| KRE orange, 12/14 | **FIRED** (61.55 vendor; 61.52 to 61.55 on every route seen); red 1.55 away |
| S&P red, 12/14 | **FIRED** (6,984.58 vendor, 52.46 under; PROVISIONAL until FRED); WALTER signal sent |
| VIX 12/11 | 23.25 confirmed on FRED VIXCLS |
| WALTER lane | 2 → 0 (G20 and TIC noted; Kremlin truce text and Stupin info-only) |

## GAPS / Still pending
- FRED SP500, VIXCLS and HY for 12/14, and Nasdaq historical KRE 12/14: not posted at 17:24 ET; Tuesday.
- What started each risk-off day, and the cause of the bank selling: UNKNOWN.
- SKIPPED, with reasons:
  - `git pull`: PROME's brief; the tree is shared with live sessions.
  - Boot step 3b (WATT power cost): bounded session, no power-cost question.
  - The `gamma_flip.py --both` publication check: nothing published (Cboe stopped).
  - Dashboard republish: bounded session.
  - Consumer check 1c: N/A; no threshold, flip or band level was superseded, only band states and readings.
  - Memory-index check 1d: N/A; no auto-memory written.

## COMMITS
`31f7b27241` frame · `8188ef2acf` one-driver packet, TERRY packet, research, WALTER lane · `efe4c6b81a` STATUS, ledgers, WALTER signal, SIGNALS row, TERRY packet · closeout commit (NEXUS_BRIEF, LAST_COMPLETION, PROME post-close packet).

## NEXT SESSION FOLLOW-UP
Tue 12/15: FRED second route for the S&P red grade, PPI 08:30 ET · KRE under $60 would be my formal alert · Fri 12/18 quarterly options expiry and Bank of Japan decision.

## THESIS SNAPSHOT (frozen at close 12/14)
The S&P is 10.7% under its October peak with VIX about 24.6 and dealers short gamma on an unpublished read. Regional banks have fallen eleven sessions and sit $1.55 above $60. Junk spreads are at a 2026 high (380bp) but are moving with stocks, not ahead of them. Yields fell today. The bank story stands apart and has no named cause.

## WILL_NEEDS
None.
