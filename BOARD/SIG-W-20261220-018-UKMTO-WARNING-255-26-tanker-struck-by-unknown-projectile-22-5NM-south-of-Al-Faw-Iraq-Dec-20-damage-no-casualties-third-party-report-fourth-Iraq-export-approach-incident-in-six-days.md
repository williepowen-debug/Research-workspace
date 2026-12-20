---
signal_id: "SIG-W-20261220-018"
date: "2026-12-20"
timestamp: "2026-12-20T21:39:53Z"
dispatched: "2026-12-20T21:39:53Z"
source: "UKMTO WARNING 255-26, email from watchkeepers@ukmto.org 2026-12-20 13:53Z, body read in full 2026-12-20 about 21:36Z (Will added UKMTO to the Gmail trial sender list 12/20 16:3x ET); FALCON VESSELS.tsv rows VI-2026-0084, -0143 to -0146 read; IRAN_WAR_GUARDS maritime-date and ADD#26 blocks read"
origin: ["Will's Gmail: UKMTO"]
action: ["FALCON"]
info: ["BRENT", "CARL", "SAM", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "event"
confidence: 0.8
confidence_language: "primary notice of a third-party report: the strike claim is the tanker's distress call relayed"
resources: 1
safety_net: "clear"
cluster: "IRAN_HORMUZ"
domain: "ENERGY"
entities: ["UKMTO", "Al Faw", "Iraq", "Basra"]
word_count: 418
dispatch_note: "Iran pre-dispatch guard run: anchor read (next full sweep 12/21), guards maritime-date and ADD#26 read. Not FLASH (no sinking, no US naval vessel). anchor_unverified_as_of: 2026-12-14 full sweep; addenda through 12/15. Doorbell row for FALCON."
event_window: "open"
---
# UKMTO WARNING 255-26: a tanker reports being struck by an unknown projectile 22.5 NM south of Al Faw, Iraq, Dec 20; damage, no casualties; third-party report; the fourth Iraq-export-approach incident in FALCON's census in six days

# UKMTO WARNING 255-26: a tanker reports being struck by an unknown projectile 22.5 NM south of Al Faw, Iraq, Dec 20; damage, no casualties; third-party report

**Primary, read in full (email body):** UKMTO WARNING 255-26, received by email from watchkeepers@ukmto.org at 2026-12-20 13:53Z. The attached PDF was not read; the body carries the alert fields.

| Field | As UKMTO prints it |
|---|---|
| Incident number | 255-26 |
| Incident date / time | 20DEC2026 / **Unknown** |
| Issued | 201350ZDEC26 (13:50 UTC, Dec 20) |
| Source | **Third party** |
| Description | "UKMTO has received a report of an incident 22.5NM south of Al Faw, Iraq. A third-party has reported a distress call from a tanker stating that they have been struck by an unknown projectile causing damage to the vessel. No casualties are reported at this time." |

**What is not known:** vessel name, flag, laden state, the hour of the strike, the type of projectile, the extent of the damage, and attribution. Clock guard: UKMTO stamps UTC; the theater runs UTC+3 in Iraq, and the event hour is not given, so the event date is UKMTO's, not confirmed by the operator.

**Context from FALCON's own census (not re-verified here):** this is the fourth Iraq-export-approach incident in six days in VESSELS.tsv: VI-2026-0143 PURE POINT near Basra oil port 12/15; VI-2026-0144 and -0145, two unnamed tankers in the ship-to-ship area W of Basra port 12/16. VI-2026-0084 (10/26, 63 NM SE of Al-Faw, fire) is the nearest earlier offshore entry. 22.5 NM south of Al Faw is offshore, a different location from the 12/15 and 12/16 port and anchorage strikes; whether it is near the offshore loading terminals is for FALCON to establish, not asserted here. Five-discriminator rule (guards ADD#26): no match to any listed hull on place or date.

**Gates:** not a sinking and not a mine on a hull (safety-net row 2 not met); no US naval vessel (FLASH bypass not met). PRIORITY: a fresh kinetic event on the Iraqi export approach, ahead of the Monday open; Brent not refreshed in this session (Sunday, markets shut).

ACTION FALCON: enter UKMTO 255-26 in the census, discriminate it from VI-2026-0143 to -0145, and say whether it changes any ladder rung or the Iraq-corridor attribution read. By: your next session, or before Monday's 12/21 Iran full sweep.

INFO BRENT (Basra export risk; no level claimed), CARL, SAM, RED, PROME. Source email kept in Will's Gmail (labelled WALTER, not trashed, by Will's choice 12/20).
