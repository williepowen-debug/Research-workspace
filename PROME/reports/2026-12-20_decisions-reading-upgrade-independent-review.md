# Independent review: Decisions app reading and copy upgrade (candidate of 2026-12-20)

**Recorded** 2026-12-20 14:58 ET by PROME session prome-d78 (context d78c254a, laptop), on Will's word in PROME chat, prompt clock 14:48 ET 12/20: review CATO's candidate independently, resolve blocking findings with CATO, coordinate installation and acceptance if it passes, preserve the reply safeguards, matching chat confirmation, saved responses and all 27 dependency checks. DOCKET line 1782.

**Candidate:** `AGENTS/CATO/prototypes/decisions/releases/2026-12-20-reading/` at commit b24f2ad87d (candidate.patch sha256 b277d5343e6e5960e5fb086af2135a3ac89a520ac77439b03d17c60717ac7f58; base e819bfbcb5).

**Reviewer:** one Opus reader, launched by PROME, in its own git worktree, with no part in writing the candidate. It applied the patch there, ran the tests, read the whole patch and ran counterexamples of its own. It restored the worktree afterwards. The reviewer's words below are PROME's faithful condensation of its returned report; its counterexample scripts were left in the session scratchpad and are not committed.

## VERDICT: PASS — nothing blocking

## Integrity (every hash matched)

| Item | Result |
|---|---|
| candidate.patch against manifest `patch_sha256` | match |
| app.py and desk.html before the patch against manifest `before` | match |
| test_reading.py, test_reading_browser.py absent before the patch | confirmed |
| `git apply --check`, `git apply` | clean |
| app.py, desk.html, test_reading.py, test_reading_browser.py after the patch against manifest `after` | match |
| `app.build_hashes()` against build-hashes.json | equal, 27 entries each |

## Tests

| Suite | Result |
|---|---|
| Named suite (test_reading, test_desk, test_wq639.CardTests, test_wq641.ReturnTests) | 52 passed |
| test_reading_browser.py under Windows Chrome | 14 of 14 checks at 1440 px and at 620 px |
| The 14 other test files in the mvp directory, before and after the patch | 242 tests, all passing on both sides |
| `app.py --check` with a temporary state folder, before and after | 15 cards, no errors; replies NOT enabled (the hooks-setting check stops first in a worktree) |

## The four preserved properties

1. **Reply safeguards: unchanged.** `accepted()`, `permissions()`, `save()` and `operate()` are not in the diff. Both copy actions make only read-only `GET /api/display` requests and write only the clipboard. "Copy proposed ruling" refuses unless the live card has the same terms hash, replies are allowed and no newer save exists. The copied text is labelled a draft with no approval or delivery by copying.
2. **Matching chat confirmation: unchanged.** The code that sets `requires_confirmation` and `app_only_enabled`, and the confirmation text, are not touched; the browser run showed "Chat confirmation required" on the card.
3. **Saved responses: unchanged.** The new "ruled separately, local save" label is a display flag only. It applies only when ALL hold: exactly one undelivered save with no receipt and no conflict; the card cannot be answered or delivered anyway; the item is gone from the queue on disk, at HEAD and at origin/master; the newest published ledger row for that exact queue number says RULED. No stored file changes; the saved words come back intact.
4. **The 27 dependency checks: unchanged.** `BUILD_FILES` and `build_hashes()` are not in the diff; the count is 27. `--check` is stricter, not weaker: it now also fails on source errors.

**Clipboard boundary and injection:** copied context and conditions come from the published options file, never from the queue's Notes column (confirmed by counterexample). Every new rendered string goes in through `textContent`; desk.html has no `innerHTML`, `insertAdjacentHTML` or `document.write`.

## The reviewer's own counterexamples (all held)

Nine Python cases: a delivered save on a ruled item is not relabelled; an item with two saved versions is not relabelled and both are kept; terms changed while the item is open keeps the card in follow-through with delivery blocked; look-alike queue ids and later OPEN rows do not trigger the relabel; an uncommitted reopen stops it; the relabel changes no stored file; a missing options file and a broken options pointer each make `--check` exit 1 naming the row; with the real acceptance check an unaccepted build disables answering and delivery. Browser cases: HTML and script tags in the question, a choice, a condition and the context showed as literal text and ran nothing; backticks and pipes kept their wording; a decision with no options card fell back to its full question with a warning and no copy button; copying was refused on a desk-wide error, an unreadable live card, a vanished card, a newer save, and replies off; every call the copy buttons made was a read-only GET.

## Minor findings (not blocking; for CATO)

- On structured cards the heading and the overview list show only the bold opening question; qualifying words after it sit in a collapsed "Full wording & evidence" section. Nothing is lost (the reply and review dialogs and both copies carry the full question), but a skim of headings sees the shortened form.
- A still-open recorded (History) card with no options card still gets the "No options card" warning, which makes `--check` exit 1: noise in the check.
- In the "ruled separately, local save" view the card's own source errors appear only inside a collapsed JSON block.
- `--check` now exits 1 on any source error. Nothing in the repo uses that exit code to block a launch (author_card.py and pilot_launch.py checked), but whoever runs it at rollout should expect the change.

## Not tested

- Enabling replies with a matching, published owner acceptance (that record does not exist until installation; the acceptance code is unchanged and its existing test passed).
- The real local state and the WQ-645 save: no real response file or database was read or opened.
- The real browser clipboard (the tests use a stand-in).
- The reviewer's browser counterexample at the narrow width.
- The laptop and desktop reopen (release README step 5).

## PROME's own finding, outside the patch

On the laptop, replies are unavailable in the CURRENT accepted build as well: `core.hooksPath` in this clone's `.git/config` reads `/home/willi/Research-workspace/scripts/githooks` (absolute), and `accepted()` requires the string `scripts/githooks`, the form `scripts/install-git-hooks.sh` writes. Same hooks folder, different string. When and why it changed is UNKNOWN. To be restored to the installer's form at installation; the app's check is not to be relaxed. The desktop's value is not checked from here.
