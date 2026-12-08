# CYPHER record — 2026-12-08 second session (re-checks, live items, 12/10 pre-reads)

**Wake:** PROME prome-92 (context ca0249d1, desktop), Will's word 12:39 ET to start each desk's next-step task; carries DOCKET line 1360 (dated 12/11). **Started:** 2026-12-08 12:51 ET (boot.py wall clock). Runtime Claude Code, Opus 5.5, launched from `PROME/`; WebSearch and curl; no sub-agents; $0. Boot reads through the bounded reader to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/CYPHER/CLAUDE.md` 4; `PROME/COMPLETION_SPEC.md` 4. boot.py: REVIEW (catalysts in 2 days; 9 re-checks due; legs 7-10 LIVE). Corrections check rc 0.

## 1. The nine carried 14-day re-checks (one search each, by the ledger rule: re-check every REPORTED / ATTEMPTS-ONLY row within 14 days)

| Row | What was checked | Source, date | State before → after |
|---|---|---|---|
| 023 CARLIY0S / CyberCartel | Straiker follow-up, named victim, loss | Search 12/08: Cybersecurity News 11/16, PYMNTS, runtimewire (all repeat Straiker 10/21) | REPORTED → REPORTED |
| 024 Mythos 5 AISI runs | Anthropic or AISI update | Search 12/08: nothing after 10/23 | ATTEMPTS-ONLY → ATTEMPTS-ONLY |
| 028 EMARKETER claim | Company statement | Search 12/08: trackers only (DeXpose, SOCRadar, Breachsense) | REPORTED → REPORTED |
| 029 Coop Italia claim | Company statement | Search 12/08: trackers, Hackmanac "pending verification" | REPORTED → REPORTED |
| 042 Bangladesh bank websites | Anything after October | Search 12/08: October items only | REPORTED → REPORTED |
| 045 Merinco (Bolivia) claim | Statement, identity | Search 12/08: SOCRadar listing only (70% confidence); Rio Times: holding company with banking stakes | REPORTED → REPORTED |
| 054 Commissary freezers | Cause or finding | Search 12/08: latest Stars and Stripes 11/04 (European outages were equipment failures) | REPORTED → REPORTED |
| 079 NWS outage | Root cause | Search 12/08: none; 11/13 called a "telecommunication outage" | REPORTED → REPORTED |
| 083 Gmail reports | Post-mortem | Search 12/08: Google still denies a broad disruption | REPORTED → REPORTED |

**None changed state.** Last_Checked set to 2026-12-08; next due 12/22. Note for PROME (no rule change proposed): 079 and 083 have no money channel and the operator does not confirm an event, so the 14-day clock will keep flagging them; the ledger has no "retired" state for a REPORTED row, and only a FALSE verdict (refuted) would stop the clock. Neither is refuted.

## 2. The three live items from the morning (new since about 09:30 ET)

**Principal Financial (107).** Newly learned: nothing material. EDGAR submissions JSON (CIK 1126328) at about 12:55 ET: no filing since 11/25 (no 8-K). Search: no ransomware or extortion claim naming Principal; no state AG notice; no restore date (secondaries repeat "progress this week"). Continued: company-stated suspicious activity, no customer-data impact found so far. Allstate (CIK 899051): no 8-K since 11/25 (a Form 144 on 12/08 only).

**Standard Chartered (108).** Newly learned: the bank's own words to Bloomberg, quoted by finews 12/07 (read): "After detecting unusual but limited activity, we immediately took precautionary measures to address and contain the issue"; additional security measures required suspending internet and mobile banking in several markets (Hong Kong, India, Pakistan, Singapore, Kenya, Nigeria). finews: unclear whether any attempt breached the bank. Search summaries 12/08: mobile apps back; browser online banking still off in Singapore, India and Hong Kong (not read: retailbankerinternational.com refused the browser-style client, HTTP 403, a STOP, not retried). No MAS or HKMA statement found; no shared provider named. Row 8 stays NOT-FIRED (no PHP2Shell tie). Continued: about 45 hours of outage.

**LG Energy Solution (109).** Newly learned: (a) The Next Web 12/08 (read): the 7 plants restarted on Monday 12/07 were ALL in the US (Holland and Lansing, Michigan; GM joint plant in Tennessee; Honda in Ohio; Hyundai in Georgia), so the US halt lasted about a day. (b) Korea Times 12/08 (read): 13 of 15 running Tuesday; China and Indonesia as early as Wednesday; the company reportedly notified KISA suspecting ransomware and declines to confirm; the science ministry opened an on-site investigation. (c) NEW: LG CNS, the group's IT-services company, found intrusion signs on 12/06 in the cloud PC (virtual desktop) systems it runs for several LG affiliates; it cut access and reported to KISA; LG Electronics, LG Innotek and LG Display moved staff to local PCs (fnnews, Seoul Economic Daily, ajupress 12/07, via search, not read). Whether this was LG Energy Solution's entry route is not stated. Morning tests: (b) halt past a week at US plants → answered NO; (a) a shared supplier route → a candidate now exists (LG CNS, group-internal so far). Forward view (unscored): about 85% the last two plants restart by 12/10 (company and Korea Times both say Wednesday); a ransomware claim or data leak in the next two weeks is the alternative that would re-open the OTTO consequence (customer names, design data).

## 3. New rows from the follow-up searches

- **116 Avaloq** (Swiss core-banking vendor): unauthorized access to its software-distribution repository, detected 11/26; company says no source code, no client data, no altered software (outside specialist); entry route, dwell time and theft unstated. finews 12/02 (read). CONFIRMED · SECONDARY. HANS P2.
- **117 Maerki Baumann** (Zurich private bank): archived client and employee data taken via an unnamed external IT provider, disclosed 12/01; FINMA and police told. CONFIRMED · SECONDARY (search summaries). No link to Avaloq stated.
- **118 NHN Cloud** (Korean cloud provider, Gwangju AI data center): NVIDIA GPU driver flaw used to reach containers, then malware on hypervisors; first attempt 11/29, notice 12/06; no personal-data leak confirmed; CVE not named by NHN (one outlet's CVE list unverified). CONFIRMED · SECONDARY. Charter route: a confirmed exploited flaw in cloud or semiconductor supply chain → VULCAN P2.
- KB-CYP-168 (Swiss pair, combo:supplier-route-to-banks), KB-CYP-169 (Korean cloud pair, combo:ai-tooling-entry), KB-CYP-170 (Woolworths, log only).

## 4. Inbox drain

`inbox_census.py CYPHER` before: top-level 1 (PROTOCOL.md, the desk's own protocol, not mail) · WALTER/ 2. SIG-W-20261208-009 → logged (row 7 Woolworths confirmed 12/04 by the company, 14M database records, KB-CYP-170; Australia Post: no report found). SIG-W-20261208-012 → discarded to VULCAN/HENRY (Nvidia/Megaspeed is export control and governance, not a cyber event). Both board_log rows written, then `git mv` to `inbox/WALTER/processed/`.

## 5. The 12/10 rows: what was done today and what waits

| Row | Done 12/08 | Waits for 12/10 |
|---|---|---|
| Post-quantum (102) | One search: no regulator or FS-ISAC December note or deadline, no named break | The Treasury 12/10 meeting leg (cannot exist before the meeting); NSA advisory text; core-vendor statements; full grade |
| Arkéa (059) | One search: no December item; provider unnamed | The weekly look (bank page, supervisors, rails, ratings) |
| Cluster watch | One search: no new incident at the listed US suppliers since 12/03; VSoft still unsourced | The week's count (window 12/03-12/10) and the VSoft drop decision |
| Escalation 7-day pass | Rows 4 and 8 read for new items only: row 4 no bank or vendor 8-K (leg 8: AGCO only, read this morning); row 8 StanChart still no PHP tie | The full pass of rows 1, 3-9 (State_As_Of 12/03, clock 12/10) |

None of these was graded today; all stay dated 12/10.

## 6. Not today

The Treasury or FSOC readout of the reported 12/10 regulator meeting (DOCKET L1360's own item) cannot exist yet. Search 12/08 still finds no Treasury notice (newsquawk relay of Politico only).

## 7. Stops and walls

- **NEW STOP:** retailbankerinternational.com refused the browser-style client (HTTP 403, 420-byte page) on the first try. Not retried; use other sources.
- Not contacted (known stops): theedgesingapore.com and freemalaysiatoday.com appeared in search results for StanChart; not fetched.
- Woolworths release, Maerki Baumann, NHN Cloud, LG CNS: search summaries only, pages not fetched.
