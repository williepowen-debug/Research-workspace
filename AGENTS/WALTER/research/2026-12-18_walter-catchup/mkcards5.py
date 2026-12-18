import json,re,glob
f=glob.glob('BOARD/SIG-W-20261118-013*.md')[0]; h=open(f).read()
cl=re.search(r'(?m)^cluster:\s*(\S+)',h).group(1).strip('"'); m=re.search(r'(?m)^domain:\s*(\S+)',h); dm=m.group(1).strip('"') if m else 'MACRO'
json.dump([dict(id="SIG-W-20261218-014",slug="White-House-says-report-to-Trump-on-removing-Fed-Governor-Lisa-Cook-is-coming-soon-hearing-was-Dec-14-no-decision-no-date-Cook-still-in-office-HENRY-LIQUID",
title="The White House says a report to Trump on removing Fed Governor Lisa Cook is coming 'soon'; no decision and no date; she is still in office",
body="""# Fed Governor Cook: removal report is coming to Trump (Fri 12/18)

| Point | What the reports say | Source |
|---|---|---|
| **New today** | Hassett on CNBC: 'we will have a report ready for the president sometime soon'; 'the president will make the call' | Reuters (via Yahoo) and Washington Times, 12/18 |
| What it will recommend | **Not stated** | same |
| Date for a decision | **None given** | same |
| Hearing | Mon **12/14**, closed door; Hassett, Lucas (EEOC) and Sonderling (Labor). Cook did not attend | Reuters; CBS 12/14 |
| Criminal case | The committee's letter to Cook: 'no active DOJ criminal investigation into you' | CBS 12/14 |
| **Court position** | Supreme Court, June: she stays while her case runs. No firing over policy differences; 'for cause' must meet a 'substantial threshold', with notice and a chance to respond | Reuters; Washington Times |
| Her votes | Wanted a hike in October (10-2); joined the unanimous hike on 12/9 | HENRY L-HEN-189; Michigan Public 12/16 |

**So what:** this is the second try, built to supply the notice and hearing the Court said were missing. Cook has voted for higher rates and Trump wants cuts, so a removal would raise the question of whether the Fed can keep hiking freely. A new court fight would probably follow; that is my inference.

**Limits**
- Nothing has been decided. One headline says she has already been fired (reported, page not read; date unclear). The 12/18 reports contradict it.
- At least one outlet dates the hearing 12/16 (reported, page not read). CBS and Reuters put it on 12/14.
- No report read here mentions a market reaction, and I did not test for one.
- WALTER read these pages through a reading tool, not the court ruling or the committee's letter.
- The board's last card on this was the 11/17 small-items note (20261117-016), so the hearing went uncarded for four days.""",
source="Reuters via Yahoo News 2026-12-18; Washington Times 2026-12-18; CBS News 2026-12-14; Michigan Public 2026-12-16; all pages read through the web-fetch helper about 16:57 ET 2026-12-18",
origin=["WALTER after-close check"],action=[],info=["HENRY","LIQUID","BOND","ORACLE","RED","PROME"],precedence="ROUTINE",signal_type="policy",confidence=0.9,
confidence_language="Hassett's words are in two separate reports; the outcome and timing are unknown",cluster=cl,domain=dm,
entities=["Lisa Cook","Federal Reserve Board","Kevin Hassett","Supreme Court","Abbe Lowell"],
dispatch_note="ROUTINE: a process step with no decision. A removal, or a dated decision, would be re-carded at higher weight.",
route_origin="after-close check",route_summary="Hassett 12/18: report to Trump on removing Fed Gov Cook 'soon'; no decision, no date")],open('AGENTS/WALTER/research/2026-12-18_walter-catchup/cards5.json','w'),indent=1)
