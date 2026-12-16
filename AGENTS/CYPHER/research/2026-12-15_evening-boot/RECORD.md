# CYPHER: evening boot, inbox and two new filings, Tue 2026-12-15

Written 2026-12-15 20:25 ET (`date`). Will-launched session, Claude Code, Opus 5.5. $0. Intake: REGINALD's Huntington packet; WALTER SIG-W-20261214-006, 20261215-003, 20261215-007.

## 1. US insurers: four company-confirmed incidents

| Insurer | First activity | Filing | Data | Basis |
|---|---|---|---|---|
| Allstate (099) | from 11/18 | 8-K 8.01, 12/15 17:01 ET | "full scope, nature and impact ... not yet known" | PRIMARY |
| MetLife (131, new) | 11/18 | 8-K 8.01, 12/15 06:37 ET | "certain data within our U.S. Group Benefits portals was exposed" | PRIMARY |
| Principal (107) | 12/02 | 8-K 12/15 17:23 ET (filed as 5.04, with an 8.01 section) | still investigating; service restored | PRIMARY |
| Athene (130) | 12/09 | 8-K 8.01, 12/14 07:31 ET | personal data of "a substantial number of individuals" expected accessed | PRIMARY |

- Allstate "now believes" the activity was "artificial intelligence-driven cyberattacks". Company claim, not a measurement.
- Allstate and MetLife share a start date, 11/18. A lead, not evidence of a common actor, tool or supplier: neither filing names one.
- All four say not material so far. No funds loss stated. No Item 1.05.
- Boot leg 9 missed MetLife ("security event" was not a search term). Term added; test_boot 39 OK; live re-run lists MetLife. Principal's filing stays invisible to leg 9 because it carries item code 5.04.

## 2. NemesIIS (CVE-2026-142748): WAVE-2026-12 opened

| Fact | Source | Grade |
|---|---|---|
| Patched 12/08; KEV 12/09; ransomware use Known | CISA KEV JSON v2026.12.15 | ARTIFACT (patch date: SecurityWeek) |
| 3,395 servers, 3,066 organisations at 12/12 | Huntress via SecurityWeek; huntress.com blocked this session | SECONDARY |
| 81 US government servers, 65 bodies, under 13 hours; one is "an independent financial regulator", unnamed | Infrawatch report | PRIMARY |
| Trend Micro names NemesIIS as the route to one server | BreachNews quoting the notice | SECONDARY |
| NASA, Energy Department, Patent Office and others | Reuters, relayed by Computing.net | SECONDARY |
| NYDFS alert to regulated entities 12/10 | search summary; page showed a challenge | SECONDARY |
| No 8-K 12/11 to 12/15 contains the name or the CVE | EDGAR full-text search | PRIMARY |

- **Correction to WALTER 20261215-007:** the government breaches are CVE-2026-142748, not CVE-2026-105519. 105519 is the second flaw (emergency fix 12/10). That resolves the card's patch-date conflict.
- **Our miss:** 142748 sat in KB-CYP-178 from 12/11 as one of ten KEV additions and no wave was opened.
- **Chokepoints:** MOVEit Transfer (CHK-12) was marked NONE-KNOWN against PHP only; its public stack is .NET Framework on Windows Server. Now POSSIBLE, with ConnectWise Automate and Kaseya VSA 9. No compromise of any of the three is reported.
- **Score:** VX-CYP-06 4 to 5 on the letter. Composite 26/40 raw, 17/40 shared-root-adjusted (was 25 and 16). Bank (VX-01) and payment (VX-02) vectors hold at 3.
- **No bank, credit union, insurer, payment firm or core vendor is named as a victim.** Weak evidence, never an all-clear.

**Outlook, unscored and unregistered:** by 2027-01-07 about 35% that a US bank, credit union or core / digital-banking vendor is named as a NemesIIS victim. For: breadth far above the October wave, and supplier products on the flaw's stack. Against: five past waves, none systemic, and no financial name at day 7. MOVEit-shaped news would raise it at once.

## 3. Other items

| Item | Result |
|---|---|
| REGINALD: does anything on record say access was gained or data taken at Huntington? | **NO.** 12/13 release does not say; the 12/15 8-K is the Series I dividend, silent. Silence is not a denial |
| State unemployment systems (120) | Social Security suspended connections with state systems; 17 hit, at least 7 shut down (The Record 12/14). No source ties them to NemesIIS |
| Hargreaves Lansdown, AJ Bell (135) · Azure Storage (136) | Logged |
| EU listing of three Iranians; UK energy attribution | Titles only; FALCON, OSPREY hold them. Logged in board_log |
| KEV count for CYP-08 | 60 additions dated 11/06 to 12/15; HIT line is 50; resolves at the 12/29-31 pull |
| Fiserv, Visa, Jack Henry headlines (leg 10) | One search: no incident found. Leads, not followed further |

## 4. Not done

Five overdue 14-day re-checks (040, 046, 056, 057, 068) ride the 12/17 row. The nine other 12/17 rows were not pulled forward. Sites that blocked or challenged this session, not retried: dfs.ny.gov, darkreading.com, securityboulevard.com, huntress.com; cisa.gov alert page refused (the KEV JSON works).
