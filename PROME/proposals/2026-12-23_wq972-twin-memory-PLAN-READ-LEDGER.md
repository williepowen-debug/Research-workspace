COUNTS: 5 ❌, 6 ⚠️, 7 ✓. Verdict: do not install as written; J4/J6 can be broken (memory seed, desk inbox), J5 has a wording gap, M3 contradicts part 1, and the price time cannot be obtained with the allowed commands.

Artifact: /home/willi/Research-workspace/PROME/proposals/2026-12-23_wq972-twin-memory-RULED.md (line numbers below). Fields: claim | quoted sentence | how checked | observed | smallest fix.

## ❌

| # | Claim | Sentence | How checked | Observed | Smallest wording change |
|---|---|---|---|---|---|
| X1 | The seed puts TERRY's candidates and verdicts into twin memory (J6, J4, M2 purpose) | L94 "seeds each `MEMORY.md` with one entry for case 1, marked as written by PROME from the twin's page and TERRY's memo" | Read PROME/inbox/processed/2026-12-23_from-TERRY_twin-trial-case-1.md; compared J4 (L28), L56 | Memo holds TERRY's list, verdicts, strikes, expiries, bid/ask and entry price ("FXI Feb-19-2027 30 put", "$0.45 or less"). The twin must read MEMORY.md whole (L52); the trial compares against a list "made without you" (L56) | "seeds each MEMORY.md with one entry written by PROME from the twin's page only; nothing from TERRY's memo, and no structure, strike, expiry or price." |
| X2 | A twin may open TERRY's own packets inside the desk folder (J6) | L53 "The desk's own folder, `AGENTS/<DESK>/`: ... Follow the evidence as deep as it goes." and L56 "You open nothing else outside those places: no other file under `AGENTS/TERRY/`" | find AGENTS/SAM AGENTS/ZHAO -iname '*from-TERRY*' | AGENTS/SAM/inbox/processed/2026-08-03_from-TERRY_fxy-card-BUILT-... and 2026-08-04_from-TERRY_RULED-... exist, inside the desk folder, allowed by the letter | Add to item 3: "Open no file whose name contains `from-TERRY`, anywhere." |
| X3 | An energy instrument can be named without a ticker (J5) | L82 "Name no energy ticker anywhere on the page, in your memory or in your final message" vs L29 "no energy instrument is named" | Compared the two; the ticker-and-direction ban at L82 sentence 3 applies only when the best expression is energy | An alternative or memory line "the Utilities Select Sector fund lost because..." obeys the text and breaks J5. M2-M5 memory requires "each instrument you looked at" (L72) | "Name no energy instrument, by ticker or by name, anywhere ... ; an energy alternative is written only as 'energy (rail)'." |
| X4 | M3 contradicts the required parts | L62 "Leave out of the rest of the page what that packet already said, except what part 2 needs." vs L63 "**The finding**, in two sentences, with its file and date." (also L65, L66) | ls TERRY inbox/processed: newest ZHAO packet is 2026-12-23_from-ZHAO_china-credit-spread-orange-vanke-export-bill.md, the case 1 finding itself | When the packet carried the finding, one twin omits parts 1, 3 evidence and 4 kill lines, another keeps them | "Do not repeat that packet's background; parts 1 to 6 are always written, briefly where the packet already said it." |
| X5 | Time cannot be obtained with the allowed commands | L81 "a price you cite is from that tool, in this session, with the time you ran it" vs L76 "The shell is for reading files and for the price tool. The price tool is ... and no other command" | Read L51, L76, L81; case 1 SAM page: "It prints a date, no quote time" | `date` is neither file reading nor the price tool; the dated entry and SUPERSEDED <date> need it too. (boot_read.py at L51 is file reading, acceptable) | "The shell is for reading files (boot_read.py included), for `date`, and for the price tool." |

## ⚠️

| # | Claim | Sentence | How checked | Observed | Smallest wording change |
|---|---|---|---|---|---|
| W1 | "Last packet to TERRY" is not defined | L54 "files whose name contains `from-<DESK>` under `AGENTS/<DESK>/outbox/` or under `AGENTS/TERRY/inbox/`"; L62 | Listed both | ZHAO outbox from-ZHAO files include ones not addressed to TERRY (to-SAM-HAWK-VULCAN, 12/23); TERRY inbox names carry no "to-TERRY"; SAM outbox has no from-SAM names at all (only to-TERRY-PROME) | "Packets to TERRY are those in AGENTS/TERRY/inbox/ (processed/ included) named from-<DESK>, and outbox files naming both; the last is the newest by file date. If none, write 'no earlier packet'." |
| W2 | Desk text can carry TERRY's ideas | L56 "If the desk's files mention an instrument TERRY listed, say so on the page." | grep of SAM/ZHAO packets and NEXUS_BRIEF | SAM 12/22 packet names LOOK-FXY-JAN58C-DEC16 and its terms. Allowed by J6; independence is partial. A twin also cannot know TERRY's list except as desk files state it | Record it in the trial record; no text change needed |
| W3 | Quoting the desk collides with word and number bans | L64 "in its own words" vs L80 "never the words buy, sell, long or short" and L29/L82 | SAM packets use "yen longs", "long yen"; SAM manual lists BZ=F | Two twins will quote differently | "The bans cover your own words; a desk quotation may keep long/short, never an energy ticker, strike or price to trade at." |
| W4 | Memory number ban reads two ways | L72 "name no structure, strike, expiry, size or price to trade at" | Compared J4 L28 | "to trade at" can be read to cover all five, letting a desk's or TERRY's strike be stored as history | "name no structure, strike, expiry, size, entry price, stop or target at all." |
| W5 | J3's "never DESK SAYS" is not in the definition | L27 "a memory line is never cited as DESK SAYS" vs L52 | Read definition | Only "not evidence ... read the desk's current file again" is stated | Add to L52: "Never mark a memory line DESK SAYS." |
| W6 | J2 omits the price tool's writes | L26 "It writes exactly two files" | Read fetch.py (audit log, .cache) | Definition L76 excepts it; invariant does not | Add "apart from the price tool's cache and log" |

## ✓

| # | Claim | Sentence | How checked | Observed | Fix |
|---|---|---|---|---|---|
| K1 | Files named from-ZHAO / from-SAM in TERRY inbox are desk-written | L54 | Listed 37 files, read headers/grep for TERRY annotations; via-PROME one opened | Desk-authored ("via-PROME" is ZHAO's text routed by PROME); no TERRY appends found by pattern (not every file read whole) | none |
| K2 | Editing a desk file is barred | L76 "Never edit, move or delete any other file." | Edit added to tools | Holds in text (tool grant does not enforce) | none |
| K3 | J1, J7: no seat, Opus, no mail/helpers/web | L40, L76 | Frontmatter | Holds; no Agent or web tool | none |
| K4 | TERRY's memo and PROME/inbox are closed to the twin | L56 "no `PROME/inbox/`" | Read | Holds (but see X1) | none |
| K5 | HEARTBEAT removed consistently | L56 | Compared v1 L12 | No remaining sentence needs it | none |
| K6 | SUPERSEDED mark vs no rewrite | L72 "Earlier entries are not rewritten." | Read | Compatible: a prefix only | none |
| K7 | Other kept v1 sentences vs M1, M5 | L77-L79 | Diff with installed twin.md | Fixed first line, tool command and current-text clauses do not conflict | none |
