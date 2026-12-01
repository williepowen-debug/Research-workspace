# SURFACES currency sweep: reader report, 2026-11-30

**Reader:** read-only subagent for DAEDALUS · **Subject:** `AGENTS/DAEDALUS/SURFACES.tsv` (11,699 B; 13 data rows on :5-17; header comments :2-4; last commit 9341836fd6 2026-11-12) · **Budget / cap:** 32,550 B / 54,250 B · **Writes:** this file only. No tracked file edited, nothing staged.
**Method:** every claim re-measured with `wc -c`, `git log -1 --format='%h %ad' --date=short -- <path>`, `git cat-file -t`, `grep -n`/`grep -c`, and these read-only runs: `scripts/check_memory_length.sh`, `scripts/validate_all.py --only B3` and `--list`, `PROME/tools/reads_check.py --fleet`, `scripts/read_cap_check.py --agent PROME|DAEDALUS`, `PROME/tools/will_brief.py --book-line` (its help says "reads FORGE/STATUS.md only, writes nothing"), and `AGENTS/TERRY/scripts/positions_from_forge.py --selftest` (no write call in the file). All git commands were prefixed `GIT_OPTIONAL_LOCKS=0`. Every cited hash resolves (`git cat-file -t` → commit): 1a82649101, ec5a7058b, 58ad6f5f7, becfe3516, 67a36afa4, 88417ced3, b46830e89f, 43066aca48, 0c37a3655, 090b2838, 9bbf9c041, 34d521d5c.

---

## (a) Summary

| # | Row (line) | Verdict | Stale cells | Headline |
|---|---|---|---|---|
| H | Header :2 | **STALE** | claim | It says "everything load-bearing … outside AGENTS/<NAME>/". At least 7 such surfaces have no row (Q1). |
| H | Header :3 | CURRENT | — | The guard is still present at `render_directory.py:296-305`, and grepping for "absent from ROSTER" still finds it (:296). |
| H | Header :4 | CURRENT | — | All 6 tokens in use are defined on :4 and mirrored at `STATE_VOCABULARY.md:275`. |
| 1 | FORGE/ (:5) | **STALE** | Enforcing_mechanism, State, Gap, Notes | "No script reads FORGE/" is false. A Claude Code save hook runs TERRY's parser on FORGE/STATUS.md at every edit, and PROME's boot parses its header. The Notes cell restates the reconcile vintage, which root `CLAUDE.md:30` forbids, and the vintage it gives is 5 weeks old. |
| 2 | BOARD/ (:6) | **STALE** (minor) | Owner_provenance (line cites), Enforcing_mechanism ("20 references"), Notes | Charter cites moved :81→:85 and :102→:106. Index and disk agree at 2,468. Last commit was 2026-11-30. |
| 3 | memory/auto/ (:7) | **STALE** | Gap | INDEX_COLD.md is now 34,728 B (106.7 % of budget, 64.0 % of cap), after sharding on 11/07. MEMORY.md is 17,857 B (69.8 %). |
| 4 | HEARTBEAT.md (:8) | **STALE** | Owner, Enforcing_mechanism, Gap | Commits are PROME-standard, not Will-gated (root :87). `check_heartbeat_chain` was **deleted**, not retained (85d1b197e7). The sweep #4 contradiction text is gone after 13 re-bases (47th base, chain 0). read_cap_check meters the file. |
| 5 | CLAUDE.md (root) (:9) | **STALE** | Notes (+ Enforcing_mechanism omission) | 21,338 B = 65.6 % / 39.3 %, not 23,257 B. "Auto-loads into every session" depends on the runtime. read_cap_check meters the file through READS whole rows. |
| 6 | AGENTS.md (:10) | **STALE** (minor) | Notes (+ Enforcing_mechanism omission) | 3,775 B (11.6 %); last commit 9d43dd3cdc 2026-11-12, not 43066aca48 11/09. The Gap residue still holds (:31, :33). |
| 7 | MESSAGING/ (:11) | **STALE** (minor) | Gap | "No conformance reader" overstates. `AGENTS/DAEDALUS/scripts/walter_route_check.py` grades desk canon against CROSS_SESSION_MESSAGING §2 rule 4, on demand only. Allowlist and last commit are CURRENT. |
| 8 | SIGNALS/ (:12) | **STALE** | Owner, Owner_provenance, Notes | SENTRY is **DORMANT** in ROSTER (:134), not in the RETIRED section (:145-149). AGENTS/SIGNALS.md's last row is 2026-11-18, not 10/21. |
| 9 | scripts/ (:13) | **STALE** | Gap | The 10/20-window count is superseded. Since 10/28, 47 commits touched scripts/ (CATO 23, DAEDALUS 14, PROME 9, 1 unprefixed). Launcher files still have no CHECKS.tsv row. |
| 10 | PROME/WILL_QUEUE.md (:14) | **STALE** | Enforcing_mechanism, Gap, Notes | def is at :820, not :850. Severity is ACTION at boot and ADVISE at closeout, not "advisory both modes". B3 types 7 rows, not 22. The file is 308,225 B (5.7× cap). Last commit 2026-11-30. |
| 11 | FORGE/timing/ (:15) | **CURRENT** | — | Banner at README.md:1. Last commit 67a36afa49 2026-08-30. 0 tool references. |
| 12 | KERNEL/ (:16) | **STALE** | Owner_provenance (cite), Enforcing_mechanism ("212"), Gap (a), Notes | WQ-150 landed in b46830e89f on 2026-11-07, so Gap (a) is closed. The last KERNEL commit is 11/07, not 9/17. 220 `def test_` matches against the cell's 212. Custody sits in its own paragraph at root :85, not in carve-out ④. |
| 13 | PROME/registry/READS.tsv (:17) | **STALE** | Gap | Today: 22 declared, 22 attested, **3 fresh** (HOMER, PHAN, WALTER), 19 stale, 26 undeclared. HOMER is now declared, with PREDICTIONS.tsv at 50,753 B in grep mode. |

**Totals: 1 CURRENT · 12 STALE** (data rows). Header: :2 STALE, :3 and :4 CURRENT.

---

## (b) Per-row detail

### Header :2-4

| Item | Measured | Verdict | Proposed |
|---|---|---|---|
| :2 "everything load-bearing that lives outside AGENTS/<NAME>/" | 7 load-bearing shared surfaces outside `AGENTS/<NAME>/` have no row: AGENTS/SIGNALS.md, FORUM/, docs/GIT_WORKTREE_PROCEDURES.md, USER.md, AGENTS/_NETWORK.md, PROME/DOCKET.tsv, PROME/GATES.tsv (Q1) | STALE | "--- Shared NON-AGENT surfaces: load-bearing surfaces outside AGENTS/<NAME>/, and so outside every AGENTS-scoped enforcer, that this register has rowed. Unrowed candidates: runs/2026-11-30_SURFACES_CURRENCY_READER.md Q1. ---" (keep the creation clause if wanted) |
| :3 guard | `grep -n "absent from ROSTER" render_directory.py` → :296 (comment). `die("unhandled FLEET_MAP-only agent(s) …")` at :302-305; `SPECIAL_UNGRADED` die at :299-301. File 442 lines; last commit 572335d24e 2026-10-03 | CURRENT | — |
| :4 tokens | `cut -f5` over :5-17: ENFORCED 3, PARTIAL 2, OWNED 3, UNMECHANIZED 2, FROZEN-DECLARED 2, ENFORCED-advisory 1. All are defined on :4. `STATE_VOCABULARY.md:275` carries the same 9-token list | CURRENT | — |

### Row 1: FORGE/ (:5)

| Cell | Measured | Verdict |
|---|---|---|
| Owner / provenance | Root `CLAUDE.md:30` "**owner: PROME**"; `:87` PROME commits `FORGE/` PROME-standard. The 7/30 ruling text was not re-located | CURRENT (by corroboration) |
| Enforcing_mechanism "No script reads FORGE/ … both scan AGENTS/*/ only (0 FORGE references each)" | The 0/0 still holds: `grep -c FORGE scripts/position_agreement_check.py scripts/ledger_staleness.py` → 0, 0. **But "No script reads FORGE/" is false.** (i) `.claude/settings.json:50` PostToolUse(Edit\|Write\|MultiEdit) → `PROME/tools/hooks/forge_validate.py`. Its docstring :6-7 says it runs `AGENTS/TERRY/scripts/positions_from_forge.py --selftest` (live-file parse check) plus a 32,550 B byte meter, and exits 2 on parser failure. `positions_from_forge.py --selftest` today → "SELFTEST: PASS". This is Claude Code runtime only. (ii) `PROME/BOOT.md:74` requires the book line from `python3 PROME/tools/will_brief.py --book-line` at every PROME boot. That parses the FORGE/STATUS.md header (`will_brief.py:321-340`, `desk_attention.forge_vintage` :68) and exits rc 1 on header-shape failure (:818-822). Today's output: "Book $45,338.94 · cash 71.12% · broker export received 2026-11-18 · marks as-of 2026-11-18 intraday · 12d since receipt", rc 0. In BOOT.md since 6eb4ed3235 (2026-10-15) | **STALE** |
| State UNMECHANIZED | Two mechanisms reach part of the surface: the hook reaches the position tables on save, and the boot line reaches the header. Neither gates on vintage age (`book_stale`, :343, is used only in the HTML page at :768) | Propose **PARTIAL** |
| Gap | The "outside every automated check" clause is false (see above). The 0-reference fact for the two scripts/ tools is true | STALE |
| Notes "Last reconcile 2026-10-22 (ec5a7058b …); Robinhood rows unverified since 9/29" | FORGE/STATUS.md:5 shows the Fidelity reconcile by ANVIL 2026-11-18 (814245c3df). :7 shows the Robinhood section refreshed to the 11/27 capture (ce4a4a8f71, 9cbf835c76). Last FORGE/ commit 9cbf835c76 2026-11-27. Root `CLAUDE.md:30` says the reconcile vintage "lives in its own header, never restated elsewhere", so this cell's restatement is itself the drift | **STALE** |
| Info | FORGE/STATUS.md 30,514 B = 93.7 % of budget / 56.2 % of cap. READS declares only `summary` (PROME :430) and `scoped` (WALTER :181, REGINALD :482), with no whole read. forge_validate.py has no CHECKS.tsv row (PROME/tools, PROME-owned) | info |

**Proposed**
- Enforcing_mechanism: "PROME/tools/hooks/forge_validate.py (PostToolUse save hook, .claude/settings.json:50, Claude Code runtime only): AGENTS/TERRY/scripts/positions_from_forge.py --selftest on the live file + 32,550 B byte warning. PROME boot (PROME/BOOT.md:74) runs PROME/tools/will_brief.py --book-line, which parses the header's two clocks and exits 1 on a header-shape failure. ANVIL reconcile per broker capture (manual PROME-directed spawn). scripts/position_agreement_check.py and scripts/ledger_staleness.py: 0 FORGE references."
- State: `PARTIAL`
- Gap: "No mechanism alerts on reconcile age: the boot book line prints days since receipt but never fails on it, and ledger_staleness.py does not scan FORGE/. The save hook does not run under non-Claude runtimes. Path-teach in ledger_staleness.py is owed by DAEDALUS under the scripts/ grant."
- Notes: "Reconcile vintage: FORGE/STATUS.md header only (root CLAUDE.md:30); not restated here. PORTFOLIO.md FROZEN (banner :3)."

### Row 2: BOARD/ (:6)

| Cell | Measured | Verdict |
|---|---|---|
| Owner_provenance ":81 … :102" | `AGENTS/WALTER/CLAUDE.md` (138 lines, charter cut 2026-11-12): every-dispatch rule (`gen_board_index.py --write BOARD/INDEX.md --cutover`) is at **:85**; scope ("WALTER/BOARD/shared LIAISON/…") is at **:106**. `grep -n "owns all writes"` → no match (the cell already says so). 34d521d5c8 = earliest INDEX commit, 2026-04-15 | STALE (cites) |
| Enforcing_mechanism | `walter_doctor.py` (154,456 B): check_board_reconcile :198 · check_board_log_path_divergence :874 · check_delivery_claim_vs_git :1078 · check_log_reconcile :1329 · check_restated_set_drift :1628 · check_cluster_review_overdue :1747. Invoked at WALTER boot step 0.5 (`CLAUDE.md:40`). "(20 references)" does not reproduce: `grep -ci board` → 115 | STALE ("20 references") |
| State / Gap | Generator `gen_board_index.py` (22,254 B) present; rowset sha256 stamp at INDEX.md:3 | CURRENT |
| Notes "signals=1811 … last commit 2026-10-28 (58ad6f5f7)" | One snapshot: HEAD dec1c0596c (2026-11-30 21:52 ET, WALTER). INDEX header `signals=2468`; `find BOARD -maxdepth 1 -name 'SIG-W-*.md' \| wc -l` → 2468; HEAD tree 2468. An earlier read during WALTER's live session saw 2467/2467 with one SIG file staged | STALE |

**Proposed** Owner_provenance: "AGENTS/WALTER/CLAUDE.md:85 (every dispatch writes BOARD SIG-W-* + gen_board_index.py --write) and :106 (scope); relocated from AGENTS/WALTER/signals/ 2026-04-14 (earliest INDEX commit 34d521d5c 2026-04-15)." Enforcing_mechanism: "walter_doctor.py (WALTER boot step 0.5): check_board_reconcile, check_board_log_path_divergence, check_delivery_claim_vs_git, check_log_reconcile, check_restated_set_drift, check_cluster_review_overdue." Notes: "INDEX header signals=2468 = 2,468 SIG-W-*.md on disk (HEAD dec1c0596c, 2026-11-30). PAT-071 counter-example: a shared surface outside AGENTS/ with a working owner and a generated index."

### Row 3: memory/auto/ (:7)

| Item | Measured | Verdict |
|---|---|---|
| INDEX_COLD.md | `wc -c` → **34,728 B = 106.7 % of budget, 64.0 % of cap**. Sharded 85f25ceddd 2026-11-07 ("cold memory index sharded"). Shards: INDEX_COLD_2026-08-waves.md 16,147 B, INDEX_COLD_EMBEDDED.md 16,854 B. Last commit f258f87b67 2026-11-30. `grep -c INDEX_COLD PROME/registry/READS.tsv` → 0 (no declared read). File's own ceiling: 51,200 B (header :3) | STALE |
| MEMORY.md | `check_memory_length.sh` → "23 lines (11% of 200), 17857 bytes (69% of 25600)", OK, rc 0 | STALE (number) |
| Mechanism | `scripts/memory_index_check.py` present. Root carve-out ③ at `CLAUDE.md:81`. Step 1d now spelled out at `docs/GIT_WORKTREE_PROCEDURES.md:27` (root :93 points there; step numbers stay citable) | CURRENT |

**Proposed Gap:** "memory/auto/INDEX_COLD.md 34,728 B = 107 % of the 32,550 B budget, 64 % of the 54,250 B cap, under its own 51,200 B ceiling; no READS.tsv declaration, so no read-cap breach. MEMORY.md 17,857 B = 70 % of its 25,600 B boot cap (flow-rule trip line 75 %)."

### Row 4: HEARTBEAT.md (:8)

| Item | Measured | Verdict |
|---|---|---|
| Owner "PROME (commits Will-gated)" | Root `CLAUDE.md:87`: "PROME commits `PROME/`, plus `HEARTBEAT.md` and `FORGE/` PROME-standard, plus Will-gated shared/root docs". Under that text HEARTBEAT commits are PROME-standard, not Will-gated | **STALE** |
| Enforcing_mechanism "retained function is not an invoker" | `grep -rn heartbeat_chain PROME/tools scripts AGENTS/DAEDALUS/scripts` → only `PROME/tools/tests/ACCEPTANCE_heartbeat_chain_format_L852_2026-10-28.md`. `git show 85d1b197e7` (2026-10-31, "WQ-578 batch 2 … dead code out") shows `-def heartbeat_chain_counts` and `-def check_heartbeat_chain`. **The function is deleted, not retained.** Retirement comments are at `prome_gate.py:1631` and `:1696` ("read_cap_check meters the file"). `read_cap_check.py --agent PROME` → "✅ HEARTBEAT.md 22,671 B 70% of budget (whole · PROME:BOOT.md-5)" (READS :115) | **STALE** |
| State OWNED | A byte meter reaches the file, but no content mechanism does. OWNED is still apt | CURRENT |
| Gap "Current content contradiction: SAM … (PROME sweep #4); owner correction pending" | HEARTBEAT.md:2 shows "FORTY-SEVENTH base" 2026-11-30, "**Amendment chain: 0.**"; last commit 144ee2f974 2026-11-30. `grep -n -i "primary read\|SAM graded\|BOJ_1030\|in-flight" HEARTBEAT.md` → 0. The P4-01 text (`runs/2026-11-02_PROME_SWEEP_04.md:7`) is not in the live file | **STALE** (contradiction no longer present; whether PROME closed P4-01 on record is UNVERIFIED) |
| Notes | `runs/2026-11-02_PROME_SWEEP_04.md` and `SURFACES_HISTORY.tsv` present | CURRENT |

**Proposed** Owner: "PROME". Enforcing_mechanism: "PROME manual synthesis/re-base plus DAEDALUS judgment-tail sweep; scripts/read_cap_check.py meters bytes via READS whole row (PROME:BOOT.md-5). The amendment-chain check was deleted 2026-10-31 (WQ-578)." Gap: "No automated content or amendment-chain check, by approved design."

### Row 5: CLAUDE.md (root) (:9)

| Item | Measured | Verdict |
|---|---|---|
| Owner / provenance | Root `CLAUDE.md:87` names root `CLAUDE.md` as Will-gated, PROME commits | CURRENT |
| Enforcing_mechanism | `consumer_check.py --mirror-map` (argparse :973; heading parse :503-513) → `PROME/SYSTEM.md:50` "### Canonical → Mirrors map" present. prome_gate names it only as hint text at **:1513**, inside `check_consumer_declared` (:1488). The cell's claim holds. **Omission:** `read_cap_check.py --agent DAEDALUS` → "✅ CLAUDE.md 21,338 B 66% of budget (whole · DAEDALUS:runtime-boot)". READS whole rows also exist for WALTER :197, REGINALD :465 and HOMER :722, plus BASIS rows for 9 desks, so reads_check ages those attestations when the file changes | CURRENT + omission |
| Gap | No internal-consistency checker found (grep across scripts/, PROME/tools/, DAEDALUS/scripts; not exhaustive) | CURRENT |
| Notes "23,257 B = 71 % / 43 %"; "Auto-loads into every session" | `wc -c CLAUDE.md` → **21,338 B = 65.6 % / 39.3 %**; last commit 6dd845f913 2026-11-24. Root `CLAUDE.md:13`: "do not assume a runtime auto-loads another runtime's instruction files", so auto-load is a Claude Code property only | **STALE** |

**Proposed** Enforcing_mechanism: "scripts/consumer_check.py --mirror-map (parses PROME/SYSTEM.md 'Canonical → Mirrors map'); prome_gate.py names it only as hint text inside check_consumer_declared, so a run is manual. scripts/read_cap_check.py meters bytes via READS whole rows; reads_check.py ages desk attestations through BASIS rows." Notes: "21,338 B = 66 % of budget / 39 % of cap. Auto-loaded by Claude Code; read explicitly at every other runtime's boot. Highest blast radius of any surface listed."

### Row 6: AGENTS.md (:10)

| Item | Measured | Verdict |
|---|---|---|
| Gap | `AGENTS.md:29` "Transmission chains and their routes live in `AGENTS/_NETWORK.md` … not restated here". Potash line :31, Cross-chain roles :33 still summarize. b46830e89f = 2026-11-07 "WQ-651 A … applied" | CURRENT |
| Enforcing "None found" | No content checker found. Bytes are metered: `read_cap_check --agent DAEDALUS` → "✅ AGENTS.md 3,775 B 12%" (READS :303; also WALTER :199, HANS :447, REGINALD :466, HOMER :723) | CURRENT for content; omission for bytes |
| Notes "4,168 B (13 %) … last commit 43066aca48 (2026-11-09)" | `wc -c` → **3,775 B = 11.6 %**. Last commit **9d43dd3cdc 2026-11-12** (WQ-679 A trims). Pointers :20/:25 → ROSTER present | **STALE** |

**Proposed Notes:** "3,775 B (12 % of budget); last commit 9d43dd3cdc (2026-11-12). The per-agent roster table is retired (WQ-128); AGENTS.md:20/:25 point to PROME/ROSTER.md; :29 points to AGENTS/_NETWORK.md."

### Row 7: MESSAGING/ (:11)

| Item | Measured | Verdict |
|---|---|---|
| Owner_provenance | Root `CLAUDE.md:110` sits under `## Data Hygiene` (:103-111): "canon is `MESSAGING/`", PROME→BRENT and PROME→SAM. The root text names no owner; PROME as owner is inferred from the sender role and commit history | CURRENT (owner inferred) |
| Allowlist | `MESSAGING/config.yaml:6-7` = BRENT, SAM. `AGENTS/BRENT/CLAUDE.md:201-214` and `AGENTS/SAM/CLAUDE.md:64-67` process top-level `inbox/MSG-*.md` | CURRENT |
| Gap "No conformance reader for CROSS_SESSION_MESSAGING.md" | `AGENTS/DAEDALUS/scripts/walter_route_check.py:8` grades desk canon against "CROSS_SESSION_MESSAGING.md sec2 rule 4". CHECKS.tsv:42 marks it MANUAL-BY-DESIGN, "no boot or closeout step names it", last run 2026-09-24 | **STALE** (overstated) |
| Notes | Last commit 88417ced3a 2026-10-05. `env_doctor.py:143-148,268-271` covers the PyYAML tier only | CURRENT |

**Proposed Gap:** "No standing conformance reader for CROSS_SESSION_MESSAGING.md. AGENTS/DAEDALUS/scripts/walter_route_check.py (manual, CHECKS.tsv MANUAL-BY-DESIGN) covers only §2 rule 4 (route-around-WALTER phrases in desk canon). MESSAGING/tests exercise the DM v1 tool. Allowlist config.yaml:6-7 (BRENT, SAM) matches both desks' charters (2026-11-30)."

### Row 8: SIGNALS/ (:12)

| Item | Measured | Verdict |
|---|---|---|
| Owner "UNASSIGNED — was SENTRY (retired)" / provenance "SENTRY archived 2026-06-27 per ROSTER RETIRED section" | `PROME/ROSTER.md:131` "## DORMANT … (2)"; `:134` "SENTRY … (Will → dormant 6/27)". RETIRED section :145-149 lists BUFFER, DOC, EARNINGS, FOREX, DARWIN, YEYOU and **no SENTRY**. `AGENTS/SENTRY/` exists (CLAUDE.md, MEMORY.md, CHANGELOG.md). Note: the banner `SIGNALS/README.md:3` also says "retired/archived … RETIRED section", the same disagreement with ROSTER | **STALE** |
| Enforcing "WALTER's boot step 7c tombstones it" | `AGENTS/WALTER/CLAUDE.md:51` "7c. Retired cron feeds: no boot read" names no path. The path is named at `AGENTS/WALTER/design/BOOT_PROTOCOL.md:221` ("`SIGNALS/inbound.md`") | CURRENT (in substance) |
| State / Gap | Banner at README.md:3 "FROZEN 2026-08-11". Files: README.md, archive, briefings, feeds.yml, inbound.md, seen.json. Last commit 77404c56bb 2026-08-29 | CURRENT |
| Notes "AGENTS/SIGNALS.md … last row 2026-10-21" | Latest dated row 2026-11-18; last commit 7fa8917b4a 2026-11-18 (LIQUID) | **STALE** |

**Proposed** Owner: "SENTRY (DORMANT per PROME/ROSTER.md:134); no live owner". Owner_provenance: "PROME/ROSTER.md DORMANT table :131-134 (Will → dormant 6/27); FROZEN banner SIGNALS/README.md:3 (2026-08-11)." Notes: "…Not AGENTS/SIGNALS.md: that live cross-agent ledger (carve-out ②, last row 2026-11-18) has no row in this register."

### Row 9: scripts/ (:13)

| Item | Measured | Verdict |
|---|---|---|
| Owner_provenance | 0c37a3655c 2026-07-31 "DAEDALUS -> PROME: scripts/ grant ACK". Charter grant at `AGENTS/DAEDALUS/CLAUDE.md:87` (PROME record 1a82649101 resolves) | CURRENT |
| Enforcing_mechanism | CHECKS.tsv 56 data rows + header (last commit b8c52a245a 2026-11-29). `validate_all.py --list`: A1-A9 selftest legs unchanged (corrections_boot_check, docket_view, orch_log, claim_check, memory_index_check, consumer_check, ledger_staleness, memory_citation_census, read_cap_check) | CURRENT |
| Gap "Since 2026-10-20, 22 commits by four authors…" | Since 2026-10-28: **47 commits** (`git log --since=2026-10-28 -- scripts/`). Most-touched files: AGENT_LAUNCHER.md 17, tests/test_agents_launcher.py 13, agents_gui.ps1 13, agents.json 7. `grep -c launcher CHECKS.tsv` → 0. No ownership decision for the launcher found by my search (DAEDALUS STATUS/CHECKS, WILL_QUEUE) | **STALE** |

**Proposed Gap:** "Since 2026-10-28, 47 commits touched scripts/ (CATO 23, DAEDALUS 14, PROME 9, 1 unprefixed). CATO's desktop launcher set (agents.py, agents_gui.*, AGENT_LAUNCHER.md, agents.json, kimi_launcher.py, research_reader.*, *_launcher.ps1, tests/*launcher*) has no CHECKS.tsv row and no recorded ownership decision. No whole shared-tool revalidation claimed."

### Row 10: PROME/WILL_QUEUE.md (:14)

| Item | Measured | Verdict |
|---|---|---|
| Enforcing "def at :850, advisory, BOTH modes" | `def check_will_queue` at **:820**. Called via `guard(...)` at :1628 (inside `mode_boot`, :1584) and :1694 (inside `mode_closeout`, :1668). It records `_owed_sev()`, which is **ACTION at boot/refresh and ADVISE at closeout** (:105-107). BOOT.md:74 requires a disposition for every ACTION OWED line; it does not block rc. The W5 done-row leg was retired 2026-11-11 (:846-848) | **STALE** |
| Gap "22 rows PASS 2026-10-28 … 147,468 B (2.7× cap)" | `validate_all.py --only B3` → "✅ B3 WILL_QUEUE.md typing [PASS, structural] **7** queue row(s), 7 cols, ids unique". `wc -c` → **308,225 B = 9.5× budget, 5.7× cap**. READS declares only `summary` (:118), `scoped` (:119, DAEDALUS :309); no whole read | **STALE** |
| Notes "last commit 2026-10-28" | **dd532be97a 2026-11-30** | **STALE** |
| Provenance 090b2838 | resolves, 2026-07-30 | CURRENT |

**Proposed** Enforcing_mechanism: "prome_gate.py check_will_queue (boot: ACTION OWED; closeout: ADVISE): passed or due needed-by ISO dates on OPEN rows + reconcile stamp >2d; validate_all.py leg B3 types the table." State: keep `ENFORCED-advisory` (never rc-blocking). Gap: "none open: check_will_queue + B3 (7 rows PASS 2026-11-30). File 308,225 B (5.7× cap), declared summary/scoped only." Notes: "Operator-facing open-items ledger, single live copy; last commit 2026-11-30 (dd532be97a)."

### Row 11: FORGE/timing/ (:15): CURRENT

Banner `FORGE/timing/README.md:1` "FROZEN 2026-08-09 … do not cite as current". Root Key Directories row at `CLAUDE.md:66`. Last commit 67a36afa49 2026-08-30. `grep -rln "FORGE/timing"` over scripts/, PROME/tools/ and DAEDALUS/scripts → 0, so the Gap ("no check") holds. No change proposed.

### Row 12: KERNEL/ (:16)

| Item | Measured | Verdict |
|---|---|---|
| Owner | Root `CLAUDE.md:85` "**Gate C custody (PROME only).** PROME is the sole active acceptance custodian". Carve-out ④ (:82) = desk submission paths | CURRENT |
| Owner_provenance "Root CLAUDE.md carve-out ④ (…custody enumeration…)" | The custody enumeration sits in the separate custody paragraph (:85, "not a numbered carve-out", :78). custody-policy.json: substitute `writer_id: RED`, `registered_by: WILL` (last commit 7395352da0 2026-08-26). 9bbf9c041 resolves (2026-08-25) | STALE (cite) |
| Enforcing "212-test suite" | `cat KERNEL/tests/*.py \| grep -c "def test_"` → **220**, which also contradicts this row's own Notes (220). Suite not run. Tools present: git_policy_check.py, live_shadow.py, audit.py (+16 others) | STALE (count) |
| Gap (a) WQ-150 | **b46830e89f 2026-11-07** "WQ-150 re-key landed". `PROME/proposals/2026-11-07_wq651-RULED.md:5` "(2) apply WQ-150 as ruled 2026-09-01"; :96 "R7 is the WQ-150 ruling". Root ④ (:82) now keys on the dated non-DRAFT ruling, `authorized_by` Will, the ruled window, naming, and the custodian's close | **STALE (closed)** |
| Gap (b) + activations | Python check of all 10 `KERNEL/GATE_C_*ACTIVATION*_20*.json`: every one has `revoked_at` set, and the latest window_end is 2026-09-02T17:00Z. README.md:3 says "NO ACTIVATION CURRENTLY LIVE" | CURRENT |
| Notes "last KERNEL/ commit 2026-09-17 (becfe3516)" | **b46830e89f 2026-11-07** (touched GATE_C_C7_RUNBOOK.md) | **STALE** |

**Proposed** Owner_provenance: "Root CLAUDE.md § Gate C custody (PROME only) paragraph and carve-out ④ (desk submissions); custody-policy.json registers RED as dormant substitute custodian; Gate A spec Will-approved 2026-08-25 (9bbf9c041)." Enforcing_mechanism: "…audit.py additions-only/durable-results + KERNEL/tests (220 `def test_` by grep, not a suite run) + C-series reviewer gate (RED or DAEDALUS, never PROME)." Gap: "Between sittings, shadow/events immutability rests on root custody prose alone. 10 dated activations exist, all revoked; none live (KERNEL/README.md:3)." Notes: "KERNEL/README.md: NO ACTIVATION CURRENTLY LIVE; last KERNEL/ commit 2026-11-07 (b46830e89f). Mode GATE C shadow, NON-AUTHORITATIVE."

### Row 13: PROME/registry/READS.tsv (:17)

| Item | Measured | Verdict |
|---|---|---|
| Gap | `reads_check.py --fleet` rc 1: "631 row(s) · **22** desk(s) with declarations · **22** validly ATTESTED · **26** desk(s) with NO declaration". Fresh **3**: HOMER 11/25, PHAN 10/28, WALTER 11/29. **STALE 19**: AEOLUS 10/21, BOND 9/28, BROCK 10/02, CREED 9/30, CYPHER 10/23, DAEDALUS 11/12 (USER.md moved 11/27), FALCON 11/04, FERT 10/26, FLG 10/23, HANS 10/09, ISHM 10/26, NEXUS 9/29, OZK 10/28, PROME 11/11, RED 9/14, REGINALD 11/17, STUE 10/28, WAL 10/22, YURI 9/25. Not attested: 0. HOMER is declared (:722-731+), and `thesis/PREDICTIONS.tsv` is 50,753 B, declared `grep` at HOMER:CLAUDE.md-BOOT-8 | **STALE** |
| Mechanism | `read_cap_check.py:327` documents READS consumption | CURRENT |
| Notes evidence pin | `AGENTS/DAEDALUS/builds/l748_time_2026-10-20/RESULT.md` present. "re-date strict flip" UNVERIFIED (not traced) | CURRENT / UNVERIFIED |
| Info | 192,345 B; last commit ad86bdb2e9 2026-11-29 | info |

**Proposed Gap:** "2026-11-30 reads_check --fleet: 22 desks declared, all attested, only 3 fresh (HOMER, PHAN, WALTER); 19 stale incl. DAEDALUS and PROME; 26 desks undeclared. No freshness certification. Roster count reconciliation still owed by the declaration owner."

---

## (c) The three questions

### Q1. Shared load-bearing surfaces outside AGENTS/<NAME>/ with no row

| Surface | Exists / size / last commit | Owner per root CLAUDE.md / AGENTS.md | Mechanical reach (named) | Recommend |
|---|---|---|---|---|
| `AGENTS/SIGNALS.md` | yes · 16,365 B · 7fa8917b4a 2026-11-18 | Root `:80` carve-out ② names it as the shared-log class (authors commit their own rows; restructures excluded). **No owner named** in either file | `PROME/tools/spawn_list.py:196,234` classifies the path for commit scope only. No content or freshness check | **Row** (UNASSIGNED owner) |
| `FORUM/` | yes · 167 tracked files · 3d0f802a07 2026-10-24 | Root `:83` carve-out ⑤: authors commit their own posts; charters/rulings/README "stay with their existing owners" (unnamed). `FORUM/README.md:16`: session orchestrator (PROME unless stated) commits | `scripts/firetime_check.py` includes FORUM/ for citation resolution only. Nothing checks ⑤'s path limit | **Row** |
| `docs/GIT_WORKTREE_PROCEDURES.md` | yes · 7,059 B (21.7 %) · 6dd845f913 2026-11-24 | Root `:93/:95/:97/:99` make it a mandatory read before every commit, pull and closeout; root doc ⇒ PROME, Will-gated (`:87`, inferred) | `read_cap_check` meters bytes via READS whole row (DAEDALUS :324). No tool references the path | **Row** |
| `docs/CANON_PROVENANCE.md` | yes · 22,747 B (69.9 %) · a68a32d8ca 2026-11-16 | Root `:5` "reasons … live in docs/CANON_PROVENANCE.md (linked, never auto-loaded)"; owner inferred PROME, Will-gated | None found (0 tool refs, 0 READS rows) | Fold into a single `docs/` row with the line above (docs/AUTO_MEMORY.md 13,192 B, e39ee0a7e0 2026-08-21, also lives there) |
| `PROME/DOCKET.tsv` | yes · 2,792,009 B · dd532be97a 2026-11-30 | Root `:69` PROME/ coordinator state ⇒ PROME | validate_all B1 typing; `scripts/githooks/pre-commit:3,16-24` line-stability refusal (hooksPath = scripts/githooks on this box); per-desk `docket_owed.py`; prome_gate DOCKET checks | **Row** (same class as the WILL_QUEUE row; cross-desk consumer) |
| `PROME/GATES.tsv` | yes · 129,440 B · cc56b26e2b 2026-11-30 | Root `:69` ⇒ PROME | validate_all B2 typing; `PROME/tools/hooks/forge_validate.py` save hook (token/fired/review_by); prome_gate; `scripts/ledger_staleness.py` | **Row** |
| `USER.md` | yes · 13,968 B (42.9 %) · 9b05b19798 2026-11-27 | Root `:58` cites its ⚖️ blocks; no owner named; root doc ⇒ PROME, Will-gated (inferred; PROME edited it in b46830e89f) | `read_cap_check` via READS whole rows (PROME :106, DAEDALUS :304, WALTER :200, HANS :448, REGINALD :467, HOMER :724); referenced by reads_check, spawn_list, boot_reuse, scripts/agents.py | **Row** |
| `AGENTS/_NETWORK.md` | yes · 13,612 B (41.8 %) · b46830e89f 2026-11-07 | Root `:24` canonical topology, "_NETWORK.md wins"; `AGENTS.md:21,29`; `_NETWORK.md:231-235` owns itself (no desk named) | `read_cap_check` via one whole row (REGINALD :472). 0 tool refs; no agreement check | **Row** |

### Q2. Co-registration guard in render_directory.py

**Yes, still present, at `AGENTS/DAEDALUS/scripts/render_directory.py:296-305`:** comment :296 "every FLEET_MAP agent absent from ROSTER tables MUST be handled"; `fleet_only = set(fleet) - set(roster)` :297; SPECIAL_UNGRADED die :299-301; `unhandled = fleet_only - set(SPECIAL) - DROP` → `die("unhandled FLEET_MAP-only agent(s) …")` :302-305. The file has not changed since 572335d24e (2026-10-03), so the lines match the 10/28 finding.

### Q3. scripts/ commits since 2026-10-28 and CHECKS.tsv coverage of new files

`git log --since=2026-10-28 --format='%h %ad %s' -- scripts/` → **47 commits** (2026-10-29 … b8c52a245a 2026-11-29). By subject prefix: **CATO 23 · DAEDALUS 14 · PROME 9 · unprefixed 1**. The unprefixed one is 7c443f0b2c "scripts/githooks: commit-msg wraps…"; it touches a PROME acceptance file, so it is PROME by inference.

New files (`--diff-filter=A`; 0 deletions, 0 renames):

| File | Added | Is it a check? | CHECKS.tsv hits |
|---|---|---|---|
| scripts/sec_contact.py | 7b066f1cf3 11/04 DAEDALUS | No: SEC User-Agent library (no CLI) | 0 |
| scripts/test_sec_contact.py | same | Test of the library | 0 |
| scripts/tests/test_orch_log_grouped_inflight.py | 19f86d2a82 11/02 DAEDALUS | Test of orch_log.py (orch_log itself = validate_all A3) | 0 |
| scripts/tests/fixtures/orch_inflight_grouped_2026-11-02.md | ef3471c62c 11/02 CATO | Fixture | 0 |
| scripts/kimi_launcher.py | 5a6296c9ab 11/02 CATO | No: launcher | 0 |
| scripts/calendar_launcher.ps1 · decisions_launcher.ps1 · agents_gui_bootstrap.ps1 | e4510e9d38 10/31 · 50b5cb7aa4 10/30 · 844466d0fc 11/11 CATO | No: launchers | 0 |
| scripts/research_reader.py · .ps1 · research_sources.json | 5c17634e96 10/29 CATO | No: local reader server (`--serve`) | 0 |
| scripts/tests/test_research_reader.py · probe_launcher_single_instance.py · fixtures/launcher_open_export_v1.json | 10/29-11/11 CATO | Tests/probe/fixture of the launcher | 0 |

**Uncovered checks: none.** No new file in the window is a state check. The 0-hit files are launchers, a library, and tests or fixtures. Separately, `PROME/tools/hooks/forge_validate.py` (a save-time check, outside scripts/) has no CHECKS.tsv row of its own (CHECKS.tsv:59 names it only in passing).

---

## (d) Not checked / limits

| Item | Why |
|---|---|
| Row 1 FORGE 7/30 ruling text; row 3 "n=6 orphan day" ratification; row 13 "8/31 five perimeter rulings" | History provenance, not re-located; ownership corroborated from root text only. |
| Whether PROME closed sweep #4 P4-01 on record | Only the live HEARTBEAT text was grepped; DOCKET/WILL_QUEUE disposition not traced. UNVERIFIED. |
| forge_validate.py firing in practice | Hook wiring and `positions_from_forge.py --selftest` (PASS) were verified. The hook itself was not invoked, since it reads stdin JSON from a live edit. |
| KERNEL suite, walter_doctor, prome_gate | Not run. prome_gate boot advances BOARD state; walter_doctor is WALTER's instrument; the KERNEL suite is excluded by the no-test-suite limit. |
| CHECKS.tsv per-row wiring beyond Q3 names | Not re-verified. |
| "Nothing cites FORGE/timing as current" | No fleet-wide citation scan. |
| Root CLAUDE.md internal consistency | Checker absence based on grep of three tool dirs only. |
| READS "re-date strict flip" | Not traced. UNVERIFIED. |
| Dirty tree | None of the 13 surfaces were dirty at read time except BOARD/ (WALTER live, then committed dec1c0596c); counts are taken from one post-commit snapshot. `scripts/brief_pin_check.py` and `AGENTS/DAEDALUS/scripts/tests/test_fleet_view.py` are modified and were ignored as instructed. |
