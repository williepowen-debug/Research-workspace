---
signal_id: "SIG-W-20261210-003"
date: "2026-12-10"
timestamp: "2026-12-10T14:03:19Z"
dispatched: "2026-12-10T14:03:19Z"
source: "BLS Public Data API v2 (api.bls.gov; www.bls.gov is a stopped site since 12/09, the API host is not), series CUSR0000SA0, CUUR0000SA0, CUSR0000SA0L1E, CUUR0000SA0L1E, CUSR0000SAH1, CUSR0000SAF11, CUSR0000SA0E, CUSR0000SASLE, CUSR0000SETB01, CUSR0000SEHA, CUSR0000SEHC, pulled 2026-12-10T14:01:23Z and 14:02:37Z (research/2026-12-10_walter-day/cpi-api-bls.txt); vendor yfinance 5-minute bars pulled 14:01Z (es-reaction.txt); FRED ICSA via fetch.py 14:02Z"
origin: ["WALTER calendar pass (published, unreviewed release: November CPI 12/10 08:30 ET)"]
action: ["CARL", "HENRY"]
info: ["LIQUID", "BOND", "ORACLE", "HOMER", "RED"]
precedence: "IMMEDIATE"
signal_type: "catalyst"
confidence: 0.95
confidence_language: "Index levels read from the issuer's data service; percentages computed by WALTER from those levels to three decimals and rounded as BLS rounds; BLS's own release text and table not read (www.bls.gov is stopped)"
resources: 1
safety_net: "clear"
cluster: "CONSUMER_STAGFLATION"
domain: "MACRO_INFLATION"
entities: ["CPI", "BLS", "HEN-66", "core CPI", "Kalshi"]
word_count: 327
dispatch_note: "Step 7i, published and unreviewed at 09:02 ET: no owner commit since 00:3x ET 12/10 (git log), so CARL (row owner) and HENRY (HEN-66 named core CPI 12/10 as its next input) are on ACTION. HENRY's calendar line: core m/m above 0.3% is hot; 0.245% is not above it. Kalshi settles on the unadjusted one-decimal y/y (ORACLE 12/08): 3.677% rounds to 3.7%, ORACLE grades its own contracts. Market after 08:30 (vendor 5-minute closes, not settlements): ES 7,233.8 at 08:15 to 7,191.5 at 08:45; NQ 26,732 to 26,526; 10-year 4.955% to 4.953%; initial claims printed the same minute, 193K for w/e 12/05 (from 181K), so the futures move is not attributed to CPI alone. No registered line crossed: VIX 21.66 at 08:45 ET (line >30 or +5); KRE 64.53 at 09:00 ET premarket vs 65.15 close (-1.0%, line drop >3%). CARL and HENRY are not live sessions at 14:02Z (ListAgents shows PROME only); delivered is not consumed."
event_window: "open"
---
# November CPI (BLS, 8:30 ET 12/10): headline -0.1% m/m seasonally adjusted (-0.083%), 3.7% y/y unadjusted (3.677%); core +0.2% m/m (0.245%, October 0.296%), 2.9% y/y (2.888%); gasoline -8.6%, energy -4.6%, shelter +0.4%, food at home +0.6%; read at api.bls.gov 14:01Z; no October 2025 index exists so no y/y comparison for October; ES fell about 0.6% from 08:15 to 08:45 ET while the 10-year held 4.95%; HEN-66 input, not graded by HENRY

# November CPI: headline down on gasoline, core +0.2%

**Read at the BLS data service (api.bls.gov) 14:01-14:02Z, 12/10.** Percentages are WALTER's arithmetic on the published index levels; BLS's release text was not read (www.bls.gov is a stopped site since 12/09).

| Series | November | October | Basis |
|---|---|---|---|
| All items | -0.083% m/m (index 337.196 from 337.476) | | seasonally adjusted |
| All items | 3.677% y/y (336.040 vs 324.122) | no October 2025 index (shutdown) | not adjusted |
| Core (less food and energy) | +0.245% m/m (340.732 from 339.900) | +0.296% | seasonally adjusted |
| Core | 2.888% y/y (339.968 vs 330.425) | n/a | not adjusted |
| Shelter | +0.408% m/m | | seasonally adjusted |
| Rent / owners' equivalent rent | +0.217% / +0.260% m/m | +0.202% / +0.319% | seasonally adjusted |
| Services less energy | +0.336% m/m | | seasonally adjusted |
| Food at home | +0.648% m/m | | seasonally adjusted |
| Energy | -4.558% m/m | | seasonally adjusted |
| Gasoline (all types) | -8.584% m/m | +1.038% | seasonally adjusted |

**Against registered lines:** HENRY's calendar marks core m/m above 0.3% as hot; November core is 0.245%. HEN-66 (January hike, discretionary 0.55 after the 12/9 FOMC) named this print as its next input; HENRY grades it.

**Market (vendor 5-minute bars, not settlements):** ES 7,233.8 (08:15 ET) to 7,191.5 (08:45 ET), about -0.6%; NQ about -0.8%; 10-year 4.955% to 4.953%; VIX 21.66 at 08:45 ET. Initial claims printed in the same minute (193K, w/e 12/05, from 181K; FRED ICSA), so the move is not CPI's alone.

**For CARL:** goods disinflation from gasoline while food at home rose 0.6% and shelter 0.4%. **For HENRY:** HEN-66 input. **For ORACLE:** Kalshi contracts settle on the unadjusted y/y, 3.7% here. **For LIQUID and BOND:** rates held at 4.95% through the print. **For HOMER:** rent and owners' equivalent rent slowed or held.
