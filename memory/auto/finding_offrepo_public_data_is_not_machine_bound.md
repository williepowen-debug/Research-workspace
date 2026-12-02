---
name: finding_offrepo_public_data_is_not_machine_bound
description: Data saved off-repo on one box reads as "needs that machine"; if it is a re-pullable public source with committed fingerprints, it is not
metadata:
  type: project
symptoms: "needs the laptop"; "files are on the other machine"; wait for the next laptop session; extracts outside the repo; blocked until machine switch
---

When a desk keeps working data outside the repo (size, owner names), the next session on the other machine tends to report the follow-up as machine-bound ("needs the laptop") and park it. Before saying so, ask two things: (1) can the data be pulled again from its public source with no per-day limit, and (2) does the repo hold a per-file fingerprint (manifest sha256) to prove the re-pull is identical? If both are yes, the blocker is about 30 minutes of download, not a machine.

Instance (n=1, DEWEY 2026-12-02, desktop): DEWEY told Will that the loan-level state-move check "needs the laptop" because the compact SEC ABS-EE extracts sat in `~/dewey_data/loanlevel_2026-12/` there. Will asked why. The SEC has no daily cap (about 26 minutes for 65.6 GB with four workers) and `manifest_2026-12-02.tsv` carries the sha256 of every source file, so a desktop re-pull is verifiable. Contrast in the same session: Collier County's appraiser downloads ARE machine- and day-bound (one download per file per day, HTTP 429), so that one correctly waited.

**How to apply:** name the real constraint (a rate limit, a credential, a Will-hands copy) rather than the location. Related: [[finding_negative_reachability_is_a_claim_about_your_request]], [[finding_two_machine_partition_clean_merge]].
