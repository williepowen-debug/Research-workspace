import json
D="AGENTS/WALTER/research/2026-12-26_morning-boot/"
b="""# Baghdad: no attack found 12 minutes past the militia's hour; its statement also threatens the UAE

**Update to 20261226-001. No attack found on pages read at 15:12Z Dec 26. That is early and is not proof of none.**

| Point | What was found | Basis |
|---|---|---|
| **After 15:00Z** | No attack on the front pages of 964media, Iran International, Kurdistan24 or Al Jazeera's Iraq page | read [P], 15:12Z |
| **UAE** | Kataib Hezbollah's statement says the UAE leadership will pay a "heavy price" for its representative in Baghdad | Press TV, 14:32Z, read [P] |
| **Arrests** | 10 commanders and members reported held; a security official says the operation is continuing | Press TV citing media reports; The National; read [P] |
| **Forces** | Army columns moving from Taji toward the Green Zone | 964media, headline only |
| **Warning** | A source close to the group: Baghdad could slide into military confrontation | Kurdistan24, headline only |
| **Talks** | Iran's foreign minister phoned Iraq's and offered to help dialogue; the Iraqi delegation's office denies it left Tehran early | 964media, headlines only |

**Unconfirmed:** an undated page (mytaiwanlife.com) says smoke is rising from the embassy. It is probably an older attack; embassy attacks were reported in March 2026.

**So what:** the UAE threat widens the possible targets to a Gulf oil exporter. No attack on the UAE tied to it was found.

**ACTION FALCON:** do your unscored odds to Dec 29 move (deadly clash about 25%; attack on US forces or diplomatic sites in Iraq about 20%; Basra stop about 20%), and does the UAE threat change your Fujairah or Khor Fakkan halt line (about 14%)? In today's read.
"""
c=[dict(id="SIG-W-20261226-004",slug="Baghdad-no-embassy-attack-found-to-1512Z-Kataib-Hezbollah-statement-also-threatens-UAE-arrests-continuing-FALCON",title="Baghdad: no embassy attack found to 15:12Z Dec 26; Kataib Hezbollah's statement also threatens the UAE; arrests continuing",body=b,source="Press TV; The National; 964media; Kurdistan24; Iran International; Al Jazeera; pages read 2026-12-26 15:02Z to 15:12Z",origin=["Press TV","The National","964media","Kurdistan24","Iran International"],action=["FALCON"],info=["BRENT","HAWK","RED","PROME"],precedence="PRIORITY",signal_type="event",confidence=0.8,confidence_language="reports: the UAE threat is from Press TV's account of the statement; no attack found is a search result, not proof",cluster="IRAN_HORMUZ",domain="GEOPOL_ENERGY",entities=["Kataib Hezbollah","US Embassy Baghdad","Ali al-Zaidi","UAE","Iraq"],dispatch_note="PRIORITY leg 2: bears on FALCON's Iraq and Fujairah odds to Dec 29. Update to 20261226-001.",route_summary="No Baghdad embassy attack found to 15:12Z 12/26; KH statement also threatens UAE leadership; 10 reported held, arrests continuing",event_window="closed",safety_net="clear",route_origin="WALTER-SEARCH")]
json.dump(c,open(D+"cards4.json","w"),indent=1)
