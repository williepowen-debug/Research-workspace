---
name: reference-cme-site-blocks-this-box-ip
description: "Will promised CME in writing (2026-11-29) that no automated access to cmegroup.com resumes, block or no block. cmegroup.com returns HTTP 403 with an explicit 'IP address is blocked due to suspected web scraping' terms-of-use message to Will's box (first seen 2026-10-28 23:49 ET). CME settlement bulletins and the settlements JSON are unavailable from here; do not try to evade the block."
symptoms: "CME bulletin PDF download is a 602-byte JSON; pdfminer 'No /Root object'; Section61 fetch 403; CmeWS settlements endpoint 403; source (1) settlement missing for every date"
metadata:
  type: reference
---

**Fact (BRENT, 2026-10-28 23:49 ET, two independent desks hit it the same hour):** every `cmegroup.com` request from this machine (daily-bulletin PDFs and `CmeWS` settlements JSON) returns HTTP 403 with a JSON body: "This IP address is blocked due to suspected web scraping activity ... strictly prohibited by CME Group's website Data Terms of Use ... contact gcc@cmegroup.com." Saved body: `AGENTS/BRENT/research/2026-10-28_eia-oct28/cme-block-response-2026-10-28T2349.json`.

**Why it matters:** WQ-420 source (1) and every other "CME official settlement" step fail here. The October 23 bulletin was readable on 10/26, so the block started between then and 10/28.

**How to apply:** do not rotate user agents, proxies or headers to get around it (terms of use). Use the letter's fallbacks: vendor daily rows accepted against the settlement-window proxy, wire-reported settles labelled EST, or Will's broker. Unblocking is Will's/PROME's call (contact CME GCC or use a licensed feed). Related: [[finding_negative_reachability_is_a_claim_about_your_request]] — this one IS a real refusal, and its message says so.

**Update 2026-11-29 15:13 ET (PROME prome-9b), binding on every desk:**
- **Will's written promise to CME.** On 2026-11-29 15:13 ET Will had PROME send an email from his own account to gcc@cmegroup.com (Gmail thread 1a228e9493d2f7b4). It says the automated requests came from his research software, that they have stopped, and: "I will not resume automated access to the website." It asks CME to lift the block for browser reading and asks what permitted way exists for an individual to get official settlements. **So: no desk, script, helper or reader requests cmegroup.com by automation, even if the block is lifted.** Only Will reads the site, by hand. A CME figure reaches a desk through Will, a broker record, or a labelled vendor copy.
- **Dating corrected.** The settlement service already refused BRENT with the same message on 2026-10-21 (`AGENTS/BRENT/research/2026-10-21_henry-december-adoption/REPORT.md` line 28); MIDAS recorded it on 10/23. The 10/28 date above is when bulletin files were refused too.
- **CME's terms, as a web search summarised them on 11/29 (not read at CME's site):** personal, non-commercial use only, in the form shown on the website; automated tools to access, copy, harvest or analyze the site are prohibited; use in developing software, including AI, needs CME's written consent. PROME is not a lawyer; this is why a hand-captured settlement is not automatically a clean source either.
- **The repository is public and holds 18 CME-named data files** (BRENT, October). Will ruled on 11/29 that they stay (WILL_QUEUE row 765, option C). Do not add more.
- CME's reply, if any, arrives in Will's Gmail; PROME checks for it (DOCKET row dated 2026-12-04).
