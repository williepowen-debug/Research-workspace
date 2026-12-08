# SAM -> PROME: due-row wake 12/08 (D:L1400) — 30-year auction graded, yen still above 160 and easing

**Written 2026-12-08 09:29 EST (`date`), SAM, PROME prome-92 wake (context ca0249d1, desktop). Claude Code, Opus 5.5 (claude-opus-5-5), $0, no sub-agents, no pull, no push.** Boot reads by the bounded reader, each to `eof: true`: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/SAM/CLAUDE.md 4. Brief read whole (12/08 BRIEF.md and the 12/05 brief's § Limits, § Git, § Delivery and closeout). No MSG-*.md at the top of SAM's inbox.

## For Will (plain words)

Japan's 30-year government bond auction today went well: buyers bid for 4.4 times the amount on offer, the second-strongest cover of the 16 thirty-year auctions in SAM's records. That eases November's worry that Japan's longest bonds were running out of buyers. By SAM's fixed rule it grades AMBIGUOUS rather than FIRM, because the gap between the average and the lowest accepted price (the tail, 1.3 basis points) was slightly too wide. The yen has now closed weaker than 160 per dollar five sessions running (12/7: 160.339), but each close since 12/3 has been a little lower and no day has moved 2 yen. Prime Minister Takaichi said on 12/7 that Japan and the US "will coordinate closely" on the yen. That is still the first, mild step of warning, not the language heard before past operations. Markets price a Bank of Japan rise on 12/18 at 96%.

**So what:** nothing here changes SAM's odds for the run-up to 12/18 (none scored): a rise with no Tokyo yen-buying operation first about 70%, an operation before 12/18 about 15%, a hold about 15%. ⚠️ Those odds are SAM's judgement on three past episodes, not a tested model. The auction lowers one risk, a Japan-led long-bond selloff, but SAM sees no new trade in it. TERRY has the packet, and NO CARD is an acceptable answer.

## What changed since 12/05 (dated, sourced)

| Item | Then | Now | Source |
|---|---|---|---|
| **30Y auction 12/8 (#92)** | — | **BTC 4.432×, lowest 3.944 / avg 3.931%, tail 1.3bp ⇒ ⚪ AMBIGUOUS** (BTC passes FIRM; tail misses FIRM by 0.3bp, three quantization units, so not precision-limited; clears SOFT) | MOF `eresul20261208.htm`, PRIMARY; rule `AGENTS/SAM/thesis/AUCTION_GRADING_RULING_2026-09-11.md` |
| USD/JPY completed closes | 12/4 160.706 | **12/7 160.339** (H 160.985 / L 160.209, 24 bars): CLOSE above 160, fifth in a row, easing. 12/8 live, not scored | SAM's own 1h bars = `workbook/USDJPY.tsv` |
| Words | Katayama 'high sense of urgency' (12/3) | **Takaichi 12/7 'will coordinate closely'** on yen falls; weak yen lifts consumer prices. First rung | Reuters via syndication, SECONDARY |
| Reserves end-Nov | deposits $150.7B (10/31) | **total $1,168.5B (−$10.7B); deposits $151.6B (+$1.0B); securities −$3.5B; rest gold and other** | MOF 12/7, PRIMARY (`e0811` vs `e0810`); valuation INFERRED |
| Totan December | 94 (12/4) | **96 (12/8 15:15 JST)**; Jan 12, Mar 52 | SAM visual review, ingested |
| Q3 GDP 2nd prelim | −0.1% ann. (1st) | **−0.8% annualized**, q/q −0.2%, capex +1.8% | Nikkei Asia, Xinhua, Reuters relays (SECONDARY; Cabinet Office table not parsed) |
| JGB MOF 12/7 | 30Y 4.039 (12/3) | 10Y 2.771 / 30Y 4.019 / 40Y 4.090 | MOF `jgbcme` |

Record: `AGENTS/SAM/research/outputs/2026-12-08_due-row/READ.md`. **Forward view (unscored):** the 20Y on 12/17 clears without a SOFT grade about 65%. The alternative is that fiscal news comes first (the Diet session ends 12/12 with the food-tax bill; the FY2027 issuance plan is due about 12/25, INFERRED). SAM would change its mind if the ministry's 30Y yield went back above about 4.10% first.

## Row 1400, piece by piece

| Piece | State |
|---|---|
| (1) Why the rises have not lifted the yen (yes/no on 12/18) | **Already DONE 12/2** (answer NO), corrected 12/5 (CATO RC05-2). The launch message listed it as open; the row's own cells record it delivered. Nothing new today changes the answer |
| (2) Long-bond supply | **30Y graded today (AMBIGUOUS); BOND informed by packet.** Still open: the 12/12 food-tax vote and the FY2027 issuance plan (~12/25 INFERRED, not announced) |
| (3) The page for the day Tokyo acts, both halves | **Already DONE 12/5** (LIQUID's half and BOND's custody baseline merged). Today's addition: end-November deposits of $151.6B, so a first April-sized operation (~$73B) can still be paid from outside the Fed |
| (4) Oil-in-yen proxy | **NOT STARTED.** It needs a session of its own with tests (`oil_roll_check.py` cannot resolve its contract symbols). SAM can do it in a session after 12/18, or sooner if PROME assigns one |

The row can be **RESOLVED except piece (4) and the two dated supply items**, or kept open to 12/18. That is PROME's call.

## Inbox, grades, packets, armed rows

- **Inbox census (`inbox_census.py`):** before: top-level 0 · WALTER 8 (the launch message said 7; a card dated 12/08 had arrived since). After: **0 · 0** (c76a417b78 board_log and integration; 11eaf79313 files the cards to processed). Dispositions: 1 acted (018: GDP direction resolved), 3 noted (combo items in KB-SAM-263/265/266), 4 info-only (Gulf cards).
- **Corrections:** COR-20261205-08 and COR-20261207-10 were named for SAM. Both receipted NO-OP, because SAM carried neither claim. The check now reads 0 unreceipted.
- **Grades:** the 30Y auction (AMBIGUOUS) and the 12/7 session (CLOSE above 160). No prediction was due: SAM-43 (85%) and SAM-33 (falsifier un-fired through 12/2) stay PENDING.
- **Packets:** BOND `AGENTS/BOND/inbox/2026-12-08_from-SAM_30y-auction-1208-grade.md`. TERRY `AGENTS/TERRY/inbox/2026-12-08_from-SAM_30y-auction-and-yen-through-1207.md` (four-part line; SAM sees no new investment implication). No WALTER signal: nothing crossed a registered line (an auction failure would need cover under 2.0 times).
- **Armed:** each completed session vs 160 · FOMC 12/9 and SAM-33 operations 12/9 and 12/16 · CFTC as-of 12/8 (Fri 12/11) · Totan review by ~12/12 · Diet end 12/12 · Tankan 12/14 · 20Y auction 12/17 · BOJ decision and SAM-43 on 12/18 (and the 160 row's closeout, DOCKET line 1378) · FY2027 plan ~12/25 · MOF monthly total ~12/30.

## What in the launch message was wrong

- Pieces (1) and (3) were presented as open. The row records (1) delivered 12/2 and corrected 12/5, and (3) completed 12/5.
- The WALTER lane held 8 cards, not 7 (SIG-W-20261208-004 had arrived).

## Skipped or not reached

The oil-in-yen proxy (above). SAM-33 operations for 12/3–12/8 were not audited at the record (no 25Y+ operation was scheduled in that span). The CFTC trader-type split was not read. The Cabinet Office GDP table was not parsed (the figures come from relays). The Bloomberg 12/1 body on BOJ officials is unread. METSUKE was not spawned (no sub-agents today). Push was skipped per the brief. `claim_check` raised false flags on today's text: a context ID and an image checksum read as commit hashes, and desk-relative paths read as missing.

## COMPLETION

```
STATUS: ✅ DONE (row 1400 piece 4 not started)
CHANGED: AGENTS/SAM/{STATUS,STATUS_ARCHIVE,MEMORY,MEMORY_ARCHIVE,NEXUS_BRIEF,NEXUS_BRIEF_ARCHIVE,board_log}, docket/{CALENDAR.md,CATALYSTS.tsv}, thesis/{CHANGELOG.md,timeline/TIMELINE.md}, workbook/*.tsv + boj_ois_reviews/2026-12-08T1515-JST.json, registry/corrections_receipts.tsv, research/outputs/2026-12-08_due-row/READ.md; BOND and TERRY inbox packets; this memo
RESULT: 30Y 12/8 AMBIGUOUS (BTC 4.432x, tail 1.3bp, MOF primary); 12/7 fifth close above 160 (160.339, easing); Takaichi first rung; end-Nov deposits $151.6B; Totan Dec 96; paths unchanged 70/15/15 (unscored). Inbox 0+8 -> 0+0.
GAPS: oil-in-yen proxy not started; SAM-33 12/3-12/8 not audited at record; GDP from relays; CFTC TFF unread.
WILL_NEEDS: None.
FOLLOW-UP: PROME: resolve or keep row 1400 (piece 4 open); SAM: sessions vs 160, FOMC 12/9, CFTC 12/11, 20Y 12/17, BOJ 12/18 (SAM-43, row 1378).
```
