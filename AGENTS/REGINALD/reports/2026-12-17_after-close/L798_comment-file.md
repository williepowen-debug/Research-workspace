# D:L798: the vendor-risk comment file after the 12/16 close

**Read:** Thu 2026-12-17, 16:05 to 16:10 ET (`date`). **State: PARTIAL.** The Fed's copy is read through its last posted letters; the OCC, NCUA and FDIC copies could not be read.

## Answer

**No bank names its core supplier or gives an outage, loss or dependence figure.** The trade groups' letters do not either. The comment file does not test whether a bank's core-system supplier is a hidden weakness. No score, trigger or forecast moves.

**Regulators have spoken about outside AI agents reaching bank accounts, twice, and I had missed both.** Fed Governor Barr said on 16 November that "major banks now report finding AI agents attempting to take actions in retail customer accounts, without the bank being able to verify authenticity, consent, and alignment with customer instructions". The OCC's examiner framework of 4 November names agents "that the bank does not control" as a possible "channel risk". My 11/17 line that no guidance exists was already wrong when I wrote it.

## What was read

| Route | Result |
|---|---|
| Fed OP-1881 (interagency guidance) | Comment numbers 115 to 144: 26 letters served, four numbers (129, 131, 132, 136) not served. C113 is also not served; nothing above 144 exists yet |
| Fed OP-1880 (Fed community-bank guide) | Comment numbers 45 to 56: 11 letters served, 55 not served; nothing above 56 exists yet |
| Read in full | ICBA (C128; its OP-1880 copy C49 is the same letter), Bank Policy Institute (C144), Wisconsin Bankers Association (C137 and C52), the core suppliers' coalition (C124) and Fiserv (C119) |
| Scanned by keyword only | Every other letter: vendors, consultants, individuals, Better Markets, Plaid, Financial Technology Association |
| regulations.gov (OCC and NCUA copies) | One request, 16:07 ET: 403, CloudFront "Request blocked". A stop; not tried again |
| www.fdic.gov (FDIC copy) | One request, 16:07 ET: 403 "Access Denied". A stop; not tried again |

The keyword scan first looked for "agentic" and "AI agent"; federal papers now say "Super Intelligence", so it was run again with that term. The second scan is what led to the Barr speech, through a software firm's letter (C138).

**Not found: the American Bankers Association and the Consumer Bankers Association.** They may be among the numbers not served, posted later, or filed only with another agency.

## Bank side

| Letter | What it says about dependence | Supplier named | Figure |
|---|---|---|---|
| **ICBA** (community banks) | "a handful of core service providers serve the large majority of community banks"; the old guidance was "often the only leverage available" to get information from them; wants a stated minimum of information a bank can demand, and the agencies to publish which suppliers they examine | No | 63% had used the same core processor for six years or longer, over a third for twenty or longer (its own 2021 figure) |
| **Bank Policy Institute** (large banks) | Banks "may lack leverage" where suppliers are concentrated; it stresses cloud and frontier AI suppliers more than core processors. "Reliance on a few cloud providers and technology platforms could heighten financial stability risks" | No | No |
| **Wisconsin Bankers** | For smaller banks these relationships "are not optional"; a supplier's "error, outage, or breach" should not count by itself as the bank's failure | No | No |

**Supplier side.** The coalition (CSI, FIS, Fiserv, Jack Henry) says members serve "thousands of banks and credit unions" and admits "there are areas where our engagement ... can and will improve". It asks what would trigger closer supervision under the agencies' 9/11 Joint Statement. Fiserv asks the agencies to keep the guidance separate from that statement, so that banks do not "place undue emphasis on core service providers".

**One outside claim, secondary, not checked at source:** the consultant RGP (C115) cites press that a January 2025 failure at FIS cut Capital One customers off for days and, by one bank's account, affected 26 other banks. That would be a named supplier with a count, but it comes from a consultant quoting news reports.

## AI agents reaching bank accounts

| Source | Status | What it says |
|---|---|---|
| **OCC Bulletin 2026-54, 11/04/2026** ("Super Intelligence: Supervisory Framework"; PDF sha256 `8a81f5ac6ab0...`, §§ 2.9, 2.10) | Primary; those sections read, not the whole document | For outside agents: "Identity, provenance, delegation, authentication, monitoring, velocity limits, dispute handling, suspension, and revocation may be calibrated to the action requested." "High-speed agent activity could affect liquidity, fraud losses, service availability, or market behavior." **It sets no expectation or rule for banks**; it is an aid for examiners |
| **Fed Governor Barr, speech in Milan, 11/16/2026** (`barr20261116a.htm`, sha256 `8d6ac820ca20...`) | Primary, read. His own views, not the Board's | The sentence above, and: "AI agents may accelerate deposit outflows during stress periods", "potentially accelerating runs that unfold in minutes". He names no bank, count or loss |
| Bank Policy Institute | Lobby letter | Nothing in the guidance should limit a bank's authority to "authenticate, limit or deny third party access", "including access by AI-enabled or other software services" |
| The two proposals | Primary, read 11/17 | AI mentioned zero times |

## So what

- For Will's thesis that regional banks on older software are targets for AI agents: **the access half is now on an official's record, at "major banks".** In October banks said on the record that they bar such agents (DEWEY 10/22), but the report that agents were already inside accounts rested on one anonymously sourced Axios story, which Morgan Stanley disputed (CYPHER CYB-INC-019). The regional half, the older-software half and any loss are still unproven. Agents using passwords customers gave them is not the same thing as an attack.
- For deposits: faster withdrawals are a stated risk, not something Barr says has happened. The place it would show is small-bank deposits in the weekly H.8 during a stress week.
- The bargaining weakness is now on record from both the small-bank and large-bank groups. It is a supervision story, not a loss story.

**Forward view, unscored.** A regional bank says in a filing or on a call that outside agents acted in its customers' accounts, by 4/30/2027 (the Q4 and Q1 reports): about 25%. Why not higher: banks have an incentive to describe it as blocked. The agencies finalize in 2027 with a nod to information access and no supplier named: about 80%. A bank filing or a supervisor puts a core-supplier outage in numbers by 6/30/2027: about 15%. An enforcement action or examination finding against a core supplier would change my mind.

**Tradeable: NO.** Nothing here is a dated price event for a bank or supplier share.

**Left for the Mon 12/21 row (D:L1714):** the numbers not served (OP-1881 C113, 129, 131, 132, 136; OP-1880 C55), anything above C144 and C56, and the ABA and CBA letters.
