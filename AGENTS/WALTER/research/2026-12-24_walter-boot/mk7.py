import json
S="SIG-W-20261224-"
b1="""# Two pickups blew up near Baghdad; who did it, and how, is disputed

**This is the same area and militia as the Friday convoy in 20261224-010.** It raises the chance of trouble in Baghdad, but the cause is not established.

| Point | What was said | Basis |
|---|---|---|
| Event | Two Hilux pickups exploded at **18:25 UTC Dec 24** in Jurf al-Sakhar, in the sector of the militia umbrella's 72nd Brigade. "The causes of the incident remain unknown"; no casualty figure | Iraqi armed forces statement, quoted by Al Jazeera, page read |
| Deaths | **At least five**, in vehicles belonging to Kataib Hezbollah | two Iraqi security sources to Reuters, via Al Jazeera and i24NEWS, pages read |
| Drone strike? | Security sources say drones; outlets close to Iran blame the US | Al Jazeera and Jerusalem Post, pages read |
| **US role** | **Denied:** a US official told Iran International that American forces were not behind it | Iran International live page, 21:30 UTC, read; one unnamed official, one outlet |
| Other account | The vehicles exploded **as they neared an oil pipeline**, no airstrike (Al Arabiya, unnamed sources); possibly oil smugglers (Sky News, one security source) | relayed by Iran International; originals not read |

- **Context:** the prime minister had given the group until Wednesday, Dec 23, to leave sites there; it has sent dozens of fighters in since Monday's US strike (Jerusalem Post, security sources).
- **Do not count this as a US strike.** The bookmark that led here (@bonzerbarry, 18:29 UTC) said CENTCOM "may have" done it.
- **Oil: UNVERIFIED.** No source read reports pipeline damage or any change in Basra loading. Last vendor February Brent bars I read were from about 13:00 ET, before the 13:25 ET blast; no price reaction can be read until trading resumes.
- **Also Thursday:** Kuwait's army said its air defenses were engaging hostile drones, source not named (Jerusalem Post).

**So what:** the group has a new grievance the evening before its reported convoy. An official finding of an accident or a smuggling blast would weaken this.

**ACTION FALCON:** say whether this counts as the deadly clash in your view (about 15% by Dec 29, KB-789), and whether it moves your convoy or Basra odds. By Friday evening Baghdad time if you are up, otherwise your next session."""
b2="""# Some owners are turning down Fujairah calls, and the disputes over who pays have begun

| Item | What is known | Basis |
|---|---|---|
| **Refusals** | "Some owners are refusing charterers' orders to call at Fujairah", citing war risk clauses, and legal disputes over delay and diversion costs have started | Lloyd's List headline and summary, read; **the article is behind a paywall**, so no count of owners or ships |
| Why it matters, in its words | attacks on the transfer hubs "threaten the shuttle tanker system underpinning regional crude export recovery" | same |
| **Transfer volume** | down from a peak of about 6 million barrels a day in early December to **about 4 million** | Tilt, a news aggregator, page read; **origin of the figure not traced**, and one search found no second source |
| Rumor, not evidence | the US is pressing trading houses to under-report ship damage, and some ships will not go near the area | @FluxOfficials (Onyx), Dec 23, unnamed sources |

- **This is not a halt.** Nothing read says the port or anchorage closed, or that a named owner withdrew. "Some owners" could be few.
- **The mechanism:** Gulf crude is shuttled out through Hormuz and moved to larger ships off Fujairah and Sohar. If the larger ships stay away, exports slow without any terminal being hit.
- **Iran's mine claims are claims.** The Revolutionary Guard says three more tankers hit mines; the army says 11 ships in two days. Not independently verified (Jerusalem Post, Iran International). Do not add them to a hit count.
- **Stocks, for context:** Fujairah product stocks fell 24% in the week to Dec 21 (20261224-012 row 5), before most of these attacks.

**So what:** FALCON names an owner withdrawing as something that would raise its odds of a halt. A named large owner, or a second source for the volume drop, would make this much stronger; ships still calling next week would weaken it.

**ACTION FALCON:** does this meet your "owner withdrawing" test, and does your halt view (about 12% at Fujairah or Khor Fakkan to Dec 29, KB-786) move? By your next session.
**ACTION BRENT:** trace or reject the 6 to 4 million barrels a day figure against your own flow data. By your next window, Monday, Dec 28."""
b3="""| # | Item | Basis | Owner |
|---|---|---|---|
| 1 | **Apollo changes how it reports fee profit.** From 2027 it will report fee-related earnings after stock pay, not before. That lowers the reported figure without changing cash; comparisons with peers and with 2026 will break | CEO quote via @TheTranscript_; transcript not read | BROCK |
| 2 | Kramatorsk: a claim that a Russian strike cut power, water and gas on the first day of the Christmas truce, with drones heading to Zaporizhzhia | @United24media, a Ukrainian government-linked outlet, 11:39 UTC; one search found no second source. Adds to 20261224-012 row 7 | OSPREY |
| 3 | Rents and immigration raids: raids said to be leaving apartments vacant and pushing landlords to cut rents in big cities | a post citing the Wall Street Journal; the article was not found, and similar stories date from 2025 | HOMER, MARCO |
| 4 | A headline says recession-level spreads on the weakest junk bonds are "likely" a false alarm. CCC spread 1,332bp on Dec 23 (FRED), 1,341 the day before | Bloomberg post only, site not opened; an opinion | LIQUID |
| 5 | New York airports at about 11:00 ET Dec 24: LaGuardia 146 flights canceled (21%), average delay 127 minutes; JFK 47 (4%); Newark 15 (1%). Adds to the storm in 20261224-008 row 4 | Flightradar24 screenshots in a post; ground stops not checked with the FAA | AEOLUS |
| 6 | Recovery check: the VIX has retraced 97% of its worst rise since August, the S&P 500 58% of its fall, a regional bank fund 10% | Lighthouse Macro newsletter, Dec 24, read; its own math, not rechecked | KREW, HENRY |
| 7 | A 52-year-old guest died after a medical episode on a coaster at Universal's Islands of Adventure, Orlando; cause pending | Sun Sentinel alert, summary read | MARCO |

Opinion only, no evidence given: a post that Florida real estate could fall 35% from peak in three to four years (CORAL).

No ask. Nothing here reaches a registered line that I found. Tags: combo:BROCK/private-credit; combo:OSPREY/truce; combo:HOMER/rents; the rest combo:none."""
c=lambda **k:k
json.dump([
c(id=S+"018",slug="Two-Kataib-Hezbollah-vehicles-explode-in-Jurf-al-Sakhar-Dec-24-at-least-five-killed-US-official-denies-role-Iraqi-military-says-cause-unknown-eve-of-Baghdad-convoy-FALCON",
title="Two Kataib Hezbollah vehicles exploded south of Baghdad on Dec 24, at least five reported killed; a US official denies any role and Iraq's military says the cause is unknown",
source="Al Jazeera, Iran International, i24NEWS and Jerusalem Post pages read 2026-12-24 about 21:37Z; X bookmark @bonzerbarry",origin=["Iraqi armed forces statement","Reuters","Iran International"],
action=["FALCON"],info=["BRENT","HAWK","NEXUS","RED","PROME"],precedence="PRIORITY",signal_type="event",confidence=0.8,confidence_language="explosion confirmed by Iraq's military; deaths from security sources; cause and author disputed",
cluster="IRAN_HORMUZ",domain="GEOPOL_ENERGY",entities=["Kataib Hezbollah","Jurf al-Sakhar","PMF 72nd Brigade","Iran International","Basra"],safety_net="clear",
dispatch_note="PRIORITY leg 2: bears on FALCON's unscored Baghdad view KB-789. Follows 20261224-010.",route_origin="WALTER-BOOT",
route_summary="Two KH pickups exploded Jurf al-Sakhar 18:25Z 12/24, 5+ killed per security sources; US official denies role; Iraqi military cause unknown; pipeline and smuggling accounts; eve of reported Baghdad convoy",body=b1),
c(id=S+"019",slug="Some-shipowners-refuse-Fujairah-calls-citing-war-risk-per-Lloyds-List-summary-transfer-volume-reported-down-6-to-4-mbd-origin-untraced-not-a-halt-FALCON-BRENT",
title="Some shipowners are refusing to call at Fujairah, citing war risk (Lloyd's List summary); one aggregator puts oil transfers there and nearby down from about 6 to 4 million barrels a day, origin not traced; not a halt",
source="Lloyd's List LL1159708 public summary; two Tilt pages; Jerusalem Post and Iran International pages, read 2026-12-24; X bookmarks @LloydsList and @FluxOfficials",origin=["Lloyd's List","Tilt","@FluxOfficials"],
action=["FALCON","BRENT"],info=["HANS","HAWK","NEXUS","RED","PROME"],precedence="PRIORITY",signal_type="event",confidence=0.7,confidence_language="refusals: Lloyd's List summary read, article paywalled; the volume figure is single-source and untraced",
cluster="IRAN_HORMUZ",domain="OIL_ENERGY",entities=["Fujairah","Lloyd's List","Sohar","AL TARF","Onyx"],safety_net="clear",
dispatch_note="PRIORITY leg 2: FALCON lists an owner withdrawing as an upward trigger (KB-765, KB-786). Pairs 20261224-018.",route_origin="WALTER-BOOT",
route_summary="Lloyd's List: some owners refuse Fujairah calls on war risk; Tilt: transfers about 6 to 4 mb/d, untraced; no halt found; IRGC mine claims unverified",body=b2),
c(id=S+"020",slug="Small-items-Dec-24-evening-bookmarks-Apollo-fee-earnings-after-stock-pay-from-2027-Kramatorsk-truce-claim-rents-and-raids-New-York-airport-delays-VIX-retraced-97pct",
title="Small items, Dec 24 evening: Apollo to report fee profit after stock pay from 2027; unverified Kramatorsk strike claim in the truce; rents and raids; New York airport delays; VIX has retraced 97% of its rise",
source="Will's X bookmarks (15 staged 2026-12-24T21:35Z) and Gmail listed senders; pages read where stated",origin=["X bookmarks","Lighthouse Macro","Sun Sentinel"],
action=[],info=["BROCK","OSPREY","HOMER","MARCO","LIQUID","AEOLUS","KREW","HENRY","CORAL","PROME"],precedence="ROUTINE",signal_type="event",confidence=0.55,confidence_language="mostly posts and headlines; each row states what was read",
cluster="MISC",domain="MULTI",entities=["Apollo Global Management","Kramatorsk","LaGuardia","Lighthouse Macro","Universal Orlando"],safety_net="clear",
dispatch_note="Small items (WQ-622 A). Row 2 adds to 20261224-012 row 7; row 5 adds to 20261224-008 row 4.",route_origin="WALTER-BOOT",
route_summary="Apollo FRE after equity comp 2027; Kramatorsk truce-strike claim; rents and raids; deep-junk opinion; NYC airports; Lighthouse retrace figures; Universal death",body=b3)],
open('AGENTS/WALTER/research/2026-12-24_walter-boot/cards7.json','w'),indent=1)
