# SET 2C, run 2026-12-02: KRE's relationships to other names (Q4 to Q7)

**Definitions:** `collection/QUESTIONS.md` § SET 2C, committed a12af1b1f7 at 22:43:26 ET, **before** any result was read (the header's "22:5x ET" was a typed clock; the commit time is the receipt). PROME packet SET 2 (Will 22:37 ET). Scripts here: `pull.py` (one-time source pull, `source/MANIFEST.tsv`), `q4.py`, `q5.py`, `q6.py`; Q7 in `../2026-12-02_Q7_kre-qqq-rerun/`. Outputs `q*_RESULT.txt` and `q*.csv`.

**After-the-run changes, all disclosed:** Q4 gained a chance check (labelled POST-HOC in its output); Q6 had an output-format bug fixed (no figure changed). No definition changed.

⚠️ One vendor (Yahoo) for prices; FRED for rates, the dollar and the high-yield spread. Constituent closes are unadjusted. Membership is the 12/01 list applied backwards (survivorship).

## Q4: KRE's 167 holdings (as of 12/02)

| Reading | Result |
|---|---|
| 63-session beta to KRE | median 0.94 (middle half 0.86 to 1.04) |
| 63-session correlation | median 0.86 (middle half 0.79 to 0.89); lowest HBCP 0.32, TBBK 0.41, MPB 0.41 |
| Contribution check | members' weight × return sum −7.43 pp over 21 sessions vs KRE −7.16%; −7.34 pp over 63 vs KRE −7.80% |
| Largest drags, 63 sessions | TBBK −29.9% (−0.24 pp), FLG −24.8% (−0.22), HWC −20.4% (−0.19), FBP −16.6%, WAFD −28.2% |
| Largest drags, 21 sessions | HWC −18.9% (−0.18 pp), WAL −12.6%, CBSH −11.6%, BANC −11.2%, TXCP −10.3% |
| Who leads a KRE break of a prior 63-session low | 24 events since 2016. Most LEAD counts: CFFN 15, BBT 15, LKFN 14, LOB, HOPE, ZION, PFS 13 each. Most LAG counts: TFIN 10, MCB, WAL 9 |
| **Chance check (post-hoc)** | names at 15+ leads: 2 observed vs 1.9 expected by chance; at 13+: 7 observed vs 11.9 expected. **No name leads more often than chance would produce** |

Label: SEEN for every name. BBT is Beacon Financial (12/01 file); Yahoo's history under BBT before 2025 appears to be its predecessor's, not BB&T's (interpretive). The drag is broad, not a few names: the ten largest 63-session drags sum to −1.70 pp of the members' −7.34 pp, and 156 of 167 holdings fell over the 63 sessions (checked by command, 22:46 ET).

## Q5: large banks NOT in KRE (JPM, BAC, WFC, C, USB, PNC, COF, FITB, KEY), 2016 to 12/02

Same-day correlation of daily returns is high in every period (basket 0.93 / 0.95 / 0.90 for 2016–19 / 2020–22 / 2023–26; JPM weakest at 0.60 in 2023–26). **No name and not the basket leads KRE by a day in all three periods: all ten TESTED, NO EDGE.** Seen, not tested: across the full span, a big-bank up day is followed by a slightly weaker KRE the next day (basket t −3.10; JPM, WFC, USB, KEY near −3), but it fails the three-period test. KRE follows them the same day; it does not lag them.

## Q6: rates, curve, credit, dollar, small-cap value, by year 2015 to 2026 (common dates to 11/27; the dollar series ends 11/27)

| Against KRE's daily return | Full-span correlation | Years with the full-span sign | Label |
|---|---:|---|---|
| High-yield spread change (ICE BofA OAS; VIOLET archive spliced with live FRED, 616-day overlap identical) | −0.54 | 12 of 12 (2026: −0.33, the weakest of the 12; 2018 −0.34) | STABLE: TESTED, INFORMATIVE (co-movement, not a forecast) |
| Small-cap value, IWN | +0.87 | 12 of 12 (2026: +0.76, the lowest of the 12) | STABLE: TESTED, INFORMATIVE (co-movement) |
| **2-year yield change** | +0.20 | 9 of 12. **+0.24 to +0.61 every year 2015–2021; −0.05 2022; −0.01 2024; −0.16 in 2026, the first clearly negative year** | REGIME-BOUND: TESTED, NO EDGE as a standing relationship |
| 2s10s curve change | +0.10 | 8 of 12; +0.21 to +0.48 in 2015–18 and 2020–21; −0.37 2023, −0.24 2025 | REGIME-BOUND |
| Broad dollar, % change | −0.18 | 10 of 12, but small in four years | REGIME-BOUND |

**What it means:** credit spreads and small caps are the standing co-movers. Rates are not: until 2021 rising short yields went with a rising KRE (read as better margins); since 2022 the link has faded, and in 2026 it has turned negative (rising yields go with a falling KRE). This matches STATUS's rates-first reading and OBS-KRW-013 from a second series and a longer span.

## Q7: KRE against QQQ (HENRY's 10/23 transition signature re-run to 12/02): see `../2026-12-02_Q7_kre-qqq-rerun/README.md`

## What this does not show
Anything about bank credit or deposits (REGINALD's); dealer positioning (HENRY's); any forecast. Co-movement is not a lead.
