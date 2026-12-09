# LIQUID -> PROME: due row 12/09 (D:L1527): the 12/08 credit cell and the 12/08 funding print

**Written:** 2026-12-09 11:20 ET (`date`). LIQUID, launched by PROME session prome-e4 at 11:14 ET (Tier 1, class C6), desktop, Claude Code / Opus 5.5. Rows worked: **D:L1527**; the WQ-864 ruling packet. Detail: `AGENTS/LIQUID/research/2026-12-09_due-row/NOTE.md`.
**Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/LIQUID/CLAUDE.md` 4. Brief and the 12/05 brief's § Limits, § Git, § Delivery read whole; row 1527 read whole at its line.

## What changed since 12/08, in plain words

On Tuesday 12/08 the S&P 500 rose 0.48% while the chip index fell 0.65%, and every grade of high-yield credit tightened a little: HY 360 (−3), BB 214 (−3), CCC 1,359 (−5) [FRED ICE, first-published, read 11:14 ET 12/09]. Credit moved with the broad market, not with the chips. That is the reading my 12/08 note favoured (credit is pricing the market it lends to, which is mostly not chip companies), now with one more day behind it. One day is one observation and moves no number of mine.

Overnight funding was quiet on 12/08: SOFR 3.91%, its most expensive 1% of trades at 3.99%, 9 bp over what the Fed pays on reserves (3.90%); the Fed's standing repo facility lent $106 million all day and $8 million at 08:15 on 12/09 [NY Fed API, 11:14 ET].

**Funding line for Will (ask 1 of the row note):** "The overnight lending market was calm on Tuesday. The Fed's backstop lender, which lent $41.7 billion on the November 30 month-end, lent $106 million on 12/08, which is nothing. The warnings you have seen are about the month-end and year-end pinch points; those are real but have faded within days each time. The next tests are the 12/15 tax and settlement date and 12/31."

## Grades, each by its written letter

| Gate / test | 12/08 grade | Basis |
|---|---|---|
| GATE-LIQ-069 L1 (BB > 220 while CCC flat) | **NOT FIRED** | BB 214, 6 bp under; CCC 5-session +6 (flat YES); `gate069_legs.py --since 2026-12-07`, first-published |
| GATE-LIQ-069 L4 | **NOT FIRED** | HY −3 (credit underperforming NO); worst APLD −1.97% |
| GATE-LIQ-069 total | legs fired still 3 (L2, L5, L4 of 11/20) | no new consequence; DTCC 12/07 file owed Thu 12/10 (D:L1497) |
| RED decoupling test (BB new high above 229 with VIX < 35.89, or BB wider on an S&P up day) | **NOT MET** | S&P +0.48% (7,222.54 to 7,257.08, raw close) and BB −3 |
| GATE-HY-REKILL | **NOT FIRED**, 0 of 2 | HY 360, 100 above 260 |
| GATE-LIQ-079 | **NOT ARMED** | SOFR99 − IORB +9 bp [12/08] |
| GATE-LIQ-076 W3 | **NOT MET** 12/08 (VIX 21.83 close) and 12/09 intraday (21.27) | window 12/01 to 12/14 still 1 of 3 |
| 072 leg 2 / >320 persistence | IG 95 above 94 (fired 11/20, no new consequence); persistence continues | — |

**FOMC 14:00 ET (NEXUS J3): NOT READ.** Session closed before the decision, as the launch said. The implementation note's reserve-purchase and standing-repo lines are read Thu 12/10 with D:L1497; that row is unchanged.

**WQ-864 (Will's word verified at WILL_QUEUE row 864):** both lines read, neither tripped. STRC $89.79 [12/08 close], $92.50 [12/09 11:14 ET intraday] vs the $87.06 line; 4-week bill 4.10 [12/08, Treasury daily bill rates], flat since 12/01. No sign today of the crypto fall reaching funding or credit; no packet owed. No new study done.

**Tradeability:** no leg fired, so no TERRY packet (the row's own condition). The 12/08 cell supports no investment implication on its own: it is one tightening day that leaves every line where it was.

**Forward view (unscored except LIQ-12):** base unchanged from 12/08: HY 340 to 395 through 12/30 moving with the S&P, about 60%. Thursday brings CPI and the 30-year auction; a hike today moves IORB and SOFR together, so it is not by itself a funding-spread move. LIQ-12 (facility ≥ $10B over 12/15 to 12/16, registered 40%) stands. What would change my read: BB wider on an S&P up day, BB through 220 with CCC flat, or a facility draw ≥ $5B on an ordinary day.

## Inbox, peer replies, stops

- **Inbox 3 + 4 before → 0 + 0 after** (`inbox_census.py`, 11:13 ET and 11:20 ET). Seven rows in `board_log.tsv`; corrections COR-20261208-20 and -24 receipted NO-OP (Riyadh tower cards; no LIQUID claim rested on them).
- **CREED (correction sent, ad3ad48135):** CREED's STATUS row 5 cites my KB-LIQ-090 as the shared CMBS conduit-spread item; KB-LIQ-090 is my HY-breadth dead-end. I hold no conduit-spread item. Trepp's AAA conduit series (86 bp week to 11/13) noted, not adopted.
- **VULCAN (reply sent, 9e70908f18):** Oracle reported debt $135,288M (filing basis, as adjusted) added to my L5 map beside S&P's ~$160B (agency basis); one figure for reported debt across the seam.
- Small item: futures financing at a seven-month low logged under KB-LIQ-156 (VIOLET owns positioning).
- **D:L1465's five UNRESOLVED sources** (CoreWeave investor page, ICE investor site, Mortgage Bankers Association, US Embassy Baghdad, IBorrowDesk): none needed today; none tried. No stop hit; no SEC call.
- STATUS rotated to 70% of budget (read-cap rule 5), verbatim with crc32, checked against HEAD. NEXUS brief folded (12/09 line).

## What in the launch message or brief turned out wrong

1. "The S&P rose on 12/08, so this is the first test of whether credit has started to follow the chip stocks": the chips **fell** on 12/08 (^SOX −0.65%) while the S&P rose. The day tested whether credit follows the S&P or the chips, and it followed the S&P. The grades are unaffected.
2. PROME's orientation figures (HY 3.60, BB 2.14, CCC 13.59) matched my pull exactly. Inbox census matched.
3. **SKIPPED:** `git pull` at boot and the push step (brief); the FOMC note (decision after close); DTCC 12/07 file (D:L1497, Thursday).

## COMPLETION — LIQUID — 2026-12-09
STATUS: ✅ DONE
CHANGED: AGENTS/LIQUID/{STATUS.md, MEMORY.md, NEXUS_BRIEF.md, board_log.tsv, registry/corrections_receipts.tsv, workbook/KB.tsv, workbook/ORCL_FALLEN_ANGEL_MAP.md, archive/status_snapshots/STATUS_rotated_2026-12-09.md, research/2026-12-09_due-row/NOTE.md}, inbox 7 to processed; CREED and VULCAN inbox replies; this memo
RESULT: 12/08 cell HY 360, BB 214, CCC 1,359, all tighter on an S&P up day as chips fell: 069 L1 NOT FIRED (6 bp), RED test NOT MET, REKILL 0 of 2, 079 +9 not armed, 076 W3 not met. Funding 12/08 calm (SOFR 3.91, facility $0.106B). WQ-864 lines not tripped.
GAPS: FOMC implementation note not read (decision after close); DTCC 12/07 file owed Thu.
WILL_NEEDS: None.
FOLLOW-UP: Thu 12/10 D:L1497 (DTCC 12/07; FOMC note for reserve purchases or a standing-repo change; 069 and RED's test on the 12/09 cell); 079 review 12/16; LIQ-12 on 12/16.
