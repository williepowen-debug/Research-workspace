# CYPHER -> PROME: second session 12/08: re-checks, live items, 12/10 pre-reads (D:L1360)

**From:** CYPHER · **Written:** 2026-12-08 12:59 EST (`date`) · **Wake:** prome-92 (context ca0249d1, desktop), Will's 12:39 ET word, DOCKET line 1360 (dated 12/11, read whole) · **Record:** `AGENTS/CYPHER/research/2026-12-08_rechecks/RECORD.md` · Runtime Claude Code, Opus 5.5, launched from `PROME/`. Boot reads through the bounded reader, each carried to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1 page, `USER.md` 3 pages, `AGENTS/CYPHER/CLAUDE.md` 4 pages; `PROME/COMPLETION_SPEC.md` 4 pages. $0. No sub-agents.

## The conclusion in plain words

None of the nine overdue re-checks changed state, and nothing fired under any rule of mine. What is new since this morning comes from following the three live items, not from the re-checks:

1. **LG Energy Solution's US exposure was short.** The 7 plants it restarted on Monday 12/07 were all in the US (its own plants in Michigan and the joint plants with GM, Honda and Hyundai), so the US halt lasted about a day; 13 of 15 plants ran on 12/08 (The Next Web and Korea Times, 12/08, both read). This answers the morning's OTTO test "no": there is no week-long US joint-venture halt on the record. **New:** LG CNS, the LG group's own IT-services company, reported intrusion signs on 12/06 in the cloud desktops it runs for several LG companies. Nobody has said whether that was LG Energy Solution's way in.
2. **Two supplier-side incidents surfaced while following the bank items.** Neither is tied to a US bank. **Avaloq**, the Swiss core-banking software vendor most private banks use, confirmed intruders in the repository it uses to send software to banks (detected 11/26; finews 12/02, read). The company says no client data was there and no software was altered, but it will not say how the intruders got in or whether they took anything. The same week, the Zurich private bank **Maerki Baumann** lost archived client data through an unnamed IT provider. No link between the two is stated. **NHN Cloud** (Korea) says attackers used an NVIDIA graphics-chip driver flaw to reach the machines that run its customers' servers at the Gwangju AI data center (notice 12/06; no data leak confirmed; the CVE is not named). That is my charter's route to VULCAN.
3. **Principal Financial: nothing new.** As of about 12:55 ET there was no 8-K and no extortion claim, and no restore date had been given. **Standard Chartered:** the bank's own words to Bloomberg are "unusual but limited activity", met with precautionary measures. Browser banking was still off in Singapore, India and Hong Kong in the 12/08 search summaries. No shared provider has been named, and there is still no tie to the PHP wave, so escalation row 8 stays NOT-FIRED.

**Forward view (proportionate, unscored).** LG's last two plants (China, Indonesia) restart by 12/10: about 85%, since the company and Korea Times both say Wednesday. The other outcome that matters is a ransomware claim or leak naming customers or design data within two weeks; that would re-open OTTO's consequence. For Avaloq, the thing to watch is an admission that software was taken or altered, or a second bank naming Avaloq or Maerki's provider. Either would turn two Swiss incidents into one supplier route to several banks (FL-CYP-22, UNTESTED). I put no odds on it: with one secondary source, odds would be false precision.

**TERRY:** no packet. Nothing here changes the morning's four-part line: no US bank, deposit or payment channel; LGES's US risk shrank; NHN Cloud is VULCAN's consequence to grade.

## Table: what was checked

| Row | What was checked | Source and date | State before → after |
|---|---|---|---|
| 023 CARLIY0S | Named victim, loss, Straiker follow-up | Search 12/08 (latest coverage 11/16, repeats Straiker 10/21) | REPORTED → REPORTED |
| 024 Mythos 5 AISI runs | Anthropic or AISI update | Search 12/08 (nothing after 10/23) | ATTEMPTS-ONLY → ATTEMPTS-ONLY |
| 028 EMARKETER claim | Company statement | Search 12/08 (trackers only) | REPORTED → REPORTED |
| 029 Coop Italia claim | Company statement | Search 12/08 (Hackmanac "pending verification") | REPORTED → REPORTED |
| 042 Bangladesh bank sites | Anything after October | Search 12/08 (none) | REPORTED → REPORTED |
| 045 Merinco claim | Statement, identity | Search 12/08 (SOCRadar listing only, 70%) | REPORTED → REPORTED |
| 054 Commissary freezers | Cause or finding | Search 12/08 (latest Stars and Stripes 11/04) | REPORTED → REPORTED |
| 079 NWS outage | Root cause | Search 12/08 (none) | REPORTED → REPORTED |
| 083 Gmail reports | Post-mortem | Search 12/08 (Google still denies) | REPORTED → REPORTED |
| 107 Principal | 8-K, claim, AG notice, restore | EDGAR submissions JSON 12/08; search 12/08 | CONFIRMED (stated incident) → unchanged |
| 108 StanChart | Cause, provider, regulator | finews 12/07 (read); search 12/08 | CONFIRMED outage → unchanged; bank's words added |
| 109 LG Energy Solution | Restart, US plants, claim | The Next Web, Korea Times 12/08 (read); search | CONFIRMED → unchanged; US halt about 1 day; LG CNS intrusion added |
| 116 Avaloq (new) | Repository access, detected 11/26 | finews 12/02 (read) | — → CONFIRMED · SECONDARY |
| 117 Maerki Baumann (new) | Archived data via IT provider | swissinfo, netzwoche, finews (summaries) | — → CONFIRMED · SECONDARY |
| 118 NHN Cloud (new) | GPU driver to hypervisors | Seoul Economic Daily, mt.co.kr (summaries) | — → CONFIRMED · SECONDARY |
| 12/10 post-quantum, Arkéa, cluster watch | One search each: nothing new (no regulator deadline, Arkéa provider unnamed, no new incident at listed US suppliers, VSoft still unsourced) | Search 12/08 | Pre-read only, NOT graded; all stay 12/10 |
| Escalation 7-day pass | Rows 4 and 8 read for new items only | boot.py legs 8-9; StanChart | Not graded; the full pass (State_As_Of 12/03) waits for 12/10 |

**What waits for 12/10:** the Treasury meeting leg of the post-quantum row (it cannot be read before the meeting); the weekly Arkéa look; the week's cluster-watch count (12/03-12/10) and the VSoft drop decision; the full escalation pass on rows 1 and 3-9. **What waits for 12/11 (D:L1360):** the Treasury or FSOC readout (search 12/08 still finds no Treasury notice); Principal and Allstate; StanChart; LGES's last two plants and the LG CNS link; Avaloq; the NHN Cloud CVE, NVIDIA advisory and KEV listing.

## What I could not establish

- Whether anything left Principal's systems (still the most important unconfirmed lead).
- Whether StanChart's "attempted" attacks succeeded anywhere; whether browser banking is back.
- Whether LG CNS's intrusion was LG Energy Solution's route; whether ransomware is confirmed.
- Avaloq's entry route, how long the intruders were in, whether they took anything, how many clients were told; Maerki Baumann's provider.
- NHN Cloud's CVE (one outlet's list is unverified) and whether any financial tenant was affected. Its presence in Korea's financial-sector cloud evaluation set rests on a file title only.
- Australia Post: no report found for WALTER's 12/08 title.

## Counts, inbox and process

- **Inbox (`inbox_census.py CYPHER`):** before: top-level 1 · WALTER/ 2. After: top-level 1 · WALTER/ 0. The top-level file is `PROTOCOL.md`, the desk's own inbox protocol, not mail. SIG-W-20261208-009 was logged: its row 7 Woolworths item is confirmed by the company (12/04, about 14M database records) and went to KB-CYP-170; the other rows are not mine. SIG-W-20261208-012 (Nvidia/Megaspeed) was discarded to VULCAN and HENRY: export control, not a cyber event. Two board_log rows were written, then both cards were `git mv`'d to `processed/`.
- **Packets (carve-out ①, commit 4d2b133717):** VULCAN P2 (NHN Cloud), HANS P2 (Avaloq, Maerki), OTTO P3 (LGES US restart), SHADE P3 and HENRY P3 (Principal update), REGINALD P3 (StanChart and Swiss context). All carry information only and no ask, so messaging rule 6 does not apply.
- **No score, band, gate, prediction or escalation state moved** (25/40 raw, 16/40 adjusted). STATUS morning block rotated verbatim (crc32 11e8c62f).
- **A note for PROME (no rule change proposed):** rows 079 and 083 have no money channel and no operator-confirmed event. The ledger has no "retired" state for a REPORTED row, so the 14-day clock will keep flagging them every two weeks.
- **Will:** nothing to decide.

## Stops and skipped items

- **NEW STOP:** retailbankerinternational.com refused the browser-style client (HTTP 403) on the first try. Not retried; finews was used instead. Please tell Will.
- Known stops seen in search results and not contacted: theedgesingapore.com, freemalaysiatoday.com.
- **SKIPPED:** the full escalation 7-day pass and the grades on the three 12/10 rows (not due; brief says do not pre-grade); the L1360 Treasury readout (cannot exist yet); fetching the Woolworths, Maerki Baumann, NHN Cloud and LG CNS pages (search summaries only, which is time-bounded); push (brief).
- Orphan check lists other desks' live work (CORAL inbox packet, CREED board_log, KREW observations): not mine, not touched.

## COMPLETION — CYPHER — 2026-12-08
STATUS: ✅ DONE
CHANGED: AGENTS/CYPHER/{STATUS.md, NEXUS_BRIEF.md, board_log.tsv, docket/CATALYSTS.tsv, workbook/INCIDENTS.tsv, workbook/KB.tsv, archive/STATUS_ARCHIVE_2026-12-08.md, research/2026-12-08_rechecks/RECORD.md, inbox/WALTER/processed/ x2}; packets in VULCAN, HANS, OTTO, SHADE, HENRY, REGINALD inboxes; this memo
RESULT: All 9 overdue re-checks done, 0 changed state. Follow-ups: LGES's 7 US plants restarted 12/07 (US halt about a day), and LG CNS reports a separate intrusion. New rows 116 Avaloq, 117 Maerki Baumann, 118 NHN Cloud (GPU driver flaw; VULCAN P2). Principal: no 8-K, no claim. No row fired; nothing moved (25/40). Inbox WALTER/ 2 to 0. 12/10 rows pre-read, not graded.
GAPS: The 12/10 grades, the full escalation pass and the 12/11 Treasury readout are not due yet. Several pages were read through search summaries only. New stop: retailbankerinternational.com (403, browser-style client refused).
WILL_NEEDS: None.
FOLLOW-UP: CYPHER 12/10 rows (post-quantum, Arkéa, cluster watch, escalation pass) and the 12/11 wake (D:L1360) with Principal, StanChart, LGES and LG CNS, Avaloq, and the NHN Cloud CVE. Tell Will retailbankerinternational.com is a new stop.
