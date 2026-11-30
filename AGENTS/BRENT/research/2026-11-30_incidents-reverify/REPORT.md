# INCIDENTS re-verify pass, 30 November 2026 (00:3x–00:5x EST)

Session brent-latenight-2026-11-29, on Will's word ("Can you work on what is still owed?", 00:33 ET). Times from `date`. Perimeter: the 12 ACTIVE rows past the 60-day re-verify budget, as listed by `boot.py` (instrument check) at 00:3x EST. Rules applied are the ledger header's: a search never refreshes `last_verified`; status changes only on a reported restart (or primary evidence of one); date traps are rejected.

## Result

**12 researched · 0 refreshed · 0 status changes · 12 note-only.** No row has a restart report or a new operator or government statement dated after its `last_verified`. The boot check will keep listing these rows, which is correct: ACTIVE is a present-tense claim that nobody has re-proved, and the flag says so.

Method: OSPREY's live ledger `AGENTS/OSPREY/domain/energy-strikes/STRIKES.tsv` first (charter step 10), then one web search per row (summaries; pages not opened unless noted), then operator newsrooms for the Gulf rows (QatarEnergy and KNPC URLs both returned HTTP 404; not retried with guessed paths).

| Row | Facility | What was found | Read |
|---|---|---|---|
| RF-009 | Kirishi (KINEF) | OSPREY RU-20261109-KIRISHI-KINEF: re-strike 11/9, the governor confirmed a fire, halt NOT reported. No restart report after the 8/30 halt (48% of capacity, Reuters via Militarnyi) | Operating state UNKNOWN |
| RF-013 | Ufa (Novoil) | No restart of the AVT-5 unit (4/02) found. OSPREY RU-20261031-UFA-NOVOIL: reformer fire 10/31, C3 (OSINT only). Interfax 8/24, Novak: "a number of refineries" resumed, none named | Not row evidence |
| RF-014 | Mina Al-Ahmadi | Argus 4/03 "hit again by drones" is the row's own vintage. An Arab Times "full capacity" item and a GDN "some units halted" item are undated in their snippets: date traps, not used | UNKNOWN |
| RF-022 | Tuapse | No 2026 restart found; the restart stories found are from 2024 and 2025 (date traps) | ACTIVE carried |
| RF-030 | Ras Laffan LNG / Pearl GTL | Nothing after the 9/21 QNA primary. Trains 4 and 6 (12.8 Mt/yr, about 17% of exports) have a 3–5 year repair horizon (QatarEnergy CEO, March) | Consistent with ACTIVE; no new evidence to refresh it |
| RF-033 | VTTI Fujairah | The Fujairah "terminals resume" items (Argus 3/06, 3/12) predate the 5/04 event: date trap. Nothing VTTI-specific after 5/05 | UNKNOWN |
| RF-039 | Jazan (7/27 shutdown) | RF-060 (Saudi Energy Ministry 11/26: "suspension of some operations") implies something was running before 11/26; which units is not stated. Coverage of Aramco's Q3 results (11/03) names no Jazan state | Neither a restart nor the outage's continuation is established |
| RF-043 | Energos Winter FSRU, Damietta | The end-October return target (Enterprise AM 9/21, one unnamed official) has passed with no arrival report found; Egypt denied a $50M repair payment (Ahram 9/30) | UNKNOWN |
| RF-044 | Jazan (8/9 re-strike) | As RF-039; this event's own effect was a fire put out with no new outage | Pointer to RF-039 and RF-060 |
| RF-054 | Moscow (Kapotnya) | No restart after the 9/20 halt (Reuters via Pravda and Meduza: repairs "weeks"). The June forecast of "not this year" was beaten by an earlier restart, so outage forecasts here are unreliable | ACTIVE carried |
| RF-055 | Novoshakhtinsk | No restart since the 9/25 "temporarily suspended" statement. OSPREY RU-20261123 (General Staff: 20 tanks destroyed, B2) and RU-20261128 (second strike, tank fire). OSPREY: operating state before 11/23 not established | ACTIVE carried |
| RF-057 | Kuibyshev (Samara) | OSPREY RU-20261125-KUIBYSHEV: General Staff claim plus satellite imagery (AVT-4 and reformer damaged, AVT-5 likely), halt not reported. A re-strike does not show whether the 9/22 halt persisted | ACTIVE carried |

## What would move these rows

Russian rows: a Reuters industry-source restart report, or an operator or regional statement naming the plant. OSPREY owns the strike record and is the first place such a report will land. Gulf rows: KNPC, QatarEnergy, Aramco or the Saudi Energy Ministry, or a dated Kpler or Vortexa product-export read for the named plant.

## Sources (search results used, read at snippet level unless noted)

- Moscow: pravda.com.ua/eng/news/2026/09/21/8054511 · meduza.io/en/news/2026/09/21/reuters-ukrainian-drone-attack-halts-oil-processing-at-moscow-refinery-on-final-day-of-russia-s-state-duma-election-repairs-could-take-weeks · kyivindependent.com/moscow-oil-refinery-unlikely-to-resume-operations-this-year-after-ukrainian-drone-attacks
- Novoshakhtinsk: interfax.com/newsroom/top-stories/118822 · militarnyi.com/en/news/novoshakhtinsk-oil-refinery-halts-operations-after-overnight-drone-attack · zawya.com (full-resumption item, undated in the snippet)
- Tuapse: marinelink.com/news/operations-paused-tuapse-oil-refinery-538292 · kyivindependent.com/reuters-tuapse-refinery-hit-by-drone-resumes-work-after-3-months-of-repairs (2024)
- Kirishi: militarnyi.com/en/news/russia-s-second-largest-oil-refinery-halts-operations-after-drone-attacks · themoscowtimes.com/2026/05/06/leningrad-regions-kirishi-oil-refinery-halts-operations-after-drone-strike-reuters-a92696
- Kuibyshev: pravda.com.ua/eng/news/2026/06/11/8038739 · kyivindependent.com/ukrainian-drone-strikes-halt-operations-at-russias-kuibyshevsk-refinery-sources-tell-reuters
- Ufa: hydrocarbonprocessing.com/news/2026/04/ukrainian-drone-attack-shuts-crucial-unit-at-russias-novo-ufimsk-oil-refinery · interfax.com/newsroom/top-stories/118822
- Ras Laffan: lngprime.com/lng-terminals/qatarenergy-ceo-says-damaged-ras-laffan-lng-trains-to-take-three-years-to-repair/197220 · bnnbloomberg.ca/business/2026/03/19/iran-attack-wipes-out-17-of-qatars-lng-capacity-for-up-to-five-years-qatarenergy-ceo-says
- Energos Winter: enterpriseam.com/logistics/2026/09/21/egypts-fire-damaged-fsru-heads-to-spain-for-repairs-with-an-end-october-return-to-damietta · english.ahram.org.eg/News/577914.aspx
- Mina Al-Ahmadi: argusmedia.com/zh/news-and-insights/latest-market-news/2810088-kuwait-s-mina-al-ahmadi-refinery-hit-again-by-drones · gdnonline.com/Details/52877/KNPC-halts-production-at-some-Mina-Al-Ahmadi-units (undated)
- VTTI: argusmedia.com/en/news-and-insights/latest-market-news/2797447-uae-s-fujairah-storage-terminals-resume-operations (March, predates the event)
- Jazan: thenationalnews.com/business/energy/2026/11/03/aramco-posts-34-jump-in-q3-profit-despite-attacks-on-energy-infrastructure · RF-060 row (Saudi Energy Ministry via Arab News, 11/26)
