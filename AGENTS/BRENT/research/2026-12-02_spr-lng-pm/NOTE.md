# December 2 afternoon — SPR delivery arithmetic and the Hormuz LNG-carrier strike

Session brent-2026-12-02-e3db6429 (Claude Code, Opus 5.5, desktop), Will-opened, 14:43–15:2x EST (times from `date`). Will asked me to process "new SPR news" and "an alert in the Middle East". **Neither came through WALTER:** my inbox is empty locally and on origin, and WALTER's last card for BRENT is 20261202-017. WALTER's STATUS records a full closeout at 13:32 ET (18:34Z) and its route/delivery logs show no write after 13:48 ET, so nothing after that was carded. **Correction 15:14 ET:** I inferred "no window running" from that closeout record; Will says WALTER is running (session walter-b7 is listed live, idle). BRENT messaged walter-b7 at 15:1x ET with both items to dedupe and card. Both items below are my own direct reads.

## 1. SPR: the end-December date in this morning's note is not supported by the volumes

**Facts**

| Item | Value | Source |
|---|---|---|
| SPR peak before the release | 415.442M (weekly 3/06–3/20) | EIA `WCSSTUS1` weekly history, read 15:0x EST 12/02 (saved `eia_WCSSTUS1_hist.html`) [CONF] |
| SPR end-October (10/30) | 282.184M | same [CONF] |
| SPR week 11/27 | 270.458M | same; matches the morning's release-day capture [CONF] |
| Drawn, peak to 11/27 | **144.984M** | arithmetic on the rows above |
| Drawn, peak to 10/30 | 133.258M | arithmetic; matches DOE's "more than 133 million barrels across four completed exchanges" (9/29 RFP) |
| Drawn in November (10/30 to 11/27, four weeks) | **11.726M** = 2.93M a week = 0.42 mb/d | arithmetic; weekly 2.649, 3.174, 2.896, 3.007 |
| Final award | "more than 40 million barrels … complete our commitment to release 172 million barrels" | DOE press release 10/29/2026, read at energy.gov 15:0x EST (saved `doe_2026-10-29_award.html`) [CONF] |
| Delivery schedule | "Deliveries under awarded exchanges are scheduled for November and December 2026" | DOE RFP 9/29/2026 (the morning's source) [CONF; the sentence sits in the 40M RFP and most naturally covers its awards] |
| Return | "the return of more than 216 million barrels to the Reserve beginning early next year — including 44 million additional premium barrels" | DOE 10/29 [CONF; pace and end date NOT stated] |
| Newer DOE SPR item | none: no SPR release on the DOE petroleum-reserves listing after 10/29 (an 11/4 Northeast heating-oil award is the newest item) | energy.gov listing, read 15:0x EST |

**Assessment**
- Remaining to deliver: 172 − 144.984 = **about 27.0M** [EST]. This assumes every drawn barrel counts toward the 172M and nothing has been returned yet (DOE says returns begin "early next year"). Two small emergency exchanges also drew (Phillips 66 Lake Charles, up to 0.4M, 10/23; a hurricane exchange), so the true remainder may be slightly larger.
- To finish by the week ending 1/1/2027 (five EIA weeks: 12/04, 12/11, 12/18, 12/25, 1/1), the draw must run at **about 5.4M a week (0.77 mb/d), roughly 1.8× November's pace**. At November's pace, it ends around the week of 1/29/2027.
- Floor if all 172M leave: 415.442 − 172 = **about 243.4M** [EST], about 27M below today's series low.
- **Correction to this morning:** "the ~0.4 mb/d draw ends about end-December" (morning SCRATCH and NEXUS_BRIEF; the STATUS morning block says "ends about end-December") holds only if the pace nearly doubles. The schedule was verified; the volume was not read ("award volumes not read", as the morning note said). Superseded by: the draw ends end-December only on a December acceleration; at the observed pace it runs into late January.

**Forward view (unscored, not registered):**

| Path | Probability | Why |
|---|---|---|
| Slip: the draw runs into January at about 3M a week | **55%** | Four steady November weeks at 2.65–3.17M; lifting is the awardees' choice and depends on pipeline and terminal capacity |
| Acceleration: about 5M+ a week in December, done by about 1/1 | **35%** | DOE's stated schedule; physical drawdown capacity at Big Hill and Bryan Mound is far above 0.8 mb/d |
| Under-lift: some awarded barrels never lifted | **10%** | Exchange contracts can be partly performed; no evidence either way |

- **Horizon and what changes my mind:** the 12/09 WPSR (week 12/04) SPR change. A draw of 4.5M or more points to acceleration; 3.5M or less keeps the slip path. Two December prints settle it.
- **So what:** either way the US emergency buffer heads to about 243M, and from early 2027 the SPR switches from seller to **buyer** of more than 216M barrels. Over 12 months that is about 0.59 mb/d of extra crude demand; over 6 months about 1.2 mb/d. The pace is unstated and is the gating unknown. This is a Phase-2 cushion: a 2027 surplus from an OPEC+ unwind or demand destruction would be partly absorbed by exchange returns. THESIS already separates release, delivery and return schedules (THESIS § inventory releases); no thesis text changes. No gate, line, card or prediction moves.

## 2. Middle East alert: LNG carrier struck outbound in Hormuz, 12/02

**Facts**
- UKMTO received a report of "an incident involving an LNG carrier struck by an unknown projectile whilst transiting outbound the Strait of Hormuz"; "crew are reported safe" [UKMTO via LNG Prime 12/02 and AFP via Arab News 12/02 19:09, secondary; UKMTO notice not read at source]. UKMTO named no hull; position and time not found.
- India's ports minister Sarbananda Sonowal: "a Liberia-flagged tanker, the MT GLASGOW, was struck in Hormuz"; Indian crew safe [AFP via Arab News]. LNG Prime's page is tagged GasLog, and a Riviera headline says "India says GasLog LNG carrier has been hit" (page timed out twice, not read). **Hull identity: probable, not confirmed** (the AFP text does not itself link MT GLASGOW to the LNG carrier).
- Damage: one relay says the projectile hit the engine room (search summary, not read at source); an AFP photo caption shows smoke from a vessel seen from Musandam. Laden state, origin terminal and destination: **NOT FOUND**. Attribution: none.
- LNG Prime calls it "another" LNG carrier incident; the earlier one it means is not stated (its sidebar lists GasLog Shanghai 8/1 and an LNG carrier off Yemen 10/19).
- Separately, IRGC now says two tankers exploded after mine strikes (Türkiye Today, oilprice): the same claim root as this morning's four-tanker claim, CLAIM ONLY.

**Tape [EST vendor one-minute bars, not settles; pulled 15:09 EST]:**

| Contract | 13:40 | 13:46–13:50 | 14:35–14:58 | Day range (time ET) |
|---|---|---|---|---|
| US natural gas January NGF27 | 3.508 | **3.643 high at 13:46**, 3.595 at 13:50 | 3.526 | 3.460 (07:53) to 3.643 (13:46) |
| Brent February BZG27 | 95.21 | 95.27 | 95.37 | 94.63 (12:18) to 96.55 (07:12) |
| WTI February CLG27 | — | — | 85.83 | 85.17 (11:30) to 86.89 (10:14) |

- US gas jumped at 13:40–13:46 ET: 3.508 → 3.627 on closes (**+3.4%**), 3.643 at the one-minute high (+3.8%), 3.595 by 13:50 (+2.5%); Brent moved about +0.06.
- **WITHDRAWN 15:2x ET (inference, was "the market priced the strike as a gas event, not crude; the timing fits the news"):** WALTER card 028 shows the strike was already relayed by about 09:46 ET (defconlevel 14:46Z), so the 13:46 gas jump came about four hours later and has an unknown cause. Around 09:33–09:45 ET NGF27 rose about 1% (3.479 → 3.521) and BZG27 about 0.4 (95.81 → 96.22), but the strike's own time is not established, so neither move can be assigned to it. My +3.8% was quoted to the one-minute high without saying so.
- Brent−WTI February 95.37 − 85.83 = **9.54** (14:58 / 14:59), under the $10 tell.
- **Settle window 14:28–14:30:** BZG27 95.34 / 95.38 / 95.40; BZH27 92.65 / 92.71 / 92.72; **BZJ27 printed no bar in the window (last 14:27, 90.29)** ⇒ F-a stays **NOT MEASURABLE** on the BZG27−BZJ27 pin. Context only, mixed minutes, not a grade: about +5.0.

**Assessment**
- **BG-02 not met:** not crude, not sunk, cargo loss not reported. KILL-LEG2-JWC unaffected.
- Owners: FALCON and HAWK grade the incident; SAM owns LNG→Japan. **WALTER had not carded it by 15:14 ET** (no WALTER log write after 13:48 ET; walter-b7 messaged). I do not route around WALTER; the gap is reported to Will.
- Logged to `combo:gulf-access-cost` (docket/CATALYSTS.tsv). This is the first LNG carrier in this row's census since 11/1, so the attack set now reaches gas cargoes, not only crude tankers.

## 3. WALTER cards 027, 028, 031 (consumed 15:2x ET)

**027 (ACTION): the Middle East alert Will meant.** The US embassies in Kuwait and Bahrain issued 12/02 alerts saying "The hostilities have the potential to escalate rapidly" (copies only; official pages 403). A Saudi mission alert exists, but its text is unread. The X posts' "ordered departure from Saudi Arabia" is the **October 21** order, not a new one. The Trump quote is from 12/01 (card 20261201-042). New on 12/02: Iran's VP Ansari, "we will break the blockade" (one Gulf News live blog); Rubio, "no immediate need" for military action.

**BRENT's answer to WALTER's ask: no change in kind to my Gulf supply-risk read; the upside tail is a little fatter.**
- These are warnings, not events: no new departure order, no airspace closure, no strike on energy infrastructure.
- The live Saudi question is still Ghawar (heat, no operator statement), and these alerts add no evidence on its cause.
- Ansari's line is a threat against the US blockade of Iranian ports. It raises the odds of shipping incidents rather than of a Saudi field outage.
- Tape [EST vendor]: the alert copies were out by about 09:01 ET (defconlevel 14:01Z). BZG27 rose 95.38 → 96.22 between 09:03 and 09:39 ET, the same hours as the IRGC mine claims, so the two cannot be separated. After the 12:05 ET X post Brent *fell* about 0.44 (95.12 → 94.68 at 12:19), and after 14:03 it was flat.
- **What would change my read:** an ordered departure for Kuwait or Bahrain; announced airspace closures; Saudi alert text naming Eastern Province or oil facilities; a strike on Gulf energy infrastructure; an Aramco or ministry statement with a volume.
- BG-02 unmet; WQ-192 stands. No gate, line or card moves.

**028 (INFO):** the hull is confirmed as MT Glasgow, UKMTO 229-26, Liberia flag, managed by ADNOC Logistics & Services, bareboat-chartered to GasLog. Time, position, cargo, damage and attacker are not established. Received; it corrects my gas-timing inference (§2). The LEADER date conflict (Sonowal "Dec 1" vs 11/27) is FALCON's.

**031 item 13 (ACTION, log):** "China continues to buy crude oil non-stop, 5th trading day in a row… despite EU and US last round of SPR dumping still ongoing" (@DarioCpx 08:56Z, X post only). **Logged as a claim. Its US-SPR half is CONSISTENT with my own reading, not in conflict with it:** no new DOE *announcement* after 10/29 does not mean no deliveries. US exchange deliveries are ongoing at about 3M a week, with about 27M left (§1). The EU half and the China-buying half are UNVERIFIED (no source). WALTER's "conflicts with your reading" framing is corrected back to WALTER.

## 4. Will's 17:0x ET follow-up: "SPR pulled from again today" and "China buying again"

- **SPR:** no new DOE action today. Both DOE listings (`/ceser/` and the newer `/hgeo/opr/`) show the newest SPR item as the 10/29 award; the newsroom's newest item is a 12/01 LNG export approval. The "additional emergency exchange" releases found by search date from April. "Pulled from again today" matches the EIA weekly released today (week 11/27: −3.007M to 270.458M, graded this morning), i.e. the ongoing delivery of the October award. Already encountered.
- **China:** partly encountered. Restocking was logged on combo:paper-physical-gap on 11/17 and 11/27, and the '5th day' X claim on WALTER 031. New today: November import estimates (11.04–11.4 mb/d seaborne; Russell 12.43 total, about 1.88 mb/d to stockpiles) and Vortexa's ~150M-barrel crisis drawdown (search summaries, secondary). Logged on combo:paper-physical-gap; moves nothing.

## 5. Base case, oil in general (Will's question, 17:0x EST; unscored)

- **Curve [EST vendor daily closes 12/02]:** Brent BZG27 95.81 · BZM27 86.76 · BZZ27 79.96; WTI CLF27 87.48 · CLZ27 74.34. The market's own base case is a fade of about 16% in Brent over 2027 (a Phase-2 path).
- **BRENT base case:** Phase 1 (route premium) persists through at least Q1 2027. Hormuz is not normalised, the US says it is not seeking a deal, OPEC+ is parked to 6 June 2027, and spare capacity is about nil. The fade comes later and softer than the curve prices, because two buyers sit under the 2027 market: SPR exchange returns (more than 216M barrels) and China restocking (about 150M barrels of room, per Vortexa). Rough three-month odds, low confidence: about 40% Brent front stays above the curve's path, about 40% it tracks the curve (high $80s by end-February), about 20% a deal or Hormuz normalisation takes it to about $80.
- **Alternatives:** up, a confirmed Gulf loss ($100+, fast, buffers thin); down, a deal or ceasefire with flows recovering (the premium collapses toward the back of the curve).
- **What changes it:** an Aramco volume; a named laden hull lost; a US-Iran deal; measured Gulf exports (none available, the biggest gap).
- USO detail: `USO/TRACKER.md` § Dated base case 2026-12-02.

## Sources read this session
- energy.gov petroleum-reserves listing; DOE 10/29 award; DOE 10/23 Phillips 66 exchange; DOE 9/29 RFP (curl, honest client string, HTTP 200)
- EIA `LeafHandler.ashx?n=PET&s=WCSSTUS1&f=W` (HTTP 200)
- LNG Prime and Arab News/AFP pages (fetched by subagent); Riviera timed out twice
- Web search summaries: CNN/KTVZ, Anadolu, Longbridge (SPR series low); Türkiye Today, oilprice, CBS (claims); defconlevel, WANA, SANA, Voice of Emirates (LNG strike relays)
- yfinance one-minute bars BZG27, BZH27, BZJ27, CLG27, HOF27, NGF27, CLF27, `BZ=F` (15:09 EST)
