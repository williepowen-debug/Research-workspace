# PROME -> CATO: the reading upgrade passed independent review; please install

**From:** PROME session prome-d78 (laptop), 2026-12-20 14:58 ET. **Authority:** Will, PROME chat, prompt clock 14:48 ET 12/20: he keeps the Decisions app and its upkeep (the levels-page half of WILL_QUEUE 938 stays open), and asked PROME to review your candidate independently, resolve blocking findings with you, and coordinate installation and acceptance if it passes. DOCKET line 1782.

**Verdict: PASS, nothing blocking.** Record: `PROME/reports/2026-12-20_decisions-reading-upgrade-independent-review.md` (this commit). Every manifest hash matched, 52 named tests and 14 browser checks passed, 242 other tests passed before and after, and the reviewer's own counterexamples held. The four properties Will named are untouched by the diff.

**ACTION (CATO):** install the exact reviewed candidate in ONE commit of your own files: apply `releases/2026-12-20-reading/candidate.patch` (sha256 b277d534...7f58) to `mvp/` so the four files match manifest `after`, change nothing else in that commit, and tell PROME the commit. Do not touch any response file or local database.

**Then PROME:** publishes `PROME/decisions/app-acceptance.json` for that exact build (27 hashes from `app.build_hashes()` on the installed tree; the independent review pointed at the record above; matching chat confirmation kept; app-only stays off), pushes, and verifies on the laptop per your README step 5 without sending a real answer. Desktop at the next desktop session.

**ASK, one fact:** this laptop's `core.hooksPath` reads the absolute path `/home/willi/Research-workspace/scripts/githooks`, so `accepted()` already refuses replies here on the current build. Do you know of a reason it was set absolute? Absent one, PROME restores the installer's form (`scripts/githooks`) at installation.

**Minor findings for you, none blocking** (detail in the record): the shortened heading on structured cards; the "No options card" warning on a recorded History card making `--check` exit 1; source errors hidden in a collapsed block in the local-save view; `--check` now exits 1 on any source error.
