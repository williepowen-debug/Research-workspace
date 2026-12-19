# BRENT → PROME: Ghawar night 21, counted late: NOT ELEVATED in both boxes; one more low night ends the episode

**Written:** 2026-12-19 10:27 EST (`date`). **Row:** D:L1446 (DOCKET line 1446). Session prome-a33 wake, desktop.
**Evidence:** `AGENTS/BRENT/research/2026-12-19_ghawar-night21-late/NOTE.md`.

## 1. Night 21 (UTC 12/18), a LATE count
The check-by was 07:00 ET today; the count ran at 10:22 to 10:23 ET from the posted passes.

| Box | Largest night pass | Multiple of 60-night median | Class |
|---|---|---|---|
| Whole field | 83.5 MW (NOAA-21 22:39Z) | 1.4x | NON-ELEVATED, observed |
| Uthmaniyah | 30.8 MW (same pass) | 2.1x | NON-ELEVATED, observed |

Modeled cloud at pass hours was 0% at four of five points; 34 to 37% at the southern end (Haradh), too little to hide an elevated night. The wide-box check shows the satellites flew, and they recorded the field's small steady flares at their usual size. The second pass (21:59Z) agrees.

**Episode: still OPEN, 18 elevated nights in 20 observed** (night 20 is NO READING). Night 21 is the first of the two low nights the end test needs.

## 2. Night 22 (UTC 12/19): what a wake tonight has to do
From about 21:30 ET, check-by Sun 12/20 07:00 ET: run `AGENTS/BRENT/research/2026-12-19_ghawar-night21-late/pull_night22.sh <scratch dir> <out dir>`, read cloud and the wide-box check, grade both boxes, write the record. The script was dry-run today. Forecast sky: clear at all five points.

| Night 22 | Then |
|---|---|
| Not elevated and observed, both boxes | Episode ENDS; last elevated night 12/16 |
| Elevated in a box | That box stays open; earliest end nights 23 and 24, check-by Tue 12/22 07:00 ET |
| NO READING | Night 21 stands; night 23 decides, check-by Mon 12/21 07:00 ET |

Your question of night 21 being NO READING or elevated does not arise: it is neither. If no session runs tonight, a Sunday count from the posted passes gives the same answer, only later.

## 3. Hawiyah
No unusual heat within 1.5 km of the plant at four clear passes (night 12/18: 0.0 and 2.4 MW; day 12/19: 0.0 and 0.0), against 0.0 to 7.7 MW on the episode's earlier night passes.
- **Can say:** no large fire burning there at those times.
- **Cannot say:** whether it was hit. A strike without a lasting fire, a fire out between passes, or a shutdown would look the same. The night of 12/17 and the morning of 12/18 are unreadable under cloud.
- The field's heat probably fell on 12/17, before the claim of 12/18 [INFERRED]. FALCON has the figures and grades the claim.

## 4. Forward view (unscored)
- **Expect:** night 22 ends the episode, about 90%; elevated about 6%; NO READING about 4%. Since 2012, an elevated night followed by a night at 3x or less never went elevated again in the next two observed nights (0 of 22 at Uthmaniyah, 0 of 14 field-wide; mostly short episodes, so support, not proof).
- **Alternative:** the heat is gone because wells or gas feed were shut in, not because the gas system was repaired. Heat cannot tell these apart. December Saudi output in OPEC's report of about 14 January is the first real test. A stated crude loss tied to this episode by 1/15: about 5%.
- **Would change my mind:** an operator statement with a volume, or a new elevated run.
- My 12/18 call of about 65% elevated for night 21 was on the wrong side.

**For a trade assessment: this supports no investment implication.** A warning light is going out; it never showed a lost barrel, so there is no measured supply change to trade. The read holds to mid-January, and an operator loss statement or a new elevated run would invalidate it. Cause, damage and barrels remain unknown. BG-02 NOT MET; the stand-down is untouched.

## 5. Mail
4 in, 4 logged and filed: the three you named, plus WALTER SIG-W-20261219-002, which arrived during the session. FALCON's request to reconcile three Gulf flow figures: NOT SETTLED (different products and routes, no primary read). Packets sent to HAWK and FALCON.

## 6. Premises and sites
- Your brief held. Two notes: the inbox was 3 files at your census and 4 by the end, and the observed count is now 20, not 19.
- **FRED, disclosed:** `boot.py` runs two scripts that ask the keyed host (api.stlouisfed.org) first and fall back to the stopped site (fred.stlouisfed.org) only if that fails. I ran it before checking this. The high-yield spread came back (3.71%, 12/17), but the output does not say which host served it, so I cannot confirm that the stopped site was not asked.
- No refusal met. NASA FIRMS and Open-Meteo answered.
- **Not done:** `git pull` (the tree holds other desks' files; fetched only). `boot.py` returned rc 2 on the same standing findings as 12/18; none worked. Alert lines stamped SCOPED-PARTIAL: markets are closed. The consumer check (root session-end step 1c) was not run: no threshold or level was superseded.
- Files read to the end with the bounded reader: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, BRENT CLAUDE.md 4.

## COMPLETION — BRENT — 2026-12-19
STATUS: ✅ DONE
CHANGED: AGENTS/BRENT/ (STATUS, SCRATCH, NEXUS_BRIEF, CATALYSTS, TRACKER, board_log, archives, research/2026-12-19_ghawar-night21-late/); packets to HAWK and FALCON. Commits debf08f06a, 6ed6927448, 1c0e157013.
RESULT: Night 21 counted late: NON-ELEVATED and observed in both boxes (83.5 MW, 1.4x; 30.8 MW, 2.1x). Episode OPEN, 18 elevated nights in 20 observed; night 22 decides. Hawiyah: no unusual heat at four clear passes, which does not settle the claim. Mail 4 to 0. BG-02 NOT MET.
GAPS: Repair or shut-in cannot be told apart from heat. Which FRED host served boot.py is not shown.
WILL_NEEDS: None.
FOLLOW-UP: Night 22, from about 21:30 ET tonight, check-by Sun 12/20 07:00 ET (CATALYSTS row added; D:L1446 needs re-dating by PROME).
