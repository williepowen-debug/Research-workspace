# TERRY STATUS

> ## ★ CURRENT STATE — 2026-12-10 09:3x EST (PROME prome-82 wake, D:L1549 / GATE-TERRY-QQQ-BOUNCEPUT-01, D:L1282, D:L1560; HELD OPEN for the 16:00 ET close) · Claude Code, Claude Opus 5.5. **NO ORDER. $0.** Memo `PROME/inbox/2026-12-10_from-TERRY_due-row-12-10.md`.
> - ⏸️ **RESTART CHECKPOINT 2026-12-10 14:1x EST (Will reboots about 14:15 ET; NOT a closeout). A fresh TERRY session on PROME's launch row (ORCH_LOG key da410fce…) does, in order:**
>   1. **QQQ bounce-put, today only:** Will may order only while QQQ trades ABOVE $653.69 AND the 650/635 put spread is ≤ $4.85 net debit as ONE complex order (×1, max loss $486.30); his hand, root rule #5. **Will has reported no order** (as of 14:1x ET). At 14:12 ET QQQ was 634.81 (−2.89%, red), screening mid $7.00. If a check is wanted before 15:55 ET: `python3 AGENTS/TERRY/scripts/chain_fetch.py QQQ 2027-01-15 --type put --no-cache --legs 650,635` plus a QQQ price; a debit is valid only if both legs carry non-zero two-sided quotes (a dead 0/0 leg fired a false alarm at 09:44 ET). No background watch is running: both were stopped 14:12 ET (`bhq1g68zs` at-cap watch, `bgp85n414` 15:55 ET last read); restart only if wanted, with the zero-quote guard.
>   2. **After 16:15 ET, QQQ close:** log the 12/10 close in card §9 (a close from 652.00 to 664.00 inclusive AND above $653.69 re-opens one order session, 12/11; otherwise not; void lines are closes ≥ 672.16 or < 608.45; QUBE's up-invalidator). If no qualifying close, the card stays live to the 12/31 close.
>   3. **After 16:15 ET, CRWV close (its LAST triggering close):** grade in card §8u: leg (a) a green close ≥ $48.00 (CRWV $44.35, −5.51%, at 14:12 ET); leg (b) LIQUID's 12/10 file posts about 20:15 ET (latest 1,112 clean [12/09], NOT MET); WQ-831 C: no loan-pricing source ⇒ no entry. The card lapses at the 12/11 close; CAL-0010 (0.40) is graded then.
>   4. **A fill reported by Will:** book it on the QQQ card, `SETUPS.tsv`, `TRADE_BOOK.md`, `setups/INDEX.md` and `history/QQQ_POSITION_HISTORY.md` (WRITE-BACK 3b, packet to QUBE); run `ledger_sweep.py`.
>   5. **Then** the after-close memo to `PROME/inbox/2026-12-10_from-TERRY_after-close-12-10.md` and closeout on PROME's ask (brief: no push).
> - **IDEA-QQQ-BOUNCEPUT-DEC08: APPROVED; 12/10 is the one order day on the 12/09 trigger.** Reads (card §9, 12/10 table): 09:03 ET pre-market red; 09:36 ET red; 09:38 ET GREEN (654.91) but screening mid $5.97; 09:44 ET 650P dead 0/0 (discarded); **09:52 ET GREEN (656.08, +0.37%), mid $4.89, worst case $5.09, IV about 26.5%: at the edge of the $4.85 cap; PROME told a broker look is worth it.** No void touched. Will's order only while QQQ > 653.69 at ≤ $4.85 (×1, max loss $486.30); TERRY cannot see his broker or a fill. Last read 15:55 ET; if unfilled, the card waits for a later qualifying close, to 12/31.
> - **IDEA-FED-NOJANHIKE-DEC08: VOID by its own cancel line on every reading; part 2 DELIVERED** (`PROME/inbox/2026-12-10_from-TERRY_fed-card-part2-wq870.md`, NOTE `research/2026-12-10_fed-card-rework-part2/NOTE.md`). HENRY's CPI kill NOT MET (core +0.245%, api.bls.gov); the 65 odds line MET on both venues (ORACLE 10:15 ET: Kalshi 72, Polymarket 72.5; both above 65 before the print). Futures 76 to 78 agree with the venues; HENRY 0.42 discretionary. TERRY recommends no order and a paper record at NO 0.28 graded 1/27; a new card without the 65 line is Will's choice and not recommended. CAL-0019 graded 1 (Brier 0.1600).
> - **CRWV ×1 APPROVED NOT-FIRED:** last triggering close is TODAY, 12/10 (order 12/11; lapse at the 12/11 close; card §8h item 3, §8t). Leg (b) NOT MET on LIQUID's reads (1,128 / 1,117 / 1,112 clean, 12/07–12/09); 12/10 file about 20:15 ET. WQ-831 C: no loan-pricing source, no entry. CRWV $46.00 (−2.00%) at 09:37 ET. Close grade after 16:15 ET.
> - **Drain 12/10:** wave 1 7 → 0 (commit ced67de539); wave 2 10 packets read, all NO CARD or integrated (`research/2026-12-10_drain/NOTE.md`); BOARD SIG-W-20261208-027 logged superseded.
> - **12/08 verdicts carried** (`research/2026-12-08_trade-angles/NOTE.md`, `research/2026-12-08_oracle-short/NOTE.md`): angle B after Broadcom's results; D and E revisit; F after 12/11 and 12/15; Oracle short NO CARD before 12/14, answer due 12/15; G about 12/11–12/18; H after 12/18. Not worked this session.
> - **Due next:** the 16:00 ET closes (QQQ trigger log, CRWV last trigger); LIQUID's 12/10 file about 20:15 ET.
> - **Carried:**
>   - Calibration rows: CAL-0010 (12/11), CAL-0011/0012 (2/19), CAL-0014 (12/31), CAL-0015 (2/17), CAL-0016 (12/18), CAL-0019 graded 1 12/10.
>   - KRE puts card MGMT-KRE-PUTS-DEC03 is Will's.
>   - USO 145C/139C dispositions `[POSITION_STATE_UNKNOWN]`.
>   - `ledger_sweep.py` check E substring defect STILL UNRESOLVED.

> ## ⤵️ **2026-12-09 17:2x CURRENT STATE block ROTATED 2026-12-10 → `archive/STATUS_ARCHIVE_2026-12-10.md`** (pre-rotation lines 3–15, crc32 `a09d0812`, 4,040 B — verbatim, contiguous, body only). ⛔ No live state moved: legs restated in the 2026-12-10 block above.
> ## ⤵️ **2026-12-08 21:19 CURRENT STATE block ROTATED 2026-12-09 → `archive/STATUS_ARCHIVE_2026-12-09.md`** (pre-rotation lines 3–19, crc32 `ef62c3db`, 2,508 B — verbatim, contiguous, body only). ⛔ No live state moved: legs restated in the 2026-12-09 block above.
> ## ⤵️ **2026-12-07 10:3x CURRENT STATE block ROTATED 2026-12-08 → `archive/STATUS_ARCHIVE_2026-12-08.md`** (pre-rotation lines 3–7, crc32 `c782ff82`, 1,970 B — verbatim, contiguous, body only). ⛔ No live state moved: legs restated in the 2026-12-08 block above.
> ## ⤵️ **2026-12-05 23:4x CURRENT STATE block ROTATED 2026-12-07 → `archive/STATUS_ARCHIVE_2026-12-07.md`** (pre-rotation lines 3–8, crc32 `006b523c`, 1,649 B — verbatim, contiguous, body only). ⛔ No live state moved: legs restated in the 2026-12-07 block above.
> ## ⤵️ **2026-12-05 22:2x CURRENT STATE block ROTATED 2026-12-05 → `archive/STATUS_ARCHIVE_2026-12-05c.md`** (pre-rotation lines 3–8, crc32 `fe3d42ac`, 1,601 B — verbatim, contiguous, body only). ⛔ No live state moved: legs restated in the 23:4x block above.
> ## ⤵️ **2026-12-05 11:5x CURRENT STATE block ROTATED 2026-12-05 → `archive/STATUS_ARCHIVE_2026-12-05b.md`** (pre-rotation lines 3–9, crc32 `da12b7fe`, 2,188 B — verbatim, contiguous, body only). ⛔ No live state moved: legs restated in the 22:2x block above.
> ## ⤵️ **2026-12-04 19:22 CURRENT STATE block ROTATED 2026-12-05 → `archive/STATUS_ARCHIVE_2026-12-05.md`** (pre-rotation lines 3–10, crc32 `113b7b2a`, 2,755 B — verbatim, contiguous, body only). ⛔ No live state moved: legs restated in the 2026-12-05 block above.
> ## ⤵️ **2026-12-03 16:2x CURRENT STATE block ROTATED 2026-12-04 → `archive/STATUS_ARCHIVE_2026-12-04.md`** (pre-rotation lines 3–9, crc32 `1fa833de`, 2,980 B — verbatim, contiguous, body only). ⛔ No live state moved: legs restated in the 2026-12-04 block above.
> ## ⤵️ **2026-12-03 14:2x CURRENT STATE block ROTATED 2026-12-03 → `archive/STATUS_ARCHIVE_2026-12-03b.md`** (pre-rotation lines 3–10, crc32 `37a1b882`, 3,387 B — verbatim, contiguous, body only). ⛔ No live state moved: legs restated in the 16:2x block above.
> ## ⤵️ **2026-12-02 21:2x CURRENT STATE block + 4 pointer lines ROTATED 2026-12-03 → `archive/STATUS_ARCHIVE_2026-12-03.md`** (pre-rotation lines 3–18, crc32 `42a62f4f`, 4,003 B — verbatim, contiguous, body only). ⛔ No live state moved: legs restated in the 2026-12-03 block above; the four pointers' rows stay in the index below.
> ## ⤵️ **2026-11-30 01:4x CURRENT STATE block ROTATED 2026-11-30 → `archive/STATUS_ARCHIVE_2026-11-30c.md`** (pre-rotation lines 11–19, crc32 `07bf640c`, 2,681 B — verbatim, contiguous, body only). ⛔ No live state moved: legs restated in the 2026-11-30 16:2x block above.
> ## ⤵️ **2026-11-29 14:27 block ROTATED 2026-11-30 → `archive/STATUS_ARCHIVE_2026-11-30.md`** (pre-rotation lines 13–20, crc32 `145ee58e`, 2,586 B — verbatim, contiguous, body only). ⛔ No live state moved: legs listed in the archive header.
> ## ⤵️ **2026-11-27 12:33 CURRENT STATE block ROTATED 2026-11-29 → `archive/STATUS_ARCHIVE_2026-11-29.md`** (pre-rotation lines 3–12, crc32 `2b8f6d45`, 5,474 B — verbatim, contiguous, body only). ⛔ No live state moved: legs listed in the archive header.
> ## ⤵️ **2026-11-26 16:21 and 2026-11-25 13:16 CURRENT STATE blocks ROTATED 2026-11-27 → `archive/STATUS_ARCHIVE_2026-11-27.md`** (pre-rotation lines 3–18, crc32 `b90ebedf`, 5,902 B — verbatim, contiguous, body only). ⛔ No live state moved: legs listed in the archive header.
> ## ⤵️ **2026-11-25 09:43 CURRENT STATE block + the 11/24–11/21 pointer lines ROTATED 2026-11-26 → `archive/STATUS_ARCHIVE_2026-11-26.md`** (pre-rotation lines 16–26, crc32 `7de4b072`, 2,561 B — verbatim, contiguous, body only). ⛔ No live state moved: legs listed in the archive header.
> ## ⤵️ **2026-11-20 CURRENT STATE block ROTATED 2026-11-21 → `archive/STATUS_ARCHIVE_2026-11-21.md`** (pre-rotation lines 3–16, crc32 `90ad78ab`, 3,604 B — verbatim, contiguous, body only). ⛔ No live state moved: every live leg is in the 2026-11-21 block or on its card.
> ## ⤵️ **2026-11-18 CURRENT STATE block ROTATED 2026-11-20 → `archive/STATUS_ARCHIVE_2026-11-20.md`** (pre-rotation lines 3–14, crc32 `8713ba31`, 6,048 B — verbatim, contiguous, body only). ⛔ No live state moved: every live leg is in the 2026-11-20 block or on its card.
> ## ⤵️ **2026-11-17 16:5x EST closeout block ROTATED 2026-11-18 → `archive/STATUS_ARCHIVE_2026-11-18b.md`** (pre-rotation lines 14–18, crc32 `113a00b7`, 2,373 B — verbatim, contiguous, body only). ⛔ No live state moved: every live leg is in the 2026-11-18 block or on its card.
> ## ⤵️ **2026-11-17 09:59 triage block ROTATED 2026-11-17 → `archive/STATUS_ARCHIVE_2026-11-17.md`** (pre-rotation lines 3–6, crc32 `b937f8fd`, 1,628 B — verbatim, contiguous, body only). ⛔ No live state moved — legs listed in the archive header.
> ## ⤵️ **2026-11-16 16:3x EST closeout block ROTATED 2026-11-18 → `archive/STATUS_ARCHIVE_2026-11-18.md`** (pre-rotation lines 9–23, crc32 `97a8a424`, 5,571 B — verbatim, contiguous, body only). ⛔ No live state moved — legs listed in the archive header.
> ## ⤵️ **2026-11-13 16:13 EST closeout block ROTATED 2026-11-16 → `archive/STATUS_ARCHIVE_2026-11-16.md`** (pre-rotation lines 17–25, crc32 `c176ca4e`, 3,383 B — verbatim, contiguous, body only). ⛔ No live state moved — legs listed in the archive header.
> ## ⤵️ **2026-11-13 10:3x part-one block + 2026-11-12 16:1x and 12:1x closeout blocks ROTATED 2026-11-13 → `archive/STATUS_ARCHIVE_2026-11-13.md`** (pre-rotation lines 3–23, crc32 `f3090e21`, 7,369 B — verbatim, contiguous, body only). ⛔ No live state moved — legs listed in the archive header.
> ## ⤵️ **2026-11-12 09:0x CURRENT STATE block + 2026-11-11 15:1x CLOSEOUT block ROTATED 2026-11-12 → `archive/STATUS_ARCHIVE_2026-11-12b.md`** (pre-rotation lines 3–18, crc32 `55c0c488`, 7,738 B — verbatim, contiguous, body only). ⛔ No live state moved — legs listed in the archive header.
> ## ⤵️ **2026-11-11 09:37 CURRENT STATE block ROTATED 2026-11-12 → `archive/STATUS_ARCHIVE_2026-11-12.md`** (pre-rotation lines 8–18, crc32 `42702f2c`, 4,337 B — verbatim, contiguous, body only). ⛔ No live state moved — legs listed in the archive header.
> ## ⤵️ **2026-11-10 blocks (19:33 closeout · 18:06 · 11:43 · 10:12) ROTATED 2026-11-11 → `archive/STATUS_ARCHIVE_2026-11-11b.md`** (pre-rotation lines 14–32, crc32 `779c1320`, 7,091 B — verbatim, contiguous, body only). ⛔ No live state moved — legs listed in the archive header.
> ## ⤵️ **2026-11-09 09:34 and 2026-11-08 12:18 blocks ROTATED 2026-11-10 → `archive/STATUS_ARCHIVE_2026-11-10.md`** (pre-rotation lines 9–16, crc32 `53006e4a`, 2,569 B — verbatim, contiguous, body only). ⛔ No live state moved — legs listed in the archive header.

> ## ⤵️ **Ten pointer lines (rotations of 2026-10-22 to 2026-11-11) ROTATED 2026-12-09 → `archive/STATUS_ARCHIVE_2026-12-09b.md`** (lines 42–60, crc32 `0fefa4a4`, 2,758 B — verbatim, contiguous, body only). ⛔ No live state moved: each rotation keeps its row in the index below.

> ⤵️ **DECLARED SIZE CAP section (2026-08-23) ROTATED 2026-11-12 → `archive/STATUS_ARCHIVE_2026-11-12b.md`** (pre-rotation lines 43–45, crc32 `0ea1012a`, 2,756 B). STATUS is bound by the root read-cap only (WQ-678 U-T02).

> Historical September 22/September 19 blocks rotated verbatim to `archive/STATUS_ARCHIVE_2026-10-14.md` (crc32 `5a06a5b9`); current duties remain above.

> ## ⤵️ **Nine pointer lines (rotations of 2026-09-19 to 2026-10-15) ROTATED 2026-12-05 → `archive/STATUS_ARCHIVE_2026-12-05d.md`** (pre-rotation lines 57–69, crc32 `343568c7`, 2,740 B — verbatim, contiguous, body only). ⛔ No live state moved: each rotation keeps its row in the index below.

> ## ⤵️ 2026-09-11 Fri session block ROTATED 2026-09-14 → `archive/STATUS_ARCHIVE_2026-09-14b.md` (pre-rotation lines 31–49, crc32 `07235fde`, 8,297 B — verbatim, contiguous). **Second cut of the same session**, forced by this session's own `Ⓕ-ter` crack amendment after a compression pass hit its floor — ⛔ **the block was moved rather than the finding trimmed.** **Every trade item in it is SUPERSEDED by the 2026-09-14 block above** (`WQ-210` discharged · `GATE-TERRY-007` re-graded at the 9/10 cell · `TRY-BRENT-REFINER` re-measured · `ROLL70` re-graded); `RISK_RULES` **5b** lives in `RISK_RULES.md`; its **⑧ credit** figures are the **9/10** vintage and the **9/11** cells have since published (**HY 265 · CCC 1,076 · BB 150 ⇒ CCC−BB 926, a fresh high**). 🔴 **TWO ITEMS CARRIED FORWARD, restated in the archive header because they still bear on tomorrow: ⑨ FOMC 9/15–16 is NOT cheap convexity** (+1.50 vol-pt kink = **1.41×** a normal day vs **1.35×** realized, n=5 ⇒ fairly priced to ~4% RICH; **no long-vol structure proposed**) **and ⑦ the book's long-premium exposure grouped by SHARED FALSIFIER** (`$5,306.67` → `$682.00`, −87.1%; **every card respected the `$500` cap and nothing caps the CLUSTER** — a 9/11 measurement, cite the date).

> ## ⤵️ ROTATED SESSION BLOCKS — index. **All cuts verbatim + contiguous; crc32 is over the BLOCK BODY ONLY, first line through last, NO trailing newline** (⚠️ slicing marker→EOF gives a 1-byte-longer body and a different crc — this off-by-one has cost a verification round; verify with `raw[raw.find(marker):-1]`). ⚠️ **`_2026-09-14b.md` carries TWO items forward in its header because they still bear on tomorrow — the FOMC 9/15–16 convexity read and the shared-falsifier exposure grouping.** ⛔ **In every cut, NO LIVE STATE MOVED** — each block's legs were verified on ≥3 other live surfaces BEFORE the cut, and each archive file's own header lists them leg by leg.
>
> | block | rotated | archive file | pre-rot lines | bytes | crc32 |
> |---|---|---|---|---:|---|
> | **2026-12-09 17:2x CURRENT STATE** | 2026-12-10 | `archive/STATUS_ARCHIVE_2026-12-10.md` | 3–15 | 4,040 | `a09d0812` |
> | **ten pointer lines (rotations 2026-10-22 to 2026-11-11)** | 2026-12-09 | `archive/STATUS_ARCHIVE_2026-12-09b.md` | 42–60 | 2,758 | `0fefa4a4` |
> | **2026-12-08 21:19 CURRENT STATE** | 2026-12-09 | `archive/STATUS_ARCHIVE_2026-12-09.md` | 3–19 | 2,508 | `ef62c3db` |
> | **nine pointer lines (rotations 2026-09-19 to 2026-10-15)** | 2026-12-05 | `archive/STATUS_ARCHIVE_2026-12-05d.md` | 57–69 | 2,740 | `343568c7` |
> | **2026-12-05 22:2x CURRENT STATE** | 2026-12-05 | `archive/STATUS_ARCHIVE_2026-12-05c.md` | 3–8 | 1,601 | `fe3d42ac` |
> | **2026-12-05 11:5x CURRENT STATE** | 2026-12-05 | `archive/STATUS_ARCHIVE_2026-12-05b.md` | 3–9 | 2,188 | `da12b7fe` |
> | **2026-12-04 19:22 CURRENT STATE** | 2026-12-05 | `archive/STATUS_ARCHIVE_2026-12-05.md` | 3–10 | 2,755 | `113b7b2a` |
> | **2026-12-03 16:2x CURRENT STATE** | 2026-12-04 | `archive/STATUS_ARCHIVE_2026-12-04.md` | 3–9 | 2,980 | `1fa833de` |
> | **2026-12-03 14:2x CURRENT STATE** | 2026-12-03 | `archive/STATUS_ARCHIVE_2026-12-03b.md` | 3–10 | 3,387 | `37a1b882` |
> | **2026-12-02 21:2x CURRENT STATE + 4 pointer lines** | 2026-12-03 | `archive/STATUS_ARCHIVE_2026-12-03.md` | 3–18 | 4,003 | `42a62f4f` |
> | **2026-12-02 15:2x CURRENT STATE** | 2026-12-02 | `archive/STATUS_ARCHIVE_2026-12-02c.md` | 3–9 | 2,538 | `d17ed762` |
> | **2026-12-02 00:3x CURRENT STATE** | 2026-12-02 | `archive/STATUS_ARCHIVE_2026-12-02b.md` | 3–8 | 2,548 | `943e812a` |
> | **2026-12-01 09:3x CURRENT STATE** | 2026-12-02 | `archive/STATUS_ARCHIVE_2026-12-02.md` | 3–8 | 3,619 | `df614207` |
> | **pointer line for 2026-11-29 22:4x** | 2026-12-01 | `archive/STATUS_ARCHIVE_2026-12-01b.md` | 11 | 279 | `ba353ed9` |
> | **2026-11-30 16:2x CURRENT STATE** | 2026-12-01 | `archive/STATUS_ARCHIVE_2026-12-01.md` | 8–14 | 3,209 | `ae37c2c6` |
> | **2026-11-29 22:4x CURRENT STATE** | 2026-11-30 | `archive/STATUS_ARCHIVE_2026-11-30b.md` | 13–21 | 3,072 | `0f22972d` |
> | **2026-11-29 14:27 block** | 2026-11-30 | `archive/STATUS_ARCHIVE_2026-11-30.md` | 13–20 | 2,586 | `145ee58e` |
> | **2026-11-27 12:33 CURRENT STATE** | 2026-11-29 | `archive/STATUS_ARCHIVE_2026-11-29.md` | 3–12 | 5,474 | `2b8f6d45` |
> | **2026-11-26 16:21 + 2026-11-25 13:16 CURRENT STATE** | 2026-11-27 | `archive/STATUS_ARCHIVE_2026-11-27.md` | 3–18 | 5,902 | `b90ebedf` |
> | **2026-11-25 09:43 CURRENT STATE + 4 pointer lines** | 2026-11-26 | `archive/STATUS_ARCHIVE_2026-11-26.md` | 16–26 | 2,561 | `7de4b072` |
> | **2026-11-24 22:43 CURRENT STATE** | 2026-11-25 | `archive/STATUS_ARCHIVE_2026-11-25b.md` | 17–22 (post-cut) | 1,721 | `56933658` |
> | **2026-11-23 12:05 CURRENT STATE** | 2026-11-25 | `archive/STATUS_ARCHIVE_2026-11-25.md` | 17–25 | 2,677 | `e48ea5cd` |
> | **2026-11-22 04:06 + 16:47 CURRENT STATE** | 2026-11-24 | `archive/STATUS_ARCHIVE_2026-11-24.md` | 13–18 | 2,219 | `84c85f1a` |
> | **2026-11-21 18:15 CURRENT STATE** | 2026-11-23 | `archive/STATUS_ARCHIVE_2026-11-23.md` | 10–21 | 3,437 | `58af0efe` |
> | **2026-11-11 09:37 CURRENT STATE** | 2026-11-12 | `archive/STATUS_ARCHIVE_2026-11-12.md` | 8–18 | 4,337 | `42702f2c` |
> | **2026-11-10 ×4 (19:33 · 18:06 · 11:43 · 10:12)** | 2026-11-11 | `archive/STATUS_ARCHIVE_2026-11-11b.md` | 14–32 | 7,091 | `779c1320` |
> | **2026-11-06 20:41 + 17:12** | 2026-11-11 | `archive/STATUS_ARCHIVE_2026-11-11.md` | 24–39 | 5,051 | `edaad1cc` |
> | **2026-11-09 09:34 + 2026-11-08 12:18** | 2026-11-10 | `archive/STATUS_ARCHIVE_2026-11-10.md` | 9–16 | 2,569 | `53006e4a` |
> | **2026-11-05 16:50 closeout** | 2026-11-08 | `archive/STATUS_ARCHIVE_2026-11-08.md` | 20–28 | 3,590 | `935c1f05` |
> | **2026-11-05 13:40 to 2026-11-02** | 2026-11-05 | `archive/STATUS_ARCHIVE_2026-11-05b.md` | 3–37 | 11,685 | `7a8af9a0` |
> | **2026-10-31 14:11** | 2026-11-05 | `archive/STATUS_ARCHIVE_2026-11-05.md` | 26–32 | 2,802 | `44081d48` |
> | **2026-10-29 Will-launched** | 2026-11-04 | `archive/STATUS_ARCHIVE_2026-11-04.md` | 21–27 | 3,174 | `e497fe0f` |
> | **2026-10-25 Codex + 2026-10-24 PROME-spawn** | 2026-10-31 | `archive/STATUS_ARCHIVE_2026-10-31.md` | 11–23 | 5,593 | `6cf66b74` |
> | **2026-10-23 ×3 (18:3x · 13:2x · 13:05)** | 2026-10-29 | `archive/STATUS_ARCHIVE_2026-10-29.md` | 17–32 | 5,131 | `d402f872` |
> | **2026-10-22 ×2 (19:38 prome-e7 + 13:36 prome-25)** | 2026-10-24 | `archive/STATUS_ARCHIVE_2026-10-24.md` | 20–31 | 4,721 | `bdd9b915` |
> | **2026-10-20 Codex block** | 2026-10-23 | `archive/STATUS_ARCHIVE_2026-10-23.md` | 26–33 | 3,493 | `9f6867a1` |
> | **2026-10-14 ×2 (21:07 prome-8e + 14:27 Codex)** | 2026-10-22 | `archive/STATUS_ARCHIVE_2026-10-22.md` | 25–37 | 4,357 | `78147cce` |
> | **2026-10-09 Fri + 2026-10-08 Thu evening** | 2026-10-15 | `archive/STATUS_ARCHIVE_2026-10-15.md` | 23–48 | 8,446 | `ab5f1433` |
> | **2026-10-08 Thu AM + 2026-10-07 Wed** | 2026-10-08 | `archive/STATUS_ARCHIVE_2026-10-08b.md` | 32–68 | 9,400 | `a82ed377` |
> | **2026-10-02 Fri** | 2026-10-08 | `archive/STATUS_ARCHIVE_2026-10-08.md` | 32–42 | 3,638 | `45c55dda` |
> | **2026-10-01 ×4 (20:57 · 16:18 · 12:50 · 10:20)** | 2026-10-07 | `archive/STATUS_ARCHIVE_2026-10-07.md` | 23–52 | 10,884 | `c381f265` |
> | **2026-09-30 ×2 (17:33 superseded + 08:04)** | 2026-10-01 | `archive/STATUS_ARCHIVE_2026-10-01b.md` | 29–51 | 5,297 | `f75ddaf6` |
> | **2026-09-28 ×2 + 2026-09-26 + 2026-09-25 14:12** | 2026-10-01 | `archive/STATUS_ARCHIVE_2026-10-01.md` | 45–74 | 5,892 | `af0c3dfe` |
> | **2026-09-25 02:58 + 2026-09-24** | 2026-09-30 | `archive/STATUS_ARCHIVE_2026-09-30.md` | 43–83 | 7,674 | `3c2ebc8b` |
> | **2026-09-19** (+9/20 tail) | 2026-09-24 | `archive/STATUS_ARCHIVE_2026-09-24.md` | 9–42 | 22,547 | `5ad593d1` |
> | **2026-09-18** | 2026-09-19 | `archive/STATUS_ARCHIVE_2026-09-19.md` | 27–44 | 9,824 | `6962e3ad` |
> | **2026-09-14** | 2026-09-18 | `archive/STATUS_ARCHIVE_2026-09-18.md` | 7–37 | 24,687 | `91f74606` |
| **2026-09-11** | 2026-09-14 | `archive/STATUS_ARCHIVE_2026-09-14b.md` | 31–49 | 8,297 | `07235fde` |
> | **2026-09-10** | 2026-09-14 | `archive/STATUS_ARCHIVE_2026-09-14.md` | 27–61 | 13,472 | `d68cce0e` |
> | **2026-09-09** | 2026-09-11 | `archive/STATUS_ARCHIVE_2026-09-11.md` | 42–68 | 8,844 | `6cd06ab7` |
> | **2026-09-08** | 2026-09-10 | `archive/STATUS_ARCHIVE_2026-09-10.md` | 33–54 | 6,871 | `de7827c1` |
> | **2026-09-02** | 2026-09-03 | `archive/STATUS_ARCHIVE_2026-09-03.md` | 33–54 | 10,124 | `f252664a` |
>
> *(Index form adopted 2026-09-14, replacing four verbose per-rotation paragraphs — `read_cap_check`'s own sanctioned remedy: collapse several verbose pointers into ONE terse index, never a reword. **Every crc, byte count, line range and no-live-state verification is preserved; only the prose around them was dropped.** Earlier rotations: `_2026-08-23` · `_2026-08-27` · `_2026-09-01` — see the size-cap banner at the head of this file.)*
---
## Standing rules + risk unit — **LIVE CANON, `STATUS.md` is the ONLY home** (do not rotate)

- **Standing rules (Will 2026-06-26):** fresh capital deploys **ONLY on a fired trigger** (no mechanical reshape; dry powder). **Max loss `$500` per card.**
- **Risk unit (Will-ratified 2026-08-04): DOLLARS — `1R ≡ $250`, hard cap `2R = $500` per idea.** ⚠️ **Verified 2026-09-14: this figure appears in NEITHER `RISK_SCORING.md` NOR `RISK_RULES.md`.** If it is ever given a second home, say which is canonical in the same edit.
- **Position truth:** from Will / `FORGE/STATUS.md` only — **pull live before any fire-card sizing** (root rule #4).

> ⤵️ **`## Capability inventory` (tooling build-states, self-declared historical) ROTATED 2026-09-14 → `archive/STATUS_ARCHIVE_2026-09-14d.md`** (crc32 `9fd5b8e4`, 4,610 B, verbatim). **HOT/COLD SPLIT:** the two live-canon items above were **promoted OUT of it before the cut** — `STATUS.md` is their only home and rotating them would have been rotating live state to hit a number. Every tool's LIVE spec is in `CLAUDE.md` § KEY FILES, the surface a session actually travels.

## ⤵️ Historical questions (resolved 8/4) ROTATED 2026-11-30 → `archive/STATUS_ARCHIVE_2026-11-30d.md` (verbatim, crc32 `bad0742a`, 358 B)

## Guardrails
- No execution; Will approval on every trade. No stale prices/option marks in cards (pull live at fire). No position triage without broker/Will truth. No macro re-underwriting — cite the thesis owner.

## ⤵️ Historical conclusion (2026-08-23) ROTATED 2026-09-10 → `archive/STATUS_ARCHIVE_2026-09-10.md` (verbatim, crc32 `ffd607e8`, 3409 B)

Self-declared history by its own heading; no gate, level, count or obligation lived in it. Rotated because the 9/10 write-back put this file **over the 32,550 B fleet read-cap budget** — ⛔ **the budget was not raised and no live state was moved.** ⚠️ Its headline *"the book is one card"* was true on 2026-08-23 and is **not** true now; the live picture is the 2026-09-10 block at the top.
