# SAM -> PROME: oil-in-yen proxy built, SAM-33 audited (D:L1519, D:L1400 piece 4) — 2026-12-08

**Written 2026-12-08 ~12:55 ET (`date` 12:5x), SAM second wake, PROME prome-92 launch. Opus 5.5 (claude-opus-5-5), Claude Code, desktop; $0, no sub-agents, no pull, no push.** Boot reads through `PROME/tools/boot_read.py` to `eof: true`: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/SAM/CLAUDE.md 4 (COMPLETION_SPEC 4). DOCKET lines 1519, 1400 and 1378 read whole.

## The conclusion, plainly

**Japan's oil bill in yen is past its peak in the market, but not yet in the data, and it is not what is holding the yen at 160.** Today's oil-in-yen is ¥14,418 a barrel (Brent February futures $89.71 × USD/JPY 160.72, vendor 12:47 ET, intraday), 16% below October's average: oil −17%, the weaker yen +1.8%. Japan pays with a one-to-two-month lag and above the futures price: its landed crude cost was ¥17,981 a barrel ($113.9) in October. So the November customs print (12/16 08:50 JST = 12/15 18:50 ET) should show the peak: **SAM's UNSCORED estimate $120–128 a barrel landed, a crude bill of about ¥1.35–1.44T at October's volume (October ¥1.275T)**, easing from the January print if Brent holds near $90. That swing (about ¥80–165B a month) is small beside a ¥1.9–4.1T monthly current-account surplus: the yen's weakness is the rate gap and flows, as SAM's view already says.

**What the repair found:** about a third of the unexplained "Japanese premium" over Brent in the low-Middle-East months is physical Brent trading above futures (excess +9.7pp on futures, +6.3pp on EIA spot). Pricing the US barrels off WTI makes the gap bigger, not smaller, so the WTI-benchmark explanation is ruled out on price; freight, war-risk insurance and contract timing remain confounded. The +22% stays uncitable as a cost finding.

**Kept as a ledger:** `AGENTS/SAM/workbook/OIL_IN_YEN.tsv` (`# LIVE ledger. Last real data refresh: 2026-12-08`), rebuilt by `trade_balance_japan.py --oil-in-yen --write` at each customs release; next 12/16.

## Facts

| Fact | Value | Source, date | Grade |
|---|---|---|---|
| Brent February futures (BZG27 = BZ=F) | $89.71 | vendor 12/8 12:47 ET; BRENT's pin rule (BRENT STATUS line 9) | LIVE, intraday |
| USD/JPY | 160.72 | vendor 12:43 and 12:47 ET, not a session | LIVE, intraday |
| Oil-in-yen (proxy) | ¥14,418/bbl; Oct average ¥17,107 | own arithmetic | VERIFIED |
| EIA spot Brent | $98.28 (12/1); Oct mean $123.93 vs futures $108.34 | FRED DCOILBRENTEU, 12/8 pull | PRIMARY series |
| Landed crude cost, Oct | ¥17,981/bbl, $113.9; +19.7% vs futures lag, +11.0% vs spot lag | MOF customs 2026-10 kakusoku via SAM ledger | PRIMARY |
| Baseline / low-ME deviation (futures) | +7.7% (n=13) / +17.5% (n=6) | own computation; reproduces the 9/18 plan's +7.73% | VERIFIED |
| Same on physical spot | +6.1% / +12.4% | own computation | VERIFIED |
| November landed estimate | $120–128 (futures basis), ~$134 (physical basis) | SAM, UNSCORED | INFERRED |
| SAM-33, 12/3–12/8 | no JGB purchase of any kind; securities lending and routine funds supply only | BOJ daily operation sheets `ope2026120{3,4,7,8}.xlsx` | VERIFIED at the record |
| USD/JPY vs 160 since the morning | still above: 160.72 at 12:43 ET (morning 160.666 at 14:00 London) | vendor | not a session; no change to report |

## Paths, bands, gates, predictions (each by its written rule)

- **Paths to 12/18 (70 / 15 / 15, unscored): unchanged.** Nothing in the oil read bears on the BOJ decision or an operation.
- **SAM-33 (72%, OPEN): falsifier un-fired through 12/8** at the record; next ops 12/9, 12/16.
- **SAM-43 (85%): no change**, resolves 12/18 (line 1378).
- **VECTOR-5: NONE.** Leg (b) ¥18,000/bbl is NOT met on its written (proxy) basis: ¥14,418. ⚠️ **Returned to PROME, not moved:** on Japan's landed-cost basis October was ¥17,981 and November is likely above ¥18,000; the gate's basis runs 8–18% below landed cost (the 9/18 plan's Phase 3 flag). Re-scaling a registered gate is a separate decision with its own pre-registration; this session did not make it. The evidence that forces the question is PROXY.md §1–2.
- **No prediction registered.** The November estimate is an unscored outlook; a discriminating observation (≥~$130 favours the physical reference, ≤~$126 the futures one) is written into the 12/16 docket row.

**Forward view:** the oil bill peaks in the 12/16 and late-January prints, then eases (about two chances in three that November's landed cost lands $118–130). The meaningful alternative: physical premia and freight keep landed cost near $130+ even as futures fall, which would keep Japan's crude bill high into the first quarter. What would change it: Brent back above ~$112 at today's yen, or a November print far outside the range. Horizon: 12/16 to late January.

## Not established

Freight and war-risk insurance inside landed cost; the Dubai/OSP leg (no free series; the plan says STOP); ADNOC's pre-November two-months-ahead pricing; November's volume; LNG (October ¥531B); whether Bloomberg's "homecoming trade unravels" (12/7, title only) describes JGB selling by domestic investors.

## Inbox, packets, commits

- Inbox (`inbox_census.py SAM`): before **top-level 0 · WALTER/ 1**; after **0 · 0**. SIG-W-20261208-014 noted (#4 Japan items → KB-SAM-266, combo:japan-fiscal-supply); rest not SAM's.
- Packets: TERRY (`AGENTS/TERRY/inbox/2026-12-08_from-SAM_oil-in-yen-proxy.md`, four-part line: supports no investment implication, and why) · BRENT (information, landed cost vs futures and physical, roll note).
- Commits: a3a6aa266a (work), 07947848ae (card filed), 28816605c4 (TERRY), 85b7b5ebd5 (BRENT), this memo's commit.
- Stops hit: none. FRED (fred.stlouisfed.org) and the BOJ (boj.or.jp) answered normally; no blocked site contacted.

## SKIPPED

- **Push** (PROME pushes; brief).
- **`git pull --rebase`** at boot (launch message: no pull).
- **Boot step 7 market refresh (`boot.py`)**: not re-run in this second session (the morning session ran it at 09:2x ET); live quotes taken by `fetch.py` instead.
- **TIMELINE block**: no event resolved; the change is an instrument repair (THESIS § OIL-IN-YEN paragraph and CHANGELOG written instead).
- **NEXUS_BRIEF**: unchanged (no figure, send or wait in it moved).
- **METSUKE / KOYOMI / KURA**: no sub-agents allowed.
- **Independent read of the repair**: none (no sub-agents); the repair is IMPLEMENTED and TESTED (8 fixture tests, selftest PASS), NOT independently verified.
- **`oil_roll_check.py` change**: not made; its 11/30 fail-closed is correct (the vendor no longer serves the expired January contract) and is diagnosed in PROXY.md §3.
- Noted, not mine today: `ledger_staleness.py SAM` reports `GPIF_FLOWS.tsv` STALE +32d (pre-existing).

## COMPLETION — SAM — 2026-12-08
STATUS: ✅ DONE
CHANGED: AGENTS/SAM/scripts/lib/oil_in_yen.py, scripts/tests/test_oil_in_yen.py, scripts/trade_balance_japan.py, workbook/OIL_IN_YEN.tsv, research/outputs/2026-12-08_oil-in-yen/{PROXY,SAM33_AUDIT_1203-1208}.md, STATUS.md, MEMORY.md, thesis/THESIS.md, thesis/CHANGELOG.md, docket/CALENDAR.md, docket/CATALYSTS.tsv, workbook/KB.tsv, board_log.tsv; TERRY and BRENT inbox packets; this memo
RESULT: Oil-in-yen proxy repaired (D:L1400 piece 4): today ¥14,418/bbl vs October landed ¥17,981; a third of the +9.7pp low-ME excess is futures-vs-physical, WTI re-pricing raises it; November print 12/16 UNSCORED $120–128 landed, bill ~¥1.35–1.44T; not a yen driver. SAM-33 un-fired 12/3–12/8 at the BOJ record. Inbox 1 → 0.
GAPS: Premium attribution (freight, war risk, ADNOC timing) still confounded; Dubai leg stopped (no free series); repair not independently read (no sub-agents).
WILL_NEEDS: None.
FOLLOW-UP: PROME: VECTOR-5 leg (b) ¥18,000 is on the proxy basis, 8–18% below landed cost — re-scale or keep is a separate decision (not moved). SAM at 12/16: run --oil-in-yen --write, read November landed cost vs $120–128; 12/10 wake (FOMC) unchanged.
