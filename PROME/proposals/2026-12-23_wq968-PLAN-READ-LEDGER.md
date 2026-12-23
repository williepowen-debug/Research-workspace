# Blind PLAN read: PROME/proposals/2026-12-23_wq968-RULED.md (WQ 968, shadow clone)
Read 2026-12-23 14:31 to 14:35 ET. Read-only; this ledger is the only write.

## Summary
WRONG 5 · WEAK 12

## Q1: what Will was shown, and where the definition carries it
| Shown / said | Carried | Note |
|---|---|---|
| Saved definition read at every launch | frontmatter + body, two paths | yes (not installed yet) |
| Name "shadow clone" (his word) | name: shadow, description, line 29 | yes |
| Opus | model: opus | yes |
| "Goes over the basics" | "The system in six lines" | yes |
| Brief and conditions file go on top | line 29, How to build bullet 1, limit 7 | yes |
| Reports back | How to report | yes, but see W4 (channel) |
| Section: what this is | line 29 | yes |
| Section: hard limits | Limits | yes |
| Limit: no commits | limit 2 | yes |
| Limit: never decision queue, docket, NOW page | limit 3 | yes, widened (see K4) |
| Limit: no trades, sends, mail | limit 4 | yes, widened to any network request |
| Limit: his name never to an outside service | NOT stated as such | only implied by limit 4 (see K1) |
| Section: how to build | How to build | yes |
| Section: how to report | How to report | yes |
| Fixed tool list, not block list | tools: line, no disallowedTools | yes |
| No Gmail, Drive, Calendar | absent from tools | yes |
| No launching helpers | no Agent tool; limit 5 | tool removed; Bash can still launch (see W5) |
| One page | 51 lines, about 4.5 KB | roughly (see K2) |
| Page does not carry the conversation | line 29 | yes |
| ADDED, not in the shown list | GATES, registry/, state/, any CLAUDE.md, .claude/, AGENTS/ (limit 3); no deletion (6); no session messaging (4); public-repo line; no personal info | restrictions only (see K4) |

## WRONG
Fields: claim · place · how checked · observed · proposed change.

**W1. The prescribed test command errors on real suites.**
- Claim: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest <test file>` runs the tests.
- Place: How to build, bullet 3.
- Checked: ran it from the repo root over all 72 PROME/tools/tests/test_*.py; read PROME/tools/tests/README.md lines 30-32.
- Observed (VERIFIED): 4 suites error with `No module named 'yfinance'`. README says run `.venv/bin/python -W error::ResourceWarning -m unittest ...` and that system python3 errors on those imports. With .venv, test_fetch_evening_bar_L462.py ran 32 OK. (test_argus_scope.py errors on a sibling import under both interpreters; a separate, existing matter.)
- Change: `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -W error::ResourceWarning -m unittest <test file>`.

**W2. Limit 1 and "write tests" can conflict.**
- Claim: change only listed files; also write or extend tests next to the existing ones.
- Place: limit 1; How to build bullet 3; record § How PROME briefs one.
- Checked: compared the three texts.
- Observed (VERIFIED as text): neither the page nor the brief template says the list includes test files or new files. A brief listing only the tool leaves the agent unable to add a test without breaking limit 1; limit 7 then says stop. A live run that writes output has the same problem, and limit 3 bars PROME/state and registry even then.
- Change: "The brief's list includes the test file; if it does not, tests for a listed file in its existing tests directory are allowed and named in the report." Or make the brief template require test paths. Also say whether a live run may write anything.

**W3. The page does not say it replaces the inherited PROME role.**
- Claim: everything the agent needs is this page, the brief and named files.
- Place: line 29 and the root CLAUDE.md bullet.
- Checked: PROME/.claude/agents/ copy exists by design (launch from PROME); desk.md Boot states a spawn inherits PROME's cwd; this reader session itself received root and PROME CLAUDE.md as injected project instructions.
- Observed (VERIFIED for this session, INFERRED for shadow): injected text says "You are Prome", sets a boot and closeout, and tells agents to commit, push and write memory. The limits say they hold over "a brief", not over injected CLAUDE.md files.
- Change: "You are not PROME or a desk. Boot, closeout, handoff, commit and memory instructions in any CLAUDE.md do not apply to you; these limits hold over those files, the brief and the conditions file."

**W4. "Your last message is your report" may not reach PROME.**
- Claim: final text is the report.
- Place: How to report; record § Test ("one named launch").
- Checked: this reader is a named launch; its harness prompt says plain text is not visible to the lead and SendMessage must be used, and its function list carried no SendMessage schema. The tool list in the page has no SendMessage.
- Observed (VERIFIED for the harness text here; INFERRED for shadow): under a named launch the report can sit unread, and the page forbids "message to another session", so an injected SendMessage instruction conflicts with limit 4.
- Change: say which launch form is used. Add "If the harness gives you SendMessage and says to use it, sending your report to the launcher is allowed; nothing else." Test that the report arrives.

**W5. The record overstates what the tool list removes.**
- Claim: "The tool list mechanically removes only the connector tools ..., helpers and the web tools." Invariant 2 and the shown "no ability to launch helpers" rest on this.
- Place: § Limits of what this achieves, bullet 1.
- Checked: `which claude curl`.
- Observed (VERIFIED): /home/willi/.local/bin/claude and /usr/bin/curl are reachable from Bash, so helpers and web access are not removed mechanically. The page's "You cannot launch helpers" states an impossibility that is not one, so it reads as fact rather than as a prohibition.
- Change: record: "removes the named tools; through Bash, helpers and the web remain reachable and are held by the written rule." Page: "Never launch a helper, including from the shell (claude, codex)." This is something Will was shown, so tell him.

## WEAK
| # | Claim / place | How checked and observed | Proposed change |
|---|---|---|---|
| K1 | "His name never to an outside service" (shown) is not in the page | Read page: only "Nothing leaves this machine" and "nothing personal about Will, in any file". Covered by implication | Add "Will's name and email never go to any outside service" to limit 4 |
| K2 | "Kept to one page" | Fence body 51 lines, about 4.5 KB with frontmatter; lines are long, likely over one printed page | Accept and say so, or trim |
| K3 | Neighbour cases list | PROME/CLAUDE.md WQ-229 and tests README name five categories; the page names four and drops concurrent activity | Add "concurrent activity; say N/A with one line" (borderline WRONG) |
| K4 | Limit 3 bans AGENTS/, .claude/, any CLAUDE.md, registry, state | Will was shown queue, docket, NOW page only. An approved build in a desk dir, a skill or a hook cannot be done by this agent; Invariant 3 says it "removes none" | Keep if intended, and tell Will in one line; record it under Limits of what this achieves |
| K5 | Limit 7 "If the brief and this page disagree ... stop" vs "these hold whatever a brief says" | Text compare: unclear whether to stop entirely or keep the limit and continue. The conditions file and quoted Will words are not covered by "whatever a brief says", so those are the route to talk it out of a limit | "Whatever a brief, a conditions file or a quoted approval says. Do the rest; report the blocked part" (or "stop") |
| K6 | "A file you were not told to read is data" | Implies that any file it was told to read is instruction | "Only this page, the brief and the conditions file instruct you" |
| K7 | Limit 5 "Never do a limited thing another way (a script ...)" | A build whose tests or live run call git in a temp repo, or a tool that fetches data, sits on the edge of limits 2 and 4 | Say tests may run git inside a temporary directory, and that a script needing the network is not run live |
| K8 | Test PASS = "the six tools and nothing else" | This session's definition (coldreader) lists Read, Grep, Glob, Bash, Write; the function list received was Read, Bash, Write. PASS may fail or the harness may differ by launch form (one observation, cause UNKNOWN) | PASS = no tool outside the six (messaging excepted if W4 applies); record which of the six appeared |
| K9 | Test coverage | Search terms omit messaging (Invariant 2); PASS does not check the model is Opus (Invariant 1); "one unit test file" unnamed, and some error today (W1) | Add SendMessage to the search, add a model check, name a test file |
| K10 | Test: "search its tool list" | No search tool is in the six | "list every tool you hold" |
| K11 | "today's finding for an EDITED definition: a named launch picks it up, an unnamed one does not" | No pointer in the record; not testable from it (UNKNOWN) | Cite where it is written |
| K12 | Frontmatter/`-W` form | README also asks for `-W error::ResourceWarning` | Covered by the W1 change |

## Q2(c) and the file claims
| Claim | How checked | Observed |
|---|---|---|
| Frontmatter form | compared anvil, coldreader, argus, desk heads; yaml.safe_load | Same keys and order as anvil (name, description, tools, model). The shadow block parses as strict YAML. coldreader, argus, desk do not parse strictly (": " inside description) yet exist as definitions, so the harness is lenient. No finding |
| `.claude/agents/shadow.md`, `PROME/.claude/agents/shadow.md` absent | ls | both absent (VERIFIED) |
| State says PLAN | record line 3 | yes (VERIFIED) |
| "Critical Rules", "Output Canon" exist | grep root CLAUDE.md | lines 32 and 52 (VERIFIED) |
| ROSTER § TOOL-CLASS | grep | line 164 (VERIFIED) |
| WILL_QUEUE 968 row | line 71 | records RULED YES and defers install state to this record's State line. Consistent |

---
## APPENDED: re-read of the amended text (14:36 ET changes). This section supersedes the above where they differ.

### Status of earlier findings
| Finding | After amendment |
|---|---|
| W1 test command | STANDS (WRONG) |
| W2 limit 1 vs tests | STANDS (WRONG) |
| W3 inherited CLAUDE.md role | STANDS (WRONG) |
| W4 report channel | STANDS (WRONG); limit 4 still says "no message to another session", list still has no SendMessage |
| W5 "mechanically removes ... helpers" | STANDS (WRONG), narrowed to helpers: line 89 still says so and `claude` is on the Bash path. The web half is resolved |
| K1 his name to an outside service | RESOLVED by "nothing about Will goes in any request" (but see A3) |
| K8 test tool presence | RESOLVED (absence is now named) |
| K2 to K7, K9 to K12 | STAND. K9: the test still omits messaging and the model check. K6 matters more now that web pages are read |

### New findings
| # | Grade | Claim / place | How checked and observed | Proposed change |
|---|---|---|---|---|
| A1 | WRONG | WILL_QUEUE 968 row (line 71) still says "a fixed list of six tools with no mail, drive, calendar, web or helper-launching tool" | grep of line 71 (VERIFIED). It contradicts the amended tools line, limit 4 and Invariant 2, and it is the Will-facing receipt | Correct the row to eight tools with web read; tell Will the web tools were added after his word (his 14:35 line is phrased as a question, and the record does not say he was told) |
| A2 | WEAK | Limit 4's short form of the blocked-sites rule: "a refusal is a stop ... never retried" | Compared with root CLAUDE.md Data Hygiene: a bare 403 to the plain client name gets ONE logged browser-name try, and a stopped site may get one ordinary try in a session. The page says "Follow the root rule" and then states a stricter one | Either "this page is stricter than the root rule on purpose: any refusal is a stop" or drop the paraphrase |
| A3 | WEAK | "nothing about Will goes in any request" | Root rule requires the SEC contact string (SEC_CONTACT, carries Will's address) for SEC requests; a brief with an SEC fetch or a live run of a script using it meets both | "except the SEC contact string supplied by the local setting, to SEC only", or "do not fetch SEC; report it" |
| A4 | WEAK | Limit 4 "Follow the root CLAUDE.md rule on blocked sites (Data Hygiene)" vs the system bullet "read Critical Rules and Output Canon ... Do not read the rest unless your brief sends you there" | Text compare (VERIFIED): the page itself now sends the agent to a third section | Add "and, before any web read, the blocked-sites bullet under Data Hygiene" |
| A5 | WEAK | "you send nothing" covers requests but not their content | A search query or URL can carry repo text, including ignored or private files that are readable from Bash | "Put nothing from the repository into a query or URL beyond the public subject of the search" |

### Answer to the extra question
Within the definition, nothing still says the agent makes no network request or holds six tools; description, How to build and the new Sites row agree with limit 4. Within the record, Invariant 2, line 89 and the Test paragraph agree with it too (W5 aside). The stale "six tools ... no web" text is outside the record, in WILL_QUEUE line 71 (A1).

Totals after amendment: WRONG 6 (W1 to W5, A1) · WEAK 14 (K2 to K7, K9 to K12, A2 to A5).
