import json
T="title only"
rows=[
("**First bond deal backed by tokenized car loans:** Figure and Agora Data, announced Dec 17: about $200M of loans, senior notes rated AA by S&P. Agora calls itself non-prime; 'subprime' is the press's word. Bond size, credit support and the lower classes are not in the release; press reports put the bonds at $192M (reported, page not read). The new part is the record-keeping, not the borrowers","company release read by a helper [P]","combo:OTTO/auto-abs OTTO, BROCK, CARL"),
("**Brighthouse commercial mortgages 180 or more days late: $11M at Dec 31, 2025 to $126M at Sep 30, 2026** (SHADE, from the Q3 10-Q). SHADE adds this to card 20261221-006 and confirms that card's chart: residential loans 30 to 59 days late went from $3M to $95M, 1.5% of a $6,195M book, while 60 days or more moved only from $108M to $119M. Apollo's $826M to $2,060M is Athene's own consolidated loans. **SHADE's odds do not change (SHD-04 20%).** What would change them: the $95M rolling into the 90-day bucket in the year-end filing","owner's packet read whole; filing read by SHADE","combo:SHADE/insurer-mortgages CREED, BROCK, REGINALD"),
("**Iran's Guard says it fired 500 missiles in a week** (Shafaq, Dec 22); **Iran warned of offensive operations against the US naval blockade** (Asharq Al-Awsat, Dec 19) and says it has begun to break it (Al Jazeera, Dec 16). Iranian claims, not checked",T,"combo:HAWK/iran-claims HAWK, FALCON"),
("**A hedge fund compares life insurers' private-credit bets with 2000 and 2008** (CNBC title, first dated Dec 14; stop-listed site, not opened); **CNBC on insurers' 2027 outlook: hurricanes, war, El Nino** (Dec 22)",T,"combo:SHADE/insurer-credit SHADE, BROCK"),
("**Senate fills SEC and CFTC seats while regulators split on private-credit risk** (Alternatives Watch, Dec 22). **House Democrats ask the Financial Stability Oversight Council to address AI-agent risk** (JD Supra, Dec 21)",T,"combo:none BROCK, CYPHER"),
("**US office vacancy dips to 18.3%, Manhattan 10.2%** (CRE Daily, Dec 21); **a market expert calls commercial real estate the biggest threat to the 2027 economy** (Fox Business, Dec 21; opinion). The data and the headline point opposite ways",T,"combo:CREED/office CREED, REGINALD"),
("**Bank of America: a $408M settlement and a 1.34% delinquency rate** (TradingView weekly recap, Dec 21). What was settled and which loans are not in the title",T,"combo:CARL/cards CARL, REGINALD"),
("**The White House's AI jobs hub sees no mass layoffs; Stanford data shows young workers 19% behind** (Fortune, Dec 21)",T,"combo:LABOR/ai-jobs LABOR"),
("**TrendForce, two notes:** AI networking drives chiplet chips and advanced packaging (Dec 22); a memory conference round-up, Samsung's 16-layer 3D DRAM (Dec 16)",T,"combo:VULCAN/memory-cycle VULCAN"),
]
tab="\n".join(f"| {i} | {a} | {b} | {c} |" for i,(a,b,c) in enumerate(rows,1))
body=f"""# Small items, second list, Tue Dec 22

The titles left from this morning's two news collections, plus SHADE's answer on the Brighthouse chart. Logging is not scoring.

| # | Item | Read how | Owner |
|---|---|---|---|
{tab}

**No ask.** Owners read their lines on the BOARD."""
info=[]
for r in rows:
    for n in r[2].split(' ',1)[1].replace(',',' ').split():
        if n not in info: info.append(n)
info+=['RED','PROME']
card=dict(id="SIG-W-20261222-012",
slug="Small-items-2-Dec-22-Brighthouse-commercial-mortgages-180-plus-days-late-11M-to-126M-per-SHADE-first-tokenized-auto-loan-bonds-AA-Iran-claims-500-missiles-in-a-week-office-vacancy-18.3pct",
title="Small items, second list, Dec 22: Brighthouse commercial mortgages 180+ days late rose from $11M to $126M in nine months (SHADE, Q3 10-Q); first bonds backed by tokenized non-prime car loans rated AA; Iran claims 500 missiles in a week; office vacancy 18.3%; and five more",
body=body,source="Research-Intake 2026-12-21 and 2026-12-22 news.json, remaining 14 titles; SHADE packet 12/22 08:22 ET; Figure and Agora release of 12/17 via StockTitan, read by a helper",
origin=["Research-Intake","SHADE"],action=[],info=info,precedence="ROUTINE",signal_type="context",confidence=0.5,confidence_language="mostly headlines only; marked rows were read",
entities=["Brighthouse","Athene","Figure","Agora Data","S&P Global Ratings","IRGC","Bank of America","TrendForce"],cluster="MISC",domain="MULTI",dispatch_note="WQ-622 A fold. Closes BM-20261222-01 and 02.",route_origin="Research-Intake; SHADE packet",route_summary="9 small items; Brighthouse CRE 180+ days $11M to $126M per SHADE; tokenized auto ABS AA")
json.dump([card],open('AGENTS/WALTER/research/2026-12-22_walter-boot/cards7.json','w'),indent=1)
