#!/usr/bin/env python3
"""60+ DQ from raw exhibit dollars (end-of-period delinquent / end-of-period pool) against the panel.
Does not import panel_10d.py. Run from AGENTS/OTTO."""
import re,glob
L=[l.rstrip("\n").split("\t") for l in open("workbook/PANEL_10D.tsv")]
led={(r[1],r[5][:7]):float(r[7]) for r in L[1:]}
num=lambda s: float(s.replace(",","")); g={}; ok=0
for f in sorted(glob.glob("research/2026-12-15_10d-november/raw/SDART*.txt")+glob.glob("research/2026-10-19_quickwins/sources/SDART*.txt")):
    t=re.sub(r"\s+"," ",open(f).read()); m=re.search(r"(SDART)_(\d{4}-\d)[-_](\d{4}-\d\d)\.txt",f); k=(f"SDART {m[2]}",m[3])
    d=num(re.search(r"delinquent as of End of Collection Period\) \{\d+\} ([\d,.]+)",t)[1])
    p=num(re.search(r"End of period aggregate Principal Balance \{8\} ([\d,.]+)",t)[1])
    g[k]=d/p*100; hit=abs(g[k]-led[k])<=0.0051; ok+=hit
    print(*k,"dollars %.4f panel %.2f"%(g[k],led[k]),"OK" if hit else "MISMATCH")
gaps=[g[(x,"2026-11")]-g[(x,"2025-11")] for x in ("SDART 2022-6","SDART 2023-1","SDART 2024-1")]
print(ok,"of",len(g),"| November YoY gaps"," ".join("%+.4f"%x for x in gaps),"mean %+.4f"%(sum(gaps)/3),"| same-age 35m %+.4f"%(g[("SDART 2024-1","2026-11")]-g[("SDART 2023-1","2025-11")]))
