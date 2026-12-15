# WQ-914 A: SITE RULES block for the four cloud routine prompts

**CURRENT IMAGES: `v2/` (2026-12-15 14:22 ET). State: INSTALLED LIVE 2026-12-15 14:23 to 14:24 ET; not yet used by a run.** PROME's byte check passed at 14:22 ET.
Block source: the record at PROME commit dfb8eb0956, 1,366 bytes, 4 lines, sha256 `a4dcae7640e6d4df30f6b455778e69b390bdb4f8d39d1a613e845a5789ca975c`, copied by script; same base images and same placement as below; removing it reproduces each 11/01 image byte for byte. Hashes: `v2/SHA256SUMS`. Second blind read: 0 errors, 5 declared cautions (in the record).
To watch on the first runs: what a routine does with a stop-list row marked UNCLEAR or INCONCLUSIVE, and whether it treats a timeout or a 429 as a refusal.

| Routine | Live `updated_at` | Live prompt = v2 image minus trailing newline | Everything else unchanged | Next run |
|---|---|---|---|---|
| Wednesday | 2026-12-15T19:23:05Z | yes (7,312 B) | yes | 2026-12-16 16:08Z |
| Monday | 2026-12-15T19:23:38Z | yes (6,491 B) | yes | 2026-12-21 14:45Z |
| Thursday | 2026-12-15T19:24:06Z | yes (7,654 B) | yes (six account connectors still attached) | 2026-12-17 19:15Z |
| Friday | 2026-12-15T19:24:32Z | yes (7,336 B) | yes | 2026-12-18 21:15Z |

Compared by script on a fresh RemoteTrigger `list` after each update: the prompt in all three places the object stores it, and every other field against the 14:18 ET listing, leaving out `updated_at`, `last_run` and `last_fired_at`.

The `after_*.txt` files and `SHA256SUMS` beside this report are the superseded first set, kept as history. Everything below describes that first set, except the live-prompt table, which still stands.

---

**State: SUPERSEDED 2026-12-15 14:20 ET, DO NOT INSTALL the images at 5d91a5457b.** PROME's blind read found two errors in the inserted text: (1) "at most ONE ordinary request" beside "If it answers, use it" can be read as one page only; (2) the stop on a challenge covered only listed sites. PROME is rewriting the block in its record; the images are rebuilt from the corrected text.

**State as first written: PREPARED, NOT INSTALLED** (written 2026-12-15 14:18 ET, BRENT, Will's window, desktop).
**Ruling:** `PROME/proposals/2026-12-15_wq914-RULED.md` (PROME commit 5bf67c6aa8). **Install row:** `PROME/DOCKET.tsv` line 1663.

## What changed
Each `after_<day>.txt` = `../2026-11-01_WQ543-preamble-install/after_<day>.txt` plus the record's inserted text (916 bytes, 3 lines, sha256 `ca5528cf21f1f852a4ccbabbd7334f3d80603f680e16c292881fc50ed1277beb`), copied by script from the record. It starts on the line directly after "Use .venv/bin/python3 for every repo script after this preamble."; the blank line and the bracketed provenance line follow it unchanged. Removing the block reproduces each old image byte for byte (asserted in the build). Hashes: `SHA256SUMS`.

## Live prompts read before any install (RemoteTrigger list, HTTP 200, 2026-12-15 14:18 ET, read only)
| Routine | Live prompt = saved 11/01 image minus its trailing newline | Bytes live | Cron (UTC) | Next run |
|---|---|---|---|---|
| Monday | yes | 5,125 | `45 14 * * 1` | 2026-12-21 14:45Z |
| Wednesday | yes | 5,946 | `0 16 * * 3` | 2026-12-16 16:08Z |
| Thursday | yes | 6,288 | `15 19 * * 4` | 2026-12-17 19:15Z |
| Friday | yes | 5,970 | `15 21 * * 5` | 2026-12-18 21:15Z |

All four enabled, `updated_at` unchanged since the 2026-11-02 install. The live text is therefore the text BRENT checked on 12/14.

## Still to do
1. PROME: byte check, and one blind read of the inserted text.
2. BRENT (this session has RemoteTrigger): full job object per routine, new prompt only; live form = image minus trailing newline. Then read back and compare prompt, cron, model, tools and connectors.
3. Mirror `SCHEDULED_RUNS.md`.
