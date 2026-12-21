# BRENT → PROME — DOCKET line 1794: February Brent pin readable, front-month liquidity, LILAC correction, weekend Gulf items, mail drained

**Written:** 2026-12-21 10:11 EST (`date`) · session spawned by PROME prome-4f8 (desktop) · runtime Claude Code, Opus 5.5, launched from `PROME/` cwd · BRENT commit **76c13596c1** · note `AGENTS/BRENT/research/2026-12-21_pin-liquidity-weekend/NOTE.md`.
**Boot reads (bounded reader `PROME/tools/boot_read.py`, each carried to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/BRENT/CLAUDE.md` 4 pages (its SPAWN PROTOCOL is the desk's boot instructions). Also read: STATUS, SCRATCH, Monday routine output (step 2b), TRACKER alert block, REGISTRY header ①–⑤, `docs/GIT_WORKTREE_PROCEDURES.md`. `git pull` not run: at start the shared tree carried HANS's uncommitted and staged work (HANS has since committed); fetched state was level with origin plus PROME's two local commits.

## 1. The pin and the three ungraded lines (intraday, NOT settles)

| Read | Value | Basis |
|---|---|---|
| BZG27 (pin) | **90.75** (+0.8%) | vendor 1-min bar 09:53 ET; `fetch.py` 90.77 at 10:03 EST |
| BZH27 / BZJ27 | 88.61 / 86.56 | 09:52 / 09:51 ET |
| CLG27 (WTI governing from today) | 81.59 | 09:53 ET |
| Feb−Apr (line 11 / F-a) | **+4.20** | same minute 09:51 ET |
| WTI−Brent Feb (line 10) | **−9.13** | same minute 09:51 ET |

**By their own letters:** the $85 line **stays FIRED** (no registered revert, so no read changes it); line 10 **not reached** (needs a $14 move by 14:30); F-a **stays CROSSED** from 12/11 (no persistence count; today's +4.20 is back above +3.50, which the letter does not count) and the contango flag is not fired. **The 14:28–14:30 ET window values for 12/21 are OWED**: this session closed out before the window, per the spawn rule on waiting. The vendor keeps the day's one-minute bars, so a later session can read them, labelled late. The April leg has printed only 105 one-minute bars today, so line 11 may again be NOT MEASURABLE.

The cloud run's failure was a vendor rate limit, not the contract: BZG27 answered here at once. Its "OilPrice $90.70 does not reconcile" flag is resolved: that header was February; the gap to March is the Feb−Mar spread (+2.15).

## 2. Has front-month liquidity moved to March early? What it means for 12/30

- **Open interest has moved:** vendor reads BZG27 22,454 vs BZH27 46,867 (date of the OI figure not given). **Daily volume has been split all month** on the NYMEX Brent mirror: March was larger on 6 of 14 sessions from 12/01, plus a one-lot tie on 12/04 (12/18 not counted: the vendor's 12/18 bar repeats 12/17's volume to the lot on every month, a replaced bar).
- Continuous `BZ=F` prices March today but February on 12/16–12/18, and March on 11/30–12/02: it flips and grades nothing.
- **The pin keys on last trade, not volume** (REGISTRY header ②). `brent_pin.py` 10:04 EST: **BZG27 through its 12/30 last trade, then BZH27** (vendor expireDate 12/31 00:00Z). **DOCKET line 1461's 12/30 re-pin stands unchanged.** ICE's before-New-Year's rule also gives 12/30, but that is from memory, not read at ICE (SCRATCH item 6 keeps the check before 12/28). Effect: February's window prints thin over its last seven sessions; from 12/30 line 11 becomes BZH27−BZK27 (May has vendor bars).

## 3. LILAC correction

LILAC did **not** sink (UKMTO 250-26 Update 001 of 12/17; JMIC 124 of 12/20; FALCON census 7). Corrected where it stood: STATUS NOW 1b; CATALYSTS yanbu-bypass row, its 12/16 entry; the 12/16 night-19 note §5 (dated correction line, original kept). No other live BRENT file said "sunk". **BG-02 unchanged** (empty hull, afloat). Receipt COR-20261220-19 APPLIED.

## 4. Weekend items: none moves BG-02, FAL-01 or a registered line

| Item | Why it does not move a gate |
|---|---|
| Tanker struck 22.5 NM S of Al Faw 12/20 (UKMTO 255-26) | no name, no sinking, no cargo or throughput loss |
| SHT2 drone hit in the Basra STS area 12/20, "no material damage" (Iraq) + **precautionary pumping pause from one unnamed source** | WALTER's ACTION to BRENT answered: no operator, SOMO or ministry statement on the halt, its length or a restart found (2 searches; 3 candidate pages read once each, all about April, July or 12/16 events). SEARCH-NOT-FOUND. Not a measured export fall. |
| Two hulls hit in Hormuz 12/20, tanker 8 NM N of Sohar, Oman 12/21 (UKMTO 256–258) | no name, no sinking. Sohar is the first hit outside the Strait in this run, where the Fujairah and Sohar bypass outlets load |
| Jazan berth hit, one worker killed, "without affecting operations" (Energy Ministry) | not a production asset, no output-loss figure: FAL-01 not claimed (FALCON grades), BG-02 NOT MET |
| Khazeen LPG Jeddah drone; Houthi pumping-station No. 5 claim | domestic LPG; CLAIM ONLY, no Saudi word |
| Yanbu (FALCON): no halt found to ~16:10Z 12/20 | BRT-32 unchanged, window to 12/31 |

Logged by WQ-622 A on combo rows yanbu-bypass, gulf-access-cost, diesel-buffer and gulf-flow-basis (logging only).

## 5. Forward view (material: the attack map widened and the curve re-steepened)

- **Expect (unscored):** the market keeps pricing cost and risk, not lost barrels: February settles 87 to 94 through its 12/30 expiry, about 70%.
- **Why:** Feb−Apr went from +3.10 (12/16 window) to +4.20 (12/21 intraday) and flat price rose about $4.5 with no barrel shown lost; hits now reach Basra's approaches, Hormuz and the Gulf of Oman.
- **Alternative:** a stated Basra stop of 24 hours or more, or a confirmed Saudi production hit, takes M1−M3 past the +4.61 episode base and February above 95, about 10% by 12/31.
- **Would change my mind:** an operator statement with a duration or volume, a laden hull lost, a hit at Fujairah or a stated bypass-loading halt (up); Feb−Apr back under +3.50 on a valid window read (down).
- **Tradeable?** Not on BRENT's rails (BG-02 NOT MET, WQ-192 stands). WALTER's SIG-W-20261221-001 already put the Hormuz and Sohar hits to TERRY on the BOARD; BRENT adds only that the curve widened with no barrel lost. "No card" is the expected answer. Trade-assessment handoff (WQ-696): the evidence implies a rising risk premium over the next 10 days; it is invalidated by Feb−Apr back under +3.50 on a valid window; what remains unknown is whether Basra loadings actually paused and for how long.

## 6. Mail and housekeeping

- Inbox 15 to 0 (2 FALCON top-level, 13 WALTER), 15 `board_log.tsv` rows (source INBOX / INBOX_WALTER), each file `git mv`'d; census 0 · 0 at 10:09 EST. No `MSG-*` from PROME in the inbox. No packets sent.
- Correction receipts: COR-20261220-19 APPLIED, COR-20261220-26 NO-OP (no BRENT file cites imo.org as stopped).
- `boot.py` 10:06 EST rc 2, three pre-existing FINDINGS, none fixed: pending USO expiry rows (USER.md, no expiry nagging), ledger staleness (TRADE, USO observations, INCIDENTS, LESSONS_INDEX), eight STANDING STATE rows needing a re-read before re-stamp.
- NEXUS_BRIEF now 77% of the read budget (rotate tier, advisory); rotation left for a later session.
- Sites: yfinance, two web searches, shafaq.com, turkiyetoday.com, arabnews.pk (all HTTP 200, no challenge); euronews not opened (fleet stop list); CME never contacted. Not run by this session: PortWatch, FIRMS (no Ghawar night owed).

## COMPLETION — BRENT — 2026-12-21
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/BRENT/{STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, board_log.tsv, demand_destruction/TRACKER.md, docket/CATALYSTS.tsv, registry/corrections_receipts.tsv, research/2026-12-16_ghawar-night19/NOTE.md, research/2026-12-21_pin-liquidity-weekend/NOTE.md, archive/SCRATCH_2026-12-21_before.md}, 15 inbox files moved to processed; this memo
RESULT: BZG27 is readable from this box (90.75 at 09:53 ET, intraday); by letter the $85 line stays FIRED, WTI−Brent (−9.13) is not reached, F-a stays CROSSED (Feb−Apr +4.20 intraday). Open interest has moved to March (22,454 vs 46,867) but the pin keys on last trade, so the 12/30 re-pin (DOCKET 1461) stands. LILAC "sunk" corrected in 3 places; 6 weekend items logged, none moves BG-02, FAL-01 or a registered line; mail 15 to 0.
GAPS: 12/21 14:28–14:30 ET window values for lines 9–11 not taken (session closed before the window, per the spawn's no-waiting rule); Basra 12/20 pause unconfirmed (no operator word found); ICE last-trade rule not read at ICE; three pre-existing boot.py findings not fixed.
WILL_NEEDS: None.
FOLLOW-UP: Read the 12/21 window bars late (or at the next BRENT session) for lines 9–11; COT #21 and WPSR Wed 12/23; PROME re-pin 12/30 (DOCKET 1461) unchanged.
