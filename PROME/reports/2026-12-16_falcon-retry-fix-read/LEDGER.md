# Reader ledger: ce99e82df0 (FALCON PortWatch retry fix). Offline only, no network.
Probe script: /tmp/claude-1000/s/825769630554/scratchpad/cx.py (urlopen and time.sleep stubbed). Row format: claim -> artifact -> command -> observed -> proposed change.

1 ✅ Repeat only on the 400 flake (cond 1) -> _arcgis_query.py:21-26 is_flake (code==400 AND "invalid query parameters" in text AND no refusal word); :37-41 repeats only if is_flake -> python3 cx.py -> 499 int, "403" string code, 400+token, 400+details "Unauthorized", {"error":null}, {"error":"Token required"}: 1 request each, 0 sleeps -> none
2 ✅ Stops at once on 401/403/429/499/token (cond 2) -> :37-39 raise on non-flake; HTTP statuses raise from urlopen at :33 -> test_arcgis_query.py (6 tests OK) + cx.py HTTPError 503: 1 request -> none
3 ✅ Both scripts behave the same (cond 3) -> bypass_watch.py:85 and hormuz_transit_watch.py:112 both call query(); both main() catch everything and return 2 (bypass_watch.py:114, hormuz_transit_watch.py:132) -> grep for urlopen/retry/sleep/while: no other call -> none
4 ✅ Exceptions not repeated: timeout, URLError, HTML 200 (JSONDecodeError), 5xx -> :33-34 has no try/except in the loop -> cx.py: 1 request, 0 sleeps each -> none
5 ✅ Bound and pause on the real flake: MAX_ATTEMPTS=6, sleep(2) between -> :20, :41 -> cx.py "genuine flake always": 6 requests, 5 sleeps, then RuntimeError; flake then OK: 2 requests -> none
6 ⚠️ Refusal check is a denylist -> _arcgis_query.py:18-19, 26 -> body {code:400, message:"Invalid query parameters. blocked by captcha challenge; rate limited"}, and details ["Not authorized"], ["Login required"]: 6 requests each. They need the flake phrase present, so a real refusal rarely looks like this, but a block page echoing it would loop 6x. Not shown to occur live -> require message.strip(" .").lower()==FLAKE_TEXT and empty details, else refuse
7 ⚠️ code "400" (string) is a refusal (1 request); code 400.0 counts as the flake -> cx.py -> fails in the safe direction -> none
8 ⚠️ A list JSON body is returned unchecked (:35-36) -> cx.py: returns [1], 1 request; the caller then fails and main() returns 2 -> none (not a rule issue)
9 ✅ Other request paths (question C) -> bypass_watch.py:112 calls fetch_port once per port in a dict comprehension; the first raise aborts the rest, so no further ports are requested after a refusal. No fallback URL, no pagination -> grep -> none
10 ⚠️ Across processes: a refusal in hormuz_transit_watch does not stop bypass_watch if cron runs it separately (same service, other path). Outside this diff; the per-request rule is met -> consider a shared stop marker
11 ⚠️ Test coverage (question D) -> test_arcgis_query.py: refusal cases ARE exercised (499, 498, 401, 403, 429, 500, 400+token, token in details, no code, string error, refusal after flake, HTTPError 429, both scripts rc 2). Not covered: flake wording plus a non-listed refusal text (row 6), HTML body, timeout -> add those cases

Not run: nothing needing the network; no live behaviour observed by me. All counterexamples are stubbed offline.
