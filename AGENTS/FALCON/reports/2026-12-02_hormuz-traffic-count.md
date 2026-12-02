# How many ships cross Hormuz? Four counts, one strait (FALCON, 2026-12-02 evening)

**Written:** 2026-12-02 about 17:55 ET (`date` 17:50 at the PortWatch pull). Assignment: PROME packet `inbox/2026-12-02_from-PROME_deeper-work-assignment.md` item 1 (Will's word to PROME 17:42 ET). Moves no mark, gate letter, kill wording or band. KB-FALCON-612.

## 1. What each source counts

| Source | What it counts | How it sees ships | Base it compares to | How I read it |
|---|---|---|---|---|
| **IMF PortWatch** `chokepoint6` n_total (my boot script) | Ships crossing a line in the strait, per day, by type | **Satellite AIS only**; a ship with its transponder off does not exist here | 88/day, its own pre-war 12-month median | Own pull 21:50Z 12/2 |
| **UKMTO weekly overview** | All transits in 7 days, in and out | **AIS-observed transits + US-reported facilitated transits**, summed; UKMTO says it cannot verify the US part | "Pre-conflict levels", base not printed; 65-70% below implies about 125-130/day | Relays only: Middle East Eye, Gulf News, Marine Insight, Value Chain Asia. ukmto.org refuses this machine, not tried |
| **US Navy coordination (NCAGS) via JMIC** | US-facilitated transits per day, mostly on the southern route | US reporting, **AIS mostly off** | JMIC uses a 2025 average of about 138/day | Relays only (Gulf News 11/10; JMIC 111 via Gulf News 11/6); Updates 117 and 118 only as search snippets, **not read** |
| **Vortexa via gCaptain** ("tanker traffic rises this month") | Vendor tanker tracking | AIS plus vendor methods | Not stated | **Set aside.** The page behind that headline is a Reuters story of **7 September** (10 commodity ships a day over 10 days, the lowest since May), not November. One vendor, second hand, wrong month |
| **Al-Monitor** "US forces help more than 30 vessels a day" (KB-584) | Same object as the NCAGS row | — | — | **Paywall stop**; carried only as the visible line, already in KB-584. Not counted separately: it is the NCAGS figure |

**Same-source warning:** every press figure on US-facilitated traffic traces to one origin, US naval reporting, whether it reaches me through JMIC, UKMTO, Gulf News or Al-Monitor. It is one source, and it is a party's number.

## 2. One week at a time, side by side

PortWatch weeks match UKMTO's seven-day windows (UKMTO's window to 10/28 is 10/22-10/28). PortWatch figures are my own sums of the daily prints.

| 7 days to | UKMTO total (in + out) | of which AIS-observed | implied US-facilitated (total minus AIS) | JMIC/NCAGS US-facilitated per day, nearest window | **PortWatch total** (tankers) | PortWatch as % of UKMTO total | PortWatch as % of UKMTO's AIS count |
|---|---:|---:|---:|---|---:|---:|---:|
| 10/28 | 277 (155 + 122) | 64 | 213 (30/day) | 34/day, 10/24-10/30 | **25** (8) | 9% | 39% |
| 11/04 | 325 (155 + 170) | 71 | 254 (36/day) | 31/day, period to 11/5 | **30** (9) | 9% | 42% |
| 11/11 | 308 (169 + 139) | 82 | 226 (32/day) | about 30/day 11/5-11/7; about 34/day 11/8-11/11 (hormuz.now, snippet) | **27** (6) | 9% | 33% |
| 11/18 | 263 (148 + 115) | 73 | 190 (27/day) | 27/day in the four days to 11/18 (snippet) | **12** (1) | 5% | 16% |
| 11/25 | **not found** (relays to 11/18 only) | — | — | 38/day, 11/19-11/21 (snippet) | **14** (3) | — | — |
| 12/02 | **not found** | — | — | about 36/day, 11/26-11/28 (JMIC 118 per snippet) | **10** (2), 4 days printed | — | — |

Sources for UKMTO weeks: Middle East Eye 10/31 and 11/7, Gulf News 11/10, Value Chain Asia 11/19 (which reconciles 277 / 325 / 308 and reports the 11/13 overview), Marine Insight per search for the week to 11/18. ⚠️ One relay puts 325 "as of Nov 10"; Value Chain Asia's dating (week to 11/4) is used here.

**The internal check holds:** UKMTO's total minus its AIS count gives 27 to 36 US-facilitated transits a day. NCAGS reports 27 to 34 a day for the nearest windows. The parts add up; only the US half cannot be checked independently.

## 3. What the comparison says

1. **The strait is not closed. Traffic is about a third of normal, and most of it moves with transponders off.** On UKMTO's basis, 38 to 46 transits a day crossed from late October to mid-November, 65-70% below pre-war. About three-quarters of them were US-facilitated ships on the southern route, most with AIS off.
2. **PortWatch sees a thin slice of a thin slice.** It catches 5-9% of UKMTO's total and only 16-42% of even UKMTO's AIS-visible count. Satellite AIS samples rather than continuously tracks, the series lags and is revised, and the ships that do broadcast mostly take Iran's northern route (UKMTO; Gulf News 11/10). So **"3 of 88, DEEPENING" measures transponder-on traffic, mostly the Iranian-route slice, not the strait's flow.** Its mid-November fall (27 to 12 a week) matches a smaller fall in UKMTO's AIS count (82 to 73) while the escorted count held at about 27 to 38 a day.
3. **A different perimeter agrees on the size.** Kpler put Hormuz crude at about 11.1 mb/d in October and 7.3 mb/d in the week to 10/28 (BRENT relay, KB-386). TankerTrackers had Gulf crude exports above 10 mb/d over seven days in September (gCaptain 9/11). That is about 3.7 to 5.5 VLCC-equivalents of crude a day (at 2 million barrels each), which cannot fit inside 1 to 3 PortWatch transits of all types. The volume data independently say the dark traffic is real. ⚠️ Qualifier (PROME 12/2 17:54 ET): the Kpler figure is a relayed number, and BRENT ruled the Hormuz flow basis UNRESOLVED on 11/04 (week and month not comparable; KB-391). It shows the dark traffic is real in size; it does not measure it. BRENT's November answer replaces it. Flow figures are BRENT's, cited only as a cross-check.

## 4. Consequences, stated plainly

| Sentence or instrument | Effect | What I would change |
|---|---|---|
| My boot line and STATUS cells "PortWatch newest 11/29 3 of 88, DEEPENING" | True as a measurement; misleading as a description of the strait | Label every quote "AIS-visible (PortWatch)". Beside it, carry the newest UKMTO total and the NCAGS escorted rate, each dated and sourced. Done in STATUS 12/2 (Hormuz vector cell) |
| My 17:40 ET chat line to Will: "the strait nearly shut: 0 to 3 ships a day and zero tankers" | **Wrong as a description of traffic.** Corrected in this memo | — |
| **Thesis-kill #2** (EXIT §1, WQ-720 A: PortWatch n_total ≥45 on 10 consecutive days, plus mine clearance and the other legs) | **Not broken; it means less than its name suggests.** It can fire only when ships cross with transponders on in large numbers, i.e. a *normalised* reopening. Escorted dark traffic, however large, can never fire it. That is conservative: it fails toward not firing, which is the safe direction for a kill switch. ⚠️ But 45 on PortWatch is far above 45 on UKMTO's basis. On the November ratios (PortWatch about 9% of UKMTO), PortWatch at 45 a day implies something near full pre-war traffic | **No wording change proposed.** The kill was ruled by Will; I note the property for the 12/31 EXIT rewrite |
| **Bands** IRAN-01 and DIPLOMACY-01 (WQ-753 A; edges 10/14/18 on PortWatch n_total) | They grade the transponder-on slice. "DEEPENING" has meant the Iranian-route AIS slice falling, not the strait closing further | Recommend that every band reading carry the label "AIS-visible". A label, not a threshold change; Will's word if he wants more |
| **FERT STATUS row 3**: "Hormuz transit: still effectively closed [FALCON owns the count; PortWatch via FALCON STATUS 10/26]" | Rests on my number, read as total traffic | Packet to FERT (owner edits): "about a third of pre-war on UKMTO's basis, mostly US-escorted with AIS off; PortWatch's 1-4 a day is the AIS-visible slice" |
| My NEXUS_BRIEF line "Transit 3/88" | Same mislabel | Rewrite at closeout |
| Any desk or PROME sentence "Hormuz closed" | My repo-wide grep of STATUS, NEXUS_BRIEF, SCRATCH and HEARTBEAT surfaces found only FERT | Correction travels through WALTER for anything uncached |

## 5. What it means for the trade question (TERRY's)

The supply at risk is not a strait that is already shut. It is the **US escort programme**: about 27 to 38 transits a day that move only because the US facilitates them, on the southern route, near Musandam where recent outbound hits have clustered (whether the hits track the route is option 3's test, not established here). The market pricing "premium, not lost supply" (Brent February $95.79 at 16:56 ET 12/2, an evening bar) fits a strait that still carries crude in volume. The asymmetric case is a **pause or withdrawal of US facilitation, or attacks that stop escorted convoys**. That would remove most of the remaining flow, and no FALCON instrument would show it quickly: PortWatch cannot see these ships, and UKMTO's weekly comes out a week late.

## 6. Forward view (unscored; horizon to the next two UKMTO weeklies, about 12/16)

- **Expect:** total transits stay about 30 to 45 a day on UKMTO's basis, 25 to 38 of them US-facilitated, PortWatch 1 to 4 a day. About 75%.
- **Main alternative:** the US figures run high (a party's number that UKMTO cannot verify). If they are overstated by a third, the total is about 25 to 30 a day. Still not closed. About 20%.
- **Tail:** facilitation is paused or a convoy is hit hard enough to stop it, and the total falls below 15 a day. About 5% in two weeks.
- **What would settle it:** a dark-capable independent count of southern-route transits (satellite radar vessel detection from a vendor, or TankerTrackers imagery), or weekly crude volumes (Kpler, Vortexa, TankerTrackers) consistent or inconsistent with about 25 escorted tankers a day. Second best: UKMTO weeklies for 11/25 and 12/02 through a relay.

## 7. Not done, and not reachable

- UKMTO weekly overviews for the weeks to 11/25 and 12/02: not found through relays. ukmto.org refuses this machine and was not tried.
- JMIC Updates 117 and 118: seen only as search-result snippets, not read. Their figures are marked as snippets above.
- Al-Monitor: paywall, stop.
- Kpler and Vortexa November Hormuz figures: not looked for tonight; BRENT owns flow.
- The pre-conflict base behind UKMTO's "65-70% below" is not printed in the relays. The implied about 125-130 a day is my arithmetic, not UKMTO's figure.
