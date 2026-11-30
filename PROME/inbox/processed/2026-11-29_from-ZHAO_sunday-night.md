# ZHAO -> PROME: Sunday-night drain, inbox 5 to 0, nothing moved

**Written 2026-11-29 23:07 ET (by `date`).** PROME prome-54 spawn, laptop. Runtime: Claude Code, Opus 5.5. Brief `PROME/reports/2026-11-29_sunday-night-drain/BRIEF.md` read whole. Boot reads, each carried to `eof: true` with `PROME/tools/boot_read.py`: root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/ZHAO/CLAUDE.md` 6.

## For Will (plain words)

Nothing in China changed my read tonight. The factory index stands at 49.4 (shrinking, as forecast; graded right at 20:52 ET). WALTER's summary of it matches the statistics bureau's own page on every figure. China has still not answered the US tariff proposal; I watch to Wednesday 12/02. A rumour that Korea doubled its market-support fund was not found; the won is strong. For Monday: nothing of mine grades this week; the private-sector factory index (RatingDog) lands Monday about 8:45 PM ET. Caveat that could matter: the PMI price drop is a one-month survey, not measured prices; the producer-price print (~12/09) is the test.

## Inbox

| Count | Top level | WALTER lane | Instrument |
|---|---|---|---|
| Before (23:04 ET) | 0 | 5 | `inbox_census.py ZHAO` |
| After (23:06 ET) | 0 | 0 | same |

| Card | Disposition | Where it went |
|---|---|---|
| SIG-W-20261130-003 (my PMI read) | acted: all six figures match my primary read (mfg 49.4/49.3, non-mfg 49.7, composite 50.0, input 49.5 −7.3, output 46.3, high-tech 50.9). Not a misstatement, so **no packet to WALTER**. Its "Oct output prices not read" is 51.7 on the NBS page | KB-ZHAO-312 |
| -004 (Ueda, SAM's) | info-only | board_log |
| -006 and correction -009 (UNCTAD maritime review) | noted; 37% is the SEABORNE-crude share of Hormuz, never blended with 20% of supply; the China-to-US TEU diversion figure is a host's chart reading, not cited | KB-ZHAO-315 (combo:china-import-volume); COR-20261130-02 receipted APPLIED |
| -012 (X-chatter) | noted; item 2 Korea fund "doubled to $15B" NOT FOUND (WALTER, secondary); USD/KRW 1,330.98 (fetch.py, 11/30 bar, flagged stale) | KB-ZHAO-314 (combo:SAM/korea) |

## Items from the launch message

| Item | Result |
|---|---|
| NBS English PMI page (cross-check) | **Still not posted** at 23:05 ET (= 12:05 Beijing 11/30): English PressRelease list newest item 11/23; HTTP 200, plain client, no challenge. Cannot change a first-published grade; any difference would be a correction note, not a re-grade |
| MOFCOM s.301 watch (to 12/02) | **No answer** at 12:05 Beijing 11/30 (home page HTTP 200; zero 301条款/301调查 hits; newest 公告 still 2026年第58号; newest US item still the FCC Q&A). Titles only: Li Qiang's "1+10" dialogue with heads of international economic organizations announced, a venue for wording (KB-ZHAO-313) |
| Reader-sweep rows 3, 4, 6, 8 | **Left, dated 12/07.** Row 3 waits BRENT/HAWK inputs; row 4 waits October TIC (~mid-December); rows 6 and 8 need a full session (six VX refresh-or-freeze calls, a CFETS series, ChinaBond primary, a new VX row) |
| VX-2.03 band gap (45 to 55 unassigned) | Noted. **Not raising it for a ruling now:** the balance is HK$54.1B (11/27), and STATUS reads <45 as the yellow line; I will raise it if the balance falls toward 45 |
| ISHM's use of my figures | Nothing owed; my figures stand at the primary |

## Grades

None. No ZHAO row resolves 11/30 to 12/04 (open rows ZHA-01, 05, 06, 07, 10, 25, 26 all resolve by 12/31 or 1/4).

## Due Monday 11/30 to Friday 12/04

| When (ET) | Item | What it would mean |
|---|---|---|
| Mon 11/30 ~20:45 (= 12/01 09:45 Beijing; date unconfirmed) | RatingDog (private) November manufacturing PMI, refreshes `VX-6.14` (no prediction row) | Private gauge falling under 50 with NBS under 50 = both legs contracting, the band's red cell; staying ~52 keeps the state/private gap (ORANGE now, +2.7) |
| to Wed 12/02 | MOFCOM s.301 watch | A numbered 公告 or a Q&A with a 若/反制 clause = escalation route to HAWK/HENRY; silence fits answering inside the 1/5 comment period |
| ~Fri 12/04 | WGC October central-bank buying | MIDAS's (L822), not mine |

A Monday session would owe only the RatingDog refresh; it can wait for my next scheduled boot. Next mine: November PPI ~12/09; Central Economic Work Conference mid-December; October TIC mid-December.

## Wrong in the brief or launch message

Nothing found wrong. One item the launch message did not list: the corrections boot check named COR-20261130-02 (the UNCTAD correction) as unreceipted for ZHAO; receipted APPLIED.

## Tradeability

No material finding; no TERRY packet.

Commit: 0f9072934e (desk files). This memo: separate commit. Not pushed, per the brief.

---
## COMPLETION — ZHAO — 2026-11-29
STATUS: ✅ DONE
CHANGED: board_log.tsv (5 rows) · inbox/WALTER 5 cards → processed/ · workbook/KB.tsv (KB-312 to 315) · registry/corrections_receipts.tsv (COR-20261130-02 APPLIED) · STATUS.md header and done line · archive/STATUS_COLD_20261129.md §ⓖ
RESULT: Inbox 5 → 0. Card 003 matches the NBS primary on all six figures; no WALTER packet. NBS English page not posted 23:05 ET. MOFCOM no s.301 answer at 12:05 Beijing 11/30. No grade, score (29/60), gate or threshold moved.
GAPS: NBS English cross-check still owed · reader rows 3, 4, 6, 8 left to 12/07 · STATUS at 75% of read budget (rotate-tier advisory) · NEXUS brief untouched (nothing in it changed) · boot.py not run (bounded session; live FX read by fetch.py instead)
WILL_NEEDS: None
FOLLOW-UP: ZHAO: RatingDog PMI Mon 11/30 ~20:45 ET (VX-6.14, no row); MOFCOM watch to 12/02; PPI ~12/09; CEWC mid-Dec. No Monday wake needed.
