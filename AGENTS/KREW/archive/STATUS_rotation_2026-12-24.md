# STATUS_rotation_2026-12-24 (verbatim, replaced at the 12/24 close by the PROME prome-a29 KREW session)

## top line 12/23 (crc32 `30ccc249`)

**2026-12-23 16:38 ET, Wed 12/23 (krew-close-ffc, PROME prome-ffc, DOCKET line 1668):** KRE closed **$61.01** (+0.66%; SPY +0.79%), $1.01 above $60.00. **KRW-02 NOT RESOLVED.** Odds stay **ON** (§ 3a re-read at REGINALD's 12/23 16:22 ET row and LIQUID's line dated 12/22; none is dated 12/23): at or under $60 by 12/31 **40%** (was 55%), back at $68.32 **1%**; THESIS **v19**, same view. **Share count 65.45M [12/22], −3.20M**, exactly the figure implied the day before; exit NOT MET; about 60.2M implied for 12/23. ⚠️ Yahoo has dropped its 12/22 daily bars; my stored 12/22 bars, read that evening, are what every figure here uses. Previous top line: `archive/STATUS_rotation_2026-12-23.md`.

## last updated (crc32 `a4d8ff6a`)

**Last Updated: 2026-12-23 16:38 ET** (12/23 close; DOCKET line 1668). Older top lines and superseded bottom lines: `archive/STATUS_rotation_2026-12-07.md` through `archive/STATUS_rotation_2026-12-23.md`.

## resume heading (crc32 `00c62824`)

## RESUME HERE (12/23 Wednesday, after the close; the newest bullets first; read this first)

## resume bullet Thu 12/24 (crc32 `d16bcff0`)

- **Thu 12/24, early close 13:00 ET (owed):** run at 16:30 ET as usual, not at 13:00 (`routine.py` accepts the bar only from 16:30; bands are written 16:00 to 20:00). Grade DAY bands EM-KRW-0070 and -0071 (the STRADDLE band, -0069, is UNAVAILABLE) and WEEK bands EM-KRW-0051 to -0053; write the week to 12/31; the options band will probably be UNAVAILABLE again. State Street's 12/23 count: **about 60.2M expected** (`collection/flows/2026-12-23_count-1222/`). FINRA's 12/15 short count may post. ⚠️ **Check first whether Yahoo serves 12/22 again:** `routine.py` never rewrites a stored bar and prints a DIFF; never take a one-day change from Yahoo's history while 12/22 is missing.

## resume bullet Mon and Thu (crc32 `355195af`)

- **Mon 12/28:** Fed deposit and lending reports (REGINALD's inference, not confirmed by the Fed). Read REGINALD first, then publish odds. **Thu 12/31:** KRW-02, -03 resolve; read State Street's distributions file after the close for a possible extra ex-date (none for KRE in any December 2006 to 2025).

## next dates (crc32 `ea2bb993`)

- **Next dates:** Thu 12/24 (early close, WEEK bands, FINRA: copy the newest `collection/<date>_short-interest/` to a new folder and run `build.py --fetch --no-daily` there), Mon 12/28 (Fed reports), Tue 12/29 (secondary reweighting), Thu 12/31 (KRW-02, -03; possible second ex-date).

## judgment heading (crc32 `2f7b291a`)

## Current judgment (KREW's own; 12/23 after the close on top; older close paragraphs: `archive/STATUS_rotation_2026-12-13.md` through `archive/STATUS_rotation_2026-12-23.md`)

## 12/23 close paragraph (crc32 `21e08d67`)

**12/23 close:** another quiet day. KRE rose 0.66% to $61.01 on 9.0M shares, in step with the S&P 500 fund (+0.79%) and big banks (+0.61%), a little ahead of small caps (+0.45%). The low was $60.56. Nothing in KRE's own record points to a bank event, and REGINALD's file says none is open.

## share count paragraph (crc32 `3fa64425`)

**Share count:** 65.45M at the 12/22 count, down 3.20M (about $194M), exactly what the 12/21 holdings file implied. The 12/22 file implies about 60.2M next (−5.25M). That would be three redemptions in a row and 15.6M shares, 52% of the 29.80M created from 12/14 to 12/18. KRE did not fall while they left ($61.19 on 12/18, $61.01 now with a $0.47 dividend paid between), so this is not the exit THESIS § 3 describes (shares, price and big banks falling together); it still fits temporary shares from the expiry and rebalance going back, and does not prove it. The exit line is 52.07M with NAV under $62.58: 13.38M away now, about 8.1M away if the next count is as implied.

## odds and forward view (crc32 `4099b542`)

**Odds and forward view, horizon 12/31 (odds ON, v19; the forward words unscored):** a close at or under $60 by 12/31 **40%**, back at $68.32 **1%**, KRE's plain base rate from $1.01 above the line, with the Huntington, CF Bankshares and LIQUID cautions beside them (`INSTRUMENT_VIEW.md`). The fall from 55% is distance and one session fewer, not new evidence. The same history puts a first cross at about 12% on 12/24, 22% by 12/28 and 30% by 12/29. I expect KRE to stay near $59.75 to $62.25 in a thin holiday week. The alternative is a renewed slide led by small banks. Toward the upside: KRE beating big banks on an up day by more than a few tenths. Toward a bank-led read: the 12/28 Fed reports showing small-bank borrowings up and deposits down, or a Huntington filing.

## inputs named (crc32 `684e35ec`)

**Inputs named, not KREW's:** REGINALD 12/23 16:22 ET: no serious event open, nothing bank-wide, no restart to Will; Huntington a candidate; CF Bankshares 'other'; `REG-T-01` not fired ($1.01 above); KRE under $60 by 12/31 about 40% (unscored, same history as KREW's). LIQUID 12/22 (20:55 ET, titles only): no funding call or review stands; no 12/23 line. HENRY 12/23 (c0fb246b2c): KRE $61.01, red (under $60) not fired. *Older reads:* `archive/STATUS_rotation_2026-12-23.md`.

## next trigger (crc32 `26019d2a`)

Thu 12/24, 16:30 ET (market closes 13:00): the close routine, DAY and WEEK bands, the odds re-read (§ 3a) and re-mark, KRW-02 at or under $60.00, State Street's 12/23 count; secondary reweighting Tue 12/29; FINRA mid-December count (includes 12/03) about 12/24; **12/31 close: KRW-02 and -03 resolve, grade by 2027-01-05**; rebalance after-check on or after 12/30; January bank earnings from 1/13; **13F filings for 12/31 by about 2027-02-16:** rerun `collection/holders/` and compare the dealer lines (Morgan Stanley 19.1M, Goldman 15.4M, Citi 8.8M at 9/30) as one weak clue to which desk the 12/04 redemption went through (dealer lines swing for unrelated reasons: Morgan Stanley +6.9M Q2 to Q3); added 12/09 00:1x ET after Will's review of PROME's 'who redeemed' note. Proof test: `PROME/DOCKET.tsv` line 1385, 2027-01-04.

## bottom line 12/23 (crc32 `4299bfee`)

## BOTTOM LINE — 2026-12-23 16:38 ET (Wed 12/23; PROME prome-ffc, DOCKET line 1668)

- **WORK:** 12/23 close routine (KRE $61.01); KRW-02 40%, KRW-03 1%, re-marked, THESIS v19; bands graded (3 of 3 held) and written; 12/22 share count 65.45M, exit NOT MET; OCC 12/22 volume; the OCC open-interest file labelled; view, brief, whiteboard; three WALTER cards read and filed; OBS-KRW-200 to -205.
- **CHECKS:** REGINALD row of 12/23 16:22 ET and LIQUID line of 12/22 read at their files. KRW-02, -03 OPEN, resolve 12/31.
- **DELIVERY:** `PROME/inbox/2026-12-23_from-KREW_after-close.md`; TERRY packet `2026-12-23_from-KREW_view-v19-odds-40-no-implication.md` (the odds figure it holds moved; no investment implication).
- **OPEN:** Thu 12/24 at 16:30 ET (§ RESUME HERE); my own second source for the 12/22 and 12/23 closes; whether Yahoo restores 12/22; CBSH basis in OBS-KRW-152.
