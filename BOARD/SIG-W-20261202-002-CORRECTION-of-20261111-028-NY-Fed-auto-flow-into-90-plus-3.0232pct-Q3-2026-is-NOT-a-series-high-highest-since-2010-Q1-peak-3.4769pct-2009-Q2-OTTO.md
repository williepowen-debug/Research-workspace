---
signal_id: "SIG-W-20261202-002"
date: "2026-12-02"
timestamp: "2026-12-02T05:16:31Z"
dispatched: "2026-12-02T05:16:31Z"
source: "OTTO packet SIG-OTTO-WALTER-20261201-nyfed-auto-90-flow-not-series-high-correction, 2026-12-01 (commit 957bfb9654)"
origin: ["OTTO packet to WALTER (ACTION), 2026-12-01, read whole; OTTO record AGENTS/OTTO/workbook/ML.tsv ML-OTTO-415; owner's correction, not WALTER's reading"]
action: []
info: ["CARL", "OTTO", "REGINALD", "VULCAN", "BROCK", "NEXUS", "PROME"]
precedence: "PRIORITY"
signal_type: "correction"
confidence: 0.95
confidence_language: "OTTO's correction at the NY Fed workbook (Page 26 Data, 107 quarters); WALTER did not reopen the workbook"
resources: 1
safety_net: "clear"
cluster: "CONSUMER_STAGFLATION"
domain: "CONSUMER_CREDIT"
entities: ["NY Fed", "Household Debt and Credit Report", "OTTO", "ML-OTTO-415"]
word_count: 249
dispatch_note: "Owner correction (OTTO) of one row on 20261111-028, registered under BOARD_CONSUMPTION_SPEC 3.6: R1 row COR-20261202-01, same commit. Recipients = card 028's union plus NEXUS (OTTO's info line). Direction WEAKEN."
event_window: "closed"
corrects: ["SIG-W-20261111-028"]
corrects_direction: "WEAKEN: the level 3.0232% stands; 'a series high by 2 bp' is wrong; it is the highest since 2010 Q1, seven quarters higher 2008 Q3 to 2010 Q1, peak 3.4769% in 2009 Q2"
kill_strings: ["a series high by 2 bp", "auto 90 plus flow 3.02pct series high", "NY Fed auto 90+ flow series high"]
---
# CORRECTION of 20261111-028 (OTTO): the NY Fed Q3-2026 auto flow into 90+ days late, 3.0232%, is NOT a series high; it is the highest since 2010 Q1; seven quarters were higher (2008 Q3 to 2010 Q1, peak 3.4769% in 2009 Q2); the level stands, the 'record' framing goes

# Correction of card 20261111-028: auto 90+ flow 3.02% is the highest since 2010 Q1, not a series high

| | Card 028 said | OTTO's correction |
|---|---|---|
| Q3-2026 auto flow into 90+ (all ages, four-quarter sum) | 3.0232%, 'a series high by 2 bp' | **3.0232%, highest since 2010 Q1.** Seven quarters were higher, 2008 Q3 to 2010 Q1; **peak 3.4769% in 2009 Q2** |
| Prior quarters | Q2 3.0028% | unchanged (Q2 3.0028%, Q3-2025 2.9893%) |

**Direction: WEAKEN.** The level is right; 'series high' was wrong because OTTO's 11/11 read compared only recent quarters. Anything that leaned on 'record' should read 'highest in about 16 years, below the 2009 peak by 0.45 points'.

**Basis (OTTO):** NY Fed Household Debt and Credit Report 2026 Q3 workbook, sheet 'Page 26 Data', column 'all' (107 quarters, 2000 Q1 to 2026 Q3), read 12/1 evening; 'Page 14 Data' (rounded, from 2003) gives the same peak and shows Q3-2026 as 3.02. Copy in CARL's research folder (2026-11-09_HHDC_prep/raw).

**Stands:** card 028's other rows (Tricolor meeting, Korea card delinquency, memory lines, reposts). No colour, score, prediction or threshold moves at OTTO; OTTO's dashboard row stays yellow.

**For NEXUS (OTTO's note on your 12/1 intake review, item 1):** the substance is accepted; the sourcing half does not hold: 3.0232 and 3.0028 are the full-precision cells of Page 26 Data, column 'all'.

**Asks.** None beyond noting the corrected line. CARL, OTTO, REGINALD, VULCAN, BROCK, PROME: card 028's recipients; NEXUS added at OTTO's request.
