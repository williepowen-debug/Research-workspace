# SAM due-row read, Tue 2026-12-08 (DOCKET line 1400)

**Written 2026-12-08 09:25 EST (`date`), SAM, PROME prome-92 wake (context ca0249d1, desktop). Claude Code, Opus 5.5, $0, no sub-agents, no pull, no push.**

## 1. 30-year auction 12/8 — GRADE: ⚪ AMBIGUOUS

Source: MOF `eresul20261208.htm` (PRIMARY, fetched 12/8 ~14:22Z, HTTP 200), equal to `workbook/JGB_AUCTIONS.tsv` row 2026-12-08.

| Field | Value |
|---|---|
| Issue | 30-Year #92 (reopening), coupon 4.2%, matures 2056-09-20, issue date 12/9 |
| Competitive bids / accepted | ¥2,051.3B / ¥462.8B ⇒ **BTC 4.432×** |
| Lowest accepted price / yield | 103.50 / **3.944%** (allotment at lowest 19.1099%) |
| Average price / yield | 103.68 / **3.931%** ⇒ **tail 1.3bp** (price tail 0.18 yen) |
| Non-price-competitive I | ¥136.3B |

**Rule** (frozen bars, `thesis/AUCTION_GRADING_RULING_2026-09-11.md`, from `CURVE_ATTRIBUTION_2026-08-17_PREREGISTRATION.md` §3): SOFT = BTC < 3.5 OR tail > 2.0bp; FIRM = BTC ≥ 4.0 AND tail ≤ 1.0bp; anything between = AMBIGUOUS.

- BTC 4.432: passes the FIRM leg (≥ 4.0) and clears SOFT (≥ 3.5).
- Tail 1.3bp: fails the FIRM leg (> 1.0bp) by **0.3bp = three quantization units** ⇒ **not PRECISION-LIMITED** (Ruling 1 tags only |observed − bar| ≤ 0.1bp). Clears SOFT (≤ 2.0bp).
- ⇒ **AMBIGUOUS.** Not a failure (BTC ≫ 2.0): no signal to WALTER.

**Context (descriptive, not the grade):** BTC is the **second highest of 16 30-year rows** in SAM's ledger (7/7 4.550 is the highest); 2026 30Y prints: 1/8 3.138 · 2/5 3.635 · 3/5 3.656 · 4/7 3.115 · 5/14 3.494 · 6/10 2.936 · 7/7 4.550 · 8/6 3.864 · 9/3 3.788 · 10/8 3.877 · **11/10 3.356 (SOFT)** · **12/8 4.432**. It breaks the two-SOFT run (30Y 11/10, 20Y 11/18). ⚠️ The auction yield (3.944%, a 4.2%-coupon bond priced above par) and the MOF constant-maturity 30Y (4.019% on 12/7) are different bases: do not difference them. A relay put the 30Y at 3.920% (−6.0bp) at 01:42Z (quote basis; WALTER 20261207-018 #4).

**What it means:** buyers turned up in size for super-long JGBs at about 3.9–4.0%. The worry that Japan's long end has no buyers as the Bank of Japan steps back — the thing November's two weak auctions pointed to — gets counterevidence here. The tail (1.3bp) says the bidding was not uniformly firm. **Forward view:** SAM expects the 20-year on 12/17 to clear without a SOFT grade (about 65%, unscored), because demand showed up at these yields today and the December decision is priced at 96%. The meaningful alternative: fiscal news before it (the food-tax bill at the Diet's 12/12 session end; the FY2027 issuance plan around 12/25, INFERRED) pushes yields up and the 20Y prints SOFT again. What would change my mind: the 30Y back above ~4.10% on MOF before 12/17, or a FY2027 plan that raises super-long issuance.

## 2. USD/JPY sessions (own 1h bars, completed London-labelled sessions)

| Session | Bars | Open | High | Low | Close | vs 160 |
|---|---|---|---|---|---|---|
| 12/3 | 24 | 160.578 | 161.045 | 160.180 | 160.930 | CLOSE above |
| 12/4 | 22 | 160.925 | 161.166 | 160.367 | 160.706 | CLOSE above |
| **12/7** | **24** | 160.735 | 160.985 | 160.209 | **160.339** | **TOUCH YES, CLOSE YES (fifth in a row)**; range 0.776 yen |
| 12/8 (live, NOT scored) | 15 to 14:00 London | 160.330 | 160.715 | 160.142 | 160.666 | intraday |

Equal to `workbook/USDJPY.tsv` (usdjpy.py, boot 12/8). Closes are easing (160.930 → 160.706 → 160.339) and no session has ranged 2 yen: the slow-grind pattern holds, no fast-move threshold fired.

## 3. Words, reserves, pricing, data

| Item | Read | Source / basis |
|---|---|---|
| Takaichi to parliament, 12/7 | Japan and the US 'will coordinate closely' on recent yen falls; a weak yen pushes up consumer inflation | Reuters via syndication (Yahoo, Investing.com), SECONDARY. **First rung**, not 'the time is approaching' / 'last warning'. A prime-minister voice, not a new rung |
| End-November reserves | **$1,168,458M, −$10,661M** m/m. Foreign-currency reserves −$2,520M (securities −$3,492M; **deposits +$972M to $151,645M**); the other −$8,141M is gold, SDR, IMF position and other | MOF 12/7 `e0811.html` vs `e0810.html` (PRIMARY). Valuation INFERRED; no operation (MOF monthly ¥0 through 11/26) |
| Totan meeting OIS **12/8 15:15 JST** | **Dec 96% (OIS 1.4688, diff 0.2412)**; Jan 12; Mar 52; Apr 21; Jun 28; cumulative Jun 2.09 | SAM visual review, `workbook/boj_ois_reviews/2026-12-08T1515-JST.json`, `--no-write` validated, 5 rows ingested. Indicative; incremental 25bp equivalents are not probabilities |
| Q3 GDP 2nd preliminary (12/8 08:50 JST) | **−0.8% annualized** (prelim −0.1%), q/q −0.2%; capex +1.8% (prelim 1.6%); consumption −0.2%; public investment −1.8% | Nikkei Asia, Xinhua, Reuters relays (SECONDARY); Cabinet Office table not parsed. Direction resolved DOWN (WALTER 20261207-018 #4). Reported as data replacement (inventories, public investment); Totan December went UP the same day |
| October current account | ¥1.90T surplus | Kyodo title (WALTER 20261208-004 #7); MOF not read |
| JGB curve MOF 12/7 | 10Y 2.771 / 30Y 4.019 / 40Y 4.090 (12/4 2.783 / 4.043 / 4.116) | MOF `jgbcme` via boot |
| US–JP 10Y / 5Y gap 12/7 | 2.239pp / 2.673pp (12/4 2.227 / 2.680) | `rate_differential.py` |

## 4. Paths to 12/18 — unchanged (unscored)

Hike with no operation first ~70% · operation before 12/18 ~15% · hold ~15%; after a hold, an operation within two weeks ~65% (SAM's conditional estimate, one precedent). **Why unchanged:** closes still above 160 but easing; words at the first rung (the PM's included); Totan up to 96 despite weaker GDP; no rate check reported. SAM-43 (85%, frozen) untouched. FOMC 12/9 is the next mover of the rate-gap leg.

## 5. Row 1400 state after this session

| Piece | State |
|---|---|
| (1) Why rises have not lifted the yen | DONE 12/2, corrected 12/5. Nothing to add today |
| (2) Long-bond supply | **30Y graded today: AMBIGUOUS.** BOND told by packet. Open: food-tax vote 12/12 (Diet end), FY2027 issuance plan (~12/25 INFERRED, not announced) |
| (3) Day-Tokyo-acts page | DONE 12/5 (both halves + BOND custody baseline). Added today: end-November deposits $151.6B |
| (4) Oil-in-yen proxy | **NOT STARTED** — needs its own session with tests (contract-symbol resolution in `oil_roll_check.py`; WTI-Midland weight). Earliest: a session after 12/18 unless PROME wants it sooner |
