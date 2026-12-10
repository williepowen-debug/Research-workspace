# Will's ruling: one-time re-check of blocked sites (2026-12-10)

**Ruling, verbatim, Will in WALTER's window, 00:09 ET 12/10 (hook clock):** "yes go ahead, check the address first"

**What he said yes to (WALTER's proposal shown 00:08 ET):** a one-time exception to root CLAUDE.md,
Blocked sites (WQ-847 B), allowing a re-check of stopped sites, with these limits:
1. CME excluded (Will's written promise of 2026-11-29; memory/auto/reference_cme_site_blocks_this_box_ip.md).
2. One request per site under the same honest client name as before; no disguise, proxy or retry. A
   challenge or block page again = stopped for good, per the rule.
3. Same internet address as the original block: a re-check from a different public address would be
   address rotation, which the rule forbids. Checked FIRST (Will's words).
4. Sites that matter first: Cboe quote service, Stooq, UKMTO, the Florida sites (Broward County records,
   Department of State and elections, Department of Education), Baker Hughes, Artemis. Paywalls
   (Bloomberg) are not bot blocks and are not re-checked.
5. PROME (owner of PROME/registry/SITE_STOPS.md) updates the list from the results.

## Address check

No repository record holds the public address of either machine (searched MACHINE_LOCAL, SITE_STOPS, the
12/04 reports and memory/auto). Most stops were recorded on the desktop. Whether the laptop shares the
desktop's public address depends on whether both use the same home connection: asked of Will.

**Address check, answered:** Will, answer received before 00:12 ET 12/10, to WALTER's question: "Yes, same home Wi-Fi": the laptop
leaves through the same home connection as the desktop, so the re-check ran from the laptop.

## Results (one request each, client name research-bot/1.0, 05:12:17Z to 05:12:20Z 12/10; RECHECK-RESULTS.tsv)

| Site | Result | Verdict |
|---|---|---|
| Cboe delayed-quote service (cdn.cboe.com, _SPX.json) | 403, Cloudflare 'Attention Required' page | STILL STOPPED |
| UKMTO (/recent-incidents) | 403, Cloudflare 'Attention Required' | STILL STOPPED |
| Broward County official records | 403, Cloudflare 'Attention Required' | STILL STOPPED |
| flaccb.org | 403, Cloudflare 'Just a moment' challenge | STILL STOPPED |
| Florida Department of Education (fldoe.org) | 403 'Access Denied' | STILL STOPPED |
| Baker Hughes rig count | 403 'Access Denied' | STILL STOPPED |
| Artemis (www.artemis.bm) | 200, 70,570 bytes of page, no challenge marker | OPEN |
| Florida Department of State (voter registration reports page) | 200, 33,390 bytes, no challenge marker | OPEN |
| Stooq (KRE daily CSV request) | 200 but 796 bytes of HTML, not the CSV asked for; body not saved | UNCLEAR: no challenge marker, but not the data either |
| Florida election results (root) | 200, 2,043 bytes of HTML; body not saved | UNCLEAR: small page, content not read |
| files.floridados.gov (root, no file path) | 400 XML (a storage error for a bare root, not a block page) | INCONCLUSIVE: the right test is a real file path |

Limits: the marker test is a word match on the first 64 KB; bodies were not saved (a WALTER design gap: a second
request would exceed the one-try limit, so the UNCLEAR rows stay unclear). The STOPPED rows are stopped for good
under WQ-847 B. The owner desk's next ordinary read settles OPEN and UNCLEAR rows: Artemis AEOLUS, Florida State
and elections MARCO and CORAL, Stooq REGINALD and OZK (or MIDAS). PROME updates SITE_STOPS.
