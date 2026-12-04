# Ghawar night 6 (UTC 2026-12-03) — BRENT count, 2026-12-04 10:47 EST

**Written:** 2026-12-04 10:47 EST (`date`), BRENT live session (Claude Code, Opus 5.5), DOCKET D:L1348. Rule unchanged from the [baseline note](../2026-12-01_ghawar-firms-baseline/NOTE.md): night value = largest single VIIRS night pass (UTC date of the pass); ELEVATED = ≥100 MW AND ≥10× the median of the previous 60 observed nights; an episode ends at the first of two consecutive observed non-elevated nights. Prior night: [night-5 note](../2026-12-03_ghawar-night5/NOTE.md).

## Answer

**Night 6 is ELEVATED in both boxes and is the episode high. HAWK's figure stands to the decimal.**

| Box | Night 6 max (pass) | 60-night median | Ratio | Verdict | Night 5 |
|---|---|---|---|---|---|
| Uthmaniyah (UTH) | **765.4 MW** (NOAA-20, 23:20Z) | 11.8 | **65.1×** | **ELEVATED** | 97.2, not elevated |
| Whole Ghawar (GHW) | **1,991.0 MW** (NOAA-20, 23:20Z) | 56.0 | **35.5×** | **ELEVATED**, sixth unbroken night | 689.0, elevated |

- **Record:** 1,991.0 MW is the **highest GHW night in the archive** (5,316 VIIRS nights, 2012-01-20 to now; prior high 1,877.4 on 2015-06-11; third 1,808.5 on 2026-10-09) [`record_max.txt`]. UTH 765.4 is the fourth-highest UTH night (top: 1,582.7 on 2015-06-11; 806.5 on 2026-11-30 of this episode).
- **Not one noisy pass:** all three night-6 VIIRS passes read high (GHW 1,841.2 at 21:37Z, 1,186.8 at 22:22Z, 1,991.0 at 23:20Z; 100–112 detections each) and MODIS 01:15Z 12/04 read 1,578.7. Daytime 12/04 lower (GHW 614.1 at 09:36Z, 107.4 at 10:34Z); daytime is not the rule's read.
- **Episode state:** UTH episode OPEN (11/28 → 12/03, 5 elevated nights; night 5 was a single-night dip, so the episode did not end). GHW episode OPEN, 6 elevated nights in an unbroken run. Archive comparison (`episodes6.txt`): only **September 2019 (Abqaiq attack)** ran longer: GHW 9 elevated nights 9/14–9/23 with a 7-night unbroken run, peak 1,190.8; this episode's peak is now 67% above 2019's.
- **Abqaiq and Khurais boxes:** 0.0–1.3 MW and 0.0–0.4 MW on every pass 12/01–12/04: **no fire signature** at either. Relevant to the Irib (Iranian state media) claim of 12/02 that Aramco facilities in Abqaiq and Khurais were targeted [Newsquawk headline via search, not opened]: the heat record does not support it (absence of heat does not prove absence of a strike).

## Cloud (modeled, not observed)

Open-Meteo forecast model, 25.2N 49.28E (`cloud_model.txt`): 12/03 21:00Z 20% (all high), 22:00Z 15% (all high), **23:00Z 0%**, 12/04 00:00Z 0%. The record pass (23:20Z) sat in modeled clear sky. **Consequence for night 5:** night 5 sat under 100% modeled high cloud (night-5 note § Cloud). The 12/03 "first decay" (UTH −73%, GHW −51%) was therefore read through cloud that can only lower fire radiative power; **night 6 shows the decay was at least partly an obstruction artefact, not a fall in flaring.** I weighted that decay too heavily on 12/03. FIRMS carries no cloud mask; the model has overstated obstruction before (11/30).

## Pulls

Two pulls, 15:45:45Z and 15:45:54Z 12/04, FIRMS NRT area API, start 2026-12-01, 4 days; pass lines and verdicts identical (`output_pull1.txt`, `output.txt`; manifests `manifest_pull1.tsv`, `manifest.tsv`, key redacted). NOAA-20 417 rows, NOAA-21 319, MODIS 55; **SNPP header only, zero rows** (as on night 5). Two pulls of one API are ONE measurement lineage (LESSONS 1); HAWK's separate run at ~15:35Z is the same lineage. Scripts copied unchanged from the night-5 folder (`night4.py`, `episodes5.py`), run here so the night-5 manifest is untouched.

## Standing questions (checked 15:46–15:55Z 12/04)

| Question | Answer | Basis |
|---|---|---|
| Aramco statement | **NOT FOUND** | `aramco.com/en/news-media/news` HTTP 200 this time (failed 12/03) but script-rendered: no news items in served HTML. The 7 "Ghawar" hits in the page are a **font name** (`font-family:"Ghawar"`), not news. Web search (extended): no Aramco statement |
| SPA statement | **NOT FOUND** | `spa.gov.sa/en` HTTP 200, script page, no Ghawar/Uthmaniyah/flaring text; web search none |
| Energy Ministry | **NOT REACHED** | `moenergy.gov.sa` HTTP 000 (no response), as 12/03 |
| Gas plant / ethane force majeure | **SEARCH-NOT-FOUND** | Web search: nothing for December; precedents only (Juaymah LPG force majeure Feb 2026; SABIC March 2026; Jubail ethane Aug 2021) |
| Media | Newsquawk 12/02 13:38Z citing Naya: satellite images show intense flaring at the Uthmaniyah gas-oil separation plants, ongoing since Sunday [headline, not opened]: the same heat signal relayed, not a statement |

## What it means (assessment, not fact)

- **Heat gives no barrels.** Record flaring at gas-oil separation plants says gas is being burned instead of processed. Two readings fit: (a) a gas-processing or gas-takeaway outage with crude still flowing (associated gas flared so oil output continues; no crude loss); (b) damage or an upset that also cuts crude. The heat cannot tell them apart. No operator statement, so **BG-02 is NOT MET** (no confirmed destroyed capacity) and WQ-192 stands.
- **The market disagrees with a supply-loss reading.** Brent February (BZG27) 95.33 on 12/02 → 92.94 on 12/03 → 90.64 at 09:47 ET 12/04 [EST vendor, about 10 min delayed, not settle]: down about 4.9% across the two days the heat rose to a record.
- **Duration odds (unscored, not registered; revises night-5's ~0/80/20):**

| Outcome | Night-5 odds | Now | What moved it |
|---|---|---|---|
| Back at baseline by 12/08 (needs two non-elevated nights first, earliest nights 7 and 8) | ~80% | **~35%** | Night 6 re-intensified to an archive record; the night-5 decay was cloud-read |
| Still elevated after 12/08 (lasting damage or long repair) | ~20% | **~65%** | Six unbroken GHW nights at rising intensity; only 2019 ran longer (9 nights) |

- **What would change my mind:** an Aramco, SPA or ministry statement with a volume (decisive either way); SABIC or other ethane/gas force majeure (favours reading (a)); Ras Tanura or Ju'aymah loadings falling in a named tracker (favours (b)); nights 7 and 8 both non-elevated under clear sky (episode end).

## Gates

BG-02 NOT MET · WQ-192 stands · nothing armed · no level, gate, letter or prediction moved. Night 7 (UTC 12/04) countable from about 21:30 ET tonight; nights 7 and 8 on PROME's 12/05 row.
