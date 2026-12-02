# SAM evening read — Wed 2026-12-02 (written from 16:59 ET, `date`)

Will-launched SAM window (PROME prome-99 brief `inbox/2026-12-02_from-PROME_session-brief-evening.md`, Will's word 16:51 ET). Claude Code, Opus 5.5. Research only, $0.

## 1. The 160 intervention leg after today

| Item | Reading | Source and limit |
|---|---|---|
| Last COMPLETED session (SAM basis, WQ-162) | **12/1 close ≈160.715, H 160.896** (graded 19:01 ET 12/1) | `../2026-12-01_usdjpy160/GRADE_160_20261201.md` |
| 12/2 London session, IN PROGRESS (completes 00:00 London = 19:00 ET) | 22 hourly bars pulled 16:56 ET: **H 161.478** (11:00 London bar = 06:00 ET), L 160.415 (04:00 London bar), last bar C 160.850 (21:00 London) | Own yfinance `USDJPY=X` 1h pull. **Not a grade**: a live bar is not a session. TOUCH is already certain for 12/2; CLOSE needs the 19:00 ET completion (price would have to fall about 0.85 yen in two hours to close under 160) |
| Vendor live print | USDJPY=X **160.82** at 21:54:31Z (16:54 ET) | boot.py `regularMarketPrice`; not a session |
| Press-reported high | 161.47, "four-month high" | Star-Advertiser search summary (page refused, HTTP 403); own bars agree at 161.478 |
| Speed | 12/2 session range so far **1.063 yen** (≈0.66%); largest one-hour fall 0.62 yen in the 13:00 London bar (08:00–09:00 ET; 161.419 → low 160.800) | Own bars. Cause of the 08:00 ET drop **not found** (no rate-check report, no official remark found in English search; US ADP is 08:15 ET on Wednesdays, not checked). Fast-move bar (1.5–2% a day) not fired |
| Katayama, Wed 12/2 | "Our stance remains unchanged. We will take decisive action if the situation demands it" (FXStreet 01:17 GMT); FXStreet analysis 13:55 GMT: stance "remained unchanged", ready for "decisive action" if necessary | FXStreet pages read. **Venue not stated**. No "rate check", "one-sided", "excessive", "speculative" or "all options" in any official's words; no US Treasury reference in her words |
| Mimura (vice minister for international affairs) | **No remark dated 12/1 or 12/2 found**; last found 11/12 "too rapid" | Search only (absence = not found) |
| Rate check or operation | **None reported** 12/1–12/2 (searches above; WALTER lane cards 005, 007) | MOF's official total for 11/27–12/28 is due about 12/30 |

### Where "decisive action" sits on 2026's own ladder

| Date | Words (REPORTED) | What followed |
|---|---|---|
| 4/24 | Katayama: can take "decisive, strong measures" against speculative moves, USD/JPY near 160 (Reuters via search summary, Japanese) | — |
| 4/30 | Katayama: "the time to take decisive action is approaching"; Mimura: "this is the last evacuation warning" (Reuters / Newsweek Japan via search summary) | MOF window 4/28–5/27: **¥11,734.9B** yen-buying (MOF, PRIMARY, `STATUS_REFERENCE.md`) |
| 7/30–8/3 | (operations at about 164) | ¥15,399.3B, joint with the US on 7/31 (MOF; FRBNY Q3) |
| 11/13 | "one-sided, rapid moves … close coordination with the US Treasury" (MOF transcript, primary) | ¥0 in 10/29–11/26 (MOF, PRIMARY) |
| **12/2** | **"stance unchanged … decisive action if the situation demands it"** | — |

**SAM grade of the wording:** a step up from 11/13 ("respond appropriately") to the **4/24 rung** ("decisive"), framed as a repeat ("stance unchanged"), not the **4/30 rung** ("the time is approaching" plus Mimura's "last warning"), which is the rung that preceded the April–May operation. Words, not an operation; the leg stays **LIVE, not FIRED**.

**What would count as the next step (any one):** Mimura or Katayama saying the timing is approaching or giving a "last warning"; a **reported rate check** (dealers asked for quotes by MOF/BOJ); "excessive" or "speculative" in an official's own words; a one-hour yen jump of about 2 yen or more without a data release (the 4/30 and 7/30 signatures); then MOF's total (about 12/30) or a BOJ current-account forecast miss.

## 2. Bank of Japan December

| Read | Value | Clock |
|---|---|---|
| Totan meeting OIS, reviewed and ingested this session | **Dec 95%** (OIS 1.4663, diff 0.2386 on base 1.2277); Jan 8%; Mar 57%; Apr 25%; Jun 29%; cumulative Jun 2.14 hikes | 12/2 15:15 JST, SHA `398468fb…`; arithmetic chain checked (each OIS step = difference within 0.0001) |
| Prior Totan | Dec 87% (11/30 15:15 JST) | ⚠️ the chart posted 12/1 was never reviewed and is now superseded: one vintage missing |
| Prediction venues (ORACLE's read, not SAM's) | Polymarket 96.0, Kalshi 95 | ORACLE 11/30 22:46Z, thin (a few thousand dollars); no newer ORACLE read |
| SAM | **~85% hike to 1.5% (unscored; from ~80%)** | Drivers: (a) Totan rose 8 points in two sessions to 95 with no BOJ walk-back; (b) USD/JPY at 161 makes a hold costlier for the BOJ (a hold invites a 162–164 test and forces MOF's hand), and the BOJ cited the yen in 2025–26 timing; (c) Maeda (former BOJ executive, Reuters 11/30): hike "barring a severe stock market pullback". Bloomberg 12/1 sourcing story body still **not read** |
| Gap to pricing | SAM ~10 points under Totan | A hold is now the surprise; most of the hike is in the price |

## 3. Forward view to 12/18 (unscored; SAM's judgement, no registered row)

| Path | SAM odds | What it looks like |
|---|---|---|
| **A. Hike to 1.5% on 12/18, no MOF operation before it** | **~70%** | USD/JPY holds roughly 159–162; the hike is priced, so the yen gain on the day depends on guidance (a 0.25% "every few months" pace per Tamura 11/26 is also roughly priced: Mar 57%). Tokyo keeps talking and waits for the BOJ |
| **B. MOF operation before 12/18** | **~15%** | Needs a fast leg (162+ inside a session or two, or a 2-yen hour). An operation now would land on a crowd already long yen (CFTC 11/24 net +139,718), so it bites less than April or July, and Tokyo would rather let the BOJ move first |
| **C. BOJ holds** | **~15%** | USD/JPY 162–164 quickly; MOF operation becomes likely (SAM: about 60% within two weeks of a hold); the long-yen speculative stock is squeezed first. A two-way yen shock in a fortnight: a volatility event, not a short-yen carry unwind |

(The three sum to 100. Path B is mostly followed by a hike anyway, so the hike total is about 85%.)

**Main alternative to the central view:** a global equity drawdown before 12/18 (Maeda's caveat; VIX closed 28.29 on 11/25) that makes the BOJ wait to January, with the yen then falling through 162 into MOF's hands.

**What would change SAM's mind:** a Nikkei/Jiji pre-meeting leak (they usually come in the week before) → hike odds up to ~95%; Tankan 12/14 weak on large-manufacturer outlook, or a 5%+ equity fall → hike odds down to ~65%; a reported rate check or "last warning" → operation-before-12/18 odds up to ~40%; a completed close back under 160 → leg dormant.

**US transmission note (for LIQUID, unchanged mechanism):** Japan's reserve deposits were $150.7B at 10/31 (MOF), about 1.6× the July–August operation at today's rate, so a first operation need not sell Treasuries; the July–August episode coincided with an $87.8B fall in reserve securities (a hypothesis, not identified UST sales).

## 4. LNG carrier MT Glasgow (WALTER card 028): what it means for Japan

- **Physical supply: small.** Japan's LNG comes mostly from Australia, Malaysia, the US and Russia. Qatar and the UAE supplied about 15% of LNG to Japan, Korea, Taiwan and Singapore together in 2025 (OIES March 2026 comment, secondary via search) and Qatar 4.4% of Japan's 2024 deliveries (S&P Global citing MOF data, secondary). Japan's October LNG imports were 4,273 kt, −26.1% y/y (Customs, SAM's trade read): demand is soft.
- **Price channel: JKM spot** (JKM was about $30 on 11/23 and $28.07 on 11/26 per secondary summaries; **no 12/2 JKM read**). Most Japanese term LNG is oil-indexed, so crude matters more to Japan's bill than one LNG hull. Hormuz is already largely shut to Qatari exports (QatarEnergy force majeure since 3/4, secondary).
- **For the yen:** a second-order trade-balance input, smaller than oil (Middle East = 79.6% of October crude volume). No SAM line moves. FALCON grades the hull.

## 5. SAM-33 (no BOJ emergency capping) — December operations audit at the record

`ope20261202.xlsx` (BOJ, read 17:0x ET): ≤1Y ¥100.0B offered (bids 462.2, accepted 100.2) · **10–25Y ¥85.0B** (bids 404.8, accepted 85.0) · **25Y+ ¥75.0B** (bids 261.7, accepted 75.1). Each matches the `mpr261130a.pdf` date and the plan size. 11/30 and 12/1: securities lending only, plus a $4M dollar operation and its collateral lending on 12/1. **No fixed-rate, unscheduled or enlarged purchase. Falsifier un-fired through 12/2.** MOF 30Y 3.937% (12/1), under 4.0.

## 6. What was not done

- 12/2 session grade: pending the 19:00 ET completion.
- Bloomberg 12/1 BOJ-officials story: body not read (no reachable copy found).
- JKM 12/2 level: not read. CFTC as of 12/1: not yet published.
- Rate differential US leg failed at boot (HTTPError); no verdict.
- Sites refused this machine: staradvertiser.com (403), japantimes.co.jp (402 paywall), archyde.com (403). Other sources used; identification unchanged.
