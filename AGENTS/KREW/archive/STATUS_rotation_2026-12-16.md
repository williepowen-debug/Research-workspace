# KREW STATUS rotation, 2026-12-16 14:28 ET (`date`): lines replaced or moved out verbatim, in file order by edit

**2026-12-15 16:34 EST, Tue 12/15 after the close (krew-436, PROME prome-436):** KRE settled **$60.24** (−2.13%; Yahoo daily bar, routine 16:31 ET; Nasdaq display the same, read by REGINALD): twelfth straight down close, $0.24 above $60, lowest since 2025-11-20. ⚠️ **THESIS v12, odds SUSPENDED:** REGINALD named a Huntington-only event at 16:15 ET (weak by its own words) and KREW's rule has no size test. The base-rate figures, kept for grading: at or under $60 by 12/31 **75%**, back at $68.32 **2%**. State Street's 12/14 count: a THIRD redemption leg (−4.55M, 46.00M shares), NO REFILL YET; the exit call is at the 12/15 count. OCC open-interest dates settled.

**Last Updated: 2026-12-15 16:34 EST** (krew-436, DOCKET line 1653). Older top lines and superseded bottom lines: `archive/STATUS_rotation_2026-12-07.md` through `archive/STATUS_rotation_2026-12-15.md`.

## RESUME HERE (12/15 Tuesday after the close; the newest bullets first; read this first)

- **Wed 12/16, after the close:** (1) the routine (`routine.py --append` from 16:30 ET), bands graded and written; (2) **State Street's 12/15 count decides the exit invalidator** by the frame written 12/14 (`collection/flows/2026-12-15_count-frame.md` § 2): MET at 52.07M or lower with NAV under $62.58 (12/14 NAV $61.49), then INSTRUMENT_VIEW to TERRY the same day; REFILL at 54.75M or higher; UNDECIDED between. KREW expects MET, about 85% (unscored); (3) if KRE closes at or under $60.00, KRW-02 resolves YES; `REG-T-01` (under $60) is REGINALD's; (4) `options/build.py --fetch` after 16:15 ET: it can now date OCC's file by itself; (5) check whether REGINALD's Huntington event still stands: the odds stay suspended until it is withdrawn, or a test or a rule says otherwise.

- **Next dates:** Wed 12/16 the routine, bands, State Street 12/15 count (exit call); Fri 12/18 rebalance, quarterly options expiry and the WEEK bands; Mon 12/21 distribution expected (pattern); FINRA mid-December short count about 12/23–24; Thu 12/31 KRW-02, -03 resolve.

| `wrapper-flows` | Is KRE's wrapper shrinking together with price (an exit) or swinging two ways? | Shares down more than 10% over 21 sessions with NAV down and KBWB also falling: **MET at the 12/04 count** (shares −22.6%, NAV −9.85%, KBWB −9.1%; OBS-KRW-099) | 11/20 drop refilled by 11/24; **12/04 drop refilled on the 12/08 count (+7.90M, OBS-KRW-119) and fully by the 12/09 count (58.95M, above 12/03; OBS-KRW-130): leg NOT MET.** 12/10 and 12/11 counts −2.85M and −5.55M: 50.55M, 21 sessions −15.5% with NAV −14.2% and KBWB lower: line MET again, refill test OPEN (OBS-KRW-147). **12/14 count −4.55M: 46.00M, 21 sessions −25.1%, NO REFILL YET; decided at the 12/15 count (OBS-KRW-155)** | any new fall |

| `positioning` | Is KRE's hedging demand (short interest, put volume, put open interest) rising or easing? | Put open interest building on calm days with short-dated $62–66 puts (both Q30 bars); short interest rising at the late-December count | 12/04 calm day: puts +44,364, FLAT by Q30, no informed-bet sign (OBS-KRW-090); Q29 INCONCLUSIVE, direction better returns; short interest follows falls (OBS-KRW-083); 11/30 count a record 89.8M (OBS-KRW-129) | ~12/23 FINRA; each `options/build.py --fetch` |

| `fund-and-index-events` | Does anything change the fund or its index (rebalance, membership, distribution, creation unit)? | An announced constituent or methodology change; a distribution date | rebalance Fri 12/18 verified (prospectus rule); distribution expected Mon 12/21, not announced; names changing unknown | 2026-12-18 |

Wed 12/16 the routine and bands; the 12/15 share count, which decides the exit invalidator by the 12/14 frame; a KRE close at or under $60.00 (KRW-02); index rebalance and quarterly expiry Fri 12/18, secondary reweighting Tue 12/29; distribution expected Mon 12/21 (pattern, not announced); FINRA mid-December count (includes 12/03) about 12/23–24; **12/31 close: KRW-01 to -03 resolve, grade by 2027-01-05**; S&P's December adds and deletes when announced; rebalance after-check on or after 12/30; January bank earnings from 1/13; **13F filings for 12/31 by about 2027-02-16:** rerun `collection/holders/` and compare the dealer lines (Morgan Stanley 19.1M, Goldman 15.4M, Citi 8.8M at 9/30) as one weak clue to which desk the 12/04 redemption went through (dealer lines swing for unrelated reasons: Morgan Stanley +6.9M Q2 to Q3); added 12/09 00:1x ET after Will's review of PROME's 'who redeemed' note. Proof test: `PROME/DOCKET.tsv` line 1385, 2027-01-04.

## BOTTOM LINE — 2026-12-15 16:34 EST (Tue 12/15 after the close, krew-436; PROME prome-436)

- **WORK:** DOCKET line 1653, all three items: routine and bands (REL-KRW-120..131, EM-KRW-0027..0032); State Street's 12/14 count read against its frame (third leg, NO REFILL YET); OCC vintage seed (12/11 and 12/14 closes dated). THESIS v12 (odds suspended on REGINALD's Huntington event; 75% / 2% kept for grading), KRW-02/-03 re-marked, view, brief, OBS-KRW-154..159; inbox 3 to 0.

- **CHECKS:** corrections rc 0, ledger staleness rc 0, read cap rc 0 (boot); KRW-02, -03 OPEN, resolve 12/31.

- **DELIVERY:** `PROME/inbox/2026-12-15_from-KREW_after-close.md`; TERRY packet `AGENTS/TERRY/inbox/2026-12-15_from-KREW_view-v12-after-close.md`; REGINALD reads the brief.

- **OPEN:** 12/15 share count (Wed evening) decides the exit call; Huntington event status; whiteboard two closes behind; KRW-02, -03 resolve 12/31.
