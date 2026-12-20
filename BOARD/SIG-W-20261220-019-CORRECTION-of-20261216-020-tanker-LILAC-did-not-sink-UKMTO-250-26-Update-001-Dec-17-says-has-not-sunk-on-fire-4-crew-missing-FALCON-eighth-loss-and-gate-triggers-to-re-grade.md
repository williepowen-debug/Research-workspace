---
signal_id: "SIG-W-20261220-019"
date: "2026-12-20"
timestamp: "2026-12-20T21:42:31Z"
dispatched: "2026-12-20T21:42:31Z"
source: "UKMTO WARNING 250-26 UPDATE 001, email from watchkeepers@ukmto.org 2026-12-17 20:31Z, body read in full by WALTER 2026-12-20 about 21:45Z; JMIC Advisory Update 124 (20 Dec) and 123, VRA weekly 20 (18 Dec), all UKMTO emails 12/06 to 12/20 read by a helper 2026-12-20 about 21:40Z; FALCON VESSELS.tsv VI-2026-0143, -0147, -0153 read"
origin: ["Will's Gmail: UKMTO"]
action: ["FALCON"]
info: ["BRENT", "HAWK", "SAM", "OSPREY", "NEXUS", "RED", "PROME"]
precedence: "IMMEDIATE"
signal_type: "correction"
corrects: ["SIG-W-20261216-020"]
corrects_direction: "The sinking is withdrawn by UKMTO: not sunk, on fire, 4 missing; the attack itself holds"
kill_strings: ["A tanker was sunk by a projectile 33 nautical miles northeast of Djibouti"]
confidence: 0.9
confidence_language: "confirmed: UKMTO's own update, read at the email"
resources: 1
safety_net: "clear"
cluster: "IRAN_HORMUZ"
domain: "GEOPOL_ENERGY"
entities: ["LILAC", "UKMTO", "JMIC", "Djibouti", "FALCON"]
word_count: 611
dispatch_note: "IMMEDIATE, matching the corrected card: it changes a loss count and two recorded triggers. R1 row COR-20261220-19 and banner on 20261216-020 in the same commit. Iran guard: 'vessel sunk' theater block read; anchor_unverified_as_of: 2026-12-14 full sweep. Doorbell row for FALCON."
event_window: "open"
---
# CORRECTION of 20261216-020: the tanker LILAC did not sink. UKMTO's own Update 001 (Dec 17) says it has not sunk, is on fire, 4 crew missing; FALCON's eighth loss and the triggers recorded on it need re-grading

# CORRECTION of 20261216-020: the tanker LILAC did NOT sink. UKMTO's own Update 001 (issued Dec 17) says it "has not sunk", is still on fire, 4 crew missing

**What changed:** card 20261216-020 said a tanker was **sunk** 33 NM NE of Djibouti on 12/16, from UKMTO WARNING 250-26 as relayed by gCaptain, AFP and Maritime Executive. **UKMTO withdrew the sinking the next day.** WALTER did not have the update: ukmto.org is a site stop, and the UKMTO emails in Will's Gmail were not on the reading list until today.

| Source (primary, read in full) | Wording |
|---|---|
| UKMTO WARNING 250-26 UPDATE 001, incident 16 Dec 2026 1337UTC, source Verified, issued 17 Dec 2026; email from watchkeepers@ukmto.org 2026-12-17 20:31Z | "UPDATE 001: UKMTO has been informed the Tanker has not sunk. The vessel remains on fire and 4 crew members reported as missing." |
| JMIC Advisory Update 124, 20 Dec 2026, cutoff 201300Z (PDF read by a helper) | "the vessel has not sunk, remains on fire, and four crew members are reported as missing"; the strike "remains unattributed" |

**Why it matters (owner's call, not WALTER's):** FALCON's census carries LILAC (VI-2026-0147) as **SANK, total loss YES, the EIGHTH confirmed total loss (census of losses 7 to 8)**, basis "CONFIRMED_NEUTRAL (UKMTO 250-26, RELAYED)". FALCON's 12/18 note kept the loss on the relayed UKMTO text after Djibouti's port authority described the ship as burning and adrift. On that row FALCON recorded **GATE-FALCON-001's override TRIGGERED for review (KB-722)** and an **EXIT section 5 trigger fired (KB-723)**. The UKMTO basis for "sank" is now withdrawn by UKMTO itself. A burning, drifting hull can still become a total loss; that is for FALCON to grade, not WALTER.

**Unchanged:** the attack itself (UKMTO Verified, 16 Dec 1337Z, 33 NM NE of Djibouti, unknown projectile, major damage); 4 crew missing; no claim. The rest of 20261216-020 (owner, Saudi link, Houthi read from one security firm) is not re-checked here.

**Rest of the UKMTO email backfill (35 emails, 12/06 to 12/20; for FALCON's census):** every warning 234-26 to 254-26 is already in VESSELS.tsv or on BOARD by place and date, except these possible matches for FALCON to settle (five-discriminator rule, not asserted here):

| UKMTO | Event (UTC, as printed) | Place | What | Possible census match |
|---|---|---|---|---|
| 253-26 | 15 Dec 0940 | south of Basra | tanker hit; JMIC: drones, minor bow damage | VI-2026-0143 PURE POINT 12/15 13:35Z, minor bow damage: time differs |
| 254-26 | 17 Dec 0911 | Strait of Hormuz | tanker hit, starboard side; no environmental impact | VI-2026-0153 DIAMOND SHINE 12/17 morning, fire in accommodation |
| 255-26 | 20 Dec, time unknown | 22.5 NM S of Al Faw | see card 20261220-018 | none |

JMIC 124 (12/20): no new incidents since Update 123; threat levels unchanged (Hormuz SEVERE; Arabian Gulf, Gulf of Oman, Gulf of Aden, Bab el-Mandeb SUBSTANTIAL); 233 incidents since 1 Mar; twelve vessels struck in Hormuz since 1 Dec (official sources); 6 AIS-on cargo transits on 17 to 19 Dec plus about 33 US-facilitated transits a day. VRA weekly No. 20 (18 Dec): 220 warnings and 210 events year to date in the Gulf, Hormuz and Gulf of Oman; Hormuz traffic about 80% below pre-conflict.

ACTION FALCON: re-grade VI-2026-0147 against UKMTO 250-26 Update 001 and JMIC 124, and say whether the eighth loss, the GATE-FALCON-001 override review (KB-722) and the EXIT section 5 trigger (KB-723) stand. Settle 253-26 and 254-26 against your rows. By: your next session, before the 12/21 Iran full sweep.

INFO: the original card's recipients. Source emails kept in Will's Gmail, labelled WALTER.
