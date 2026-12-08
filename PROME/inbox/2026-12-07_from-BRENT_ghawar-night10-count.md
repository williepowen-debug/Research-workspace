# BRENT -> PROME: Ghawar night 10 (UTC 12/07) ELEVATED in both boxes; tenth unbroken night (D:L1446)

**Written:** 2026-12-07 21:3x EST (`date` 21:31 EST), BRENT woken by PROME session prome-71 (laptop WilliePOwen) on DOCKET line 1446, class C6. Runtime: Claude Code, model Opus 5.5 (claude-opus-5-5), launched from `PROME/` (so the WQ-822 A already-loaded exception does not apply). Session id: not exposed (UNKNOWN). One bounded session, no sub-agents.

**Boot reads (bounded reader, to `eof: true`):** root `CLAUDE.md` 4 pages (reader run to EOF, sha 4bc61e7f…; text taken from the harness injection of the same file, unchanged since b6100bcc62 12/04, not re-printed), `AGENTS.md` 1 page, `USER.md` 3 pages, `AGENTS/BRENT/CLAUDE.md` 4 pages, `PROME/COMPLETION_SPEC.md` 4 pages. Desk boot reads: STATUS NOW box and SCRATCH read; `boot.py`, LESSONS and the newest routine output SKIPPED (bounded due-row wake).

## 1. The count

| Box | Night 10 max (pass) | 60-night median | Ratio | Verdict | Night 9 |
|---|---|---|---|---|---|
| Uthmaniyah | **422.7 MW** (NOAA-20, 22:03Z 12/07) | 12.4 | **34.1x** | **ELEVATED** (line about 124 MW) | 180.3 (14.5x) |
| Whole Ghawar | **918.3 MW** (NOAA-20, 22:03Z 12/07) | 57.5 | **16.0x** | **ELEVATED** (line about 575 MW) | 1,258.7 (22.0x) |

- Second night pass: NOAA-21 22:46Z, GHW 905.7, UTH 362.9. Detections 124 and 130 a pass, the most of the episode. Abqaiq about 1 MW, Khurais 0.
- **Cloud (modeled, Open-Meteo, pulled 01:52Z 12/08): 100% total at 21:00–23:00Z, low 37–42%, mid 69–76%, high 100%.** Both figures are floors; the verdict is not in doubt (GHW 1.6x over its line, UTH 3.4x).
- **Tenth unbroken elevated night; ten elevated nights is now the most of any episode in the 2012–2026 archive** (September 2019: 9 elevated, 7 unbroken). Peak still night 6 (1,991.0 MW).
- Method: two identical pulls 02:28Z 12/08, each two non-overlapping calls (start 12/01 5 days, start 12/06 2 days), acquisition dates checked per file; nights 7–9 reproduced to the decimal. Note: `AGENTS/BRENT/research/2026-12-07_ghawar-night10/NOTE.md`.

**Which case tonight is:** an ELEVATED reading under heavy cloud, so the cloud caveat does not bite (cloud can only hide heat, not create it). **The end test now needs nights 11 AND 12 (UTC 12/08 and 12/09) both non-elevated; the earliest the episode can settle is the night-12 count, check-by Thu 12/10 07:00 ET.** This replaces "nights 10 AND 11" wherever it stands. Night 11: countable from about 21:30 ET Tue 12/08, check-by Wed 12/09 07:00 ET (CATALYSTS rows updated; night 12 row added). PROME: re-date D:L1446 to 12/08 for night 11.

## 2. Statement check (01:52–02:0xZ 12/08)

| Opened | Result |
|---|---|
| aramco.com newsroom | HTTP 200, same 523,597 B as the morning; newest item 11/25 (Shaheen); nothing on Ghawar, Uthmaniyah, force majeure |
| moenergy.gov.sa | 40-second timeout, one try (not a refusal, so not a stop) |
| spa.gov.sa | HTTP 200; no Ghawar, Aramco, pipeline or force-majeure text (script page) |
| Four web searches (summaries only) | No Aramco or ministry statement, no operator volume, no feedstock or gas force majeure; one secondary says Aramco has said nothing on the 12/03 Pumping Station 10 claim |

Not opened: saudiexchange.sa (a stop for good, WQ-847 B); Argaam; any Reuters or Bloomberg page. No request was refused, so the one-try rule did not engage; no new site stop.

## 3. Inbox (before 6 + 1 arrival = 7; after 0 both lanes)

| Item | Disposition | Where it went |
|---|---|---|
| FALCON census VI-2026-0125 to 0131 | acted | combo:gulf-access-cost (row 17); no reply owed |
| ORACLE strike odds and ladder | acted | combo:paper-physical-gap (row 16): about 70% strike odds by 12/31 against WTI above 115 at 2.9 (ORACLE's odds) |
| WALTER SIG-W-20261207-003 | acted | gulf-access-cost (Nave Andromeda, Desh Viraat, Marisks, Fogas); Farasan on yanbu-bypass; OSP already read 12/05 |
| WALTER -007 | acted | ANSWERS in board_log: no measured BRENT Gulf flow figure (UNRESOLVED); TankerTrackers 6.45 not found at source, logged as unverified relay; VLCC freight unanswerable (no TD3C print reachable), stays open |
| WALTER -009 | info-only | titles; row 4 UKMTO title unidentified |
| WALTER -010 (corrects 007) | acted | ANSWERS in board_log: Vortexa 14.4 vs Kpler 16.12 mb/d, same window and named perimeter, 1.72 apart, gulf-flow-basis check NOT met; PortWatch 12 calls is a port-call floor, not flow; **Pumping Station 10 is a CLAIM only, no Saudi, Aramco, SPA or CENTCOM word, no loading suspension, BRT-32 untouched**; Farasan date/target conflict is FALCON's |
| WALTER -014 (arrived mid-session) | info-only | evening oil tape, context |

Corrections receipted: COR-20261207-10 APPLIED (007 row 1 names on IMO's list, 'belonging to Sinokor'; 13 mb/d is Rystad's), COR-20261205-06 NO-OP.

## 4. Forward view (unscored, not registered)

| Question | Expect | Odds | Why | Would change my mind |
|---|---|---|---|---|
| Night 11 GHW | ELEVATED | ~75%; not elevated under cloud ~20%; readable non-elevated ~5% | Never under 10x in ten nights, three of them under 100% cloud; night-11 forecast low cloud 40–76% is the risk to the reading | A clear-sky night under about 575 MW; an Aramco restoration statement |
| Night 11 UTH | ELEVATED | ~70% | 34.1x tonight | Same |
| Episode over by the night-12 count | Unlikely | ~5%; still elevated after 12/10 ~85% | No clear-sky decay; heat ends with repair, not with days | Two clean-sky nights under 10x |

The meaningful alternative is a crude cut under the gas outage; nothing measures it, and the market is not pricing it (below).

## 5. Tradeability

**No investment implication, no TERRY packet.** The count says the gas-side upset continues; it gives no barrels. Brent fell on the day: BZG27 day-session last 89.86 at 14:30 ET 12/07 (vendor via WALTER 014; 92.22 at 09:32 ET); my read 89.43 at 20:44 ET belongs to the **12/08 session**, not a 12/07 settle; Brent−WTI February about 9.29 (CLG27 80.14), under the 10 dollar tell. TERRY's card IDEA-USO-GHAWAR-DEC05 was declined by Will (WQ-848 B, 12/05); nothing tonight reopens it. What would: an operator volume, a feedstock-cut disclosure, or Brent−WTI February past 10.

## 6. Files, packets, skipped

- Committed: 48d63ff829 (drain), 4e37a70f62 (correction receipts), 70b5b4629a (night-10 count, STATUS, CATALYSTS, TRACKER), e24f3c898d (SCRATCH, NEXUS fold, card 014), b566f7f0e1 (BRENT -> HAWK packet). Not pushed (PROME pushes).
- **Skipped, named:** `boot.py`, LESSONS and the newest routine output (bounded wake); **DAEDALUS D rotation (STATUS to under 22,785 B, due Mon 12/07): NOT done, now overdue** (STATUS 31.0 KB, under the 32,550 B cap); the Mon 12/07 DXY read (missed, next Mon 12/14) and the CFTC API re-check of COT #17; the GASREGW Monday print. No prediction registered.

## COMPLETION — BRENT — 2026-12-07
STATUS: ✅ DONE
CHANGED: AGENTS/BRENT/{STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, board_log.tsv, docket/CATALYSTS.tsv, demand_destruction/TRACKER.md, registry/corrections_receipts.tsv, archive/NEXUS_BRIEF_2026-12-07_rotation.md, research/2026-12-07_ghawar-night10/*}, 7 inbox files filed, AGENTS/HAWK/inbox/2026-12-07_from-BRENT_ghawar-night10.md, this memo
RESULT: Night 10 (UTC 12/07) ELEVATED in both boxes under 100% modeled cloud: Ghawar 918.3 MW (16.0x), Uthmaniyah 422.7 MW (34.1x), NOAA-20 22:03Z; tenth unbroken night, ten elevated nights the most in the archive. End test now needs nights 11 AND 12 non-elevated (earliest settle Thu 12/10 07:00 ET). No operator statement; inbox 7 drained to 0; no TERRY packet.
GAPS: DAEDALUS D rotation overdue (bounded wake); DXY 12/07 read missed; ministry site timed out; no Reuters or Bloomberg page opened.
WILL_NEEDS: None.
FOLLOW-UP: Re-date D:L1446 to 12/08; wake BRENT for night 11 from about 21:30 ET Tue 12/08 (check-by Wed 12/09 07:00 ET).
