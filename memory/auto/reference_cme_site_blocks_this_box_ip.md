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

**Update 2026-11-29 23:20 ET (PROME prome-54), from DAEDALUS's trace of our own records and code (nothing was sent to CME; `PROME/inbox/processed/2026-11-29_from-DAEDALUS_sunday-night.md`, DOCKET L1324):**
- **Dating corrected again.** CME first refused this machine with the explicit IP-block wording on 2026-09-24 (HENRY's record, VERIFIED by DAEDALUS), not 10/21. Refusals came and went (200s on 10/12, 10/13, 10/26) before the hard block of about 10/26 to 10/28. The "two independent desks" in the first paragraph were two BRENT sessions.
- **One refusal was worked around in October.** On 2026-10-12 MIDAS answered a CME 403 by retrying with a browser-impersonating library (curl_cffi) and got 200 (`AGENTS/MIDAS/sources/2026-10-12_pgm-followup/cme_retry_access.json`, read by PROME). SAM's 9/09 scripts sent browser-style client names. Under root `CLAUDE.md` § Blocked sites that is evasion. Will was told on 11/29; whether it changes what he wrote to CME is his call.
- No scheduled job or loop targets CME; the requests were ad hoc, from at least nine desks (one of them DAEDALUS's own 10/08 sweep reader).
- Cboe is a different case: its history CSV files answer a plain request (HENRY 11/29); the refusal of 11/20 was the delayed-quote endpoint only.
