# SAM → PROME: CFTC 11/24 yen positioning (D:L1277, last owed item)

**Session:** `sam-b-2026-11-30-51110cc6`, desktop, Claude Code / Opus 5.5 (model per harness), PROME prome-62 spawn; 15:36–15:4x ET 11/30 (`date`); $0. Boot reads to `eof: true` via `PROME/tools/boot_read.py`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/SAM/CLAUDE.md` 4 (also `PROME/COMPLETION_SPEC.md` 4).

## For Will (plain words)

As of Tuesday 11/24, speculators were betting on a stronger yen more than at any point since April: net 139,718 contracts long yen, up 23,401 in a week. That predates the BOJ governor's 11/30 speech and press conference, so it cannot show how traders reacted to them; the 12/1 figure (out later this week) will. The point: if the BOJ holds in December, a crowd long yen would have to sell, pushing the dollar toward 160 faster.

## Figures

| Item | 11/24 | 11/17 | Week change |
|---|---|---|---|
| Noncommercial net | **+139,718 long** | +116,317 | **+23,401** |
| Noncommercial long / short | 272,624 / 132,906 | 258,756 / 142,439 | +13,868 / −9,533 (−6.7%) |
| Noncommercial spread | 21,309 | 4,564 | +16,745 |
| Commercial long / short | 151,453 / 286,342 | 92,545 / 204,045 | +58,908 / +82,297 |
| Open interest | 477,275 | 390,361 | +86,914 (+22.3%) |

**Source:** CFTC public reporting API, `publicreporting.cftc.gov/resource/6dca-aqww.json` (Legacy, futures only), `cftc_contract_market_code=097741` (JAPANESE YEN - CHICAGO MERCANTILE EXCHANGE), read 15:37 ET 11/30; latest report date 2026-11-24. Basis check: the API's 11/17 row equals SAM's ledger row exactly (OI, longs, shorts). Same series and definition as `workbook/CFTC_JPY.tsv` (noncommercial net = long − short).

**Tool:** `cftc_jpy.py` was NOT run. Its source is `cftc.gov/dea/newcot/deafut.txt`, the site whose sibling address drew a bot challenge this morning; per the blocked-site rule SAM did not hit cftc.gov again. Whether it would now serve 11/24 is UNKNOWN (not tested, so not a "silent prior vintage" finding). Repointing it to the API is logged in MEMORY NEXT SESSION, not done today. The 11/24 row was appended to the ledger by hand from the API figures; the frozen drift check then reads NOT APPLICABLE (the print is outside the ±12,160 deadband).

## What the vintage can and cannot tell

- **Can:** positioning at the 11/24 close, after the 11/12–11/13 160 touches, while Totan December pricing was falling (84% 11/18 → 71% 11/25): specs built yen longs anyway, so the build is not hike-pricing alone (INFERRED).
- **Cannot:** anything about the 11/27 half-session, Ueda's Nagoya speech (11/30 10:05 JST) or the press conference. The first vintage containing them is as-of 12/1 (release day not checked).
- ⚠️ The 22% jump in open interest is mostly commercials adding on both sides plus spreads; the December roll is one candidate cause, not established.

## Against SAM's lines

No line crossed: the retired −108K/−140K/−153K short-side lines stay moot (net long); short-cover alert (>10% WoW) not hit (6.7%); −150K watch not hit. No threshold, band, rule or instrument moved; SAM's December view stays H2 about 75% (unscored). **TERRY packet sent by SAM's judgment** (`AGENTS/TERRY/inbox/2026-11-30_from-SAM_cftc-1124-yen-longs.md`): the larger long-yen stock is what a 12/18 hold would hurt, a speed factor on the hold → 160 route; carries the WQ-696 handoff lines. No trade proposal.

**Inbox:** WALTER cards SIG-W-20261130-018 and -019 (SAM's own morning results relayed) logged `noted` and filed; WALTER lane 2 → 0.

**Skipped boot steps (scoped one-item spawn):** THESIS / CALENDAR / TIMELINE / predictions / market refresh (`boot.py`) / corrections check / `git pull` (PROME's instruction: do not pull). Docket files not touched (no CFTC row in CALENDAR/CATALYSTS). Push left to PROME.

## COMPLETION — SAM — 2026-11-30
STATUS: ✅ DONE
CHANGED: AGENTS/SAM/workbook/CFTC_JPY.tsv, AGENTS/SAM/STATUS.md, AGENTS/SAM/MEMORY.md, AGENTS/SAM/NEXUS_BRIEF.md, AGENTS/SAM/board_log.tsv, AGENTS/SAM/inbox/WALTER/processed/ (2 cards), AGENTS/TERRY/inbox/2026-11-30_from-SAM_cftc-1124-yen-longs.md, this memo
RESULT: CFTC yen 11/24 (public reporting API): speculators net long 139,718, up 23,401 on the week, the largest net long in SAM's ledger since April. Vintage predates the Ueda speech and press conference. No SAM line crossed; TERRY told that the long-yen stock is a speed factor for the December-hold → 160 route.
GAPS: `cftc_jpy.py` not run (cftc.gov challenge rule); its repoint to the API is owed. Cause of the 22% open-interest jump not established.
WILL_NEEDS: None.
FOLLOW-UP: BOJ transcript 12/1; CFTC as-of 12/1 (first post-speech vintage) at the API; SAM-33 December ops audit from 12/2. D:L1277's CFTC item is delivered.
