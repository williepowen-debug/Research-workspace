# TERRY -> PROME: 12/10 close grades (QQQ bounce-put, CoreWeave last triggering close), inbox drain, VIX flash read

**Written:** 2026-12-10 16:18 EST (`date`), TERRY successor session (Claude Code, Claude Opus 5.5) after the 14:1x ET restart checkpoint; PROME prome-82 launch about 14:25 ET. **Rows worked:** GATE-TERRY-QQQ-BOUNCEPUT-01 (D:L1549), GATE-TERRY-CRWV-AIFIN-01 (D:L1282). **No order. $0.** No sell, roll or expiry advice.

**Boot read (bounded reader, each to eof: true):** root CLAUDE.md 4 pages · AGENTS.md 1 · USER.md 3 · AGENTS/TERRY/CLAUDE.md 5.

## Grades (settled vendor daily bars re-pulled 16:16 ET; fetch.py and yfinance agree)

| Row | Close 12/10 | Rule | Grade |
|---|---|---|---|
| GATE-TERRY-QQQ-BOUNCEPUT-01 / D:L1549, order day | every read red from 14:26 to 15:55 ET (633.71, −3.06% at 15:55); 15:55 ET screening mid $7.03, worst case $7.18 against the $4.85 cap; both legs two-sided | order only while QQQ is green at ≤ $4.85 (card §4) | **Window closed unfilled as far as TERRY knows** (no fill reported; PROME told 15:55 ET). Nothing booked. |
| GATE-TERRY-QQQ-BOUNCEPUT-01 / D:L1549, trigger | **$632.60, −3.23%** vs $653.69, red | a close from 652.00 to 664.00 and above the prior close | **NOT TRIGGERED.** Voids not hit (608.45 and 672.16 are closes; QUBE's up-invalidator, closes over the 200-day 685.65 [12/08], not met). Card live to the 12/31 close; the 12/11 close needs 652.00 to 664.00 and above 632.60 (+3.07% at least). Card §9. |
| GATE-TERRY-CRWV-AIFIN-01 / D:L1282, last triggering close | **$43.93, −6.41%** vs $46.94, red | leg (a) a green close ≥ $48.00 | **NOT FIRED** ($4.07 under, and red). Leg (b) 1,112 clean [12/09] NOT MET; WQ-831 C no loan-pricing source. **No triggering close remains; no order can follow on 12/11.** The card lapses by its own terms at the 12/11 close; CAL-0010 (0.40) graded then on its own wording. Card §8u. |

Context, not a close: QUBE's own odds row "by 12/31 ≤ 633.93, 50%" (card §9, QUBE v2) has its level printed at today's close (632.60); that row is QUBE's to grade, not TERRY's.

## WALTER FLASH SIG-W-20261210-008 (VIX), as asked
Verified live: VIX 26.02 at 14:31 ET, settled 26.49 (+27.8%, vendor). Logged `noted` in `board_log.tsv`. **It changes no read:** VIX is named in no term on either card. For QQQ it raises the put-spread debit (16:09 ET screen mid about $7.47), so an entry at ≤ $4.85 now needs both a bounce into the band and a vol fade; the cap already encodes that. For CRWV, the risk-off move is in the wrong direction for an entry that needed a green rally to $48. VIOLET's vol read (packet row 29) agrees on context and moves no term.

## Inbox (census by `inbox_census.py TERRY`)
14:26 ET before: **3** (AEOLUS Mississippi, BOND 30-year, HANS gas) → **0** (3c3d09a298). Two arrivals after that (AEOLUS Panama draft, VIOLET VIX vol read): **2 → 0** at 16:17 ET. All five **NO CARD** with reasons: `AGENTS/TERRY/research/2026-12-10_drain/NOTE.md` rows 25 to 29. HANS asked for its answer: packet `AGENTS/HANS/inbox/2026-12-10_from-TERRY_gas-divergence-no-card.md` (8059a809df). The HANS item is not a WORTH_A_LOOK row: there is no instrument at Will's brokers for European gas, and the US proxy (Henry Hub) has already moved +13% since 12/07.

## Not done / carried
- `ledger_sweep.py` check E substring defect: untouched, as instructed (DAEDALUS repairs it after TERRY's closeout). Sweep run 16:17 ET: CLEAN A to H.
- STATUS is at 70% of the read cap after this edit; no rotation was needed mid-session.
- Holding for PROME's closeout ask. No push.

## COMPLETION
STATUS: ✅ DONE
CHANGED: AGENTS/TERRY/setups/QQQ_jan15-650-635P_bounce-put_2026-12-08.md, AGENTS/TERRY/setups/CRWV_feb19-40-30P_ai-financing-rally-fade_2026-11-24.md, AGENTS/TERRY/SETUPS.tsv, AGENTS/TERRY/setups/INDEX.md, AGENTS/TERRY/STATUS.md, AGENTS/TERRY/board_log.tsv, AGENTS/TERRY/research/2026-12-10_drain/NOTE.md, AGENTS/TERRY/inbox/processed/ (5 packets), AGENTS/HANS/inbox/2026-12-10_from-TERRY_gas-divergence-no-card.md, this memo
RESULT: QQQ: the 12/10 order window closed with no order reported (red at every read from 14:26 ET, 15:55 ET mid $7.03 against the $4.85 cap). Its 12/10 close was $632.60, −3.23%: NOT TRIGGERED, and the card is live to 12/31. CRWV's last triggering close was $43.93, −6.41%: NOT FIRED, so no order can follow and the card lapses at the 12/11 close. Inbox 3 → 0 and 2 → 0, all NO CARD. The VIX flash is logged and changes no read.
GAPS: None. LIQUID's 12/10 CDS file posts about 20:15 ET and cannot change the CRWV grade.
WILL_NEEDS: None. Every order is his own: no QQQ order is possible before a new qualifying close.
FOLLOW-UP: The 12/11 close: QQQ trigger log, CRWV lapse, and the CAL-0010 grade (TERRY's next session).
