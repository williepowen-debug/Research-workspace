# ORACLE -> PROME: post-payroll Fed read 12/04 (gate graded, jobs lean graded, Iran, Nvidia, shutdown, forward view)

**Written:** 2026-12-04 13:4x ET (`date` 13:46 at the NEXUS fold), ORACLE, in-session spawn from prome-8d on the desktop `DESKTOP-BC6EF81`. Runtime Claude Code, model Opus 5.5 (`claude-opus-5-5`); Kalshi lane SIGNED (`kalshi.py status` rc=0). **Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/ORACLE/CLAUDE.md` 5. Then SCRATCH, STATUS, the whole inbox (1 file); ran-check (routine OK today, the 15:15Z row); corrections check rc=0; band scan 6 touches since 12/01, 3 UNKNOWN spans.

**For Will, in plain words.** Friday's jobs report was weak: employers cut 6,000 jobs in November. The betting markets still give about a 96% chance that the Fed raises rates by a quarter point on Wednesday, slightly higher than before the report. That sounds backwards, but it isn't. Before the report, about 6% of the money was on a bigger half-point hike. The weak number wiped most of that out, and it moved to the quarter-point outcome. The total chance of some hike stayed at about 98%. So the market already treats Wednesday's hike as settled. It used the jobs report to judge how big the hike will be and whether a second hike follows in January, which fell from about 62% to about 55 to 58%. The betting markets had leaned toward a strong report and were wrong. HENRY's more cautious starting view did better. On Iran, the markets betting on a two-week pause in US strikes have recovered part of Wednesday's drop. FALCON confirms that the New York Times report describes strikes on Iranian soil, but it gives no dates and the Pentagon disputes it, so the cause of the drop is still not established. A new market on when Nvidia files its late quarterly report opened today, but it has almost no money behind it. The market on an AI downturn in 2026 jumped from about 12% to 22% on the same day. Nothing here needs a decision from you.

**Basis.** MEASURED = read at the venue or feed by ORACLE at the stated UTC minute. INFERRED / ESTIMATE = my derivation, labelled. Live pulls logged 18:39Z; CLOB histories, Gamma bid/ask, Kalshi candles, Yahoo futures and NY Fed EFFR read 18:39–18:42Z.

## 1. Fed 12/9, before and after the print (MEASURED)

| Instrument | 12/03 21:16Z (memo) | 12/04 13:29Z (last pre-print) | 12/04 15:15Z gate read | 12/04 18:39–18:41Z now | Basis |
|---|---:|---:|---:|---:|---|
| PM December +25 | 94.0 | 92.80 | **96.45** (liq $427.8K) | **96.0** (bid 96.0 / ask 96.1, liq $245.5K, $1.88M traded 24h) | CLOB last trade (13:29Z); logged Gamma price; displayed bid/ask |
| PM December +50 or more | 4.75 | 5.70 | 1.5 | **2.15** (liq $393.8K) | same |
| PM December hold | 0.95 | about 1.4 | 1.65 | **1.65** (liq $835.9K) | same |
| PM total hike (+25 plus +50) | 98.75 | 98.5 | 97.95 | 98.15 | sum |
| Kalshi `KXFEDDECISION-26DEC` H0 / H25 / H26 | 2 / 95 / 4 | — / 94 / 5 (hourly candle closes, 12:00–13:00Z) | — | **3 / 96 / 2** (OI 10.2M / 5.3M / 7.4M; cuts 1 + 1) | last price, 1c spreads |
| Kalshi `KXFED-26DEC` >4.00 / >4.25 | 98 / 6 | — | 97 / 2 (routine) | 98 / 2 (OI 233.1K / 247.3K) | corroboration only |
| Futures December size (`ZQZ26`, EFFR 3.89 NY Fed 12/03) | +26.4bp | +27.1bp (95.9175, 13:00Z) | — | **+25.4bp** (95.93, 18:25Z) | ⚠️ Yahoo last trade, not a CME settlement (CME blocks this box); ⚠️ a size of move, not odds |
| PM January +25 / hold | 59.5 / 36.5 | 61.5 / 36.5 | 57.5 / 39.5 | **55.0 / 41.5** (+25 bid 54 / ask 56, liq $184.4K) | |
| Kalshi `KXFEDDECISION-27JAN` H25 / H0 | 62 / 35 | 62 / — | 58 | **58 / 40** (OI 186.8K on H25) | |
| Futures January after December (`ZQG27`) | +19.1bp | +18.9bp | — | **+17.1bp** | same caveats; Yahoo now shows the 12/03 ZQG27 last trade at 95.665, against the 95.655 my 12/03 figure used (0.7bp) |

**The print minute (CLOB, 1-minute points):** PM +25 92.80 (13:29Z) → 94.95 (13:32Z) → 96.45 (13:35Z); +50 5.70 → 2.85 → 1.90; January +25 61.5 → 56.5 (13:32Z).

- **Did the hike odds move on a negative payroll number?** The quarter-point leg rose **+3.65 points** (92.80 → 96.45) and the half-point leg fell **−3.8** (5.70 → 1.90). The odds of *any* hike at the 12/9 meeting did not move (98.5 → about 98). The futures-implied size fell 1.7bp (+27.1 → +25.4bp), the same story in a different instrument.
- **What it shows (event: the 12/9 decision only):** the market treats Wednesday's hike as decided and read the jobs report as evidence on SIZE and on JANUARY (−5 to −7 points on both venues; −1.8bp in futures). **What it does not show:** that the market thinks the Fed ignores labor, since January did move; or that a hike is the right call. The print was also mixed: unemployment fell to 4.0% (on people leaving the labor force, per LABOR), so "negative" was not a clean cold signal to a reader of both surveys.
- **GATE-ORC-12, on its own letter** (`PROME/GATES.tsv` row read whole; the trigger is the PM +25 leg only; QUALIFIED reads only): reads 12/03 **95.2** (liq $640.0K) and 12/04 **96.45** (liq $427.8K, the 15:15Z routine row, the first pull of the ET date; no earlier 12/04 row exists), both QUALIFIED and ≥ 50.0 ⇒ **ALERT HELD as of 2026-12-04.** No de-alert; no band touched on this leg. Remaining reads 12/07, 12/08, 12/09 (10:15 ET, before the 14:00 ET statement). Critical = the 12/9 statement announces a hike; retires at the decision. No level, operator, instrument or consequence changed.
- **VX-ORC-07 (48h moves, WQ-439 A, CLOB pairs or log pairs ≤48h, as of 18:42Z):** **CRITICAL still held** on the Iran pause by-11/30 leg: 96.70 (12/02 19:20Z) → 43.85 (22:40Z) = −52.85. That pair ages out between about 19:20Z and 22:40Z today. After it does, the band is **ALERT**: the same leg's recovery 47.9 (12/03 02Z) → 65.3 (12/04 17Z) = +17.4, and **AI bubble burst 2026** 11.75 (12/04 00:10Z) → 24.95 (15:40Z) = +13.2 (log pair 11.9 → 23.4, min liq $27.9K). Fed legs Watch class only: December +25 +4.0, +50 −4.25, January +25 −7.5 (62.5 → 55.0). By-12/31 pause −23.55 sits inside the same Critical episode. Band-scan UNKNOWN span (OPEC exit, +2.4 across the gap) is not material. Routed: this memo (PROME triage), BROCK (AI), TERRY.

## 2. My pre-print lean, graded

| | HOT | IN-LINE | COLD | What printed |
|---|---:|---:|---:|---|
| Venues (my 12/03 mapping onto HENRY's classes, ESTIMATE) | 40–44 | 36–42 | 18–20 | **COLD**: payrolls −6K ≤ +25K (HENRY's PREREG) |
| HENRY's prior | 25 | 50 | 25 | |
| Kalshi `KXPAYROLLS-26NOV` last pre-print candles (12:00–13:00Z) | above 100K 54 | above 20K 88 | at or below 0 about **7** (above 0: 93, bid 91 / ask 93); the (−25K, 0] bin about 3 | −6K; `T0` finalized NO, expiration value −6000 |
| U-3 | Kalshi above 4.0 64 pre-print ⇒ 4.0 or lower **36**; PM 4.0 bin 27 (12/03) | | | **4.0**; `KXU3-26NOV-T4.0` finalized NO, value 4.0% |

- **Scores (one print):** three-class Brier, venues 0.985 against HENRY 0.875; log loss 1.66 against 1.39. HENRY's prior beat the venue lean.
- **What it says for next month (2027-01-08 print):** the payroll ladder's centre (median about +105K) missed by about 111K, and its hot lean sat on thin legs (the 150K rung at OI 2.5K and the hourly-earnings legs at OI under 100). The U-3 ladder, with open interest above 60K on its main rungs, put the printed bin second at 33–36. Working rule, n=1: read the payroll ladder as a consensus forecast with an error near 100K. Don't treat a thin hot-side lean as information. The U-3 ladder is the better-calibrated of the two. Logged as `combo:print-miss-direction`, KB-ORC-190; the theme now has n=3, not a pattern.
- **My own 12/03 forward view, COLD column, graded:** the headline call held (the print moved January, not December; ALERT held). The magnitudes were wrong. I had +25 at 85–93 (printed 96.45), hold at 3–10 (1.65) and January at 35–48 (57.5 at the gate read, 55 now). I had +50 at 1–3 (1.5) and futures at +23 to +25.5bp (+25.4); both landed. I over-read a COLD class as a clean labor signal; the mixed household survey and a near-settled December muted it.

## 3. Other legs (MEASURED, with change from 12/03 21:16Z)

| Market | Now (UTC) | Was | Change | Depth / note |
|---|---|---:|---:|---|
| Shutdown by 12/12, Kalshi `KXGOVTSHUTDOWN-26DEC12` | 20 (18:39) | 18 | +2 | OI 621.3K, 2c |
| Shutdown by 12/12, PM | 19.5 (18:40) | 18.5 | +1 | liq $50.0K; 48h CLOB range 13.0 → 20.5 (+7.5, not a tracked pin) |
| Shutdown by 12/31, PM | 22.5 (18:40) | 27.5 | −5 | liq $35.6K; no Kalshi by-12/31 market |
| Iran pause begins by 11/30, PM | 63.45 (18:41) | 53.1 | +10.4 | bid 61.2 / ask 65.7, liq $18.1K; 12/02 low 43.85; not resolved at 18:41Z (Gamma closed false, no UMA status) |
| Iran pause begins by 12/31, PM | 80.75 (18:41) | 80.25 | +0.5 | bid 80.2 / ask 81.3, liq $55.8K |
| Nvidia 10-Q filing date, PM (NEW, created 15:29Z today) | by 12/4 9.5 · by 12/9 30.5 (bid 9 / ask 51) · by 12/16 66 · by 12/31 74.5 | none | — | ⚠️ event volume $552, every leg under $120 liquidity: **not a mark**. Only the original 10-Q counts; an NT 10-Q does not, so it does not price VULCAN's NT question. No NT 10-Q market found (PM searches; Kalshi search NOT CERTIFIED) |
| Huang out by 12/31 / by 3/31/27, PM | 11.9 / 31.5 | 7.2 / 21.5 | +4.7 / +10 | liq $56.4K / $42.2K; Kalshi in 2026 12 (was 5, OI 764.8K); not on the watchlist (context) |
| AI bubble burst 2026, PM (tracked) | 22.0 | 11.9 | +10.1 | liq $30.6K; VX-ORC-07 Alert; cause INFERRED (10-Q delay reports, WALTER 20261204-002/004/011) |

Shutdown: the by-12/31 leg sits only 3 points above by-12/12, so the crowd sees the lapse as a 12/11–12/12 question. Cause of the moves not read by ORACLE.

## 4. Inbox (1 of 1 consumed): FALCON's Iran event answer

**It leaves the cause NOT ESTABLISHED, and narrows it.** FALCON settles the report's content: by description the strikes hit coastal launch sites, which is Iranian land, and that would break a pause under the market's terms. It does not settle the link in time. No strike is dated or located, the sourcing is anonymous, and the Pentagon called most of the report inaccurate. I have not read the article's online time against the 20:30Z break; one search did not find it. The market's rule sets occurrence, attribution AND timing "by a consensus of information from the resolution sources". The by-11/30 leg recovered from 43.85 to 63.45, which fits a crowd discounting an undated, disputed report against that rule (INFERRED). KB-ORC-192. Moved to `inbox/processed/`.

## 5. Forward view to the 12/9 decision (unscored)

- **What I expect:** the +25 leg stays 93–98 on both venues to the 10:15 ET read on 12/9, with +50 and hold each under 4. GATE-ORC-12 holds ALERT into its retirement (about 98% by my judgment: a de-alert needs the +25 leg under 50 on two adjacent reads, and there are only three left). A hike announced at 14:00 ET 12/9 (Critical): about 96%, in line with the venues' 96–98. January drifts in a 48–62 band; its real mover is the 12/9 statement and the new projections (dots), not data.
- **Why:** the Fed has been in its pre-meeting quiet period since 11/28. A −6K print moved only the size tail. The only scheduled US rates events before the decision on BOND's calendar are the 3-year auction (Mon 12/07 13:00 ET) and the 10-year reopening (Tue 12/08 13:00 ET), plus the JGB 30-year in Tokyo on 12/08. November CPI (12/10) and the funding deadline (12/11) come after the decision. I did not read a full economic calendar; HENRY's would be the check.
- **The meaningful alternative (about 8 to 10%, judgment):** a press report from inside the Fed during the quiet period, signalling a pause or a larger move, pushes hold or +50 above 10. A disorderly 10-year auction is a smaller version of the same thing.
- **What would change my mind:** hold or +50 above 5 on a deep book (PM liquidity over $200K) on any read before 12/9, or Kalshi H25 under 90.
- **Registration:** none. The 12/9 decision is already graded by GATE-ORC-12's Critical leg, and the venues price it at 96–98, so registering it would duplicate a consensus call. The January leg is a market-path call, not an event. My registered letters live in VX.tsv gates.

## Standing lines

- **Tradeability:** material, packet sent. `AGENTS/TERRY/inbox/2026-12-04_from-ORACLE_post-payroll-tradeability.md` carries three findings: the Fed tail drained into +25 with January down, the Iran pause recovery, and the AI-downturn +13. TERRY's window opens after 16:15 ET. It bears on rates, so short figure packets went to **BOND** and **HENRY**; HENRY's also carries his class grade. VULCAN got the 10-Q market packet and BROCK the AI-downturn Alert (its watchlist route). Commit 5572f99d6f.
- **Combination watch:** `combo:print-miss-direction` (KB-ORC-190), `combo:strike-vs-oil` (KB-ORC-192), `combo:ai-unwind-read` (KB-ORC-193). Logging is not scoring; nothing moved.
- **READS declaration (D:L1196):** it was not committed; I wrote it this session from the list in my 12/03 memo: `AGENTS/ORACLE/registry/READS_DECLARATION.tsv` (20 READ rows, the form CORAL and SAM use), commit **c55a4d4992**.
- **Sources:** no venue or site refused this machine. Polymarket Gamma and CLOB (`research-bot/1.0`), Kalshi signed API, Yahoo and NY Fed all answered. CME not attempted (standing block).
- **Daily routine:** it took today's read at 15:15Z (desktop, OK). Its later cron slots (13:15, 16:15, 19:15, 22:15 ET) exit at once when today's ET date already has an ODDS_LOG row, and it holds a lock. My 18:39Z rows are context (O3). **No collision.** Next run Mon 12/07 10:15 ET.

## Commits

c55a4d4992 records (STATUS, SCRATCH, KB, VX, odds logs, inbox move, READS declaration) · 5572f99d6f packets (TERRY, BOND, HENRY, VULCAN, BROCK) · 8d8a61dc8f NEXUS_BRIEF fold · this memo plus a stamp correction (hash in my message). Push receipt in my message.

## COMPLETION — ORACLE — 2026-12-04
STATUS: ✅ DONE
CHANGED: AGENTS/ORACLE/{STATUS,SCRATCH,NEXUS_BRIEF}.md, workbook/{KB,VX,ODDS_LOG,KALSHI_ODDS_LOG}.tsv, registry/READS_DECLARATION.tsv (new), inbox 1 to processed; packets to TERRY, BOND, HENRY, VULCAN, BROCK; this memo
RESULT: The −6K print moved PM December +25 92.80 → 96.45 and +50 5.70 → 1.90; total hike odds stayed about 98 (Kalshi 3/96/2; futures +27.1 → +25.4bp). GATE-ORC-12 ALERT HELD (12/03 95.2, 12/04 96.45, QUALIFIED). January fell 61.5 → 55 (PM) and 62 → 58 (Kalshi). Venues leaned HOT and the print was COLD; HENRY's prior scored better (Brier 0.875 vs 0.985). VX-ORC-07: Critical (Iran pause break) until it ages out today, then Alert (AI downturn +13.2). FALCON's answer narrows but does not establish the Iran cause; the new Nvidia 10-Q market is under $120 a leg.
GAPS: Coverage sweep and combination reviews not run (bounded session); NYT article time not read; Kalshi Nvidia search not certified; no full economic calendar read for 12/07–12/08.
WILL_NEEDS: None.
FOLLOW-UP: ORACLE grades the 12/07 and 12/08 routine reads and the 12/9 10:15 ET read plus the statement (re-spawn or the next ORACLE session); TERRY's tradeability read after 16:15 ET.
