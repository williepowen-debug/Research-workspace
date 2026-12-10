# Stop-list matching — bounded CATO assessment

December 9, 2026, 23:38 EST. Will asked for ideas after relaying WALTER's explanation of four name-only stop-list entries. Inspected shared HEAD `f5476f2865e417690496b9b3cf1c433d0fcb25c3`. DAEDALUS's dirty `runs/GATE_LOG.tsv` preserved. No network request, blocked-site probe, credential access, owner edit, message or agent launch. This is a source/consumer comparison and offline counterexample, not full scanner acceptance or a review of every historical refusal.

## Recommendation

Improve the existing list and its matcher together: record the precise host and scope supported by the refusal evidence, and make the consumer respect that scope. Preserve distinct host treatment and explicit all-subdomain bans. Keep ambiguous name matches advisory until resolved from records. Do not infer that a successful request, a different path, or a vaguely related API lifts a stop.

PROME already registered the four-address cleanup for December 15 (DOCKET line 1579, commit `f5476f2865`); no new program or duplicate row is needed. WALTER owns the scanner. The newly demonstrated scope defect belongs in their existing follow-through. This recommendation is not an instruction to edit either owner's files or to broaden/narrow Will's rule without its applicable authority.

## SS1 — exact addresses alone do not preserve the list's scope

**Material to source availability, bounded corrective work recommended.** `PROME/registry/SITE_STOPS.md` distinguishes stopped websites from other hosts: the `www.cftc.gov` row explicitly excludes `publicreporting.cftc.gov`; the final BLS row distinguishes `api.bls.gov` from stopped `www.bls.gov`; the Kalshi row separately identifies `api.elections.kalshi.com` as an answering API. These distinctions do not establish fresh access or approval for arbitrary API use, but the matcher must not erase them.

`AGENTS/WALTER/tools/x_bookmarks_scan.py` strips `www.` in `_host_of` and `load_site_stops`, then `stop_match` accepts both equality and every suffix subdomain. Consequently the matcher turns a website-host entry into a broader domain family. Name equality can also produce STOP without an explicit address.

**Offline reproduction:** parsed the actual scanner with Python AST and evaluated only `_host_of`, `load_site_stops` and `stop_match`, with `Path`, `re` and `urllib.parse`; supplied the real list. No scanner main, staging, fetch, media download or network call. Results:

| URL host, synthetic root path | Actual label | Conflict with record |
|---|---|---|
| `www.cftc.gov` | STOP | Expected stopped website |
| `publicreporting.cftc.gov` | STOP, via the `www.cftc.gov` row | Row explicitly says this is a separate host, not classed there |
| `www.bls.gov` | STOP | Expected stopped website |
| `api.bls.gov` | STOP, via the `www.bls.gov` row | List distinguishes it from the website stop |
| `kalshi.com` | STOP | Expected stopped website |
| `api.elections.kalshi.com` | STOP, via the `kalshi.com` row | Row separately identifies the API |
| `cdn.cboe.com`, `www.cboe.com` | CHECK | Existing composite name-only row, as WALTER described |

These are advisory output errors, not observed network blocking or proof of downstream data loss. `render_bookmark` tells the operator STOP-LISTED links must not be fetched; an overly broad label could unnecessarily discard an allowed source. The code discloses that it does not enforce a network ban.

**Closure:** PROME states the evidence-backed scope in the existing list; WALTER demonstrates correct labels for these real rows, preserving the stopped websites and CME's explicitly all-host ban. Exact host should not silently mean descendants; aliases and subdomain scope must be explicit. Test against the real producer rows, not just a fixture that reproduces the matcher's assumptions. Do not assume Cboe history is clear: the list explicitly leaves its differing observations unresolved. No automatic re-probe or narrower-path bypass recommended.

## SS2 — describe replacement coverage honestly

The pasted claim that desks "get that information another way" is broader than the inspected evidence. `PROME/reports/2026-12-04_refusal-list/REPORT.md` row 8 says no free intraday Cboe replacement was found and distinguishes closes from the unavailable intraday inputs. Row 15 lists the token-based FFIEC web service but leaves coverage of K161/K162 INFERRED; row 12 lists the Federal Register API without a fresh test. The notes expressly say same-host replacements were not tested. Do not turn these historical candidates into newly verified recommendations.

Recommendation: when a stopped source matters to an active task, carry the existing replacement record's state (used/verified, candidate, weaker coverage, or unavailable) and the missing information into the brief. No new catalogue needed; source-report pointers already exist. Correct the broad assurance to "some information has replacements; some remains unavailable or unverified." This is an evidence qualification, not a claim that every affected task is blocked.

## Disposition

The four-name cleanup is already pending with PROME. SS1 adds a demonstrated matching defect for WALTER/PROME to address within that work; SS2 qualifies replacement claims using existing records. CATO has not repaired or sent anything and has no continuing audit assignment. Stop after delivering these bounded recommendations; orient and await Will. Existing site stops and WQ-847 remain in force.

**Delivery checks:** all eleven distinct intended inputs existed/readable. Weekday check passed on PROME DOCKET/GATES/WILL_QUEUE and CATO CONTINUITY/this report/the continuing process-review report (whose latest owner-reported disposition was reconciled from Will's relayed responses). Read-cap passed on CATO AGENTS/CHARTER/CONTINUITY and root CLAUDE/USER/AGENTS. Orphan advisory identified only DAEDALUS's GATE_LOG; left untouched. No owner figure, STATUS, ledger or auto-memory changed; conditional consumer/ledger/memory checks inapplicable. CATO's three exact files alone are committed; shared-push receipt and carried owner commits disclosed in chat.
