"""PROME note 2 and 4: reprice ALL debt, at 1.0 and at CREED's 1.25 line; share of failures due to the rate, by count and by debt."""
import json
R=json.load(open("company_split.json")); N={"BB":6.96,"B":8.82,"CCC":11.0}
print("CREED property, by balance: old 15.9 new 35.3 rate share of failures %.0f%%"%(100*(35.3-15.9)/35.3))
for scope in("due 2027-29","all debt"):
    for L in(1.0,1.25):
        for t in("CCC","B","BB","ALL"):
            q=[r for r in R if t in(r["tier"],"ALL")]
            for r in q: r["x"]=r["e"]/(r["I"]+(r["debt"] if scope=="all debt" else r["due"])*max(0,N[r["tier"]]-r["old"])/100)
            a=[r for r in q if r["o"]<L]; b=[r for r in q if r["o"]>=L>r["x"]]; D=sum(r["debt"] for r in q); s=lambda z:sum(r["debt"] for r in z)
            print(f"{scope:12} line {L}: {t:4}n={len(q):3} now {len(a):2} rate {len(b):2} | rate share by count {100*len(b)/max(1,len(a+b)):.0f}% ; by debt: now {100*s(a)/D:.0f}% rate {100*s(b)/D:.0f}% share {100*s(b)/max(1,s(a+b)):.0f}%",[r["t"] for r in b] if t=="ALL" else "")
