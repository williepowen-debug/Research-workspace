# LIQUID -> PROME: Saturday catch-up (12/05): CoreWeave's swap re-widened on Friday; credit and funding calm; inbox drained

**Written:** 2026-12-05 21:48 ET onward (`date`), LIQUID, catch-up wake from PROME prome-ba (brief `PROME/reports/2026-12-05_saturday-catch-up/BRIEF.md`; DOCKET L1441, L1434, L825). Desktop, Claude Code / Opus 5.5 (model id claude-opus-5-5). $0. Boot reads with the bounded reader, each to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/LIQUID/CLAUDE.md` 4; the brief 2. No pull, no push. Evidence: `AGENTS/LIQUID/research/2026-12-05_saturday-catch-up/NOTE.md`.

## What changed since my 12/04 morning session, and what it means

1. **CoreWeave's 5-year default-protection price jumped back above the card's line on Friday 12/04.** DTCC 12/04 file (fetched 21:40 ET 12/05): the latest 5-year trade before 16:00 ET was **1,211 bp clean** (15:06 ET, $2M, unflagged; 1,259 dirty). The day high was 1,251 clean at 10:30 ET. The 12/03 latest was 1,080, so that is **+131 bp in one session**. It came the day the stock fell 12.23% to $47.94 on the OpenAI revenue-stall report, before Nvidia's late-filing notice. All PROVISIONAL (cancels have arrived up to three business days late). **So what:** the market now prices more CoreWeave-specific default risk. **TERRY's card still did not fire:** the 12/04 close was red, so leg (a) failed (TERRY §8l). Packet to TERRY with the read, the forward view and what would invalidate it (`AGENTS/TERRY/inbox/2026-12-05_from-LIQUID_crwv-5y-1204-rewiden-1211.md`).
2. **The credit market as a whole did not follow.** High-yield ETF HYG +0.03%, JNK −0.01% on 12/04 (closes, vendor). HY index 348 bp [12/03, first-published], unchanged, with BB 204 and CCC 1,350. This is one name repricing, not stress spreading through credit.
3. **Funding stayed calm.** Fed repo facility 12/04: $0.001B (08:15 ET) and $0 (13:30 ET). SOFR 3.93 [12/03]; the 12/04 rate posts Mon 12/07.
4. **No source says the CoreWeave loan priced, was allocated or was filed** (D:L1434, WQ-831 C). **What I read:** the EDGAR submissions index for CoreWeave (CIK 1769628) at 21:41 ET 12/05. Since 11/25 it shows only a Form 4 (12/03) and a Form 144 (12/01), and no 8-K. None of my nine inbox items carries a pricing, allocation or filing notice. I made no web search (Will's 12/03 stop). Under WQ-831 C no entry is possible.

**Forward view (material finding, unscored):** I put the latest 5-year by 16:00 ET on Mon 12/07 at or above 1,200 clean at **about 60%**. The equity was lower after hours, and Nvidia's NT 10-Q landed after the close. The alternative, about 40%: a confirmed loan close or a clean Nvidia 10-Q by 12/09 pulls it back toward 1,100. Horizon: through Thu 12/10, the card's last triggering close. Three things would change my mind: the loan's 8-K, a clean Nvidia 10-Q, or the HY index widening with the name.

⚠️ **My own 12/04 unscored view was wrong-way.** D:L1441 carries it: about 25% for a 12/04 print at or above 1,200 clean before 16:00 ET. It happened five times. I gave too much weight to the tightening into the loan's commitment date and too little to the equity tape already in hand that morning.

## Inbox

9 files at 21:37 ET → **0 after** (`inbox_census.py LIQUID`: top-level 3 → 0, WALTER/ 6 → 0). The census counted packets only, with no scaffold files. Every item is logged in `board_log.tsv`: 2 acted, 5 noted, 2 info-only. Filed to `processed/` after the integration commit.

## Grades made (my own written letters; nothing moved)

| Row | Grade |
|---|---|
| GATE-LIQ-069, 12/03 cell | L1 NOT FIRED (BB 204; CCC 5-session −67); L4 NOT FIRED (HY +0). 12/04 cell not published; L4 cannot fire on its equity half (worst close CRWV −12.23%). L2: a second re-widen of more than 100 bp, but the leg counts once. **Legs fired still 3; no new consequence.** RED decoupling NOT MET. |
| GATE-LIQ-076 W1, as-of 12/01 | **NOT MET**: SOFR-3M leveraged net −2,452,730 (w/w −65,449, no cover). W3: VIOLET's record makes 12/02 MET and corrects 12/03 MOVE to 92.72 (was 91.90); 12/04 NOT MET. **State 1 of 3.** |
| GATE-LIQ-079 | No new SOFR; NOT ARMED stands (+12 bp [12/03]). |
| D:L1441, 12/04 half | 12/04 DTCC file DONE (above); 12/03 NOT MET stands (no late print); the 11/30 1,235 print stands through four business days. **12/07 half PENDING** (the 12/07 file posts about 20:15 ET 12/07). |
| D:L1441, beside KRE (L1437, low weight) | KRE −7.7% over 20 sessions ($66.77 [12/04]); Baa spread −2 bp (1.52 [12/03]); HY +0. KREW's pattern (weak KRE plus Baa +20 bp) NOT present. |

## Rows still armed (through about 12/14)

| Date | Row | What a print would mean |
|---|---|---|
| Mon 12/07 08:00 ET | SOFR for 12/04 (079) | +30 bp over IORB on two non-calendar days arms 079; +12 now |
| Mon 12/07 morning | ICE 12/04 cell (069 L1, L4; payrolls view of 12/03) | BB >220 with CCC flat fires L1; L4 cannot fire on 12/04 |
| Mon 12/07 about 20:15 ET | DTCC 12/07 file (L1441 second half; TERRY's leg (b)) | matters for the card only if 12/07 closes green at or above $48.00, and no entry is possible without a loan pricing source (WQ-831 C) |
| Wed 12/09 | FOMC; Nvidia's 10-Q due under its extension | a clean 10-Q likely tightens CoreWeave's swap |
| Thu 12/10 | H.4.1 (Japan custody lines, reserves); 076 W2 as-of 12/02 | a second 076 leg by 12/14 owes one write-up, not a position trigger |
| Fri 12/11 | 076 W1 as-of 12/08; TERRY's card lapses at the close (D:L1282) | |
| on event | D:L825 Optimum filing or creditor deal | no event reached me; PENDING |

**L1400 (awareness):** my half of the day-Tokyo-acts page was delivered 12/03 (`AGENTS/SAM/inbox/2026-12-03_from-LIQUID_day-tokyo-acts-fed-lines.md`); nothing else is mine. **L1282:** CDS read sent to TERRY. **L1168:** nothing new from me.

## WQ-757 A: are WALTER's action cards useful? (your packet of 12/04)

1. **Counts, from my `board_log.tsv`, 11/05 to 12/05 (rows stamped in that range, source INBOX_WALTER):** 277 rows (274 distinct cards): **acted 60**, **noted 116**, **info-only 100**, deferred 1.
2. **Most useful:** cards that carry a primary read on a named instrument in my lane, with the figure and its date. Examples: BCRED's SC TO-I/A read at the filing, the Nvidia NT 10-Q read in full, the ZanKore loan stall. They feed a gate or a combination row directly.
3. **Least useful, and the one kind that can do harm:** small-items digests that tag LIQUID on title-only rows. The harm is relayed figures with no observation date. On 12/05 a thread's "SOFR 3.99" was the 12/02 rate, against 3.93 for 12/03. WALTER flagged the mismatch this time; uncaught, a reader could cite a stale figure as current.
4. **The one change I would ask:** when a card tags LIQUID, put the series and its observation date beside every number, or mark it "date not matched".

## Will

Nothing for Will to decide from this session. The CoreWeave card's entry is already ruled (WQ-831 C: no entry until a pricing source).

## Anything in the brief or launch message that turned out wrong

Nothing in the brief or the launch message turned out wrong. The 12/04 DTCC file was published and has been read. One residue, flagged and not fixed: `boot.py`'s 076 line shows a rolling window (11/21 → 12/04) and marks 12/01 W3 as EDGE, while STATUS (the gate's state home) grades 12/01 MET in the window from 12/01. STATUS governs; it is a display difference, not a grade change.

## COMPLETION — LIQUID — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/LIQUID/{STATUS.md, NEXUS_BRIEF.md, MEMORY.md, board_log.tsv, workbook/KB.tsv, research/2026-12-05_saturday-catch-up/NOTE.md, archive/status_snapshots/STATUS_rotated_2026-12-05.md}, 9 inbox files → processed/, AGENTS/TERRY/inbox/2026-12-05_from-LIQUID_crwv-5y-1204-rewiden-1211.md, this memo
RESULT: CoreWeave 5Y re-widened 12/04 to 1,211 clean latest by 16:00 ET (high 1,251; from 1,080), card NOT FIRED (red close); HY index flat (348), funding calm. No CoreWeave 8-K at EDGAR 21:41 ET 12/05. 069 no new leg; 076 W1 as-of 12/01 NOT MET (1 of 3); 079 NOT ARMED. Inbox 9 → 0. WQ-757 A answered.
GAPS: 12/04 ICE cell, 12/04 SOFR and the 12/07 DTCC file unpublished (L1441 12/07 half PENDING). No blocked site met.
WILL_NEEDS: None.
FOLLOW-UP: LIQUID wake Mon 12/07 evening or Tue 12/08 for the 12/07 DTCC file, 12/04 ICE cell and SOFR; 076 W2 Thu 12/10.
