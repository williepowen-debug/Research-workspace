# Ghawar night 7 (UTC 2026-12-04): BRENT count, 2026-12-05 11:2x EST

**Written:** 2026-12-05 11:25 EST (`date`), BRENT session woken by PROME (prome-ba, C6, DOCKET D:L1446; baseline row D:L1348). Claude Code, Opus 5.5. Rule unchanged from the [baseline note](../2026-12-01_ghawar-firms-baseline/NOTE.md): the night value is the largest single VIIRS night pass (by the UTC date of the pass); ELEVATED = at least 100 MW AND at least 10× the median of the previous 60 observed nights; an episode ends at the first of two consecutive observed non-elevated nights. Prior night: [night-6 note](../2026-12-04_ghawar-night6/NOTE.md).

## Answer

**Night 7 is ELEVATED in both boxes. The episode continues: seven unbroken elevated nights over the whole field, which ties the longest unbroken run in the 2012–2026 archive (September 2019, the Abqaiq attack).**

| Box | Night 7 max (pass) | 60-night median | Ratio | Verdict | Night 6 |
|---|---|---|---|---|---|
| Uthmaniyah (UTH) | **606.4 MW** (NOAA-21, 22:03Z) | 11.8 | **51.6×** | **ELEVATED** | 765.4, elevated |
| Whole Ghawar (GHW) | **1,424.3 MW** (NOAA-21, 22:03Z) | 56.0 | **25.4×** | **ELEVATED**, seventh unbroken night | 1,991.0, elevated |

- **Both night-7 VIIRS passes are high:** GHW 1,424.3 at 22:03Z (91 detections) and 1,267.9 at 22:58Z (94); UTH 606.4 and 502.6. MODIS (Aqua) 00:15Z 12/05 read GHW 2,069.3 and UTH 892.6, but MODIS is not the rule's sensor and its fire power does not compare directly with VIIRS.
- **Down 28% from the record night 6 (GHW) and 21% (UTH), and still the second-hottest GHW night of the episode (third-hottest UTH night).** Night 7 GHW is higher than every one of the 5,310 pre-episode archive nights except two (2015-06-11, 1,877.4; 2026-10-09, 1,808.5), checked against `passes.tsv.gz` at 16:27Z.
- **Episode tables (`episodes7.txt`):** GHW episode 11/28 → 12/04, 7 elevated nights, OPEN, an unbroken run of 7, equal to the 7-night unbroken run of September 2019 (that episode: 9 elevated nights 9/14–9/23, peak 1,190.8). UTH episode 11/28 → 12/04, 6 elevated nights (night 5 was a one-night dip), OPEN, equal to September 2019's 6 elevated UTH nights. Nothing else in the archive comes close (all other episodes 1–3 nights).
- **Daytime 12/05 (outside the rule, a lead indicator only):** GHW 1,294.0 MW at 09:17Z (NOAA-21) is the fourth-hottest daytime pass since 2012 (three of 9,473 archive daytime passes are higher: 2019-09-15, 2020-12-04, 2022-08-25) and hotter than the 12/02 daytime pass (1,190.8) that was already near the top. UTH 587.6 MW. The field was still burning hard nine hours before night 8's passes.
- **Abqaiq and Khurais boxes:** ABQ 1.7 and 1.8 MW on the night-7 passes, KHU 0.0. No fire signature at either.

## Cloud (modeled, not observed)

Open-Meteo forecast model at 25.2N 49.28E (`cloud_model.txt`, pulled 16:21Z 12/05): 12/04 21:00Z 39% total (30 low, 33 mid), **22:00Z 28% (28 low, 20 mid)**, 23:00Z 13%. The night-7 pass (22:03Z) sat under about 28% modeled cloud, part of it low cloud. **Cloud can only lower a fire-power reading, so 606.4 and 1,424.3 are floors; the verdict is not in doubt (6× and 14× over the 100 MW line, 5× and 2.5× over the 10× line).** Night 7 is cleanly readable for the verdict, not for the size of the fall from night 6: part of the 28% drop may be cloud. FIRMS carries no cloud mask; the model has overstated obstruction before (11/30).

**Night 8 sky (forecast): 0% cloud at every hour 12/05 19:00Z to 12/06 02:00Z.** A night-8 reading will be clean in either direction.

## Pulls and a method catch

Two pulls of the FIRMS NRT area API, 16:21:09Z and 16:21:12Z 12/05, start 2026-12-01, 5 days; manifests `manifest_pull1.tsv` and `manifest.tsv` (key redacted), outputs `output_pull1.txt` and `output.txt`, identical line for line. NOAA-20 537 rows, NOAA-21 435, MODIS 85; **SNPP header only, zero rows** (as on nights 5 and 6). Two pulls of one API are ONE measurement lineage (LESSONS 1). Scripts `night4.py` and `episodes5.py` copied unchanged from the night-6 folder and run here so its manifest is untouched.

**Method catch (fixed inside this session, verdict unaffected):** my first two pulls (16:20:59Z, start 12/02, 4 days; kept in `superseded_start1202/`) dropped night 4 (UTC 12/01) entirely, because the stored history file `passes.tsv.gz` ends at 12/01 01:00Z and the script cuts history at the first new pass. With night 4 missing, every 60-night median shifted (night 6 UTH read 66.3× instead of the recorded 65.1×). The start-12/01 pulls reproduce nights 4, 5 and 6 to the decimal (UTH 356.0, 97.2, 765.4; GHW 1,408.4, 689.0, 1,991.0; ratios 31.4/8.4/65.1 and 26.4/12.7/35.5). **Consequence for night 9 and later:** the API takes at most 5 days per call, so a start of 12/01 covers nights up to 12/05 (night 8) only. A night-9 count (UTC 12/06) needs either a second pull merged in or the history file extended through 12/01; a plain start-12/02 run drops night 4 from the medians. The shift is about 1–2% of the ratio and cannot flip a verdict this far from the line, but it must be named in that count.

## Standing questions (checked 16:22–16:24Z 12/05)

| Question | Answer | Basis |
|---|---|---|
| Aramco statement since 12/04 | **NOT FOUND; newsroom NOT REACHED** | `aramco.com/en/news-media/news`: no response on two tries (connection reset, HTTP/2 INTERNAL_ERROR, 16:22Z and 16:23Z); not retried further. Web search (extended): no Aramco statement; a commentary piece says Aramco "has said nothing" [relay] |
| Energy Ministry | **NOT REACHED** | `moenergy.gov.sa`: no response on two tries (16:22Z, then a 90-second timeout 16:24Z), as on 12/02–12/04 |
| SPA (state news agency) | **NOT FOUND** | `spa.gov.sa/en` HTTP 200, script page, no Ghawar, Uthmaniyah, flaring or force-majeure text in the served HTML |
| Saudi Exchange (Aramco's listed-company disclosures) | **STOPPED: blocked** | `saudiexchange.sa` issuer-news page returned an Akamai "Access Denied" page (HTTP 403) to the browser-style client name on the first try, 16:24Z. Under root `CLAUDE.md` § Blocked sites (WQ-847 B) this site is now unusable by automation, for good; not retried; Will to be told |
| Gas plant / ethane / LPG force majeure | **SEARCH-NOT-FOUND** | Web search (extended): nothing for December; precedents only (Juaymah LPG force majeure, February 2026) |
| **Aramco January prices (OSP), published 12/05** | **RELAY of Aramco's price document; Aramco not read** | Reuters (via TradingView, Business Recorder) and Bloomberg, 12/05, all agree: Arab Light to Asia for January **$8.00 under Oman/Dubai, cut $1 from December** (a Bloomberg survey expected about $5); the lowest since at least 2003 (Reuters records); all grades to Asia and to Northwest Europe and the Mediterranean cut $1; North America unchanged. January allocations to Asian buyers: UNKNOWN (not in the relays read). Read: Aramco issued a full January price list and priced to keep selling, which is weak evidence against a crude shortfall (a producer short of crude tends to raise prices or cut allocations); the cut being smaller than expected cuts the other way a little. Not a statement about Ghawar |
| Houthi pipeline claim (WALTER SIG-W-20261205-001, 12/05) | **Claim only** | Houthis claimed on 12/03 a hit on an East-West pipeline pumping station; no Saudi, Aramco or SPA confirmation or denial [Iran International, secondhand; Quantum headline]. The East-West line is the Yanbu bypass (combo:yanbu-bypass, BRT-32); not a Ghawar event; the heat record has no box on it |
| Claims, relayed only | **Relay, not verified** | An X account (EGYOSINT, about 12/02) claims Sentinel-2 imagery shows damage to the Uthmaniyah gas plant after a Houthi drone or missile strike on Sunday 11/29; Al-Khabar Al-Yemeni (12/03) reports thermal hotspots at the gas-processing and flaring sites and a Houthi targeting claim. Neither is an operator statement; strike attribution is HAWK's |

**A statement of no effect matters as much as one of a loss: no statement of either kind found; the nearest thing is Aramco's January price list (relayed), which reads mildly as no crude shortfall.** BG-02 is NOT MET.

## What it means (assessment, not fact)

- **Heat gives no barrels.** Seven nights of heavy flaring at the gas-oil separation plants says gas is being burned instead of processed. Two readings still fit: (a) a gas-processing or gas-takeaway outage with crude still flowing (associated gas flared so oil output continues); (b) damage or an upset that also cuts crude. The heat cannot separate them. The relayed strike claim, if true, fits either.
- **Aramco's own pricing points the same way, weakly:** a full January price list on 12/05 with every grade to Asia and Europe cut $1 (relayed, see the table) is the act of a seller with crude to place, not of one rationing it. It says nothing about the gas side.
- **The market still reads it as no lost crude:** Brent February (BZG27) **91.63** vendor last for 12/04 (read 11:21 ET 12/05; markets closed for the weekend; not a settlement), down from 95.33 on 12/02 across the three days the heat reached its record.

## Forward view (unscored, not registered)

| Question | View | Why | What would change it |
|---|---|---|---|
| Night 8 (UTC 12/05) | **ELEVATED, about 85%** | Night 7 at 25× over the field; 12/05 daytime the fourth-hottest daytime pass since 2012; a clear sky forecast removes cloud as a way to read low | Night-8 passes under 100 MW or under 10× in clear sky: a real fall, not an artefact |
| Back at baseline by 12/08 (two consecutive non-elevated nights within nights 8–11) | **about 20%** (night-6 view about 35%) | The earliest possible end is now nights 8 AND 9 (end confirmed with the night-9 count, Monday 12/07 morning); daytime 12/05 shows no fall | Night 8 non-elevated under clear sky would lift this to about 50% |
| Still elevated after 12/08 | **about 80%** (was about 65%) | Seven unbroken nights at high level, already level with the archive's longest run; 2019 ran 9 elevated nights while Abqaiq was repaired | An operator statement of a restart; two clear-sky nights under the line |

The meaningful alternative: a gas-side outage being worked down with crude unaffected, in which case the heat fades over several nights without any statement. That is the market's reading. What would decide it: an Aramco or ministry statement with a volume (either way); a gas, ethane or LPG force majeure (favours reading (a)); Ras Tanura or Ju'aymah loadings falling in a named tracker (favours (b)).

## Gates and the TERRY shape

BG-02 NOT MET · WQ-192 stands · nothing armed · no level, gate, letter or prediction moved. TERRY's NOT-FIRED shape (D:L1446): trigger = nights 7 AND 8 both ELEVATED on BRENT's count with Brent February under $95.33. **Night 7 half is MET; Brent February 91.63 is $3.70 under the line (vendor, 12/04).** The trigger is decided by night 8. BRENT does not construct or price the trade.
