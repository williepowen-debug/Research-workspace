# Yanbu visibility from two free substitutes (D:L1401 piece 2)

**Written:** 2026-12-04 13:17 EST (`date`), FALCON, PROME spawn prome-8d (Claude Code, Opus 5.5, desktop). Assignment: `inbox/processed/2026-12-02_from-PROME_deeper-work-assignment.md` item 4. Carried gap this serves: KB-168 (the Yanbu terminus proxy, spec'd 9/10, unbuilt). **This is a visibility read, not the KB-168 proxy, and it builds no checker, gate or recurring report.**

## For Will (plain words)

Yanbu is Saudi Arabia's Red Sea oil port, the main exit while Hormuz is mostly shut; about 2.5 million barrels a day left it in October (Vortexa, via Rigzone). The free satellite count I use for Hormuz cannot see Yanbu at all (IMF PortWatch prints zero there every day; MEMORY 2026-11-05). I tested two free substitutes against the one known Yanbu stop on record (from 9/11 2026, "no Saudi crude has departed Yanbu since September 11", Vortexa via Argus, 9/15):

1. **Tanker counts at Bab el-Mandeb and Suez (TankerMap):** **failed that test.** During the September stop neither count moved, because Yanbu cargoes were not using Bab at the time. Since the late-September restart, the Bab crude count has tripled (about 2.7 to about 8.5 a day), which probably is Yanbu traffic heading to Asia, so today a stop would probably show, but that is untested.
2. **Dated vendor figures quoted in the press (Kpler, Vortexa via Reuters, Argus and others):** **passed** (the September stop was in print 4 days later), but they arrive irregularly; the newest Yanbu-specific figure I found is about two weeks old and second-hand.

So: I can now say what a Yanbu stop would probably look like within about a week, not prove one quickly. A big attack would still reach me first as a news event.

## 1. The two substitutes, side by side

| | Substitute 1: TankerMap chokepoint counts | Substitute 2: vendor figures quoted in the press |
|---|---|---|
| What it counts | Tanker transits at Bab el-Mandeb and the Suez Canal, crude and product, both directions, no cargo origin (vendor methodology route-versioned-v2, bab-el-mandeb-transit-v5, suez-canal-transit-v5; coverage 93.7%, confidence "unknown", warnings legacy_unknown_lineage) | Yanbu loadings in barrels a day by Kpler or Vortexa, relayed by Reuters, Argus, Rigzone, Bloomberg or secondary sites |
| Access | Free JSON, own pull 2026-12-04 18:13Z, archived `domain/tankermap/2026-12-04_bab_suez_daily_bars.csv` | Free press; primaries are paid (Will 9/22: no paid access) |
| Cadence and lag | Daily, about 1 day; series revised between vintages (MEMORY 10/07) | Irregular; none for 36 days in Oct–Nov (FAL-06, MEMORY carried item) |
| Known-positive control (9/11 stop) | **FAILED**: Bab crude 2.70/day (9/01–9/10) vs 2.79/day (9/11–9/24); Suez crude 9.70 vs 11.07. No visible change | **PASSED, n=1**: "no Saudi crude has departed Yanbu since September 11, according to Vortexa data cited by Argus" (OilPrice/Argus 9/15) and the Kpler blog the same day: about 4 days |
| Why | In September Bab crude sat at its floor (about 2.7/day), so Yanbu cargoes were not using Bab (Houthi ban era; Misbar 9/26). Suez is structurally weak for Yanbu: large tankers from Yanbu to Europe usually unload into the SUMED pipeline at Ain Sukhna rather than transit the canal, and the canal count is dominated by other trades (INFERRED) | A stop of that size is news, and the vendors publish it |

## 2. The current regime on substitute 1 (own pull, completed UTC days)

| Window | Bab crude / day (min to max) | Suez crude / day |
|---|---|---|
| 7/06–7/21 (before the 7/22 Houthi embargo) | 5.69 (3 to 10) | 9.25 |
| 7/23–8/02 (embargo) | **0.82** (0 to 3): fell within one day of 7/22 | 9.73 |
| 8/31–9/20 (before the restart) | 2.67 (0 to 7) | 10.24 |
| 9/11–9/24 (the Yanbu stop) | 2.79 (1 to 5) | 11.07 |
| 11/02–11/29 (four weeks) | **8.54** (4 to 14) | 12.39 |
| 11/30–12/03 | 7.75 (6 to 9) | 9.25 |

Weekly Bab crude: 18–19 a week through the week of 9/14, then 31, 50, 49, 64, 54, 59, 58, 57, 64, 60 (weeks of 9/21 to 11/23). The rise starts with the Yanbu restart and Vortexa's 2.4 (Sep) to 2.5 (Oct) mb/d Yanbu figures (Rigzone relay). **INFERRED, not established:** the increment of about 5.8 a day over the September floor is mostly Yanbu crude heading south to Asia. Other possible contributors: Bypass crude from Fujairah heading north to Suez, Egyptian or Sudanese cargoes; the count has no origin or direction.

## 3. What a Yanbu stop would look like, in days

| Day after loadings stop | Substitute 1 (Bab crude) | Substitute 2 (press) | Other |
|---|---|---|---|
| 0 | Nothing: tankers already loaded keep sailing | Nothing | The cause usually arrives first as news: a strike, a Saudi Civil Defence or Energy Ministry statement, a Houthi claim |
| 1–2 | Nothing reliable; daily counts range 4 to 14 in normal weeks, so one low day means nothing | Nothing | |
| 3 | First fall possible: Yanbu to Bab is about 700 nautical miles, about 2.4 days at 12 knots (own arithmetic) | Possible trade-press note | |
| 4–7 | **Signature: a 3-day Bab crude sum of 12 or less (normal about 25), then a 7-day sum under about 30 (normal about 60), back toward the September floor of about 19 a week** | **Signature: a dated sentence such as "no crude has departed Yanbu since <date>" citing Vortexa, Kpler or TankerTrackers; about 4 days in the September case** | |
| 7+ | Holds near the floor while the stop lasts | Monthly figures confirm | |

These thresholds are descriptive (what the series would show), **not a gate, alarm or registered bar**. They are fitted on one regime and never tested against a real stop in it.

## 4. Confusions to rule out

- **A Houthi enforcement event at Bab looks the same on substitute 1, and faster** (7/22: a fall within one day). GATE-FALCON-001 leg 2's exclusion clause already says a Bab step-down that coincides with a Yanbu halt is not enforcement-attributable unless a Houthi act on a hull falls in the window (`domain/FRESH_LEG_BASELINE.md` line 54). Read the two together: Bab falls + no Bab hull event + a Yanbu news event = Yanbu; Bab falls within a day + a Bab hull event = enforcement.
- **A partial cut** (for example the Kpler relay "Yanbu loadings under 3 mb/d by 11/20, roughly 38% of design capacity", secondary, outlet not pinned) would barely move substitute 1 and may never be printed by substitute 2. Neither substitute bounds a partial loss well.
- **Series revision:** TankerMap revises history between vintages; compare like-for-like vintages only.

## 5. Newest Yanbu figures found today (substitute 2), all relayed

| Figure | Period | Relay | Status |
|---|---|---|---|
| About 2.5 mb/d Yanbu crude, up from 2.4 in September | October | Vortexa via Rigzone (search summary) | REPORTED, basis crude |
| Under 3 mb/d, about 38% of design capacity | by 11/20 | Kpler via a secondary report (search summary, outlet not pinned) | REPORTED, unverified |
| Kpler expected Yanbu to return to pre-attack levels by November | forecast | Kpler media briefing 10/05 (PDF title) | forecast |
| Gulf crude and condensate 14.4 mb/d, 88% of pre-war (Gulf-wide, includes bypass) | 11/01–11/25 | Vortexa via Reuters relays (wisevoter, KFGO 12/02) | not Yanbu-specific; BRENT's lane |

**Owner note:** flows and barrels are BRENT's. This file is visibility method for my production rung and the Saudi Red Sea front, not a flow figure.

## 6. Forward view (unscored, not registered)

- **Expect:** no Yanbu stop by 12/31 (about 90%). Houthi fire at Saudi Red Sea sites continues (Jazan 11/25 and 11/26; Riyadh debris 12/3) but in 128 days only Jazan has been damaged; Yanbu's 11/5 scare was intercepted (KB-393).
- **Alternative:** a Yanbu loading halt of 3 days or more by 12/31, about 7% (my 12/2 figure to 12/09 was about 7% for a halt of any length; held, horizon extended, so slightly generous).
- **What would change my mind:** a damaging hit at Yanbu or a Petroline pumping station stated by the Saudi state; a Bab crude 3-day sum of 12 or less with no Bab hull event; a vendor "no departures" sentence.
- **Tradeability:** nothing material changed today; no TERRY packet from this piece (BRENT gets the method).

## 7. Not done

- No historical port-call series for Yanbu was found free (PortWatch blind, TankerMap has no port endpoint: `/api/analytics/ports?port=yanbu` returned 404 at 18:13Z).
- Direction of Bab transits is not available in the free JSON.
- KB-168 stays UNBUILT; this read does not discharge it.
