# Acceptance: the news collector records what a failed request returned (DOCKET line 1589, item 2)

**Written before the edit:** 2026-12-15 09:13 ET (`date`), PROME session prome-436. **Purpose class:** DOMAIN (the collection lane's instrument).
**File edited:** `scripts/fetch_newsweep.py` in the private collection repository (Research-Intake). **Test:** `scripts/test_newsweep_failure_detail.py` there.
**reads:** 0 independent reads. A small self-contained logging change; WALTER checks the next batch's health lines at the next scheduled run.

## The defect, in its own terms

A failed request is counted by exception class only (`HTTPError x68`). A refusal, a challenge, a rate limit and a server error cannot be told apart, so the root Blocked-sites rule cannot be applied to the feed.

## Conditions

| # | Condition |
|---|---|
| F1 | An HTTP error is counted by status in `requests.failed_by_status` (key = the code as text) for every failure, not a sample |
| F2 | Up to 5 failures per leg are kept in `requests.failed_samples`, each with class, status, reason and at most 200 characters of the body |
| F3 | A failure with no HTTP status (timeout, connection error, a config row from which no request can be built) is counted under `none` and sampled with status null |
| F4 | A body that cannot be read leaves an empty body in the sample; the failure is still counted once |
| F5 | One request per config row, as before: no failure causes a second request |
| F6 | The three existing accounts still close, and `failed_by_class` is unchanged for the same inputs |
| F7 | A run with no failure has `failed_by_status` = {} and `failed_samples` = [] |
| F8 | The client name, the address and the request itself are unchanged |

## Neighbours considered

| Category | Test or N/A |
|---|---|
| Ordinary | F7: an all-success run |
| Overlap | The RSS leg shares the same request path: one failing RSS feed is counted and sampled on its own leg, not on Google's |
| Wrong owner | N/A: one file, one owner (the collection lane, PROME); no other desk's rows are written |
| Missing information | F3 and F4 |
| Concurrent activity | N/A to the code. For the push: WALTER confirmed no scan open and no collection run in progress (its message of about 09:12 ET 12/15); `gh run list` is read before the push |

## Completion note

Written 2026-12-15 09:14 ET (`date`).

| State | What holds |
|---|---|
| IMPLEMENTED | Collection repository commit ea4cbf6, pushed to its `main` (6eb798c..ea4cbf6): `_note_failure` in `scripts/fetch_newsweep.py`, two new keys per leg, the degraded reason names the statuses |
| TESTED | By the author only: the new test failed on 13 checks before the edit and passes all its checks after; the three existing newsweep test files and `test_entity_class.py` pass unchanged. `test_cruise_delivery.py` needs arguments and was not run |
| INDEPENDENTLY VERIFIED | No. No independent reader. WALTER reads the next batch's health lines after the next scheduled run (10:17 ET 12/15 or later) |
| STILL UNRESOLVED | Not yet seen on a real failed request: the first live run with a failure is the first real evidence. The cause of the 12/10 all-fail run stays UNKNOWN; this change only makes the next one classifiable |
