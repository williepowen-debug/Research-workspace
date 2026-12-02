---
signal_id: "SIG-W-20261202-029"
date: "2026-12-02"
timestamp: "2026-12-02T20:20:15Z"
dispatched: "2026-12-02T20:20:15Z"
source: "Downdetector-based reports via urgent.news (17:57Z), express-gazette (18:02Z), gvwire 12/2; newsroom.wf.com; githubstatus.com history RSS incident 121bhnw0ptrb; statuspage.keeper.io history RSS incident 0jpgrxhznhrg; moneyvox.fr, ouest-france.fr snippets (BRED); X posts @Polymarket 18:42Z, 19:02Z, @Nostre_damus 18:59Z (Will's bookmarks); Rule 9 helper returned 2026-12-02 by 20:18Z"
origin: ["Will's X bookmarks 2026-12-02: @Polymarket 18:42:50Z and 19:02:00Z, @Nostre_damus 18:59:49Z"]
action: ["CYPHER"]
info: ["GIBBS", "LIQUID", "RED"]
precedence: "PRIORITY"
signal_type: "catalyst"
confidence: 0.85
confidence_language: "status pages read for GitHub and Keeper; Wells Fargo scale from Downdetector rewrites only; no attack attribution anywhere"
resources: 1
safety_net: "clear"
cluster: "CYBER"
domain: "CYBER"
entities: ["Wells Fargo", "GitHub", "Keeper Security", "BRED Banque Populaire", "Downdetector"]
word_count: 339
dispatch_note: "CYBER v0.45/0.48: market, payment and cloud outages are in CYPHER's lane; every cyber claim routes to CYPHER. PRIORITY, not IMMEDIATE: a named bank is affected but no cyber cause is stated by the bank or an authority. verify_research_verdict: CONFIRMED (outages), CORRECTED-FRAMING ('cyberattacks'), INDETERMINATE (Wells Fargo cause, duration)."
event_window: "open"
---
# Outages Wed 12/2: Wells Fargo online banking (login, balances, transfers; 2,000+ Downdetector reports from about 11:45 ET; no bank statement, cause and restoration unknown); GitHub Actions and Webhooks ('a database-related cause', 'a cascading failure', open at 19:52Z); Keeper Security vault API errors 18:27-19:19Z. No company or authority calls any of them a cyberattack; the X post listing them as 'cyberattacks' is CORRECTED-FRAMING

| Victim | What happened | Cause stated | Read? |
|---|---|---|---|
| Wells Fargo | Online login, balances, recent transactions, transfers, website not loading; Downdetector from about 11:45 ET (16:45Z), over 2,000 reports by 17:28Z; no source mentions ATMs or Zelle | **None.** No statement; newsroom (newsroom.wf.com) shows nothing 12/1-12/2; restoration UNKNOWN | **P** (urgent.news 17:57Z, gvwire, express-gazette: rewrites of Downdetector reporting, not original reporting) |
| GitHub | 'Incident with Webhooks and Actions', first post 16:26Z; Actions, Webhooks, Notifications, Issues, PRs, Projects, code scanning, token creation; some trigger events lost; Webhooks normal 19:08Z, Actions recovered 19:52Z, incident still open then | GitHub: 'a database-related cause' (17:02Z), 'a cascading failure' (18:23Z); no security wording | **P** (githubstatus.com RSS, incident 121bhnw0ptrb) |
| Keeper Security | 'API errors in the US data center'; vault access failing 18:27Z, recovered by 18:58Z, resolved 19:19Z | Root cause not stated; no security wording | **P** (statuspage.keeper.io RSS) |
| French banks | Only BRED Banque Populaire is a confirmed cyberattack: **card 20261202-023** (repeat). Crédit Mutuel Arkéa (early Nov) and Banque Delubac (late Nov) are earlier | — | **S** |

**One line per claim (CYPHER rule 0):** @Nostre_damus · 2026-12-02 18:59Z · 'Cyberattacks so far today - French Banks - Wells Fargo - Github - Keeper' · actor none named · verdict CORRECTED-FRAMING (one confirmed attack, BRED; three outages with no attack attribution, GitHub positively non-attack). @Polymarket 19:02Z 'Wells Fargo hit by widespread outage…' CONFIRMED as a user-reported disruption. @Polymarket 18:42Z 'GitHub currently experiencing major outage' CONFIRMED.

- **So what:** a top-four US bank's customers could not log in or move money for at least part of the trading day, with no cause given. If Wells Fargo later names a cyber cause, this becomes a named-bank cyber event (IMMEDIATE class); until then it is an operational outage. Not found by my search: Reuters, AP or Bloomberg text.
- **Asks.** CYPHER: log the three outages and the claim; watch for a Wells Fargo cause statement. GIBBS (large banks), LIQUID (payments) and RED info.
