# Tape scan repair: acceptance conditions

**Written:** 2026-12-18 15:50 ET (`date`), before any edit to `tape_scan.py`. **Owner:** WATT. **Why:** the independent read of 2026-12-16 (`PROME/reports/2026-12-16_watt-tape-scan-read/LEDGER.md`) found three ways the scan exits 0 on a tape that holds a run. **Extends** `2026-11-16_TAPE_SCAN_ACCEPTANCE.md` (A1 to A10 stay in force).
**reads: 0** (this repair episode; PROME reads the diff once after delivery)

**The property:** exit 0 means every 5-minute interval from the scan start to the last print was read as ONE finite price at a KNOWN time. An interval that was sent but cannot be read is not a quiet interval.

| # | Condition | Finding |
|---|---|---|
| R1 | In the fall-back hour, a price is placed on the clock only if the listing order of the payload forces its place, whichever way the feed lists (newest first or oldest first). If the order does not force it, the interval is UNREADABLE. | ❌ 1 |
| R2 | Two copies of one interval with the same price are one print. Two copies with different prices make the interval UNREADABLE, in either listing order. A row that names another pricing node fails the whole call. | ❌ 2 |
| R3 | A price that is missing, not a number, NaN or infinite makes its interval UNREADABLE. | ❌ 3 |
| R4 | An UNREADABLE interval is always a hole, also when it is alone between two low prices or is the first or last interval sent. It is sent to the verified feed (call 2). If that does not fill it, the span prints as UNKNOWN and the exit is 2. A run found elsewhere on the tape still prints. | all three |
| R5 | The last print's age is stated on every result. The text of exit 0 names the span read and the part not read, and says how many intervals rest on the unverified feed alone. | ⚠️ 1, ⚠️ 2 |
| R6 | A replay flag, or `--now`, without `--replay-unverified` exits 2 and makes no request. | ⚠️ 3 |
| R7 | `totalRows` counts as a number in any spelling. If it is absent or unreadable the call fails. | ⚠️ 4 |
| R8 | Replay serves saved rows in their saved order with their raw prices, so tests see what a live call sees. | ⚠️ 5 |
| R9 | The cutoff marker anywhere else in STATUS, indented or bulleted included, counts as a duplicate. | ⚠️ 6 |
| R10 | No level, gate letter, score or prediction moves. At most 2 requests. The gap grade of 12/15 (one run, 11/17 07:00 to 07:30) and the 22 old tests still hold. | neighbours |

**The five categories.** Ordinary: R10. Overlap: an interval that is duplicated AND non-finite; a conflict inside the fall-back hour; a conflict beside a real run. Wrong owner: R2 other node. Missing information: R3, R7, a fall-back hour with one copy absent. Concurrent activity: N/A, the scan writes nothing and one process reads it.

## Declined, with the reason
- **⚠️ 1, shortening the 60-minute tail.** One observation only of the feed's real delay (12/15: the 16:00 print was there at 16:05). The tail is deferred, not lost: the STATUS cutoff is the last interval read, so the next scan starts 60 minutes before it. The unread minutes are now printed.
- **⚠️ 2, re-checking every interval on the verified feed.** The risk is real: on 10/27 the verified feed held $2,093.07 at 18:40 that the unverified run did not (KB-194). A true fix must also re-read days already scanned, because the verified feed arrives 1 to 4 days late. The weekly coverage pass already reads the whole verified tape for that purpose. The scan now says which intervals rest on the unverified feed alone.

## State after the edit (2026-12-18)
- **IMPLEMENTED:** R1 to R10 in `tape_scan.py`.
- **TESTED by the author, offline:** 70 of 70 checks pass (22 old, 48 new). The same 70 run against the script before the repair: 38 pass, 32 fail, so the new checks do detect the defects.
- **INDEPENDENTLY VERIFIED:** no. PROME reads the diff.
- **STILL UNRESOLVED:** the live path. PJM refused the key (HTTP 401) on 12/18, so the repaired script has not read one live tape. Not checked: whether the live call always sends `totalRows` (every saved payload has it; if it is absent the scan now exits 2).
- **Behaviour change to know about:** an infinite price, which used to exit 1, now exits 2. One unreadable interval anywhere now exits 2 unless the verified feed fills it.
