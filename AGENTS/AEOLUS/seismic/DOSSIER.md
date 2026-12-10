# AEOLUS · SEISMIC — baseline dossier

**First read: 2026-08-13** (folder created same day). **Status: 🟡 event-triggered watch — no trigger fired by AEOLUS; S-5 letter met on 2026-12-08 (Kilauea), awaiting AEOLUS grade.**

> **Last real data refresh: 2026-12-10**  ·  **Gap scan 10/29→12/10** (worker; full report `RUN_REPORT.md`)

---

## 🟠 GAP SCAN 2026-10-29 → 2026-12-10 (worker observation, pulled 2026-12-10 16:51 ET; AEOLUS grades)

**Current state: one trigger's LETTER is met NOW (S-5, Kilauea). Nothing else met. The worker fires nothing.**

| Trigger | Gap result | Letter |
|---|---|---|
| **S-5** | **Kilauea ADVISORY/YELLOW -> WATCH/ORANGE on 2026-12-08 23:43:35Z** (`codeChangeDate`), NVEWS **Very High Threat**, still WATCH/ORANGE at the 2026-12-10 notice (alertDate 20:01:19). HVO: precursory activity for episode 58 began Dec 8, episode likely Dec 10-12. GVP weekly (to 12/1) still had Advisory/Yellow, consistent with a change on 12/8. | **BOTH LEGS MET NOW (current, not historical)** - not fired by worker. WQ-731: alert-only events are log-only for the promotion count. |
| S-2 | FDSN 10/29-12/10: M6.0+ = 19, **M7.0+ = 1**: M7.4 295 km ESE of Attu Station, Alaska 11/30 (PAGER green, tsunami=1 flag only, remote Aleutians). PAGER red/orange = 0. Largest others M6.8 (Nueva Palestina Mexico 11/30, depth 139 km, green; Timor-Leste 11/21, green). Side note: M5.01 Manhattan Beach CA 11/28 (LA area, green, below any threshold). | not met (OR table reading; no insured estimate in pulled sources) |
| S-1 | GVP RSS HTTP 200 this time (edition 12/2, week 11/26-12/2): new eruptive activity **Pelorus Reef, Tonga** (submarine, from 11/20; pumice rafts; aviation Yellow, maritime Red). No VEI, no stratospheric SO2 reported; no SO2 command registered. | not evidenced |
| S-3 | no closure reported in GVP; no VAAC command registered | not evidenced (instrument gap) |
| S-4 | no named energy asset in pulled USGS content; no registered instrument | not evidenced (instrument gap) |

**Coverage caveats:** (1) GVP RSS holds ONE edition, so weeks 10/29-11/25 are not visible through the registered command. (2) `volcanoApi/elevated` returns only the latest alert change, so any Kilauea WATCH episode between 10/17 and 12/8 would not show; the only evidence on that span is the prior-state field (ADVISORY/YELLOW immediately before 12/8) and GVP to 12/1. (3) The `hansApi` notice link returned `[]`; the HVO synopsis above is from the `elevated` record itself.

**Counts:** 30-day significant feed 24 (max M7.4), elevated US volcanoes 3 (Kilauea and Great Sitkin WATCH/ORANGE, Ahyi ADVISORY/YELLOW; Shishaldin no longer listed), GVP items 23. Dormancy clock (README) unchanged by the worker; AEOLUS decides whether the S-5 state matters to it.

---

> *(superseded header) **Last real data refresh: 2026-10-29**  ·  **Gap scan 9/28→10/29 run 2026-10-29 (worker; full report `RUN_REPORT.md`)***

---

## 🟡 GAP SCAN 2026-09-28 → 2026-10-29 (worker observation; AEOLUS grades)

| Trigger | Gap result | Letter |
|---|---|---|
| **S-5** | **Kilauea WATCH/ORANGE → ADVISORY/YELLOW on 2026-10-17 19:59:31Z** (`codeChangeDate`). Letter held both legs **2026-09-07 23:00:41Z → 2026-10-17 19:59:31Z = 39.87 days**. HVO 10/28: eruption paused after episode 55 (10/17); episode 56 forecast Nov 1–7. | **EXITED — not met now** (historical span recorded, not a score) |
| S-2 | FDSN 9/28–10/29: **M7.0+ = 2** — M7.7 Panama 10/09 (Panama City 207 km) · M7.0 Nagqu, Tibet 10/22 (Nagqu 191 km). Both PAGER **economic orange**, point estimates USD 369M / 414M **total economic, not insured**. PAGER red = 0. | not met on **either** reading (table OR; prose AND) |
| S-1 | **GVP RSS HTTP 403** ("Smithsonian site temporarily unavailable", 2 tries); no SO₂ pull registered | **not evidenced (gap)** |
| S-3 | no VAAC command registered; GVP down | not evidenced (gap) |
| S-4 | no named energy asset in pulled USGS content; no registered instrument | not evidenced (gap) |

**Owed #8(a) RULED 2026-11-23 (WQ-731): S-5 log-only for the promotion count; Kilauea 9/07–10/17 does not count; S-5b not approved; governing text = README § PROMOTION / KILL.** Original worker PROPOSALS of 10/29, kept as history: full text in `RUN_REPORT.md` 2026-10-29 (git history if overwritten). Headlines: **(a)** S-5 is a pure alert-state test with no consequence leg, no defined reading of the two-scale slash, and no exit/re-fire rule — proposed split into S-5a (log-only state) and S-5b (state + a dated consequence instrument). **(b)** S-2: the **OR** table is the consistent reading; the AND³ line lives in `AGENT.md` L55 and `SOURCES.md` L30 (not in README prose) and contradicts its own "M6.5 under a city … is the routable event" example.

---

> *(superseded header) **Last real data refresh: 2026-09-28**  ·  **Dark-window scan 8/27→9/28 run 2026-09-28***

---

## 🟠 DARK-WINDOW SCAN 2026-08-27 → 2026-09-28 — one trigger's LETTER met in the gap (worker observation; AEOLUS grades)

| Trigger | Gap result | Letter |
|---|---|---|
| **S-5** | **Kilauea ADVISORY/YELLOW → WATCH/ORANGE on 2026-09-07 23:00:41Z, NVEWS "Very High Threat"; still WATCH/ORANGE at 9/28 18:21Z notice** (USGS volcanoApi/elevated `codeChangeDate`). Summit-confined per HVO synopsis. | **BOTH LEGS MET — not fired by worker** |
| S-2 | USGS FDSN 8/27–9/28: **M7.0+ = 0**; M6+ = 6, all PAGER green. Only yellow+ PAGER: M5.5 Jiangyou, China 9/03, **ECONOMIC** orange (point est. $393M total, not insured) | not met |
| S-1 | GVP week 9/10–9/16: max plume 2.5 km above crater (Aira); no stratospheric-injection report | not met (partial coverage) |
| S-3 | no closure reported in GVP; **no registered VAAC command** | not evidenced (gap) |
| S-4 | no named energy asset in pulled sources; **no registered instrument** | not evidenced (gap) |

⚠️ **Coverage caveat:** GVP RSS carries ONE edition (pubDate 9/17, week 9/10–9/16); weeks 8/27–9/9 and 9/17–9/28 are not visible through the registered command.

---

> *(superseded header) **Last real data refresh: 2026-08-27**  ·  **Source + trigger audit run 2026-08-27***

## 🔴 AUDIT 2026-08-27 — sources verified, and TWO M7+ EVENTS WERE SITTING UNASSESSED

**Audited the way the charter says to — by checking the triggers and sources still RESOLVE, never by entry count.**

**All three sources return HTTP 200** (USGS significant_month.geojson · USGS volcanoApi/elevated · GVP WeeklyVolcanoRSS). **The instruments are sound.**

⚠️ **But the feed carried 13 significant events in 30 days, including two M7+ that this folder had never graded:**

| Date | Event | PAGER | S-2 verdict |
|---|---|---|---|
| **2026-08-14** | **M7.7** — 68 km NNW of Ende, **Indonesia** | YELLOW | **NOT FIRED** — low insured density, limited-impact alert, 51 felt reports, no tsunami, no insured-loss estimate located |
| **2026-08-10** | **M7.4** — San José del Palmar, **Colombia** | 🔴 **RED** | **NOT FIRED** — but on stated grounds, not asserted ones |

🔑 **The Colombia grading is the one that needed doing properly.** A **RED** PAGER alert is USGS's highest impact level, and the 8/13 dossier disposed of it in half a clause (*"both M7+ events in low-insured-density areas"*). **PAGER RED estimates FATALITIES and TOTAL ECONOMIC loss — not INSURED loss.** Colombian insurance penetration is ~2–3% of GDP, so a red economic alert does **not** imply the **>$10B insured** figure S-2 requires. **PERIL AND LOSS ARE DIFFERENT INSTRUMENTS** — the same discipline `hurricane/` and `wildfire/` carry, applied here. **If a credible insured-loss figure surfaces → REGINALD.**

🔴 **AND THE M7.7 IS THE REAL FINDING: it occurred ONE DAY AFTER the 8/13 dossier and went unassessed for 13 days.**
**`seismic/` is exempt from the #1 guard's *standing-live-read* obligation — that exemption is correct and I am not proposing to change it.** But **the exemption is from maintaining a standing read, NOT from grading a trigger-relevant event when one occurs.** Nothing in my boot sequence distinguishes those two things, so a folder whose *quiet* is expected also stays quiet when it should not be.
⇒ **Rule adopted: the seismic source audit runs whenever the folder is touched, and its FIRST question is "did any qualifying event occur since the last audit?" — not "is the dossier stale?"** Entry count still proves nothing; **an ungraded M7+ does.**

**S-1 · S-3 · S-4 · S-5: unchanged, NOT FIRED** (no VEI 5+ / stratospheric SO₂; no >48 h aviation closure; no named energy asset; Great Sitkin still WATCH/ORANGE at *High* not *Very High* threat).

---

> *(superseded header) **Last real data refresh: 2026-08-13**  ·  **Dossier written: 2026-08-13**
> *Two-clock header (PAT-044) — `scripts/ledger_staleness.py` reads the first line. **The data date, not the edit date**: a hygiene edit must NOT bump it.*
> **Observations → `seismic/workbook/SERIES.tsv`** · findings → central `workbook/KB.tsv` · synthesis → `STATUS.md`. **Flow is one-way.**
> **Feeds:** C1 · C2 · C3 · C4 (on trigger only)

> **This dossier's normal state is "nothing to report."** Absence of recent entries is the expected condition, not neglect — see `README.md`. **Audit the triggers and sources, not the entry count.**

---

## 1. BASELINE — established 8/13 so a future spike has something to be measured against

**Why record a baseline at all:** without it, the first alarming headline has no denominator, and *any* M7 reads as exceptional. **It is not** — the 30-day window below contains **two M7+ events and neither fires a trigger.**

### Significant earthquakes, past 30 days (USGS, 8/13)

| Mag | Date | Location | Trigger? |
|---|---|---|---|
| **M7.4** | 8/10 | 5 km S of San José del Palmar, **Colombia** | ❌ — Chocó region, low insured density |
| **M7.3** | 7/17 | 52 km W of Puerto Madero, **Mexico** | ❌ — offshore Chiapas |
| **M6.8** | 7/28 | **Kumamoto Region, Japan** | ⚠️ **see §2 — the one worth a look** |
| M6.4 | 7/17 | 96 km SW of Puerto Madero, Mexico | ❌ |
| M6.3 | 8/05 | south of the Kermadec Islands | ❌ — remote |
| M6.3 | 8/05 | 32 km SW of Sarangani, Philippines | ❌ |
| M6.2 | 7/14 | 32 km WSW of Sarangani, Philippines | ❌ |
| M5.8 / M5.7 | 7/28 | NW of Oula Xiuma, China | ❌ |
| M5.6 | 8/08 | 57 km WNW of Skwentna, Alaska | ❌ |
| M5.5 | 7/19 | 5 km S of Chambara, Peru | ❌ |
| M5.0 | 7/23 | 38 km SSE of Spearman, **Texas** | ❌ — but see note |

**12 significant events in 30 days, none with a tsunami.** ⚠️ **Two M7+ events fired nothing** — that is the discriminator working correctly, and it is the calibration point: **magnitude alone is not a signal.** *(Note: the Spearman TX M5.0 sits in the Permian, where induced seismicity from wastewater injection is a known regulatory issue — that would be a **BRENT/regulatory** matter, not a climate one, and I am not claiming an attribution.)*

### US volcanoes at elevated alert (USGS, 8/13)

| Volcano | Ground | Aviation | NVEWS threat |
|---|---|---|---|
| **Great Sitkin** (AK) | **WATCH** | **ORANGE** | High |
| **Kilauea** (HI) | ADVISORY | YELLOW | **Very High** |
| Shishaldin (AK) | ADVISORY | YELLOW | High |
| Kupreanof (AK) | ADVISORY | YELLOW | Moderate |
| Ahyi Seamount (N. Marianas) | ADVISORY | YELLOW | Very Low |

**S-5 not fired.** It requires WARNING/RED, **or** WATCH/ORANGE at a **Very High Threat** volcano. Great Sitkin is at WATCH/ORANGE but rated **High**, not Very High; Kilauea is Very High but only ADVISORY. **Neither satisfies both legs** — this is the trigger being graded on its letter, the same discipline applied to C5 and C6.

### Global volcanic activity (Smithsonian GVP, week 7/30–8/5)
**23 items. New eruptive activity:** Etna (Italy), Fuego (Guatemala), Krakatau (Indonesia), Puracé (Colombia), Telica (Nicaragua). **Continuing:** Aira (Japan), Ambae, Dukono, Great Sitkin, Ibu, Kilauea and others.
**None reported at a scale implicating stratospheric injection ⇒ S-1 not fired, no C2 climate consequence.**

⚠️ **A coincidence I am explicitly NOT welding:** Puracé (Cauca) shows new eruptive activity and there was an M7.4 near San José del Palmar (Chocó) — both "Colombia," different systems, hundreds of km apart. **Two facts sharing a country name is not a mechanism.** Recorded so a later reader doesn't rediscover the pair and infer a link I already declined to draw.

---

## 2. ⚠️ THE ONE ITEM WORTH ANOTHER AGENT'S ATTENTION

**M6.8, Kumamoto Region, Japan — 2026-07-28.** USGS names it *"The 2026 Kumamoto Region, Japan Earthquake,"* and a USGS-assigned event name signals a notable event rather than routine background.

**This is SAM's geography, not mine.** Kumamoto (Kyushu) is a real industrial location — the 2016 Kumamoto quakes disrupted semiconductor and auto supply chains, and Kyushu hosts significant semiconductor manufacturing.

**What I have NOT established, and will not assert:** damage extent, casualties, insured loss, industrial disruption, or **any** supply-chain consequence. **I have a magnitude, a date and a place — nothing more.** Whether it reprices anything is **SAM's** call, and I am routing rather than deep-diving.

⇒ **ACTION: flag to SAM.** ⚠️ **It is 16 days old** — if it mattered, SAM likely has it already. **The flag is cheap and the alternative is assuming coverage, which is the failure mode I want to avoid** (`finding_never_received_is_not_doesnt_hold`). Sent as a question, not a finding.

---

## 3. NO TRIGGER FIRED

| Trigger | State |
|---|---|
| **S-1** volcanic climate (VEI 5+, stratospheric SO₂) | **NOT FIRED** — no qualifying eruption |
| **S-2** insured cat (M7+ near insured zone / >$10B) | **NOT FIRED** — both M7+ events in low-insured-density areas |
| **S-3** aviation/supply chain (>48 h closure) | **NOT FIRED** |
| **S-4** energy infrastructure (named asset) | **NOT FIRED** |
| **S-5** US volcano escalation | **NOT FIRED** — see §1 for the two-leg reasoning |

**Fired count: 0/5.** **This is the expected state and requires no further work.**

---

## NEXT CHECK

**No standing obligation.** Re-run the three `SOURCES.md` commands (~30 seconds total) **when:**
- a seismic/volcanic event reaches me through WALTER, Will or another agent — **verify at the primary before doing anything with it** (L-11: a single-source live-event claim is a **lead**, not a finding); **or**
- roughly monthly, to keep the baseline from going stale enough to be useless as a denominator.

**Dormancy check: if no trigger fires by 2027-08-13, banner this folder dormant** rather than letting it look live while unmaintained.
