# 2026-12-21 — February Brent pin readable; front-month liquidity; LILAC correction; weekend Gulf items

**Session:** PROME wake prome-4f8 (desktop), DOCKET line 1794, Tier 1 follow-up to the Monday routine (`demand_destruction/data/monday_2026-12-21.md`, commit 0283b33878). Opened 10:02 EST (`date`). Runtime: Claude Code, Opus 5.5, spawned from PROME's cwd; charter and root files read explicitly.
**Record + grade by letter only. No gate letter, threshold, score or position moved. `$0`.**

## 1. Live prices (vendor yfinance via `fetch.py` and one-minute bars, this box) — INTRADAY, NOT SETTLES

`fetch.py price` at 10:03:23–10:03:29 EST; one-minute bars pulled 10:03:35 and 10:04:38 EST. Vendor futures run about 10 minutes behind (L925).

| Contract | Last 1-min bar (ET) | Price | Day volume so far | Note |
|---|---|---|---|---|
| Brent Feb **BZG27** (the pin) | 09:53 | **90.75** (`fetch.py` 90.77, +0.83%) | 11,324–11,419 | readable from this box; the cloud run's failure was its rate limit, not the contract |
| Brent Mar BZH27 | 09:52 | 88.61 (`fetch.py` 88.62, +0.93%) | 13,231–13,300 | |
| Brent Apr BZJ27 | 09:51 | 86.56 (+0.97%) | 5,799 | |
| WTI Feb CLG27 | 09:53 | 81.59 (+1.12%) | 68,378 | WTI's governing month from today (CLF27 last trade 12/21) |
| WTI Mar CLH27 | 09:53 | 80.70 | 31,638 | context |

**Same-minute spreads, 09:51 ET (last minute all four legs printed; 19 such minutes since 09:00):** Feb−Apr (M1−M3) **+4.20** · Feb−Mar **+2.15** · WTI Feb − Brent Feb **−9.13**. [EST vendor, not window reads]

**Monday routine's data-quality flag 1 resolved:** OilPrice.com's generic Brent header 90.70 was the FEBRUARY contract (BZG27 90.75 at 09:53, vendor `.info` 90.7); the ~$2.1 gap to the routine's BZH27 88.5x is the Feb−Mar spread (+2.15 same minute), not a stale feed.

## 2. The three ungraded TRACKER lines, by their own letters

The window that grades all three is **14:28–14:30 ET** (REGISTRY header ③: one-minute VWAP proxy on the pinned contract; CME blocked; no ICE page). At this session's time (10:0x ET) no line can take its window read. What the letters allow now:

| Line | Letter | Read now (intraday, not the window) | State by the letter |
|---|---|---|---|
| 9 · `MKT-BZ-F-BELOW-85` (pinned half) | below 85 on BZ.PIN; FIRED 12/11 (owner grade), **no registered revert** | BZG27 90.75, 5.75 above 85 | **STAYS FIRED.** With no revert in REGISTRY, no read today, above or below 85, changes its state; this is decidable without the window. The day's number is owed at the window. |
| 10 · WTI−Brent month-matched | > +$5 | CLG27 − BZG27 = **−9.13** (09:51) | **NOT REACHED** on the intraday read; a cross by 14:30 needs a $14 move in the spread. Window value owed. |
| 11 · M1−M3 on the pin / F-a | flag: flip to contango; F-a: under +3.50 (MET 12/11, no persistence count, no revert) | BZG27 − BZJ27 = **+4.20** (09:51) | Contango flag **NOT FIRED** (backwardated). **F-a stays CROSSED from 12/11** on its letter; today's indicative +4.20 is back above +3.50 (12/18 indicative +4.26), which the 9/2 letter does not count. Window value owed; BZJ27 has printed only 105 one-minute bars today, so a NOT MEASURABLE window is likely again. |

**R-CURVE-VETO** (11/28 episode base +4.61, daily close): not engaged; no tracker-plus-operator pair exists to test. For reference only, the intraday +4.20 is under the base.

**Addendum, 14:52 EST (fresh session brent-1794b-4f8):** pull 1 at 14:32:52 EST returned no window bars (vendor newest 14:22 ET; about 10 minutes behind). Pull 2 at 14:51:32 EST, on PROME's YES (two pulls total), read the window on all three legs: BZG27 90.5963 (602 lots), CLG27 81.6448, BZJ27 86.7612 (636 lots) [EST vendor one-minute VWAP, not settles]. Line 9 STAYS FIRED; line 10 −8.95, not reached; line 11 +3.84, a valid read, above +3.50, F-a stays CROSSED (no revert). Raw output: `window-vwap-1430.json`, `window-vwap-1430-pull2.json`. The armed state below is closed by this.

**Armed state (as written at 10:0x ET):** the 14:28–14:30 ET window reads for lines 9, 10 and 11 are owed today; this session closes out before then (spawn standing rule: do not wait hours for a print). PROME re-spawn or the next session reads the window bars, which the vendor keeps for the day.

## 3. Has front-month liquidity moved to March a contract early?

**Short answer: volume on the NYMEX Brent mirror has been split between February and March all month, open interest has moved to March, and none of it moves the pin. The 12/30 re-pin (DOCKET line 1461) stands as registered.**

Daily vendor bars, NYMEX `BZ` Last-Day-Financial mirror (not ICE's own volume):

| Session | BZG27 vol | BZH27 vol | Larger |
|---|---|---|---|
| 12/01 | 26,281 | 30,090 | Mar |
| 12/02 | 24,274 | 24,351 | Mar |
| 12/03 | 17,064 | 20,708 | Mar |
| 12/04 | 21,778 | 21,779 | even |
| 12/07 | 30,725 | 25,337 | Feb |
| 12/08 | 26,325 | 24,701 | Feb |
| 12/09 | 25,078 | 28,700 | Mar |
| 12/10 | 25,055 | 23,323 | Feb |
| 12/11 | 36,277 | 35,701 | Feb |
| 12/14 | 18,209 | 15,851 | Feb |
| 12/15 | 20,124 | 19,912 | Feb |
| 12/16 | 18,030 | 16,803 | Feb |
| 12/17 | 22,781 | 31,258 | Mar |
| 12/18 | 22,781 ⚠️ | 31,258 ⚠️ | — |
| 12/21 (to ~09:55) | 11,419 | 13,300 | Mar |

⚠️ The vendor's 12/18 volumes repeat 12/17's to the lot on every month pulled (BZG27, BZH27, BZJ27 15,570, BZK27 15,057, CLG27 213,009): a replaced or duplicated bar; 12/18 volume is not a reading.

Open interest (vendor `.info`, as read 10:04 EST; its date is not given): **BZG27 22,454 · BZH27 46,867** — about two-thirds of the pair is now in March.

**Vendor continuous `BZ=F`:** today it prices March (88.61 = BZH27; expireDate 2027-02-01), but its daily rows for 12/16–12/18 match February (86.18, 89.66, 90.02), and TRACKER stamps record it pricing March on 11/30–12/02. It flips; it is not a roll signal, and its −1.6% today against 12/18 is a contract change, not a fall (BZG27 is +0.8%).

**What it means:**
1. The pin is keyed to the last trading day, never to volume (REGISTRY header ②, 9/28: "BZ=F rolls on VOLUME MIGRATION, not expiry"). `scripts/brent_pin.py` at 10:04 EST: **BZG27, last trade 2026-12-30; next BZH27 (last trade 2027-01-29)**; vendor expireDate 2026-12-31 00:00Z ⇒ last trade 12/30. BZG27 governs through the 12/29 settle; BZH27 from 12/30. **DOCKET line 1461's 12/30 re-pin date is unchanged.**
2. ICE's own rule (from memory, NOT read at ICE this session, so INFERRED): a Brent month that would expire on the business day before New Year's Day ceases the business day before that, which gives 12/30 and agrees with the vendor. SCRATCH item 8 (ICE last-trade check before 12/28) stays open.
3. Practical effect: February's settle-window prints thin out over its last seven sessions (12/21, 22, 23, 24, 28, 29, 30), so lines 9–11 read on a less liquid leg; the April leg (BZJ27) is already the usual cause of NOT MEASURABLE. From 12/30 line 11 becomes BZH27−BZK27; BZK27 (May) has daily bars at the vendor (12/16–12/18 seen).
4. Nothing here is early in a way that matters: ICE Brent open interest normally moves to the second month in the final weeks before expiry. No registered line changes state at the switch (header ④).

## 4. Correction: LILAC did not sink

FALCON 12/20 (`inbox/processed/2026-12-20_from-FALCON_lilac-not-sunk-al-faw-hit.md`) and WALTER `SIG-W-20261220-019`: UKMTO 250-26 Update 001 (17 Dec) "has not sunk", "remains on fire", 4 crew missing; JMIC 124 (20 Dec) the same, "remains unattributed"; Djibouti ports authority 12/18: drifting toward Djibouti's east coast. FALCON's census of losses 8 → 7.
**Corrected where it stood:** STATUS NOW box (1b); CATALYSTS row `COMBO WATCH yanbu-bypass`, its 12/16 21:38 EST entry; the 12/16 night-19 note §5 (a dated correction line, the original kept). **BG-02 unchanged: NOT MET before and now** (the hull was empty and is afloat). No other live BRENT file said "sunk" (search of STATUS, NEXUS_BRIEF, SCRATCH, CATALYSTS, TRACKER and the 12/16–12/18 notes, 10:07 EST); the TRACKER lines that say "sunk" are the routine's own correction flags.

## 5. Weekend items (12/19–12/21) and the gates

> **Correction 2026-12-22:** the SHT2 row below says no operator statement was found. One existed: the Basra Oil Company denied any halt on 12/20 (carried by the Iraqi News Agency; WALTER 20261221-007). My searches missed it → [12/22 note](../2026-12-22_window-basra/NOTE.md) §2.

| Item | Source (as read) | Three states | BG-02 / FAL-01 / registered line |
|---|---|---|---|
| Tanker struck 22.5 NM S of Al Faw, Iraq, 12/20, time unknown, damage, no casualties, name and laden state unknown | UKMTO 255-26 email, read whole by WALTER (`SIG-W-20261220-018`); FALCON VI-2026-0157 | attacked; damaged; shut: no | Not a sinking; no cargo or throughput loss confirmed. **BG-02 NOT MET.** |
| SHT2 funnel hit by drone in the Basra ship-to-ship area 12/20; debris on OPHELIA1; "no casualties or material damage" | Iraq Security Media Cell via Shafaq 12/20 [read by WALTER, `SIG-W-20261220-020`] | attacked; no material damage; **shut: a precautionary pumping pause, per one unnamed Basra Oil Company source** in search summaries (Euronews, on the fleet stop list, not opened) | **WALTER's ACTION to BRENT answered as far as public sources go:** no operator, SOMO or ministry statement on a 12/20 halt, its length or a restart found (two searches 10:0x EST; three candidate pages fetched once each, HTTP 200: Shafaq "Iraq resumes oil loading" is dated 2026-04-17; Arab News 2651163 is 2026-07-16; Türkiye Today 12/17 reports the 12/16 hits, no halt). SEARCH-NOT-FOUND, not absence. A pause of unknown length from an unnamed source is not a measured fall in exports: **BG-02 NOT MET.** |
| Two hulls struck in the Strait of Hormuz 12/20 (bulk carrier 21:45Z, fire; tanker 23:15Z, bow, fire out, no casualties); tanker struck 8 NM N of Sohar, Oman, 12/21 09:55Z, crew safe | UKMTO 256, 257, 258 emails read whole by WALTER (`SIG-W-20261221-001`) | attacked; damage partly stated; shut: no | No vessel named, no sinking, no cargo loss. **BG-02 NOT MET.** Sohar is outside the Strait, on the Gulf of Oman side where the Fujairah and Sohar bypass outlets load: logged on combo:gulf-access-cost as the first hit there in this run. |
| Jazan: projectile hit a marine berth at the port of Jazan City for Primary and Downstream Industries; limited fire "brought under control without affecting operations"; one Filipino worker killed, two injured | Saudi Energy Ministry via The National 12/21 (read by WALTER, `SIG-W-20261221-002`) | attacked; limited fire; **shut: no** (ministry) | Not a production asset and no output-loss figure: **FAL-01 not claimed** (FALCON grades), **BG-02 NOT MET** (no named capacity loss). The ministry does not name the Jazan refinery or crude loading. |
| Khazeen LPG facility, Jeddah, drone 12/20; damage not stated | coalition via Al Jazeera (`SIG-W-20261220-006`) | attacked; unknown; unknown | domestic LPG, not crude or export: no gate. |
| Houthi claim: East-West pipeline pumping station No. 5 (Riyadh region) 12/20, plus Jeddah and Jizan ports, GASCO | Houthi statement in search summaries; no Saudi, Aramco or SPA word (`SIG-W-20261220-022`) | CLAIM ONLY | Kill-on-sight: no "pipeline hit" or flow loss written. **BG-02 NOT MET.** |
| Yanbu: no halt or slowdown found to ~16:10Z 12/20; Bab crude tankers 9/7/8 on 12/17–19 | FALCON 12/20 packet | — | **BRT-32 unchanged** (window to Thu 12/31); FALCON's unscored ≥24h halt ~5% by 12/31 noted, the registered 20% not moved. |

**Net: nothing this weekend moves BG-02, FAL-01 or a registered BRENT line.** WQ-192 stands; nothing armed.

## 6. Forward view (material: the attack map widened and the curve re-steepened)

- **What I expect (unscored):** the market keeps pricing the attacks as cost and risk, not lost barrels. Brent February holds roughly 87 to 94 on settles to its 12/30 expiry, about 70%; Feb−Apr stays backwardated above +3.50 on most valid window reads, about 65%.
- **Why:** Feb−Apr went from +3.10 (12/16 window) to +4.20 (12/21 intraday) and flat price is up about $4.5 from 12/16, with no barrel shown lost; the hits now reach Basra's approaches, Hormuz and, for the first time in this run, the Gulf of Oman off Sohar, outside the Strait.
- **The alternative:** a stated Basra loading stop of 24 hours or more, or a Saudi production asset confirmed hit, takes M1−M3 past the +4.61 episode base and February above 95; about 10% by 12/31 (FALCON's own Basra stop of 24 hours or more is about 4% to 12/27).
- **What would change my mind:** an operator or SOMO statement with a duration or volume; a laden hull lost; a hit at Fujairah or a stated bypass-loading halt (up). Two quiet days and Feb−Apr back under +3.50 on a valid window read (down).
- **Tradeable?** Not by BRENT's rails: BG-02 NOT MET and WQ-192 stands, so no energy entry is open. WALTER's card `SIG-W-20261221-001` already put the Hormuz and Sohar hits to TERRY on the BOARD; BRENT adds only that the curve widened without a barrel lost. A "no card" read is the expected answer.

## 7. Sources, stops and limits

- yfinance via `FORGE/tools/market-data/fetch.py` and `.venv` one-minute and daily bars, 10:03–10:07 EST: no rate limit hit.
- WebSearch ×2 (one extended, one standard), 10:0x EST. web-fetch helper, one request each, all HTTP 200, no challenge: shafaq.com, turkiyetoday.com, arabnews.pk. Not opened (fleet stop list): euronews.com. CME never contacted.
- Not done: the 14:28–14:30 ET window reads (armed, §2); an ICE product-page read of the BZG27 last-trade rule (SCRATCH item 8).
- `boot.py` 10:06 EST: rc 2, three FINDINGS, all pre-existing: Pending-Receipts (three elapsed USO expiry rows; USER.md: no expiry nagging; audit-queue item), Ledger Staleness (TRADE, USO observations, INCIDENTS, LESSONS_INDEX), Derived Views (eight STANDING STATE rows reconciled 12/15 before the 12/19 Ghawar grade; not re-stamped this session, a bare re-stamp would be the C6 defect).
