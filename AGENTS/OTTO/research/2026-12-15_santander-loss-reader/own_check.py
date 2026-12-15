# OTTO's own check: raw text only, does NOT import panel_10d.py
import re,glob
led={}
L=[l.rstrip("\n").split("\t") for l in open("workbook/PANEL_10D.tsv")]
h={c:i for i,c in enumerate(L[0])}
for r in L[1:]: led[(r[h["deal"]],r[h["collection_period"]][:7])]=r[h["cnl_pct"]]
num=lambda s: float(s.replace(",",""))
for f in sorted(glob.glob("research/2026-12-15_10d-november/raw/SDART*.txt")+glob.glob("research/2026-10-19_quickwins/sources/SDART*.txt")):
    t=re.sub(r"\s+"," ",open(f).read())
    i=t.find("since Cut-off Date (beginning of period)")
    seg=t[i-25:i+620]
    if f.endswith(("2024-1_2026-11.txt","2023-1-2025-09.txt")): print("TAIL:",seg,"\n")
    m=re.search(r"(SDART_\d{4}-\d)[-_](\d{4}-\d\d)\.txt",f); key=(m[1].replace("_"," "),m[2])
    pool=num(re.search(r"Initial Purchase [\d,]+ \S+ \S+ ([\d,.]+)",t)[1])
    rows=re.findall(r"\{(\d+)\} ([A-Z][^{}]*?) \{\1\} ([\d,.]+)( %)?",seg)
    print(key,"panel",led[key],"pool",pool,[(a,b[:60],c+d) for a,b,c,d in rows])
