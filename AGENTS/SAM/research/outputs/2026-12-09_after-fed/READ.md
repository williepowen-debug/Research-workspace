# SAM — after the Fed, 12/09 close read (DOCKET lines 1519 and 1562)

**Written:** 2026-12-09 17:14–17:3x ET (`date` 17:14 at start), desktop, PROME session prome-e4 launch (context ce2b7eb0) on Will's 17:03 and 17:08 ET words; Opus 5.5; $0; no sub-agents; no pull, no push.
**Bases:** USD/JPY = own yfinance `USDJPY=X` 1-hour bars aggregated to Europe/London calendar sessions, COMPLETED sessions only (WQ-162, `STATUS_REFERENCE.md` § USD/JPY MEASUREMENT BASIS). A London session completes at 00:00 London = **19:00 ET**; a bar of the current session is intraday and is not scored. US yields: Treasury par curve (`rate_differential.py`) when published; 12/09 was NOT yet on home.treasury.gov at 17:10 ET, so the day's US move below is the vendor CBOE yield index (`^FVX`, `^TNX`, 5-minute and daily bars), labelled vendor. JGB yields: MOF `jgbcme.csv` (latest 12/08 at 17:09 ET). Brent: BRENT's pinned named month **BZG27** (February) to its last trade 12/30, vendor last, not a settle.

## 1. USD/JPY sessions against 160

| Session | Bars | Open | High | Low | Close | vs 160 |
|---|---|---|---|---|---|---|
| 12/7 | 24 | 160.735 | 160.985 | 160.209 | 160.339 | CLOSE above (5th) |
| **12/8** | **24** | 160.330 | 160.852 | 160.142 | **160.750** | **TOUCH YES, CLOSE YES: SIXTH completed close above 160 in a row**; range 0.710 yen |
| 12/9 (live, NOT scored) | 23 to the 22:00 London bar | 160.734 | **161.682** (19:00 London bar = 14:15 ET) | 160.726 | 160.989 at 17:10 ET | intraday; completes 19:00 ET |

Count by SAM's rule: **six completed closes above 160 (12/1 160.715 · 12/2 160.627 · 12/3 160.930 · 12/4 160.706 · 12/7 160.339 · 12/8 160.750)**; never a completed close under 160 since 12/1. The 12/9 session is a seventh unless USD/JPY falls about 1 yen in its last two hours (not graded here). The 12/9 high **161.682 is the highest session high since 7/30** (the last operation day; `workbook/USDJPY.tsv`), above the 12/2 high 161.478. No session has ranged 2 yen (12/9 so far 0.956): the fast-move threshold has not fired. Closes had eased 12/3 → 12/7 and turned back up 12/8.

## 2. The Fed and the rate gap

**The Fed (PROME's read of the Fed's own pages, relayed, not read by SAM):** +25bp to 4.00–4.25%, 12-0; 2027 median dot 4.625% against 4.125% in September; no forward-guidance sentence.

**USD/JPY around the decision (vendor 5-minute bars, ET):** 13:55 161.224 → 14:15 high 161.682 (+0.46 yen on the statement) → 15:05 low 160.939 (−0.74 from the high, press-conference window) → 16:00 161.123 → 17:10 160.998. Net from the minute before the statement to 17:10: −0.23 yen. **The yen's weakness today came BEFORE the Fed** (160.73 at the London open → 161.2 by 06:00 London, about 01:00 ET); the decision itself ended mildly yen-positive.

**US leg (vendor index, NOT Treasury official):** 5Y 4.848 (12/8) → **4.778** (12/9), −7.0bp; intraday 4.821 at 13:55 → 4.861 at 14:05 (+4.0bp) → 4.773 low at 14:55. 10Y 5.004 → **4.937**, −6.7bp; 4.973 → 5.000 (+2.7) → 4.929. This agrees with BOND's read (statement +4 to +5bp at 2–5Y, reversed to −3 to −4bp from 13:59; `PROME/inbox/processed/2026-12-09_from-BOND_fomc-curve-and-oracle-treasury-leg.md`; BOND measured from 13:59, I measure close to close).

**Japan leg:** MOF 12/08 5Y 2.117 / 10Y 2.720 / 30Y **3.959** (back under 4.0 after the strong 30Y auction; 4.019 on 12/7). The MOF 12/09 curve was not published at my read, and Tokyo trades the Fed first on 12/10.

| Gap | 12/7 | 12/8 (official both legs) | 12/9 (INFERRED: vendor US close, JP leg held at 12/8) |
|---|---|---|---|
| 5Y | 2.673pp | **2.733pp** | about 2.66pp |
| 10Y | 2.239pp | **2.290pp** | about 2.22pp |

The 12/9 column is an estimate across two bases and is NOT written to `RATE_DIFFERENTIAL.tsv`; the Treasury and MOF 12/09 prints replace it.

**What the day did to the gap that drives my read.** Two gaps moved in opposite directions. (a) **The traded gap narrowed** by about 5–7bp (US yields fell by the close). (b) **The expected policy gap widened:** the Fed's 2027 median sits 50bp above September's. On the BOJ side, Totan 12/9 15:15 JST (before the Fed) prices December at 96% and a cumulative 2.04 hikes by June 2027 (about 1.76% if each is 25bp). Fed 4.125% midpoint against BOJ 1.25% is 2.875pp today; after a December BOJ hike 2.625pp; the 2027 median against a BOJ near 1.75–2.0% leaves it near 2.6–2.9pp. **So the gap is not expected to compress through 2027 on the Fed's own projections** — the question the v1.8 candidate asks ("is the rate gap compressing again?") gets a No from the Fed side today. That is the structural yen-weak force. On the day, though, the yen did not trade the gap: it weakened in Asian and European hours before the Fed and firmed a little after. The level is being held up by the carry gap and flows, not by a fresh widening.

## 3. Totan meeting OIS, 12/9 15:15 JST (reviewed, ingested)

| Meeting | OIS % | incremental 25bp equivalent | cumulative hikes | 12/8 |
|---|---|---|---|---|
| Dec 2026 | 1.4688 | **96%** | 0.96 | 96 / 0.96 |
| Jan 2027 | 1.4950 | 11% | 1.07 | 12 / 1.08 |
| Mar 2027 | 1.6238 | 52% | 1.58 | 52 / 1.61 |
| Apr 2027 | 1.6688 | 18% | 1.76 | 21 / 1.81 |
| Jun 2027 | 1.7388 | 28% | 2.04 | 28 / 2.09 |

Visual transcription `workbook/boj_ois_reviews/2026-12-09T1515-JST.json`, image SHA `d03a6175…`, `--no-write` validated, 5 rows ingested. December unchanged; the 2027 path a touch lower. Indicative OTC medians; incremental equivalents are not probabilities and counts are not cumulative probabilities. Pre-Fed.

## 4. Official words (no second rung)

Reuters analysis 12/9 ('Yen's quiet unraveling set to test Tokyo's nerve', syndicated; search summary, page not read, SECONDARY): an official said intervention cannot be ruled out but **conditions so far do not require immediate action**; Mimura has stayed quiet; Katayama's 'decisive action' line unchanged. Bloomberg title 12/9 00:00Z 'Japan rewrites its playbook for defending the yen' (title only, body not read). **No rate check or operation reported. The words have not moved past the first rung; if anything the official line is a step down.** investing.com is a stopped site and was not contacted.

## 5. Oil in yen at this close (ledger re-read)

| Reading | Level | Basis |
|---|---|---|
| VECTOR-5 leg (b) forward proxy | **¥14,507/bbl** = BZG27 $90.11 × USD/JPY 160.99 | vendor last 17:13 ET, intraday until settles; the line is ¥18,000 on THIS basis: **not met** (19.4% below) |
| **Beside it (WQ-863 A): Japan landed import cost** | **¥17,981/bbl ($113.9), October 2026, kakusoku, MOF customs** | the latest realized month; November prints 12/16 08:50 JST |
| 12/8 reading for comparison | ¥14,418 (BZG27 $89.71 × 160.72, 12:47 ET) | +0.6% on the day |

`workbook/OIL_IN_YEN.tsv` is event-driven and unchanged (no customs release since 11/29). **Tool defect found and repaired:** the forward-proxy line read the continuous `BZ=F`, which the vendor rolled to March (BZH27 $88.13) on 12/9 while BRENT's pin is February to 12/30, so the tool printed ¥14,188 on the wrong contract. `scripts/lib/oil_in_yen.py` now resolves BRENT's pin (`AGENTS/BRENT/scripts/brent_pin.py`, read-only use), fails closed with no BZ=F fallback, and prints the landed cost beside every reading. Acceptance: names the pinned month (BZG27 on 12/9) ✅; pin unresolved ⇒ 'UNAVAILABLE (reason)' and the landed line still prints ✅ (stubbed); empty customs ledger ⇒ 'landed import cost: UNAVAILABLE' ✅ (stubbed); the 8 existing fixture tests pass. IMPLEMENTED and TESTED by SAM; not independently verified.

## 6. Forward view (unscored; no prediction registered)

| Path to the BOJ decision 12/18 | 12/8 | 12/9 | Why |
|---|---|---|---|
| BOJ hikes, no operation first | ~70% | **~70%** | Totan 96% unchanged; Fed hike adds yen pressure, which argues for the BOJ, not against |
| MOF operation before 12/18 | ~15% | **~15%** | Level is the highest since 7/30, but SAM's 2026 playbook (`research/outputs/2026-12-02_evening/INTERVENTION_PLAYBOOK_2026.md`) found level and speed were NOT the triggers: both 2026 operations followed slow weeks, hit speculators SHORT the yen (they are LONG now, +90,615), and had a reason beside the level (a BOJ hold in April, a US partner in July). None of the three markers is present; the words are on the first rung; an official says no immediate need |
| BOJ holds | ~15% | **~15%** | nothing new against December |

- **USD/JPY against 160 into 12/18:** at least one completed close back under 160 before the decision **~30%** (it sits about 1 yen above; recent sessions range 0.7–1.4 yen; the BOJ hike itself has not lifted the yen beyond the day in any of the last three rises).
- **Tomorrow, US CPI 08:30 ET 12/10 (each side, so no session is needed for it alone):**
  - **Hot** (core above consensus): US 2–5Y up; USD/JPY likely re-tests 161.68 and 162. By the playbook a move alone has drawn words, not operations (November's +1.50% week got words only), so the hot print matters through what Tokyo SAYS next: if the second rung follows ('approaching', Mimura 'last warning') or a rate check is reported, operation-before-12/18 goes to **~40%** (the playbook's registered branch); without it, **~15–20%**.
  - **Cool:** US yields fall; USD/JPY drifts toward 160; a completed close under 160 becomes **~45%** before 12/18, and on such a close operation odds go to **~5%** (playbook branch); otherwise ~10–15%. BOJ December unchanged (the BOJ is not set by US CPI).
  - **In line:** no change to any line above.
- **What would change my mind:** a second-rung word (Mimura 'last warning', 'excessive' or 'speculative') or a reported rate check → operation ~40%; a US Treasury statement on the yen → ~30% (playbook branches); a non-zero MOF total → the leg FIRED; a completed close under 160 → the intervention leg goes dormant; a Tankan (12/14) or press leak against December → hold odds up.
- **Next dated events:** MOF weekly flows Thu 12/10 08:50 JST (18:50 ET 12/9) · US CPI 08:30 ET 12/10 · US 30Y auction 13:00 ET 12/10 · CFTC as-of 12/8 on Fri 12/11 · Diet end 12/12 · Tankan 12/14 · customs November 12/16 08:50 JST (the VECTOR-5 gap read for PROME) · 20Y JGB 12/17 · **BOJ and National CPI 12/18**.

## 7. WQ-863 A encoded (DOCKET line 1562)

Will's words verified at `PROME/WILL_QUEUE.md` row 863 (RECENTLY DONE): *"863: Keep the existing rule and show landed import cost alongside it. Revisit after the customs release without treating one print as conclusive."* PROME's packet agrees with them. Encoded: leg (b) unchanged (¥18,000/bbl, at-or-above, Brent pinned month × USD/JPY); landed cost per barrel shown beside every reading with month, stage and source (STATUS § KEY THRESHOLDS VECTOR-5 row, `thesis/THESIS.md` § OIL-IN-YEN, the tool's output line); after the 12/16 release SAM sends PROME the gap and the further prints it would want (docket row added). No re-base, no new leg, no pre-registered wording. My record and his words agree on every point.

## 7a. SAM-33 at the record, 12/9 (JST)

`https://www.boj.or.jp/statistics/boj/fm/ope/d_release/ope/2026/ope20261209.xlsx` (HTTP 200, read 17:1x ET 12/9): outright purchases 1–3Y offered ¥330.0B (bids 1,145.2, accepted 330.4) · 5–10Y ¥305.0B (bids 433.5, accepted 305.1) · 10–25Y ¥85.0B (bids 332.3, accepted 85.2), all at the Oct–Dec plan sizes (`mpr260930a.pdf`, unchanged in the December plan); securities lending only otherwise; **no 25Y+ purchase, no fixed-rate or unscheduled operation: falsifier UN-FIRED through 12/9.** Next: 25Y+ on 12/16.

## 8. Tradeability

Packet to TERRY (`AGENTS/TERRY/inbox/2026-12-09_from-SAM_after-fed-yen.md`) with facts, levels and dates. Whether anything is a card is TERRY's call.
