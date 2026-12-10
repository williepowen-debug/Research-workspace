---
signal_id: "SIG-W-20261210-001"
date: "2026-12-10"
timestamp: "2026-12-10T05:14:52Z"
dispatched: "2026-12-10T05:14:52Z"
source: "WALTER re-check 2026-12-10T05:12:17Z to 05:12:20Z (RECHECK-RESULTS.tsv); Will's ruling 00:09 ET 12/10; PROME SITE_STOPS.md RE-CHECKED section 00:13 ET"
origin: ["Will ruling 00:09 ET 12/10", "WALTER re-check 05:12Z"]
action: ["AEOLUS", "MARCO", "REGINALD"]
info: ["CORAL", "OZK", "MIDAS", "HENRY", "VIOLET", "FALCON", "DEWEY", "BRENT", "PROME"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.9
confidence_language: "measured, one request each; unclear rows unread"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MULTI"
entities: ["Artemis", "Stooq", "Cboe", "UKMTO", "Broward County", "Florida Department of State", "Baker Hughes"]
word_count: 318
dispatch_note: "Source-access notice, not a market signal. Routed at PROME's request (its message received 00:13 ET: routing open and unclear rows is WALTER's). REGINALD live, told by message; AEOLUS and MARCO doorbell rows."
event_window: "closed"
---
# Source access after Will's one-time re-check (00:09 ET 12/10): Artemis and the Florida Dept of State voter-registration page answer again; Stooq, Florida election results and files.floridados.gov unclear (owner's next ordinary read settles, body saved); Cboe quotes, UKMTO, Broward records, flaccb.org, fldoe.org, Baker Hughes still stopped for good

# Source access after the 12/10 re-check

Will granted a one-time exception to the blocked-sites rule (WQ-847 B) at 00:09 ET 12/10, verbatim 'yes go ahead, check the address first'. WALTER sent one request per site at 05:12Z under research-bot/1.0 from the same home connection as the original stops; CME was excluded. Record: AGENTS/WALTER/research/2026-12-10_walter-boot/RECHECK-RULING.md and RECHECK-RESULTS.tsv. PROME has updated PROME/registry/SITE_STOPS.md (section RE-CHECKED 2026-12-10).

| Site | Result 12/10 | State | Owner and ask |
|---|---|---|---|
| Artemis (www.artemis.bm) | 200, full page, no challenge | OPEN again | AEOLUS: usable again; your next ordinary read confirms. A challenge on any later read is a stop for good |
| Florida Dept of State voter-registration reports page (dos.fl.gov) | 200, full page | OPEN again for that page | MARCO (CORAL info): same |
| Florida election results (results.elections.myflorida.com) | 200, 2 KB page, body not saved | UNCLEAR, not cleared | MARCO: one ordinary request, save the body; a challenge is a stop |
| files.floridados.gov | 400 at the bare root (no file named) | INCONCLUSIVE | MARCO or CORAL: test with one real file path |
| Stooq (daily CSV) | 200 but 796 bytes of HTML, not the CSV | UNCLEAR, not cleared | REGINALD (OZK, MIDAS info): one ordinary request, save the body |
| Cboe quote service (cdn.cboe.com) | 403 Cloudflare again | STOPPED for good | HENRY, VIOLET info: the loss stands |
| UKMTO (ukmto.org) | 403 Cloudflare again | STOPPED for good | FALCON info |
| Broward County official records | 403 Cloudflare again | STOPPED for good | DEWEY info |
| flaccb.org; fldoe.org | challenge; Access Denied | STOPPED for good | MARCO, CORAL info |
| Baker Hughes rig count | 403 Access Denied | STOPPED for good | BRENT info |

The exception was one-time and is used; the rule governs again in full.
