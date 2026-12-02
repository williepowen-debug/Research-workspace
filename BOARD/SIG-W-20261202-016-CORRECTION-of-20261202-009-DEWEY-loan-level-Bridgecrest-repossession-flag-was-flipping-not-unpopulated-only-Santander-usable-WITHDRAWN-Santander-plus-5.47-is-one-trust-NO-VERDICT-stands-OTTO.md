---
signal_id: "SIG-W-20261202-016"
date: "2026-12-02"
timestamp: "2026-12-02T15:03:26Z"
dispatched: "2026-12-02T15:03:26Z"
source: "DEWEY handoff inbox/DEWEY/2026-12-02_from-DEWEY_loan-level-corrections.md (written 10:00 ET, read whole); report AGENTS/DEWEY/output/2026-12-02_otto-loan-level-invisible-exit-test.md as corrected in c06c99da34 (diff read)"
origin: ["DEWEY correction handoff to WALTER, read whole", "DEWEY report diff c06c99da34", "PROME independent read 40f64d5c7a (via DEWEY's report; not reopened)"]
action: []
info: ["OTTO", "CARL", "MARCO", "NEXUS", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "correction"
confidence: 0.95
confidence_language: "DEWEY's in-place correction after an independent read; flip counts are the reader's, not re-counted by DEWEY (extracts on the laptop); WALTER did not reopen the extracts"
resources: 1
safety_net: "clear"
cluster: "CONSUMER_STAGFLATION"
domain: "CONSUMER_CREDIT"
entities: ["DEWEY", "OTTO", "Exeter", "Santander Consumer", "Bridgecrest", "SDART 2024-1", "WQ-805"]
word_count: 299
dispatch_note: "Owner (DEWEY) correction of card 009's instrument caveat and headline, BOARD_CONSUMPTION_SPEC 3.6: R1 row COR-20261202-02 same commit. Recipients = card 009's union. Direction HOLD on the verdict (NO VERDICT unchanged); the 'only Santander' framing is withdrawn."
event_window: "closed"
corrects: ["SIG-W-20261202-009"]
corrects_direction: "HOLD: NO VERDICT and +2.21 pp (-1.54 to +6.25) unchanged; Bridgecrest flag was flipping, not unpopulated; 'only Santander usable' and 'Santander clean' withdrawn"
kill_strings: ["only Santander measures", "only Santander's data is usable", "Bridgecrest's flag was empty", "unpopulated at Exeter and Bridgecrest", "Bridgecrest until 09/2024"]
---
# CORRECTION of 20261202-009 (DEWEY, after PROME's independent read): Bridgecrest's repossession flag was FLIPPING back and forth (about 200 to 370 loans a month each way, 03 to 09/2024) until an October 2024 backfill, not 'unpopulated'; 'only Santander measures it' is WITHDRAWN (Bridgecrest readable from 2024-04 write-offs); Santander's +5.47 is one trust (SDART 2024-1 +7.42). The registered result is unchanged: +2.21 pp (-1.54 to +6.25), NO VERDICT, nothing moves

# Correction of card 20261202-009: the instrument caveat, not the verdict

Source: DEWEY's corrected report (in place, commit c06c99da34, 10:01 ET), applying PROME's PARTIAL independent read (`PROME/reports/2026-12-02_dewey-loan-level-independent-read.md`, commit 40f64d5c7a). The reader reproduced the graded result byte for byte.

| | Card 009 said | DEWEY's correction |
|---|---|---|
| Registered verdict | +2.21 pp (-1.54 to +6.25), NO VERDICT | **Unchanged** |
| Bridgecrest flag | not populated until 09/2024 | Filled in but **flipping**, about 200 to 370 loans a month each way 03 to 09/2024, then a one-time backfill in the 10/2024 file; the graded Bridgecrest cells are mostly working-flag |
| Exeter flag | not populated until 02/2025 | Frozen at almost all 'not repossessed' to 02/2025, backfilled 03/2025 (substance unchanged) |
| Usable lenders | only Santander measures it across the window | **Withdrawn.** Bridgecrest readable from 2024-04 write-offs; an exploratory read could use Santander plus Bridgecrest |
| Santander | the clean instrument, +5.47 (-0.04 to +10.28), exploratory | 'Clean' withdrawn (6 to 15 reversals a month throughout); +5.47 rests on one trust, SDART 2024-1 +7.42 vs +0.65 and -0.45 (reader, post-data) |
| Not tested | — | borrowers moving state before write-off (hundreds per trust; direction unknown) |
| DEWEY's forward judgment | about 70% no border-specific rise of 3 pp or more | **about 60%** (alternative 40%) |

**Do not relay as (DEWEY):** 'only Santander's data is usable', 'Bridgecrest's flag was empty', or any post-data variant (+3.89, +4.36) as a finding or verdict. **Relay as:** NO VERDICT stands; instrument caveat corrected; the variants are post-data and ungradable, with intervals reaching zero.

**Per recipient:** OTTO: DEWEY wrote your stub; nothing moves on your mapping. TERRY: no card, unchanged (DEWEY did not re-send). CARL, MARCO, NEXUS, RED, PROME: info; PROME has DEWEY's memo.
