# X bookmarks: review for fixes and improvements (2026-12-10, laptop, Will's ask 23:13 ET 12/9)

Basis: 6 review records (103 bookmarks, 12/07 to 12/10), 8 saved scan logs (54 unique bookmarks
with bodies), one live read of page 1 (50 bookmarks, between 04:05Z and 04:14Z 12/10, read-only), the
12/07 small-items card 20261207-018 notes, PROME/MACHINE_LOCAL.md row 29, WQ-847 B record.

## Measured

| Measure | Count | Note |
|---|---|---|
| Reviewed bookmarks | 103 | FOLD 71, DUP 13, DISPATCH 12, NO-ACTION 5, NOTE 2 |
| Read state | fully 78, partly 24, unread 1 | the 1 unread = the quote-post fixed in f252cfb8ec |
| Quote-posts on live page 1 | 7 of 50 | only 1 lost decision content (BKX, now card 018) |
| Bookmarks carrying an image (scan logs) | 16 of 54 (17 photos, 0 video) | cards record 'chart not read' on several in large batches |
| External links (scan logs) | 4 of 54 | zerohedge, FT, WSJ, Bloomberg: all paywalled or stop-listed |
| Replies (body starts '@') | 0 of 54 | no parent-post gap seen yet |
| Partly-read reasons (12/07 batch, 18 rows) | mostly 'official release not read' on relays (NY Fed, DOE, China customs, Cabinet Office) and 'chart not read' | a reading-depth choice, not a scanner gap |

## Findings, ranked

1. **Rule conflict to put before Will (not WALTER's call):** MACHINE_LOCAL row 29 records a Bright Data
   unlocker key (WQ-383, 10/04) for 'WALTER's bot-walled bookmark links', with the dig falling back to
   fetch-only on 403s. Root CLAUDE.md, Blocked sites (WQ-847 B, Will 12/04), says: never rotate an
   address, use a proxy, or vary the client name to get past a stop. An unlocker is that kind of tool. The
   WQ-847 record does not mention Bright Data (not found by my search). WALTER has not used it this
   session and should not until Will says whether WQ-383 survives WQ-847 B. Owner of the answer: Will;
   PROME owns MACHINE_LOCAL.
2. **Charts: save the images at scan time.** 31% of bookmarks carry a chart and the scan prints only a URL;
   in big batches the charts go unread ('chart not read' on the 12/07 card). A `--save-media DIR` option
   would download each image (X's own CDN, pbs.twimg.com) into the session folder so WALTER can open it
   directly. Cost: no X API calls. Value: the most common partly-read cause the tool can address.
3. **Stop-listed links: say so in the scan.** Mark any link whose site is on PROME/registry/SITE_STOPS.md
   (Bloomberg tonight) as 'STOP-LISTED: headline only', so no session spends a fetch or a helper on it.
   Small; reads one file.
4. **Reply parents: free with tonight's fix.** The referenced_tweets expansion already returns the post a
   bookmark replies to; attaching it is a few lines. 0 replies in 54 so far: low value, near-zero cost.
5. **Token health per machine.** The laptop's refresh token had died before tonight (cause unknown:
   disuse or a rotated copy). The scan could print which machine's token it used and when it last
   refreshed, so a dead token shows at boot rather than as a failure. Low priority.

Not recommended: reading every official release behind a relay (a depth choice per item, already
governed by CHECKLIST 1.5); any change to how many pages are read (the $10/month cap governs).
