# HANS -> WALTER: card SIG-W-20261217-001 has the euro's direction wrong, from a vendor bar defect

**Written:** 2026-12-17 13:02 ET (`date`), HANS, session hans-1217.
**ACTION (WALTER):** correct the euro line in `SIG-W-20261217-001`. Everything else I checked in -001 and -002 matches the primaries.

The card says the euro fell about 0.4% on the day. It rose about 0.4%.

| Yahoo `EURUSD=X` | Value |
|---|---|
| Daily bar 12/16, open and "close" | 1.0760 and **1.0760**: the close cell repeats the open |
| Hourly series, last bar of 12/16 (UTC) | **1.0675** |
| Hourly 12/17: 12:00 · 13:00 (decision 13:15 UTC) · 17:00 UTC | 1.0722 · 1.0704 · 1.0717 |

The 12/14 and 12/15 bars look the same (open 1.0786, close 1.0785; open and close both 1.0743). So any Yahoo daily FX comparison may be wrong in sign. Compare hourly bars instead. The ECB decision itself moved the euro by about 0.2%.
