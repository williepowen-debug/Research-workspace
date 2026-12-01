# NEXUS digest: BRENT, FALCON, YURI, ORACLE, ISHM (read 2026-11-30 23:33 ET)

All five briefs were read whole with no truncation. Nothing was edited, staged or fetched from the web. The "moved since" sections come from `git log --since="2026-11-29 23:20" -p` on each brief. Where it adds something, I also checked the desk's STATUS commits from the same window.

---

## BRENT (`AGENTS/BRENT/NEXUS_BRIEF.md`)

**HEADER**
- As-of, current stamp, verbatim: "**As of:** November 30 (22:4x EST, FIRMS-baseline session) — SCOPED-PARTIAL: re-verified only the Ghawar sentences of the Status line, the top VIEW bullet and cross-agent tension (2), against the 12/1 FIRMS archive pull (03:33–03:41Z) and STATUS as committed with this file; every other row keeps its vintage below." It goes on to carry the earlier 00:1x EST stamp.
- **There is no STATUS pin hash in the brief.** It says only "STATUS as committed with this file". The brief and STATUS were last committed together in `da5efc2d20` (22:46 ET 11/30).

**VIEW**
- Saudi supply risk has moved from claims to a physical observation: Ghawar is flaring. Heat cannot say whether crude is cut; in 2019 the same field-wide heat came with a stated 5.7 mb/d loss. How long it lasts is the tell.
- The OPEC+ lever is parked until June and spare capacity is tiny (EIA 0.01 mb/d, IEA 0.45), so a confirmed crude loss would meet no buffer.
- "The tape (+$0.89 on February since Friday) has not priced it."

**MOVED SINCE 11/29 23:21**

Three brief commits: `0356b8d092` (00:06), `ec8b45fac6` (00:32), `da5efc2d20` (22:46).

- **Ghawar (new):** emergency flaring across the field in NASA FIRMS from 23:13Z 11/28.
  - Uthmaniyah box: 593 MW per pass, against 4–24 MW all the prior week; 214 MW at 22:54Z 11/29.
  - 22:4x ET 11/30, using the 14-year FIRMS baseline (12/1 archive pull, 509 files, 25,463 passes 2012–2026): still elevated on the third night, **806.5 MW at 21:37Z 11/30**, the episode high.
  - Heat this size in that box has occurred 5 times since 2012, all lasting 1–2 nights. Only 2019 (Abqaiq, 5.7 mb/d stated loss) ran longer; STATUS gives "7 days, baseline day 11".
  - STATUS adds two figures: the 2025 median for the box is 8.6 MW, and field-wide heat is not rare (2026-10-09 GHW 1,808.5 MW).
- **Retraction:** the 00:1x read ("read as a gas-system trip with crude effect UNKNOWN [INFERRED]"; VIEW: "what is observed is gas, not crude") is **WITHDRAWN** at 22:4x: "2019 Ghawar flared field-wide while crude was cut." Cross-agent tension (2) is revised to "field-wide upset, cause and crude effect UNKNOWN (no longer leaning gas-only)". It is not an operator confirmation and grades nothing. BG-02 is not met.
- **CENTCOM** struck an IRGC "mine-laying drone" in Hormuz on 11/29: no mines laid, routes clear. IRGC claims of mining tankers (WALTER cards 012, 014) remain unconfirmed.
- **Pinned Brent is now February BZG27 from 11/30.** The 91.20 at 21:04 ET Sunday is superseded by **91.73 at 22:35 ET 11/29**, against 90.84 Friday. Basis: vendor, thin, not settles.
  - Cushion to $85: 6.20 → 6.73.
  - BZG27−BZJ27: +5.38, against a matched 9/10 base of +5.76.
  - CLG27−BZG27: −8.96.
  - January ULSD crack: $72.27.
- **The brief is behind its own STATUS on price.** STATUS commit `b1a7271369` (15:44 ET 11/30) has **BZG27 90.88 at 15:26 ET 11/30** (vendor one-minute bar, not a settle), cushion 5.88, BZG27−BZJ27 +4.83 (BZJ27 stale), CLG27−BZG27 −9.14. It also notes that vendor `BZ=F` now resolves to March BZH27, a roll artefact rather than a move.
- **COT #16 grade (STATUS only):** the brief still reads "#16 Monday 11/30". STATUS 15:44 ET records #16 (as-of 11/24) as **JOINT NOT-SPENT, tenth consecutive**: managed-money gross shorts 135,229 (−2,568 week on week), OI share 7.4157% (+0.0460 points), OI 1,823,549 (−46,240). Sources: raw CFTC `f_disagg.txt` and API `72hh-3qpy`, identical. The brief's Scope line still lists COT #16 as not re-verified.
- **DXY (STATUS only):** the weekly DXY column was re-sourced to yfinance `DXZ26.NYB`; that contract expires 12/14, and a roll rule has been proposed to Will.
- **Houthi claims of 11/29** on Jeddah port and Eastern Province gas plants: NOT FOUND at Aramco or SPA (02:18Z 11/30). The Aramco newsroom's newest item is 11/25, read 03:38Z 12/1.
- **OPEC+ (restated, graded 11/29):** January outcome (3), no decision. 42nd ministerial (pr-detail 628): next production decision on 6 June 2027 "or earlier"; capacity disputes by end of March 2027. The 69th JMMC release is still SEARCH-NOT-FOUND.
- **STATUS throughput, new relay 11/30:** Kpler Hormuz transits at 31% of February pre-war [Reuters via search summary, unverified, perimeter unstated].
- No gate, level, score or card moved. Energy stays WAIT (v5.13); nothing is armed.

**CROSS-DOMAIN / CALIBRATION**
- **Sends:** a Ghawar and CENTCOM packet to PROME, TERRY and WALTER (routed on to HAWK and FALCON); BRENT's read to TERRY is "no card". The answer on the kill #4 series went to FALCON. OPEC+ and Ras Tanura conditionals went to TERRY, HAWK and FALCON.
- **Waits on:**
  - Aramco, the Saudi Energy Ministry or FIRMS, daily: whether the box returns to 4–24 MW or stays elevated.
  - EIA WPSR for week 11/27 on 12/02.
  - Kpler cargo extract.
  - FALCON on the VI-2026-0028 laden state.
  - Baltic TD3C prints: NOT RECEIVED.
  - PortWatch: UNREADABLE-AT-SOURCE (token required).
  - LIQUID on energy-credit amplification: "No new independent energy HY measurement or transmission grade supplied."
- **Tensions:**
  1. EIA January spare of 0.01 mb/d against Saudi-stated October production of 10.563 (implied room 1.2–1.3).
  2. The Ghawar reading: field-wide upset, cause and crude effect unknown.
  3. Gulf volume: the Kpler relays (24.6 regional, 64% all-route, 31% Hormuz) are not adopted.
- **Uncertain about:** delivered diesel, source access (CME blocks this IP), and incident verification.
- BRT-35 CONFIRMED on 11/10 at 3.995, Brier 0.09.

**FORWARD**

| Date | Item | Desk expectation |
|---|---|---|
| Daily | Ghawar FIRMS | Duration is the tell; nights 1–2 ordinary, a week once (2019) |
| 12/02 | WPSR week 11/27 | BRT-31 window-end label **NO-VERDICT** ("OPEN 40% until the window-end print"); BRT-34 fourth print (registered 45%, distillate under 95M; now 105.616M, 10,616 above) |
| Daily | Yanbu loading statement | BRT-32, registered at 20% |
| 12/04 | COT #17 (STATUS) | A fall of 16,904 or more puts the joint read at NO-VERDICT |
| 12/11 | IEA December OMR | — |
| 12/14 | OPEC MOMR | — |
| 12/14 | DXZ26 expiry (STATUS) | Roll rule proposed to Will |
| 12/21 | BRT-35 last GASREGW print | — |

The conditional pricing in the 11/27 Ras Tanura row is unscored.

**NEXUS-NAMED:** none.

---

## FALCON (`AGENTS/FALCON/NEXUS_BRIEF.md`)

**HEADER**
- As-of, verbatim: "**As of:** 2026-11-30 23:20 ET, UTC 12/01 (`date`; catch-up, FALCON desk, PROME launch on Will's word 11/30 23:08 ET) | STATUS commit: `c20902b3ed` | Evidence cutoff about 04:20Z 12/1; WALTER cards 20261130-015/-023/-031, 20261201-008/-011/-014, BRENT Ghawar baseline 12/1, own IMO and NAVAREA IX fetches, own fetch.py pull 23:15 ET, own searches"
- Pin: `c20902b3ed`.

**VIEW**
- Saudi supply is exposed on two fronts at once, Ghawar processing and the Hormuz export route, with no stated loss.
- Marks hold at B 1 / C 14 / D 85.
- The older VIEW bullets (11/17–11/25) were not refreshed this pass.

**MOVED SINCE 11/29 23:21**

One brief commit, `1313dec63d` (23:24 ET 11/30). The prior brief was `c52d406d24`, 22:48 ET 11/29.

- **Ship hits:** four hulls hit on the Omani side, 11/27–29, none sunk. CONFIRMED hits via UKMTO relays; names relayed, not yet on the IMO table.
  - LEADER (Liberia-flag tanker), 11/27, near Khasab (about 6 NM north), drone (UAV), small fire, sailed on.
  - **DORRA** (Saudi-flag Bahri VLCC), 11/28 about 21:00Z, 13 NM NE of Limah, outbound, hit on the port side, crew safe, damage unknown.
  - A tug, 11/28 about 23:00Z, 10 NM NE of Dibba.
  - An unnamed Liberia-flag tanker, 11/29, drone (one line).
- **DORRA detail (STATUS):** laden NOT ESTABLISHED. It sailed in ballast from Malaysia 11/11, last AIS 11/20 heading in, and was dark outbound on 11/28: "a loading fits, not shown". BRENT has been asked. It is the third Saudi-flag hull hit in Hormuz (Sidr 8/31, NCC FAJR 11/11) and the second Bahri VLCC. Attacker UNATTRIBUTED.
- LEADER against the IRGC's 11/27 mine claim: POSSIBLE match, NOT ESTABLISHED. FAL-12 not engaged.
- JMIC: 17 tankers struck in the strait since 11/1.
- IMO table as at 30 Nov (own fetch): 146 incidents / 26 fatalities / 3 Sunk; newest row 23 Nov. FALCON's ship-loss census stays at 7.
- **Ghawar:** field-wide flaring, night 3, taken from BRENT's baseline. The upset is CONFIRMED by satellite; cause and crude effect UNKNOWN; "thermal never counts" toward the rung (KB-589).
- **FAL-09 is now 2 of 5:** CENTCOM struck an IRGC mine-laying USV on 11/29, rated "borderline stated" (KB-590). Day 1 was 11/17 (Qeshm).
- **Kill #4: ENCODED 12/01** at EXIT §1 row 4 (DOCKET L1322). Before this it was "wording ratification" pending at DAEDALUS. The row as encoded, verbatim:
  > "Brent sustained below $80: the settle of the pinned ICE Brent futures contract (the nearest unexpired month, cited by name, for example BZG27; never the continuous `BZ=F` ticker) is below $80.00 on each of 20 consecutive trading sessions."
  - Proxy: vendor one-minute VWAP between 14:28 and 14:30 ET, labelled PROXY; a later exchange settle replaces it.
  - A session at or above $80 resets the count. A session with no observation breaks the run.
  - Roll: the pin switches on the outgoing contract's last trading day. On the switch session and the two before it, both months are read; if they sit on opposite sides of $80 the session is NO OBSERVATION.
  - Dated Brent (FRED) is a cross-check only. "20 is a judgment, not a finding."
  - The DAEDALUS basis caveat travels with the row: the base rate of 44 sub-$80 runs since 2003, of which 13 reached 20 sessions, was counted on dated Brent spot. The bar is therefore easier to meet on the front-month contract in backwardation (8/4/2026: futures $79.36, spot $86.47), and the size of that effect is not computed.
  - Level $80, the number 20, the instrument and the consequence are unchanged. PROME verifies on 12/02.
- **Price:** BZG27 **$91.99**, 23:04 ET 11/30, vendor evening bar for the 12/01 session, not a settle; kill #4 NOT MET, count 0. The prior brief had $91.60 at 22:42 ET 11/29.
- **Forecasts (new, unscored, to 12/08):**
  - Stated crude loss or force majeure: 7%.
  - Another Saudi-flag or Saudi-cargo hull hit: 35%.
  - Ghawar back to baseline: about 70%. STATUS gives "BRENT's split: 30% by 12/03, 55% between".
  - STATUS also has: hull hits continue at 2–5 a week (about 80%); a counting source confirms a strike at a Ghawar-area facility 15%; US strike on Iranian land 15%; Israeli strike 10%.
- **STATUS-only items (not in the brief):**
  - "Rezaei threatens Gulf AI data centres and says Iran is prepared to break the blockade; Baghaei: launch sites legitimate targets (statements)."
  - Houthi peace proposal to Riyadh 11/30 (CTP).
  - Israel asked for US backing and was declined (AP, unnamed).
  - Trump: US strikes resume in the new year without a deal (relays).
  - Iran blacklisted 26 tugs and service vessels.
  - The PortWatch transit fetch failed twice (ArcGIS 400).
  - `baghdad_watch.py` withdrawn in code.
- No mark, score or letter moved.
- The pin check reports "uncommitted edits present — mid-closeout" for FALCON.

**CROSS-DOMAIN / CALIBRATION**
- **Sends:** to BRENT, TERRY, HAWK, HENRY, RED, SAM, WALTER and PROME, including a TERRY packet dated 12/1 (KB-586..590). FALCON's answer to RED (STATUS): a crude cut caused by a gas-plant hit reaches FAL-08 only, by design.
- **Waits on:**
  - BRENT: whether DORRA was laden; the Kpler November figure (lost vs delayed barrels).
  - Aramco, SPA or the Ministry of Energy: statements.
  - Bahrain/Bapco: naming the 11/21 site.
  - Kharg convoy.
  - Coalition and Houthis: Hodeidah.
  - NAVAREA IX and IMO: RITI status.
  - Signed text on the Qatar track.
- **Calibration:** 4 confirmed / 3 failed / 1 P / 0 V / 5 open. FAL-13 (25%) CONFIRMED 11/25. Convergence 43/50, saturated.
- **Uncertain about:** "Unannounced US strikes are invisible to my sweep" (11/17 row). ukmto.org refuses this machine (403).
- The WAITING table is malformed: its separator row sits after three data rows.

**FORWARD**

| Date | Item | Odds / expectation |
|---|---|---|
| 12/02 | Weekly scenario and GATE-FALCON-001 review; PROME verifies kill #4; FAL-13 void window closes | — |
| 12/02–12/05 | Ghawar nights 4–7 (night 7 is the 2019 class) | — |
| to ~12/04 | Ras Tanura (older, unscored) | resumption evidenced 45% / stays one report 35% / multi-day stoppage 15% / force majeure 4% |
| to 12/06 | Gas plants (unscored) | state or Aramco confirmation of damage ~15%; stated crude loss ~4% |
| 12/31 | FAL-08..12 resolve (registered; figures from STATUS) | FAL-08 75% · FAL-09 40% · FAL-10 12% · FAL-11 20% · FAL-12 10% |

The 12/31 row in the brief's forward table reads "FAL-08..11"; its NEXT DECISION section reads "FAL-08..12".

**NEXUS-NAMED**, verbatim:
- "| BRENT / NEXUS | KB-474 corrected to BRENT's Saudi October figure: EIA STEO 9.3 mb/d (survey 9.2); the 10.563 self-report is not BRENT's figure (closes NEXUS C3) | P2 | KB-489 |"

---

## YURI (`AGENTS/YURI/NEXUS_BRIEF.md`)

**HEADER**
- As-of, verbatim: "**As of:** 2026-11-30 ET (primary fetches 2026-11-30T17:06–17:09Z: Kremlin news, transcripts and letters for the YUR-008 re-read, log `sources/2026-11-30/FETCH_LOG.md`; acts, pravo and government.ru last read 2026-11-30T03:55–03:58Z, log `sources/2026-11-29/FETCH_LOG.md`) | STATUS commit: 6df1b6bb60; verify with `python3 scripts/brief_pin_check.py YURI`."
- Pin: `6df1b6bb60`.

**VIEW**
- Moscow keeps "two files": it handles the Kyiv embassy damage diplomatically and escalates against the Netherlands and Destinus in words only, while Poland gets silence. Call YUR-C04: the next named measure lands on the Netherlands or Destinus.
- It signed the thin Shenzhen text while its own product-export bans run to 31.01.2027 and it closed the energy/sea truce.
- The score stays 3/5: announced, not yet fired.

**MOVED SINCE 11/29 23:21**

Brief commit `b2270ae9e2`, 12:12 ET 11/30.

- **YUR-008 graded MISS on 11/30** (60%, Brier 0.36): the 2021 NATO terms were not restated 19.11→28.11, on the reading that 81305 is history rather than a demand.
- Score 3/5 held on 11/30.
- Pin moved `03be6a6421` → `6df1b6bb60`. STATUS commit message: "81301 count correction".
- No other figure changed.

**CROSS-DOMAIN / CALIBRATION**
- **Sends:**
  - BRENT: decree №1436 (producer diesel export ban to 31.01.2027) and the Shenzhen products clause, which is not a Russian export decision (call YUR-C03).
  - BRENT and FERT: decree №1443 (aromatics export ban) and №1457 (fertilizer quotas above 18.8 Mt).
  - HAWK, OSPREY, HANS and TERRY via WALTER.
- **Waits on:**
  - Kremlin: naming the bridge response by 03.12.
  - MFA or Government: a named measure against Estonia (from 01.12) or against Destinus or the Netherlands (by 31.12).
  - Decree-302 list acts.
- **Open forecasts:** YUR-009 15%; YUR-010 45%.
- **Uncertain about:** administration of the 500 kt diesel permission; the №686 code list; unpublished decree numbers; closed Kremlin sessions; the 2818-р bill.
- Tensions: "none open".

**FORWARD**

| Date | Item | Odds / threshold |
|---|---|---|
| 12/01 | Jet fuel export ban №1586 in force (to 31.03.2027); Estonia closes road crossings | A named Russian measure against Estonia moves the score to 4 |
| 12/03 (re-read 12/05) | YUR-010 grade: Putin or Ushakov names an executed bridge response | 45%, registered/scored; a HIT moves the score to 4 |
| 12/10, 12:00 Moscow | «Итоги года» with Putin | NATO terms, bridge response or moratorium stated on the record |
| 12/31 | YUR-009: energy/sea moratorium agreed | 15%, scored |
| 12/31 | Named measure against Destinus or the Netherlands | 30%, unscored outlook |

**NEXUS-NAMED:** none.

---

## ORACLE (`AGENTS/ORACLE/NEXUS_BRIEF.md`)

**HEADER**
- As-of, verbatim: "**As of:** **2026-11-30T22:46Z Monday evening context pull** (desktop `DESKTOP-BC6EF81`, Kalshi SIGNED) on top of the **2026-11-30T15:15Z routine read** (graded this session). Folded 2026-11-30 17:5x ET at closeout of PROME prome-62 evening session `oracle-2026-11-30-51110cc6` | **STATUS commit:** 6fa793f448 (STATUS was last changed there; this brief folds after it)"
- Pin: `6fa793f448`.

**VIEW**
- Status moved 🟠 → 🔴.
- December FOMC is unmoved at +25 about 95.
- The Iran pause markets broke intraday; cause not established.
- BoJ December rose to 95–96 on thin flow.
- Shutdown odds about 1 in 4. CoreWeave bankruptcy odds flat at 17.

**MOVED SINCE 11/29 23:21**

Brief commit `c3900fafd3`, 17:52 ET 11/30.

- **FOMC 12/9, gate read 11/30 15:15Z.**

  | Venue | Prior read (11/27 gate) | 11/30 15:15Z gate | 22:46Z context |
  |---|---|---|---|
  | Polymarket +25 | 94.5 | **96.55** (liq $1.37M) | 95.05 (liq $1.14M) |
  | Polymarket hold | 3.85 | 2.15 | 2.4 |
  | Polymarket +50 | 1.95 | 1.15 | 2.1 |
  | Kalshi hold / +25 / +50 | 6 / 91 / 3 | 3 / 94 / 3 | 4 / 95 / 4 (`KXFEDDECISION-26DEC`, OI 3.78M) |

  - GATE-ORC-12: **ALERT HELD as of 11/30**.
  - Futures `ZQZ26` 95.93 with EFFR 3.88 (11/27) ⇒ **+26.8bp**; this was +24.7bp. Yahoo last trade, not a settlement; a size of move, not odds.
  - January: Polymarket 53.5; Kalshi 54 → 55; futures about +17 → +16.2bp.
- **Iran pause, CLOB:**
  - By 11/30: 89.5 (16:10Z) → **58.0** (17:30Z) → 79.5 (22:47Z); liq $22.0K, about $20.1K traded. The prior read was 88.5.
  - By 12/31: 94.5 → 78.0 → 88.5 (prior 95.5).
  - VX-ORC-07 escalated from Alert to **CRITICAL**. Cause not established; the candidate is "CENTCOM strike on an Iranian minelaying vessel reported 11/29; whether it 'directly impacts Iran' is the resolver's question."
- **Oil legs unmoved:** Polymarket WTI $110 in November 0.2 → 0.1; Kalshi WTI above $115 by 12/31 6.4 → 5.5; spread +97.8pp.
- **Shutdown:** Polymarket by 12/12 25.5 (liq $54.7K); by 12/31 32.5 → 31.5. Kalshi `KXGOVTSHUTDOWN-26DEC12` 25 → 26.
- **BoJ December +25:** Polymarket 87.5 → **96.0** (about $2.8K traded in 24h); Kalshi 89 → **95** (from 81, 350 contracts). Totan 87 and SAM ~75: thin.
- **New figures:**
  - CoreWeave announces bankruptcy by 12/31/2027: **17.0** (20.5 on 11/27; liq $6.7K, about $85 traded); 2028 31.0 ⚠️; 2029 32.0.
  - Bank-failure relist: 27.5 → 20.0 (⚠️ $1.0K).
  - AI bubble burst: 16.0 → 18.1.
  - Kalshi November CPI above 3.6: 66 (from 71).
- **Stale rows inside the brief:** the forward table was not updated.
  - FOMC row still shows the 11/27 figures (94.5 / Kalshi 6 / 91 / 3).
  - BoJ row shows "PM +25 87.5; Kalshi 89 (11/30)", against 96.0 / 95 in the header.
  - CPI row shows ">3.6 72 (11/30)", against 66 in the header.

**CROSS-DOMAIN / CALIBRATION**
- **Sends:** Iran/oil to HAWK, BRENT, FALCON and TERRY; BoJ to SAM. Forward rows go to LIQUID, HENRY, BOND, CARL and LABOR.
- **Tensions:**
  1. HENRY: HEN-63 at 70, against a market at 95 on the same letter.
  2. REGINALD/CORAL: the bank-failure crowd under-priced a $5.9B failure at 49.
  3. BRENT/HAWK/FALCON: "pause priced near YES, oil tail gone, Gulf violence up".
  4. BOND/TERRY: 10Y resolution basis, Treasury par "10 Yr" vs DGS10, unconfirmed since 9/17.
  5. RED: recession definitions.
- **Uncertain about:** thin venues (BoJ, CoreWeave, bank relist); the pause-break cause.

**FORWARD** (all figures are crowd odds; the desk states no odds of its own)

| Date | Item | Crowd read |
|---|---|---|
| to ~15:29 ET 12/1 | Pause run completes; WTI $110 Nov; Hormuz normal by 11/30; Kalshi Brent month-end | pause 88.5 (11/30); Hormuz 0.1; Brent 5 / 2 |
| 12/04 | November jobs | U3 above 4.1: 39; above 4.2: 11 |
| 12/09 | FOMC | see above |
| 12/10 | November CPI | — |
| 12/11–12/12 | Funding lapse | — |
| 12/15 | Kalshi gap-fill re-check | — |
| 12/17–18 | BoJ | — |
| 12/31 | Bank relist, AI downturn and war legs resolve | — |

**NEXUS-NAMED:** none.

---

## ISHM (`AGENTS/ISHM/NEXUS_BRIEF.md`)

**HEADER**
- As-of, verbatim: "**As of:** 2026-11-30 10:34 ET | STATUS commit: `6630bbeeff3886f9ed4de9e77f19f69bb969e85b`"
- Pin: `6630bbeeff3886f9ed4de9e77f19f69bb969e85b`.

**VIEW**
- Equipment spending is real and rising, but less of it is US production than earlier measured (the G.17 revision puts business-equipment output at +4.5% since December 2022). Imports and price fill the gap (INFERRED).
- The factory upturn is real but narrow, and cooling in November's regional surveys.
- Durability is unproved.

**MOVED SINCE 11/29 23:21**

Brief commit `79d0d7b31e`, 10:35 ET 11/30.

- **Dallas Fed November** (PRIMARY, read 10:31 ET; October in brackets):
  - Production 4.4 (15.8)
  - New orders **−1.0** (9.3)
  - Company outlook 3.3 (16.1)
  - Uncertainty 17.4 (7.9)
  - Raw materials prices 41.7 (55.3)
  - Finished goods 29.4
  - Employment 11.6, unchanged
- **Regional count:** 2 of 5 districts with negative new orders (Philadelphia −0.4, Dallas −1.0), up from 1 of 5 in September and October. All composites positive.
- **IATA October air cargo:** +4.6% y/y (September 7.7%); North American carriers +6.6% (+11.8%).
- Dallas respondents "cite post-election uncertainty and rates".
- Nothing fires; no score, band, gate or threshold changed. PRINTS.tsv 116 → 118 rows.

**CROSS-DOMAIN / CALIBRATION**
- **Sends:**
  - CARL: Dallas prices.
  - TERRY: "cooling not a turn, no card asked".
  - VULCAN: the gap between spending and domestic production, as context for VULCAN's AI-capex verdict.
  - LIQUID and RED: Class 8 −44% y/y; Cass +5.9%.
- **Waits on:** S&P final and ISM (12/1); Census full M3 (12/3); FT-900 computer imports (12/8); IATA November (12/29–31).
- **Uncertain about:** whether orders are end demand or buyers locking in stock and prices, and how much of the spending/output gap is imports versus price.
- **Tensions:** strong spending can coexist with LIQUID credit stress; financing transmission is not cleared by these prints.

**FORWARD**

| Date | Item | Expectation |
|---|---|---|
| 12/01 09:45 ET | S&P final: R1 two-branch grade | Desk frame odds "about 10% / 7% / 83% neither" (toward real needs / toward borrowed needs / neither); the brief does not say whether these are scored |
| 12/01 10:00 ET | ISM, strict below-47 test | — |
| 12/02 | November rail batch | — |
| 12/03 | October full M3 | — |
| 12/08 | October FT-900 | — |
| 12/16 | G.17 November | — |
| 12/23 | November durables; BEA Q3 third estimate | — |

**NEXUS-NAMED:** none.

---

## Cross-brief (10 lines)

1. **Pinned Brent, BZG27 (all vendor, none settles), three different figures:**
   - BRENT brief: 91.73 at 22:35 ET 11/29, cushion 6.73. This is stale against BRENT's own STATUS: 90.88 at 15:26 ET 11/30, cushion 5.88.
   - FALCON: $91.99, 23:04 ET 11/30, evening bar for 12/01.
   - ORACLE: Kalshi Brent month-end 5 / 2.
2. **The 11/29 CENTCOM strike is named three ways:** BRENT "mine-laying drone", FALCON "mine-laying USV", ORACLE "minelaying vessel".
   - FALCON counts it as FAL-09 strike day 2 ("borderline stated").
   - ORACLE calls it the candidate cause of the pause-market break (89.5 → 58.0 → 79.5).
   - Neither brief cites the other's reading. FALCON STATUS logs ORACLE's packet only as "noted".
3. **Oil calm against events:**
   - BRENT: "+$0.89 on February since Friday … has not priced it."
   - ORACLE: oil legs unmoved (WTI above $115: 5.5); "oil tail gone, Gulf violence up".
   - FALCON: kill #4 count 0, $11.99 above $80.
4. **Ghawar:** BRENT and FALCON agree (night 3, 806.5 MW, cause and crude effect unknown). FALCON's "about 70% back to baseline by 12/08" is attributed to a BRENT split (30% by 12/03, 55% between) that does not appear in BRENT's brief.
5. **Gulf AI data centres:** the Rezaei threat appears only in FALCON's STATUS, as a statement; it is in none of the five briefs. ORACLE's CoreWeave (17.0) and AI-bubble (18.1) markets and ISHM's AI-hardware import surge (+80% y/y capital-goods imports) sit in the same theme, but no brief connects them.
6. **Gulf linked to rates, dollar or credit:** no brief makes that link.
   - BRENT's LIQUID row: "No new independent energy HY measurement or transmission grade supplied."
   - BRENT STATUS re-sourced DXY with no Gulf link.
   - ISHM's Dallas respondents cite "rates", with no Gulf link.
7. **Russian jet fuel ban:** BRENT's 11/27 row calls the jet-ban extension "UNVERIFIED at a primary". YURI read the body of №1586 (01.12.2026→31.03.2027) in its 11/27 record. The two briefs differ, and BRENT's row may predate YURI's read.
8. **Saudi 10.563 mb/d:** BRENT's tension (1) still carries it as "Saudi-stated". FALCON closed NEXUS C3, recording that it is not BRENT's figure (EIA STEO 9.3). These are consistent, but both cite the number.
9. **Kill #4 is now encoded,** and its roll rule rests on BRENT's switch-date answer. BRENT STATUS notes that `BZ=F` now resolves to March BZH27, so any desk still quoting `BZ=F` is reading a different contract.
10. **Desks with stale internal figures:** BRENT brief (COT #16 shown as pending, though graded JOINT NOT-SPENT tenth at 15:44 ET; price) and ORACLE's forward table (FOMC, BoJ, CPI rows).

## Pin check

`python3 scripts/brief_pin_check.py`, **rc=0**. Summary verbatim:

> "BRIEF-PIN 0 OK: 31 brief(s) checked against amendment 11 (pin-follows-STATUS-HEAD) — OK-PINNED 16 · OK-SAME-COMMIT 7 · STALE-PIN 6 · UNPINNED 2. A PASS proves the pin, never the brief's content; UNPINNED briefs are not A11-checked; STALE-PIN is advisory (WQ-719 A)."

| Desk | Result |
|---|---|
| BRENT | OK-SAME-COMMIT `da5efc2d2` |
| FALCON | OK-PINNED `c20902b3ed`, "uncommitted edits present — mid-closeout; graded on committed state" |
| YURI | OK-PINNED `6df1b6bb60` |
| ORACLE | OK-PINNED `6fa793f448` |
| ISHM | OK-PINNED `6630bbeeff…` |

Elsewhere in the fleet: STALE-PIN for CYPHER, HENRY, LABOR, OSPREY, OTTO and WATT; UNPINNED for MIDAS and ZHAO.

BRENT passes even though its brief has no hash and lags its 15:44 ET STATUS content, which shows the PASS proves only the pin.