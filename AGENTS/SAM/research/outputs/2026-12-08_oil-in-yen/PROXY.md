# Oil-in-yen proxy, repaired: what it shows on 2026-12-08

**Written 2026-12-08 12:5x ET (`date` 12:49 ET at the last tool check), SAM, PROME prome-92 wake (DOCKET lines 1519 and 1400, piece 4). Opus 5.5, $0, no sub-agents.** Plan this executes: `../2026-09-18_oil-in-yen-rebenchmark-plan.md` (Phases 1 and 3; Phase 2's Dubai leg stays STOPPED, no clean free Dubai series). No gate, threshold, band or prediction moved.

## 1. The answer in plain words

- **Today's oil-in-yen (the forward proxy):** Brent's February futures contract $89.71 × USD/JPY 160.72 = **¥14,418 a barrel** (vendor last, 12/8 12:47 ET, intraday). That is **16% below October's average (¥17,107)**: oil −17.2%, the weaker yen +1.8%, so the yen's fall has given back about a tenth of the oil relief.
- **But Japan has not felt that relief yet, and pays more than the futures price.** Japan's landed crude cost (customs value ÷ volume) was **¥17,981 a barrel ($113.9) in October**, 20% above the futures reference on the usual one-to-two-month cargo lag and 11% above the physical (EIA spot) Brent reference. Cargoes arriving in November were priced in September–October, when Brent was highest.
- **So the oil bill should peak in the November customs print (12/16 08:50 JST, 12/15 18:50 ET), stay high in December's, and ease from January's** if Brent holds near $90. SAM's working estimate, UNSCORED: November landed cost **about $120–128 a barrel (¥19,000–20,300), central $124**, a crude bill of **about ¥1.35–1.44 trillion at October's volume** (October ¥1.275T). January's print: about ¥17,100–18,250 a barrel.
- **What it means for the yen: little.** The swing is roughly ¥80–165B a month against October, small beside a current-account surplus of ¥1.9–4.1T a month (October ¥1.90T, Kyodo title; August ¥4.06T, MOF). Oil has fallen 17% since October while the yen weakened 1.8%: **the yen at 160 is not an oil story now.** The rate gap and flows carry it (STATUS § View, unchanged). The oil channel is a lagging, modest drag that should fade from the January print.
- **VECTOR-5 leg (b) (oil-in-yen ≥ ¥18,000 a barrel) is NOT met on the basis it was written on** (¥14,418; it would need Brent about $112 at today's yen). ⚠️ On Japan's landed-cost basis October was already ¥17,981 and November is likely above ¥18,000. The gate was set on a proxy that runs 8–18% below landed cost, so the same line on the landed basis is about ¥21,150 (low-ME wedge). **Flag, not a move:** re-scaling a registered gate is a separate decision (plan Phase 3); returned to PROME.

## 2. What the repair found about the "+22% premium"

| Test | Result | Grade |
|---|---|---|
| Landed cost vs futures (old basis), high-ME months (ME share ≥85%, n=13) | **+7.7%** mean, sd 4.2pp (ledger columns; reproduces the 9/18 plan's +7.73% n=13) | VERIFIED, own computation from `workbook/TRADE_BALANCE.tsv` |
| Same, low-ME months (2026-05 to 2026-10, n=6) | **+17.5%**, sd 3.8pp → excess **+9.7pp** | VERIFIED, own computation |
| Landed cost vs **physical** spot Brent (EIA via FRED `DCOILBRENTEU`), same lag window | high-ME **+6.1%** (sd 4.4); low-ME **+12.4%** (sd 7.4) → excess **+6.3pp** | VERIFIED, own computation; FRED last obs 12/1 |
| ⇒ futures-vs-physical gap | **about a third of the excess** (9.7 → 6.3pp) is physical Brent trading above futures in war months (spot vs futures monthly means: Sep $114.2 vs $102.3, Oct $123.9 vs $108.3) | VERIFIED arithmetic; attribution INFERRED |
| US crude priced off WTI instead of Brent (METI US share, June 32.3%, July 37.0%; BRENT at the METI primary, `AGENTS/BRENT/research/2026-09-18_news-catchup/REPORT.md`) | the reference FALLS, so the deviation RISES (June +3.8 → +7.1%, July +18.3 → +19.6%) | VERIFIED sign; **benchmark mismatch on price is RULED OUT as an explanation of the premium**; only freight on the long US voyage could carry it, and freight stays an unquantified residual |
| April 2026: ME share still 85.8%, war prices | deviation **+20.6%** (futures) / +17.1% (spot), as high as the low-ME months | one month; points away from the slate change and toward war-time physical premia or contract timing; NOT a finding (n=1, ADNOC's two-months-ahead pricing not modelled) |
| Slate share vs deviation, month by month (Apr–Oct) | no ordering: June 64.6% ME +3.8% (spot), April 85.8% +17.1% | descriptive, n=7, no fit claimed |
| Which reference forecasts better in this regime | futures + regime wedge has the lower spread (3.8pp vs 7.4pp) | in-sample only; November's print is the first out-of-sample test |

**Status of the +22%:** still UNRESOLVED as a cost finding (plan Phase 4 holds). What changed: the excess is now printed net of the measured baseline (Phase 1), a third of it is identified as the futures-vs-physical gap, and the WTI-benchmark explanation is excluded on sign. Freight, war-risk insurance and contract timing remain confounded.

**A discriminating observation for 12/16 (registered here, not a prediction):** the futures basis implies November ~$124 (±1sd $120–128); the physical basis implies ~$134 (±1sd $125–143). A print at or above ~$130 favours the physical reference; at or below ~$126 the futures reference. Overlap is wide: one print will not settle it.

## 3. Facts used

| Fact | Value | Source, date | Grade |
|---|---|---|---|
| Brent February futures (BZG27, = BZ=F since 12/1) | $89.71 (12:47 ET), $89.74 (12:43 ET) | vendor via `fetch.py` / yfinance, 12/8 intraday; BRENT's reference rule (`AGENTS/BRENT/STATUS.md` line 9: February BZG27 from 11/30; 91.63 vendor last 12/4) | LIVE, intraday, ~10 min vendor delay |
| WTI front (CLF27) | $81.60 (12:43 ET) | vendor via `fetch.py` | LIVE, intraday |
| USD/JPY | 160.72 (12:43 and 12:47 ET) | vendor `regularMarketPrice`, not a session | LIVE, intraday |
| EIA spot Brent / WTI | 12/1 $98.28 / $86.72; Oct mean $123.93 / $102.07; Nov $95.66 / $89.38 | FRED `DCOILBRENTEU`, `DCOILWTICO`, pulled 12/8 12:4x ET | PRIMARY series (EIA), last obs 12/1 |
| Landed crude cost, October | ¥1,275.0B ÷ 11,273 thousand kl = ¥17,981/bbl, $113.9 at ¥157.9 | MOF customs 2026-10 kakusoku, `workbook/TRADE_BALANCE.tsv` (pulled 11/29) | PRIMARY, via SAM's parser |
| ME share of crude volume | Oct 79.6%, Sep 62.0%, Aug 62.6% | same, customs basis (never blended with METI) | PRIMARY |
| BZ=F roll | 11/30 close $95.66 = the expiring January contract; February $90.44 the same day | vendor named contracts, 12/8 | VERIFIED; the vendor no longer serves BZF27's history, so `oil_roll_check.py` fails closed on 11/30 (correct behaviour). The continuous series' fall from ~$95 to ~$90 across 11/30 is mostly the roll |
| Monthly means used for lag windows | vendor BZ=F continuous front-month means (rolls inside by definition); Dec month-to-date through 12/8 | yfinance, 12/8 | basis named; Jan-print estimate uses a partial December |

## 4. What it does not show

LNG (October ¥531B, a third of the energy bill), freight and insurance separately, the Dubai/OSP leg (ADNOC grades moved to prompt Dubai on 11/1; earlier they priced two months ahead of loading), contract timing, November's volume (the bill scales with it), hedging, subsidies, and any causal link to the yen beyond the size comparison above.

## 5. How it is kept

**A ledger, not a one-off:** `workbook/OIL_IN_YEN.tsv`, header `# LIVE ledger. Last real data refresh: <date>`, rebuilt from its sources by `scripts/trade_balance_japan.py --oil-in-yen --write` at each customs release (event-driven; `scripts/ledger_staleness.py SAM` reads it as ok). Logic in `scripts/lib/oil_in_yen.py`; tests `scripts/tests/test_oil_in_yen.py` (8 fixture-only tests, no network, all pass 12/8). The boot-wired release print now adds the excess line beside the unchanged ±20% gross band (Phase 1). No new boot-wired script (a new top-level script needs a charter MANUAL-ONLY entry; this session may not edit the charter).

## 6. Repair-completion note (four states)

- IMPLEMENTED: lib module, `--oil-in-yen` flag, Phase 1 excess line, ledger.
- TESTED: 8/8 new tests; `trade_balance_japan.py --selftest` ALL PASS; `boot.py --tools` 21 tools, no drift; ledger staleness ok. Neighbours: ordinary (live run) · overlap (stage dedupe, the 2026-09 kakuho row below 2026-10) · wrong owner N/A (Brent marks are BRENT's; this module reads vendor and EIA series and cites BRENT's pin rule, never writes BRENT's figures) · missing information (no METI share → no slate; lag month missing → None; <3 baseline months → no line; FRED down → spot columns blank) · concurrent activity N/A (single writer, SAM's own ledger).
- INDEPENDENTLY VERIFIED: NO (no reader this session; no sub-agents allowed).
- STILL UNRESOLVED: the +22% attribution; Dubai leg; freight; ADNOC timing; the gate's basis (PROME).
