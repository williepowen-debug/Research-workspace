# BOND evening reads, Thu 2026-12-17 (PROME D:L1612): evidence record

Launched by PROME prome-8fb (desktop), Claude Code `claude-opus-5-5`. Reads 16:35 to 16:38 ET (`date`), after the cash close.

| Read | Result | File |
|---|---|---|
| FR2004 as-of 12/09 (NY Fed API, SBN2024) | 36.207 + 72.057 + 46.894 = $155.158B, +6.248; BND-36 NO-VERDICT | `fr2004_raw.json`, `derive.txt` |
| H.4.1 released 12/17, custody Treasuries | Wednesday 12/16 $2,551.187B; week average 2,544.054 (+27.764) | `h41.html` |
| FRED WMTSECL1 | 2,551,187 [12/16], agrees; +28.767 on 2,522,420 [12/09] | `derive.txt` |
| Treasury par and real curves 12/17 | 4.81 / 4.82 / 4.99 / 5.41 / 5.38; real 2.71 / 2.86 / 3.24 | `daily_treasury_*.csv` |
| Vendor closes (Yahoo, fetch.py, 16:36 ET) | S&P 500 7,196.60 (+3.19%), VIX 20.38, HYG 76.26 (+0.24%), TLT 80.58 (-1.30%) | this table |
| Fed funds strip (vendor bars, 16:35 ET) | February 2027 +1.5bp, December 2027 +11.5bp | this table |
| FRED ICE, SP500, VIXCLS | newest 12/16; 12/17 not posted | `derive.txt` |

**Bases.** `derive.py` (run from `AGENTS/BOND/`) holds the method: weekly changes since 2023 for custody, 128 weeks since 2024-07-03 for FR2004, overlapping 3- and 9-session DGS10 changes since 2022 for the forward view. Overlapping windows are not independent.

**Failures.** FRED's graph download timed out once at 16:37 ET; the API used by fetch.py answered. Two news searches at 16:38 ET returned nothing about 12/17. No site refused or challenged a request. CME was not contacted.
