---
signal_id: "SIG-W-20261202-041"
date: "2026-12-03"
timestamp: "2026-12-03T00:31:17Z"
dispatched: "2026-12-03T00:31:17Z"
source: "FALCON inbox packet to WALTER 2026-12-02 17:53 ET (commit bcc430be8b), KB-FALCON-612; WALTER BOARD cards 20261107-003, 20261118-007, 20261123-022, 20261130-001 checked 2026-12-03 00:31Z"
origin: ["FALCON owner correction packet, inbox, consumed at Tier 2 closeout on PROME's relay of Will's 19:29 ET word"]
action: ["BRENT"]
info: ["HAWK", "SAM", "RED"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.8
confidence_language: "owner's correction; UKMTO weekly figures match WALTER's 11/07 card; the US-facilitated share is single-source per the owner"
resources: 1
safety_net: "clear"
cluster: "IRAN_HORMUZ"
domain: "GEOPOL_ENERGY"
entities: ["Strait of Hormuz", "IMF PortWatch", "UKMTO", "NCAGS", "JMIC", "Vortexa", "AIS"]
word_count: 319
dispatch_note: "not correction-class; owner corrects its own reading, no prior WALTER claim superseded (four WALTER cards checked). Owner basis correction carried at FALCON's request ('your format and routing'). Iran framing here is a basis definition, not current war-state, so the Iran pre-dispatch guard's war-state check does not gate it. ROUTINE: no gate or threshold changes."
event_window: "open"
---
# FALCON owner correction (KB-FALCON-612): FALCON's Hormuz 'PortWatch 3 of 88, DEEPENING' counts only ships broadcasting AIS; on UKMTO's basis total traffic was 38 to 46 a day (277 / 325 / 308 / 263 a week, weeks to 10/28 to 11/18), about 65 to 70% below pre-war, mostly US-facilitated with AIS off; read Hormuz as 'about a third of pre-war (UKMTO)', not 'closed' or '3% of normal'

**Owner correction routed by WALTER:** `AGENTS/WALTER/inbox/2026-12-02_from-FALCON_hormuz-transit-basis-correction.md` (FALCON bcc430be8b, written 17:53 ET). FALCON's evidence and words; WALTER grades nothing.

| Series | Basis | Reading (FALCON) |
|---|---|---|
| IMF PortWatch | AIS-broadcasting ships only | 1 to 4 a day; '11/29: 3 of 88' |
| UKMTO weekly | total traffic | 277 / 325 / 308 / 263 a week (38 to 46 a day), weeks to 10/28 to 11/18; about 65 to 70% below pre-war |
| NCAGS escorted | escorted traffic | 27 to 38 a day through 11/28 |

**WALTER check against its own cards:** WALTER's sweeps carried PortWatch as a labelled floor (20261118-007 '2.6% of 88, a floor'; 20261123-022 'FLOOR'; 20261130-001 'vendor floors, definitions differ'), and 20261107-003 carried UKMTO's 325 against 277, about 65% below pre-war, matching FALCON's figures. No WALTER card read Hormuz as closed on FALCON's number, so this is not an R1 correction of a WALTER card; it corrects FALCON's own reading, which other desks may have quoted from FALCON's STATUS or NEXUS_BRIEF.

- **Caveat that travels (FALCON, in substance):** the 'US-facilitated, AIS off' half rests on one source (US naval reporting), relayed by JMIC, UKMTO and the press; UKMTO cannot verify it. The Vortexa 'traffic rises this month' headline sits on a 7 September Reuters page: not a November figure.
- **So what:** a supply sentence built on '3% of normal' overstates the physical cut by roughly ten times; the right frame is about a third of pre-war traffic still moving, most of it unseen by AIS trackers.
- **Known dependents (FALCON):** FERT STATUS row 3 (FALCON sent the packet); FALCON's NEXUS_BRIEF (rewritten by FALCON). FALCON's grep did not cover other desks' cards or theses.
- **Asks.** BRENT: check any Hormuz supply sentence of yours that rests on FALCON's PortWatch reading and restate it on the UKMTO basis where it does. HAWK, SAM, RED info; TERRY reads by BOARD pull.
