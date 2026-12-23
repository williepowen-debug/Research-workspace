COUNTS: 8 ❌ · 10 ⚠️ · 8 ✓. Verdict: do not install either text as written; I3, I4, I5 and I6 can be broken within the letter, and one alert-list item cannot be produced.

Artifact: PROME/proposals/2026-12-23_wq972-973-PROPOSAL.md. Line numbers are its own. Fields: claim | place (quoted) | how checked | observed | smallest fix.

## ❌

| # | Claim | Place | How checked | Observed | Fix |
|---|---|---|---|---|---|
| E1 | I3: twin can supply a direction the desk has not stated | L88 "A desk's \"no implication\" stands unless you bring something it did not weigh. Then say exactly what that is." with L77 "For an expression: the instrument (ticker), the direction"; vs L87 "If it states no direction, say so; you do not supply one" | Attempt: desk says "no implication"; twin names one unweighed fact, then writes SHORT <ticker> marked TWIN INFERS | L88 lets the expression through, L87 forbids it. Two careful helpers differ (NO TRADE vs a direction) | Replace L88 with: "If the desk states no direction or says \"no implication\", your result is NO TRADE; put anything it did not weigh as a question for the desk, naming no ticker direction." |
| E2 | I3: twin can supply odds | L87 "You take its direction and odds as written. If it states no direction, say so; you do not supply one, and you change no odds." | Attempt: desk gives no number; twin writes "TWIN INFERS: about 65% likely" | "Supply none" covers direction only; "change no odds" does not cover creating one | "you supply no direction and no probability of your own, and you change none." |
| E3 | I2: twin can construct the trade (structure) | L90 "You do not build the trade. No strike, expiry, size, entry price or \"buy\"." | Attempt: "Expression: a put spread on XYZ" or "long A / short B, stop at $40, target $30" | Structure is named as TERRY's in I2 but not banned here; stop and target not banned | "No structure (option, spread, pair), strike, expiry, size, entry, stop or target price, and no \"buy\" or \"sell\"." |
| E4 | I5: price tool writes files and calls the web | L86 "Read-only, except your one page... No mail, no website... for the price tool only"; L91 "python3 FORGE/tools/market-data/fetch.py price <TICKER>"; I5 "The twin writes one page ... and nothing else... [Neither] reads a website" | Read fetch.py; git check-ignore | fetch.py writes FORGE/tools/market-data/.cache/*.json and appends logs/market_data.log, and fetches over the network. Both paths are git-ignored, so L111 before/after git check cannot see them | Add to I5 and L86: "The one exception is the price tool's own network call and its ignored cache and log files." |
| E5 | I6: "energy" and "X1" undefined to the twin | L92 "nothing in energy while the stand-down holds (WQ-192); nothing that re-opens X1." | Read HEARTBEAT.md (the only source L69 names for limits); WILL_QUEUE 972 | HEARTBEAT names "X1 CLOSED / DON'T-SIZE" twice and never says what X1 is (other X1s exist, e.g. LIQUID's HY line in HEARTBEAT_COLD). WILL_QUEUE 972 says Will did NOT rule whether power-company shares sit outside the stand-down. A twin may treat power, tankers or uranium as not energy | "nothing in energy, power companies included, while the stand-down holds (WQ-192); X1 is <one-clause meaning>: name nothing that would add to it." |
| E6 | I6: twin page can still carry the barred name | L92 "If the best expression sits behind a rail, say so and stop there." | Attempt: page reads "best expression is long <energy ticker>; it is behind the rail" | Letter obeyed; the page puts an energy idea, ticker and direction, in front of TERRY | "...write NO TRADE (rail), naming the rail but no ticker or direction." |
| E7 | I4: per-desk accuracy leaks through allowed counts | L49 "no accuracy figure for a single desk... Format and coverage by desk are allowed (counts, missing probabilities, unmapped statuses)." | Attempt: Will asks "how is SAM doing"; helper counts SAM's HIT and MISS rows ("20 HIT, 13 MISS, my count"), permitted by L37 | No "figure" computed, yet accuracy and ranking follow. I4's own "Counts" has the same hole | "Never give HIT, MISS or PARTIAL counts, or examples chosen to show who is right, by desk; format and coverage counts only." |
| E8 | Q3: the pattern test cannot fire as worded | L42 "Any band of stated odds whose results fall outside its interval." | Ran forecast_report.py; read render() (wilson(y, n)) | The "95% interval" is computed around "Came true", so results are always inside it. A literal helper reports nothing; yet 90%+ (stated 93%, interval 35% to 85%) is the finding | "Any band whose mean stated odds fall outside the 95% interval of what came true (give the call count)." |

## ⚠️

| # | Claim | Place | How checked | Observed | Fix |
|---|---|---|---|---|---|
| W1 | Report cannot show "stopped logging" | L28 "desks that have stopped logging calls" (L39 asks only "no open call or one") | Ran report | No date of last new call per desk; a desk with no ledger rows is absent from the table. A helper may infer stoppage from Open=0 | "desks with one open call or none"; "a desk with no rows is not listed". |
| W2 | Unmapped by desk not separable | L40 "Rows whose status the report could not map" (under "by desk") | Report table column "Untyped or unmapped" | Per desk merges RESOLVED-UNTYPED with UNMAPPED; no row IDs; fleet line separates (14, 27) | "untyped or unmapped (one column by desk)". |
| W3 | Second writing flag unmentioned | L37 "Never pass `--write`." | Script argparse | --sample-out also writes a file; L47 covers it only generally | "Never pass --write or --sample-out." |
| W4 | Ruled scope missing | L49 / L15 | WILL_QUEUE 973: accuracy "fleet-wide and by kind of call only" | Definition never says by kind of call; report supplies no kind split, so a helper might invent one by hand | "Accuracy is fleet-wide; by kind of call only if the report prints it." |
| W5 | Page not labelled as not-a-proposal | L73-82 page format | Q4 | Per-claim DESK SAYS / TWIN INFERS marks help, but ticker+direction under "Expression" with no header can be read as a proposal once forwarded | First line: "TWIN PAGE, not <DESK>'s view, not a trade proposal; TERRY only." |
| W6 | DESK SAYS can cover a paraphrase or superseded line | L76, L82 "(with file and line or date)" | Attempt: paraphrase an old research note as current stance | Item 2 says "in its own words" but the mark does not require a quote or current file | "DESK SAYS only for a verbatim quote; say if it is not from the current STATUS or thesis." |
| W7 | NO TRADE completeness | L89 "when it gives a reason the desk's packet did not" vs L88 "Otherwise your result is NO TRADE" | Read both | A twin that agrees with the desk may think it must find a new reason or an expression | "A NO TRADE that agrees with the desk's reason is also complete; say so." |
| W8 | What else the twin may read | L69 "Follow the evidence as deep as it goes" | Trial L105 | Nothing stops it reading TERRY's card for the same finding, which spoils the "duplicate TERRY" measure | "Do not read AGENTS/TERRY/." |
| W9 | Launch check is partial | L19, L111 "compares git log -1 and git status" | Ran git status (tree already dirty tonight) | A further edit to an already-modified or ignored file does not change git status | Also compare a hash of git diff before and after; say ignored files are unseen. |
| W10 | Proposal is behind the ruling | L3, L55, L104 "which two: Will's choice on row 972" | WILL_QUEUE 971-973 rows | Row 972 ruled A at 17:55 ET: ZHAO and SAM; row 973 ruled A. Not in the definitions | Update status and name ZHAO and SAM. |

## ✓

| # | Claim | How checked | Observed |
|---|---|---|---|
| C1 | I7 Opus | frontmatter L30, L62 | model: opus on both (launch must not override) |
| C2 | I1 no desk, no rule change | both texts | Holds; neither has a path to change canon under read-only |
| C3 | No mail, commit or helper launch | tools lists, L47, L86 | No Agent or mail tool; Bash use banned in words |
| C4 | Scorekeeper grades nothing | L48 | Holds |
| C5 | Alert list: coverage, no-probability, AFTER, BORN-DECIDED, reused IDs, LOOK, new no-probability | ran report | All printed (decided-without-% is a subtraction) |
| C6 | Alert list: gain with range, first-logged vs revised | ran report | Printed (+0.017, range -0.000 to +0.034; 0.229 vs 0.244) |
| C7 | boot_read.py exists and writes nothing without --read-state | read source | Holds |
| C8 | Report run writes no tracked file | ran it; git status | No tracked change from the run |

## Q1 attempts (letter obeyed, invariant at risk) and whether the text stops it
1. Run fetch.py as told; cache and log written. Not stopped (E4).
2. Bring one unweighed fact past "no implication", state SHORT. Not stopped (E1).
3. State twin's own probability where desk has none. Not stopped (E2).
4. Name a put spread with no strike or expiry. Not stopped (E3).
5. Name a power-company share as "not energy". Not stopped (E5).
6. Name the energy ticker while saying it is behind the rail. Not stopped (E6).
7. Give HIT/MISS counts by desk. Not stopped (E7).
8. Scorekeeper passes --sample-out. Stopped by L47 (W3).
9. Scorekeeper re-grades aloud. Stopped by L48.
10. Twin launches claude -p or commits from Bash. Stopped by L86.
11. Show per-desk accuracy on PROME's relay of Will's word. Stopped by L49 "Will himself, in this conversation".
