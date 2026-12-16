# State Street's 12/15 KRE share count, read against the frame committed 12/14

**Written 2026-12-16 14:28 ET (`date`), KREW pre-close session, DOCKET line 1668.** Source: State Street `navhist-us-en-kre.xlsx`, HTTP 200 at 14:25 ET 12/16, sha256 `9ed97b05...` (`source/`). Script `read.py`, output `OUTPUT.txt`. Frame: `../2026-12-15_count-frame.md` (642ec1588d, written before either count).

| Item | 12/14 | 12/15 | Line |
|---|---:|---:|---|
| Shares outstanding | 46,002,585 | **51,102,585** (+5,100,000, +11.1%) | below 52.07M: yes, by 0.97M |
| Net asset value | $61.487129 | **$60.204368** | below $62.58: yes |

**Class: EXIT LEG MET, by the letter.** Test, strict on both sides (CATO RC15-1's reading of the frame, accepted): count BELOW 52.07M AND NAV BELOW $62.58. A count of 54.75M or more is a refill. Anything else, exactly 52.07M included, is undecided.

**The letter is met; the substance is mixed.** 5.1M of the 12.95M shares that left over 12/10 to 12/14 came back in one count (39%), a rise larger than 99.3% of one-day changes since 2012. It stopped 3.65M short of the refill line. The fund is still 13.3% smaller than on 12/09, and 20.7% smaller over 21 sessions with NAV down 17.2%. The starting point matters (CATO): against 12/07 (45.65M) the count is up 5.45M.

## The rebound history, with and without the misprint (CATO RC15-1)

Cases since 2012 where the count fell 15% or more over three counts; how many rose 13.2% or more at the next count (the rise that 52.07M needed from 46.00M):

| Sample | Cases | Rebounds | Share |
|---|---:|---:|---:|
| 2014-10-07 row excluded (a misprint: the file's own assets imply 56,652,585, OBS-KRW-112) | 22 | 3 | 14% |
| 2014-10-07 row included as published | 23 | 4 | 17% |

Cases overlap and cluster; descriptive only. KREW uses the first row. A count rebound was not the only way out of MET: NAV at $62.58 or higher would also have done it (3.9% above the $60.24 close). OBS-KRW-155 said a rebound was needed: overstated.

## What the count cannot settle
- Who left, or why. The frame's § 3 said the FINRA short count would separate holders leaving from lending unwound. **That was too strong** (CATO): covering and new shorting can offset each other, and holders and borrowers can leave together. The mid-December count (FINRA schedules it for 12/24, per CATO) can favor one explanation; it cannot separate them alone.
- Anything about bank credit (REGINALD's).

**After this call:** the 12/15 call stands as written. A later count at 54.75M or more is recorded as a refill after the call, beside it. Counts are posted overnight: this file was stamped 01:31 ET 12/16 by the server, so a count can be read the next morning, not only in the evening.
