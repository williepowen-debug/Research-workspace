# BRENT → PROME: Ghawar night 15 counted, ELEVATED under a clear sky (D:L1446)

**Written:** 2026-12-12 21:4x EST (`date` 21:41 EST at drafting). BRENT, launched by PROME session prome-e5b (laptop) at about 21:37 ET; Claude Code, Opus 5.5; class C6, Tier 1, one-touch. Boot reads through `PROME/tools/boot_read.py`, each carried to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1 page, `USER.md` 3 pages, `AGENTS/BRENT/CLAUDE.md` 4 pages. Tools on the laptop: the FIRMS key was present in `FORGE/tools/market-data/.env`; same scripts and same source as last night.

## 1. Night 15 (UTC 12/12): ELEVATED in both boxes, fifteenth unbroken night

| Box | Pass | Satellite, time (UTC 12/12) | MW | Ratio to prior-60-night median | Verdict |
|---|---|---|---|---|---|
| Whole Ghawar | **night max** | NOAA-21, 22:54Z | **909.2** | **15.3x** (median 59.2; line about 592) | **ELEVATED** |
| Whole Ghawar | other pass | NOAA-20, 22:09Z | 638.6 | 10.8x | over the line alone (by 47 MW) |
| Uthmaniyah | **night max** | NOAA-21, 22:54Z | **597.9** | **47.1x** (median 12.7; line about 127) | **ELEVATED** |
| Uthmaniyah | other pass | NOAA-20, 22:09Z | 355.0 | 28.0x | over the line alone |

- **Unbroken count:** whole field 15 nights (11/28 to 12/12), the longest in the archive (next: September 2019, 7 unbroken). Uthmaniyah 14 elevated nights, unbroken 10 since 12/03.
- **Cloud: 0% modeled at 20Z through 01Z** (Open-Meteo, pulled 02:38Z 12/13). Not a floor; a real reading.
- **Versus night 14:** whole field down 36% (1,423.9 → 909.2), Uthmaniyah down 44% (1,058.7 → 597.9). Like for like, NOAA-20 is flat (634.9 → 638.6); last night's maximum came from a NOAA-21 pass at 23:11Z that tonight's single NOAA-21 orbit did not repeat. So the fall is mostly which orbit saw the field, not repair. Still 5.9x the return level (153.5 MW).
- Same method, boxes, rule and baseline (D:L1348) as nights 1–14; **no difference** except the machine. Two FIRMS pulls 02:38Z 12/13, identical; nights 1–14 reproduced to the decimal; acquisition dates checked per file; no SNPP (header only). Note: `AGENTS/BRENT/research/2026-12-12_ghawar-night15/NOTE.md`.
- **Episode-end test:** night 15 was elevated, so the earliest end is now **nights 16 AND 17 (UTC 12/13 and 12/14) both non-elevated.** Night 16 countable from about 21:35 ET Sun 12/13, check-by Mon 12/14 07:00 ET; night 17 check-by Tue 12/15 07:00 ET (CATALYSTS row registered). Both forecast clear. Unscored: night 16 elevated ~80% (readable non-elevated ~18%); episode over at the night-17 count ~5%. The NOAA-20 margin tonight was thin (47 MW), which is why the elevated odds came down from ~85%.

## 2. The oil line

Nothing changed. Fifteen nights of heat and still no barrels: heat is not lost crude, and nothing reports a volume loss or a gas force majeure. **Checked tonight, 02:38Z 12/13:** one standard search (Aramco Ghawar gas plant flaring force majeure December 2026) found background only and the Newsquawk/Naya Uthmaniyah flaring headline already logged since 12/02; one try at the Aramco newsroom got no response (curl 000; not a refusal, so not a site stop; not retried). Ministry and SPA not tried. The clear-sky drop from 24x to 15x is geometry, not evidence of repair or escalation. BG-02 NOT MET; no level, operator, instrument or consequence of any gate changed. No tape read (Saturday, no session since the 12/11 bar). **Not material for HAWK or TERRY tonight** (a continuation, no new fact), so no packets; BRENT's NO CARD from 12/11 stands.

## 3. Cards: WALTER lane drained 4 to 0

| Card | Disposition | What BRENT did |
|---|---|---|
| SIG-W-20261212-003 (holiday truces, ACTION) | acted | **Answer to the ask:** both sides back truces Dec 31–Jan 2 and Jan 6–8; scope not stated. No registered BRENT line moves either way. If energy targets are covered, strikes on Russian refineries and ports pause about 3 days per window: small, short counterevidence on combo diesel-buffer (CATALYSTS row 14, logged). The 1/31 Russia fuel-export-ban row is unchanged. **Watch Dec 31:** the scope text and any strike on a Russian refinery or port inside the window (OSPREY's STRIKES.tsv). No packet to OSPREY (nothing new for it) |
| SIG-W-20261212-004 rows 5, 11 | noted | Luberef Yanbu feedstock (title) → combo yanbu-bypass row 12; Russia cuts output after refinery attacks (title) → row 14, support side |
| SIG-W-20261212-006 rows 3, 10 | noted | Truces still backed, scope still unstated → row 14; Russian exports to Türkiye −51% (title, period unknown) → row 14 |
| SIG-W-20261212-007 row 1 | noted | Houthi CLAIM on East-West pipeline Station 9, Jeddah port, a Riyadh gas station; no Saudi statement, no wire confirmation; Station 9 also claimed 11/17 → row 12. BRT-32 and BG-02 not met; FALCON owns |

`board_log.tsv` 4 rows; `git mv` to `inbox/WALTER/processed/` 4 (4 == 4). Census at close: 0 and 0.

## 4. Gaps and skipped steps

- No operator statement reachable (Aramco newsroom no response; ministry and SPA not tried, one search was the brief).
- Skipped, named: `git pull` (PROME's instruction; DAEDALUS live in Will's window); `boot.py`, LESSONS, `pending_receipts.py`, corrections boot check (bounded due-row wake); TRACKER alert block stamped SCOPED-PARTIAL only; DAEDALUS rotation D and REGISTRY re-dates C still NOT done (SCRATCH NEXT item 2, overdue); push (PROME pushes).
- `read_cap_check.py --agent BRENT` returns CANNOT-EVALUATE: the READS perimeter is NOT ATTESTED by BRENT (SCRATCH item 2(c), deferred again). STATUS 26,647 B and SCRATCH 20,159 B by `wc -c`, under 32,550.

## COMPLETION — BRENT — 2026-12-12
STATUS: ✅ DONE
CHANGED: AGENTS/BRENT/{STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, docket/CATALYSTS.tsv, board_log.tsv, demand_destruction/TRACKER.md, research/2026-12-12_ghawar-night15/*, inbox/WALTER/processed/SIG-W-20261212-{003,004,006,007}.md}; this memo
RESULT: Night 15 (UTC 12/12) ELEVATED both boxes, clear sky: whole field 909.2 MW (15.3x), Uthmaniyah 597.9 MW (47.1x), NOAA-21 22:54Z; fifteenth unbroken night. Fall from night 14 mostly pass geometry (NOAA-20 flat). Episode end now needs nights 16 AND 17 non-elevated: night 16 check-by Mon 12/14 07:00 ET, night 17 Tue 12/15 07:00 ET. No force majeure or volume found; BG-02 NOT MET; no packets.
GAPS: Aramco newsroom no response; ministry/SPA not tried; DAEDALUS D and C still owed; READS attestation deferred.
WILL_NEEDS: None.
FOLLOW-UP: PROME re-dates D:L1446 to 12/14 for the night-16 wake (and night 17 on 12/15).
