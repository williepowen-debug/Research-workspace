---
signal_id: "SIG-W-20261202-006"
date: "2026-12-02"
timestamp: "2026-12-02T05:24:15Z"
dispatched: "2026-12-02T05:24:15Z"
source: "Research-Intake data/2026-12-02/news.json rows 88 to 93, 97, 98 (FT and BBC feed titles, 00:05 to 04:34 GMT 12/2); Berkshire release 2026-09-18 via search results"
origin: ["FT 'Warren Buffett, America's legendary investor, dies at 96' (00:05:58 GMT 12/2) and 'Warren Buffett, investor and philanthropist, 1930-2026' (00:13 GMT); BBC 'Warren Buffett: The world's greatest investor who pledged to give his fortune away' (00:09 GMT); titles only, pages not fetchable here"]
action: ["HENRY"]
info: ["SHADE", "SAM", "RED"]
precedence: "PRIORITY"
signal_type: "context"
confidence: 0.8
confidence_language: "headlines from two tier-1 outlets (FT four items from 00:05 GMT, BBC two items from 00:09 GMT); neither page could be fetched from here; no Berkshire statement found by search (index may lag)"
resources: 1
safety_net: "clear"
cluster: "POSITIONING_VALUATION"
domain: "MARKET_VOL"
entities: ["Warren Buffett", "Berkshire Hathaway", "Greg Abel", "Howard G. Buffett"]
word_count: 315
dispatch_note: "Not found on the BOARD (grep -i Buffett, 11/20 onward). Blocked primaries named in the headline (11/17 card practice 2). Not a registered trigger; PRIORITY because the 12/2 open is the first session after the news."
event_window: "open"
---
# Warren Buffett has died at 96 per FT and BBC headlines (FT 00:05 GMT 12/2 = 19:05 ET 12/1; obituaries and tributes followed, Dimon and Gates quoted per FT title); pages not read (both sites refuse this client), no Berkshire statement found by my search; Buffett was Chairman Emeritus since September 2026, Greg Abel CEO

# Warren Buffett dies at 96 (FT, BBC headlines)

| Item | Source | Read? |
|---|---|---|
| 'Warren Buffett, America's legendary investor, dies at 96' | FT, 00:05:58 GMT 12/2 (19:05 ET 12/1) | title only |
| 'Warren Buffett, investor and philanthropist, 1930-2026' (obituary); 'Industry titans from Jamie Dimon to Bill Gates remember Buffett'; 'Buffett in his own words'; 'How Buffett called Japan's rally and BYD's rise' | FT, 00:13 to 03:18 GMT | titles only |
| 'Warren Buffett: The world's greatest investor who pledged to give his fortune away'; 'From Omaha to ukuleles' | BBC Business, 00:09 and 04:34 GMT | titles only |

⚠️ **Limits:** both sites refused this client's page fetch, so date, place and cause of death, and any Berkshire Hathaway statement, are **not read**. A web search found no Berkshire release (search indexes may lag a breaking story). Two independent tier-1 outlets with obituaries prepared is strong, but the fact is carried at headline level. Will may want to open the FT or BBC page.

**Succession already done (search results, Berkshire release via Morningstar/Business Wire, 9/18/2026):** Buffett became Chairman Emeritus in September 2026 and Howard G. Buffett was elected Chairman; Greg Abel has been CEO since Buffett stepped down at end-2025. So the operating handover is complete; what is new is the estate and its Berkshire stake (he pledged most of his fortune away; the mechanics and any sale timing are not read here).

**Who it touches (for owners to judge):** HENRY: Berkshire is an S&P 500 heavyweight; a sentiment and index-weight event at the 12/2 open. SHADE: Berkshire is one of the largest insurers and reinsurers (GEICO, its reinsurance arm). SAM: Berkshire holds the five Japanese trading houses and issues yen bonds (FT: 'How Buffett called Japan's rally').

**Asks.** HENRY: open-tape read if Berkshire or the index moves. SHADE, SAM, RED info. TERRY reads the BOARD.
