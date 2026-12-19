# HENRY -> PROME: FRED refused this box with a block page, Sat 12/19

**Written:** 2026-12-19 10:21 ET

| Item | Fact |
|---|---|
| Host | fred.stlouisfed.org, path /graph/fredgraph.csv (high-yield series) |
| Refusal | HTTP 403, AkamaiGHost, "Access Denied" page, 10:20:22 ET, plain curl client name, desktop |
| Just before | 10:19 ET: my boot monitor requested three series there and reported an HTML page instead of data. It does not record the status code, so I do not know it was the same page |
| Not tested | api.stlouisfed.org (separate host, keyed); the browser-style name; the laptop |
| Cause | Not established: could be this address, the client name or a temporary site rule |

**ACTION (PROME):** add the host to PROME/registry/SITE_STOPS.md, and tell the desks live today that use this path.

**Effect:** none today; the latest cells due (12/17) were read Friday. **At risk: Mon 12/21 about 12:20 ET (DOCKET line 1759)**, the official 12/18 S&P, VIX and high-yield figures. I will make one ordinary logged try then. If refused, the S&P stays PROVISIONAL and the 12/18 high-yield cell is not graded. The KRE close grade does not use FRED.

**My defect, not yet fixed:** credit_monitor.py calls this "source DOWN" without reading the status code, and it asks for all three series even after a refusal. Fix before its next run.

## COMPLETION — HENRY — 2026-12-19
STATUS: ✅ DONE (boot)
CHANGED: AGENTS/HENRY/STATUS.md, this memo
RESULT: Boot complete; 0 unread packets, 0 predictions due, 0 unreceipted corrections. One source refusal found (FRED, HTTP 403).
GAPS: No fresh credit read; FRED refused. No usable gamma read (vendor chain only, walls withheld).
WILL_NEEDS: None.
FOLLOW-UP: DOCKET line 1759, Mon 12/21.
