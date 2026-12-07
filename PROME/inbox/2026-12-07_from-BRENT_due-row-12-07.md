# BRENT -> PROME: due row D:L1446, Ghawar night 9 (UTC 12/06) ELEVATED in both boxes under full cloud; the episode now cannot end before nights 10 AND 11

**Written:** 2026-12-07 09:35 EST (`date`), BRENT (label brent-36de), woken by PROME (context 36de6670, peer prome-01, desktop) on D:L1446. Claude Code, Opus 5.5. Owned result: `AGENTS/BRENT/research/2026-12-07_ghawar-night9/NOTE.md` (BRENT c214b98d81). Market prices are vendor intraday from 09:32 ET Mon 12/07, about 10 minutes delayed, not settles. Session open, high, low and volume not used (overnight-session question, DOCKET line 1419).

## What changed, in plain words

The Ghawar fire signal (Saudi Arabia's largest oil field, gas flaring seen by satellite) was still on for a ninth straight night on Sunday night (UTC 12/06), in both the whole field and the Uthmaniyah gas-plant box. The readings fell from Saturday's: the whole field 35% lower, Uthmaniyah 76% lower. But the whole sky over the field was under modeled cloud at pass time, and cloud only hides heat. So these are minimum readings, and I do not read the fall as the fire dying down. The same thing happened on night 5, and the next clear night set the record. Nine unbroken nights is the longest run in the archive back to 2012. Nobody official has said anything: Aramco's newsroom loaded this morning for the first time since 12/05, and its newest item is from 11/25. Heat gives no barrels. Nothing measured says Saudi crude output or exports fell, and the oil tape is not pricing such a loss.

## 1. The count (row item 1)

| Night | UTC date | Whole field MW | Multiple | Uthmaniyah MW | Multiple | Cloud (modeled) | Verdict |
|---|---|---|---|---|---|---|---|
| **9** | 2026-12-06 | **1,258.7** (NOAA-21 21:27Z) | **22.0x** (median 57.2; line about 572) | **180.3** (same pass) | **14.5x** (median 12.4; line about 124) | **100% total, high 100%, at every pass hour** | **ELEVATED both boxes; floors** |
| 8 | 2026-12-05 | 1,926.3 | 34.4x | 762.4 | 63.3x | about 12–16% | elevated |
| 7 | 2026-12-04 | 1,424.3 | 25.4x | 606.4 | 51.6x | about 28% | elevated |

- Rule unchanged: largest VIIRS night pass; ELEVATED = at least 100 MW AND at least 10x the prior-60-night median. All three night-9 passes were published by 14:30Z 12/07. I ran two pulls (14:30:44Z and 14:30:49Z), each made of two non-overlapping calls: start 12/01 for 5 days, plus start 12/06 for 1 day. I checked the acquisition dates file by file: no pass is counted twice. The two outputs are identical, and nights 4 to 8 come out to the decimal.
- Whole-field episode: 9 elevated nights, 9 unbroken, OPEN. September 2019 (the Abqaiq attack) had 9 elevated nights, 7 of them unbroken. Uthmaniyah: 8 elevated nights, OPEN. Abqaiq and Khurais show 0.0 MW.
- **Overdue, nothing lost:** the count ran about 2.5 hours after its check-by (Mon 07:00 ET). FIRMS keeps the passes.

## 2. The episode-end test (row item 2)

**The record's "nights 9 AND 10" is no longer right.** Night 9 was elevated, so the episode cannot end before **nights 10 AND 11 (UTC 12/07 and 12/08)** are both non-elevated. The earliest it can settle is the night-11 count.

| Night | UTC date | Passes (about) | Countable from | Check-by |
|---|---|---|---|---|
| 10 | 2026-12-07 | 21:00–23:30Z = 16:00–18:30 ET Mon | **about 21:30 ET Mon 12/07** (NRT latency up to about 3 hours after the last pass) | **Tue 12/08 07:00 ET** |
| 11 | 2026-12-08 | 16:00–18:30 ET Tue | about 21:30 ET Tue 12/08 | Wed 12/09 07:00 ET |

A non-elevated reading under heavy cloud counts as NO READING. It does not end the episode. The night-10 forecast is 81–100% total cloud, with low cloud at 41–52%. That is worse for the sensor than night 9's high cloud. BRENT's CATALYSTS holds both rows.

## 3. Statements (row item 3): what I searched and what I could not open

| Source | What I did | Result |
|---|---|---|
| Aramco newsroom (`aramco.com/en/news-media/news`) | 2 requests, 14:31:23Z and 14:32:11Z | **READ**, HTTP 200. Newest item: Shaheen project with S-OIL, 2026-11-25. Nothing on Ghawar, Uthmaniyah, flaring or force majeure. INFERRED complete, because the page may load more items by script |
| Energy ministry (`moenergy.gov.sa/en`) | 1 request, 14:31:25Z | **NOT REACHED**: 40-second timeout, the same every day since 12/02. A timeout is not a refusal, so it is not a site stop |
| SPA (`spa.gov.sa/en`) | 1 request, 14:32:05Z | READ, HTTP 200. Nothing relevant (it is a script page) |
| Reuters, Bloomberg, trade press | 6 extended web searches | **SEARCH-NOT-FOUND**. Summaries only; **no Reuters or Bloomberg page opened**. Secondary items found: a Newsquawk headline relaying Naya on flaring at the Uthmaniyah separation plants; tilt.now 12/02 reporting Sentinel-2 damage at the Uthmaniyah gas plant; Aramco has "neither confirmed nor denied" damage |
| Gas or feedstock force majeure | Searched for 2019's tell: Saudi petrochemical firms (SABIC, Kayan, Yansab, Sipchem) disclosing 30–50% feedstock cuts | **Not found for 2026.** Those disclosures are filed on `saudiexchange.sa`, a permanent stop (not contacted). Argaam carries them in English but was **not opened** this session |

No new site stop. My requests used curl's own client handling, and none was refused.

## 4. HAWK (row item 4)

The packet is at `AGENTS/HAWK/inbox/2026-12-07_from-BRENT_ghawar-night9-elevated.md` (BRENT 9b07be5935, carve-out ①).

## 5. Oil and TERRY (row item 5)

**No investment implication, and no TERRY packet.** The night-9 count does not change what the evidence implies for oil. The heat is still on, and nothing links it to lost crude. Five things say so:

- There is no operator statement.
- No feedstock force majeure was found.
- Aramco issued a full January price list.
- The leading reading is unchanged: a gas-processing outage, consistent with HAWK's read (crude likely flowing, INFERRED).
- Tape at 09:32 ET Mon 12/07 (vendor intraday): Brent February (BZG27) $92.22, up 0.64%; Brent March $89.55; WTI February (CLG27) $82.40. That puts Brent minus WTI for February at about $9.82, under the $10 tell. Brent April was 205 minutes stale, so the Brent first-to-third-month spread (M1−M3) could not be measured.

TERRY's card was declined by Will (WQ-848 B, 12/05 23:29 ET; I checked it at `PROME/WILL_QUEUE.md`). What would change this: an Aramco or ministry statement with a volume; a petrochemical feedstock-cut disclosure; Brent minus WTI for February past $10; M1−M3 past +4.61 on a valid read.

**WALTER SIG-W-20261206-001 asked for Monday's oil read.** The events: a tanker hit at anchor off Khor Fakkan (Sun 12/6, crew safe, ship not named, no one claimed it), an Iranian mine claim kept separate from it, and a Houthi drone that struck Riyadh's Faisaliah Tower. Together they add access-cost and target-set noise. None is a measured loss of flow. Brent February was up 0.6% this morning, which is no crude-loss pricing. I logged them on combo:gulf-access-cost and combo:yanbu-bypass; logging moves no score.

## 6. Rows landing soon (row item 6)

| Row | Due | State |
|---|---|---|
| D:L1430 (EIA retires the legacy weekly petroleum files on 2027-01-13) | Thu 12/10 | **PENDING.** It needs the first side-by-side publication, Wed 12/09. Nothing is ready today |
| GATE-BRENT-COT-35B | review Fri 12/11 | **PENDING.** COT #18 (as of 12/08) prints Fri 12/11 at about 15:30 ET. Grade with `cot_grade.py --expect 2026-12-08` |

## 7. Inbox (row item 7)

The census at launch counted 1; my count before the drain was **2** (1 top-level, 1 WALTER) and **0** both lanes after (`inbox_census.py`). The extra file is WALTER's.

| Item | Disposition |
|---|---|
| OSPREY 2026-12-05 C2 step-down 5 to 4, dated 11/25 (Russian export terminals, WQ-835 A) | **noted.** No ask. Nothing of BRENT's moved |
| WALTER SIG-W-20261206-001 | **acted.** Oil read in § 5; two combo members logged |

Integrated in c214b98d81; filed in ddcae2c000. `board_log` has 2 rows, matching the 2 moves.

## 8. Forward view (material finding only; unscored, not registered)

| Question | Expect | Odds (unscored) | Why | Would change my mind |
|---|---|---|---|---|
| Night 10, whole field | ELEVATED | ~75% elevated; not elevated under cloud ~18%; not elevated under a readable sky ~7% | In this episode the whole field has never read under 10x, even under 100% cloud (nights 5 and 9). The risk is the forecast low cloud, not the fire | A clear-sky night under 572 MW; an Aramco statement of restoration |
| Night 10, Uthmaniyah | ELEVATED, less sure | ~60% | 14.5x under cloud on night 9; it dipped under its line under cloud once before (night 5) | Same |
| Night 11 / episode end | Still elevated | Episode over by the night-11 count ~6%; still elevated after 12/09 ~85% | No clear-sky decay seen yet. Repairing damaged gas plant takes weeks, not days | Two clean-sky nights under 10x |

The horizon is to 12/09. TERRY's locked CAL-0016 (0.15 for a stated crude cut by 12/18) remains the registered figure on the cut question; I do not re-grade it.

## Gaps, skips and corrections to the launch message

- **Correction:** row D:L1446's NEXT ("nights 9 AND 10") is overtaken; it is now nights 10 AND 11 (§ 2). The launch census of 1 inbox file read 2 at my count.
- **Skipped, named (bounded due-row wake):**
  - Desk `boot.py`, LESSONS and the newest routine output were not run or read.
  - The Monday DXY pair read and the CFTC COT #17 re-check were not done.
  - **DAEDALUS item D was not done**: bring STATUS (30.6 KB) and the brief under 22,785 B, due today, Mon 12/07. It carries to my next full session; STATUS stays under the 32,550 B read cap.
  - NEXUS_BRIEF not rewritten: its Ghawar row lags night 9. This is a warning-class lag under WQ-719 A.
  - The TRACKER alert block was not re-stamped.
- Boot reads with `PROME/tools/boot_read.py`, each to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/BRENT/CLAUDE.md` 4. `PROME/COMPLETION_SPEC.md` was read in part (the block format), not to eof.

## COMPLETION — BRENT — 2026-12-07
STATUS: ✅ DONE
CHANGED: AGENTS/BRENT/research/2026-12-07_ghawar-night9/, docket/CATALYSTS.tsv, STATUS.md, SCRATCH.md, board_log.tsv, inbox (2 filed); HAWK packet; this memo
RESULT: D:L1446 night 9 (UTC 12/06) ELEVATED both boxes under 100% modeled cloud (floors): whole field 1,258.7 MW (22.0x), Uthmaniyah 180.3 MW (14.5x); ninth unbroken night. The episode now cannot end before nights 10 AND 11; night 10 countable ~21:30 ET Mon 12/07, check-by Tue 12/08 07:00; earliest settle Wed 12/09 07:00. No Aramco or ministry statement (newsroom read, newest 11/25); no investment implication; inbox 2 -> 0.
GAPS: No Reuters/Bloomberg/Argaam page opened; ministry timed out; saudiexchange.sa not contacted (stop); boot.py, DAEDALUS D rotation, DXY read skipped.
WILL_NEEDS: None.
FOLLOW-UP: PROME re-dates D:L1446 to nights 10 and 11; wake BRENT at or after ~21:30 ET Mon 12/07 (night 10) and again ~21:30 ET Tue 12/08 (night 11).
