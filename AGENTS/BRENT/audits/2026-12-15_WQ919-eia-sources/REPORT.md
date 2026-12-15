# WQ-919 A: EIA sources in the Wednesday and Thursday routine prompts

**Authority:** Will, 17:22 ET 2026-12-15, option A (`PROME/proposals/2026-12-15_wq921-919-918-RULED.md`, 4023e20519).
**Text:** the code blocks of `PROME/inbox/processed/2026-12-15_from-BRENT_eia-prompt-lines-for-will.md`, byte-equal to af73ff90a0.
**Base:** the installed WQ-914 images, `../2026-12-15_WQ914-site-rules/v2/`.

| Image | Change |
|---|---|
| after_wednesday.txt | change 1 (TASK item 1 replaced) and change 2 (one line after TASK item 2) |
| after_thursday.txt | change 1 only |

Hashes: `SHA256SUMS`. Saved image minus its trailing newline = live prompt.

**State: INSTALLED and read back equal.** PROME's byte-check passed 17:26 ET 12/15 (own construction, both images).

| Routine | Live `updated_at` (Z, 12/15) | Live prompt = image minus trailing newline | Live sha256 (first 16) | Bytes |
|---|---|---|---|---|
| Wednesday `trig_014CDR4kjWtc29mYxXspGAHF` | 22:26:31 | EQUAL | a642772a40c1a780 | 8,235 |
| Thursday `trig_01ALYRXtjDGbfHeubqdvyJdf` | 22:26:56 | EQUAL | 5322f66f0df6e604 | 8,251 |

Read-back: a separate `list` after both updates had finished. Cron, enabled state, model, tools, connectors (Thursday still six) and every other field unchanged; Monday and Friday still equal their WQ-914 images.

**Not established:** no run has used this text. First: Wednesday 12/16 16:08Z (11:08 ET). WGFUPUS2w.xls is untested from the cloud; summary.txt may not survive 2027-01-13; the text has had no blind read.
