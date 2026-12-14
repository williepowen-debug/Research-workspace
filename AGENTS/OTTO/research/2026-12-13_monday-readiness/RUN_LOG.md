# OTTO s061 run log, Sun 2026-12-13 (PROME Monday-readiness sweep)

One line per network action. Format: time (from date) | tool | URL or query | host | result.

Run start: 2026-12-13 20:59:35 EST (Equifax probes below were the first network action; their UTC stamps are from the same commands)
2026-12-14T01:59:35Z..01:59:36Z | curl (UA Mozilla/5.0) | assets.equifax.com/marketing/US/assets/originations-credit-trends-{september,october,november,december}-2026.pdf | assets.equifax.com | 404 x4 (guessed full-month names)
2026-12-14T01:59:49Z..01:59:52Z | curl (UA Mozilla/5.0) | ...-august-2026 (control) · -sep- · -oct- · -nov- · -dec-2026 · -202609 · efx-...-202609 · -202610 · -202611 | assets.equifax.com | august 200 (control) · oct 200 · nov 200 · sep/dec/yyyymm 404
2026-12-13 21:00 EST | curl | ...-oct-2026.pdf, ...-nov-2026.pdf | assets.equifax.com | 200 each; saved raw/ with sha256 (READOUT §1)
2026-12-13 21:00:48 EST | python (recap_pull._http, token) | https://www.courtlistener.com/api/rest/v4/docket-entries/?docket=72046760&date_filed__gte=2026-12-09 | www.courtlistener.com | 2 entries; see raw/api_docket_entries_72046760_since1209.txt
2026-12-13 21:00:49 EST | python (recap_pull._http, token) | https://www.courtlistener.com/api/rest/v4/docket-entries/?docket=72046761&date_filed__gte=2026-12-09 | www.courtlistener.com | 1 entries; see raw/api_docket_entries_72046761_since1209.txt
2026-12-13 21:00:49 EST | python (recap_pull._http, token) | https://www.courtlistener.com/api/rest/v4/docket-entries/?docket=72046805&date_filed__gte=2026-12-09 | www.courtlistener.com | 0 entries; see raw/api_docket_entries_72046805_since1209.txt
2026-12-13 21:00:49 EST | python (recap_pull._http, token) | https://www.courtlistener.com/api/rest/v4/docket-entries/?docket=71483359&date_filed__gte=2026-12-09 | www.courtlistener.com | 20 entries; see raw/api_docket_entries_71483359_since1209.txt
2026-12-13 21:01:04 EST | panel_10d.py --dry-run --only 'SDART 2024-1' (SEC contact from scripts/sec_contact.py) | data.sec.gov / www.sec.gov | rc=0;   POSITIVE CONTROL — re-parse frozen exhibit: EART 2022-3 cnl_pct must equal 27.58 (10-D filed 2026-06-30 (frozen exhibit)): PASS ✓
2026-12-13 21:02:39 EST | python urllib (configured SEC contact) | https://data.sec.gov/submissions/CIK0002162931.json | data.sec.gov | HTTP 200; 7 filings; see raw/sec_submissions_CIK0002162931.txt
2026-12-13 21:02:49 EST | python urllib (configured SEC contact) | https://www.sec.gov/Archives/edgar/data/2162931/000092963826004583/index.json | www.sec.gov | HTTP 200; ['0000929638-26-004583-index-headers.html', '0000929638-26-004583-index.html', '0000929638-26-004583.txt', 'eart2026-5_fwp.htm']
2026-12-13 21:02:54 EST | python urllib (configured SEC contact) | https://www.sec.gov/Archives/edgar/data/2162931/000092963826004583/0000929638-26-004583.txt | www.sec.gov | HTTP 200; saved raw/EART2026-5_FWP_20261208_0000929638-26-004583.txt
2026-12-13 21:03:02 EST | curl (browser UA, as 11/06) | https://www.coxautoinc.com/insights/manheim-used-vehicle-value-index-november-2026-trends/ | www.coxautoinc.com | HTTP 200 194817
Run end: 2026-12-13 21:05:21 EST
HOSTS CONTACTED: assets.equifax.com, www.courtlistener.com (REST API with the existing token), data.sec.gov and www.sec.gov (configured SEC contact), www.coxautoinc.com. NOT contacted: veritaglobal.net, PACER, CME, NYSCEF, Law360, Kroll, Quartr, omniagentsolutions.com. No refusal or challenge from any host.
