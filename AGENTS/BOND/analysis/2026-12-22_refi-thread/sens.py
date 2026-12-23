import json,collections
R=json.load(open("company_split.json"))
for L in(1.0,1.25,1.5,2.0):
    for t in("CCC","B","BB","ALL"):
        q=[r for r in R if t in(r["tier"],"ALL")]; a=sum(r["o"]<L for r in q); b=sum(r["o"]>=L>r["nw"] for r in q)
        dn=lambda f:sum(r["due"] for r in q if f(r))/sum(r["due"] for r in q)*100
        print(f"pass {L}: {t:4} n={len(q)} fail now {a} ({dn(lambda r:r['o']<L):.0f}% of debt due) rate alone {b} ({dn(lambda r:r['o']>=L>r['nw']):.0f}%)",[r["t"] for r in q if r["o"]>=L>r["nw"]] if t=="ALL" else "")
print("both-measure fail now",sum(r["o"]<1 and (r["o2"] or 9)<1 for r in R)); print("fallback rows",sum(bool(r["fbk"]) for r in R)); print("sum interest",sum(r["I"] for r in R),"added",sum(r["a"] for r in R),"due",sum(r["due"] for r in R))
