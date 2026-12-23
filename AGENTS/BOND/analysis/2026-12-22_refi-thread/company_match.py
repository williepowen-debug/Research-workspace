import sys,re,json,time,urllib.request,urllib.parse,collections
S="/tmp/claude-1000/s/489905437038/scratchpad/"
A=json.load(open(S+"bonds.json")); T=json.loads(open(S+"tick.json").read())
STOP=set("INC CORP CO LLC LTD LP PLC THE COMPANY CORPORATION HOLDINGS HOLDING HLDGS HLDG GROUP GRP REGD P/P 144A SR UNSEC SECURED NEW DE OF AND & SA NV LIMITED INTERNATIONAL INTL TRUST PARTNERS OPERATING OPER PARTNERSHIP FINANCE FIN FINANCING CAP CAPITAL ISSUER BORROWER US USA AMERICA ENTERPRISES INDUSTRIES".split())
def tok(s):
    s=re.sub(r"\b(REGD|SER|V/R|P/P|144A|WI|\*|\d[\d.]*)\b.*$","",s.upper()); s=re.sub(r"/.*$","",s) if s.count("/")==1 and len(s.split("/")[0])>6 else s
    return [w for w in re.sub(r"[^A-Z0-9& ]","",s.replace("-"," ").replace("."," ")).split()]
key=lambda s:tuple(w for w in tok(s) if w not in STOP)
ix=collections.defaultdict(set); nm={}
for v in T.values():
    k=key(v["title"]); nm[v["cik_str"]]=(v["ticker"] if v["cik_str"] not in nm else nm[v["cik_str"]][0],v["title"])
    if k: ix[k].add(v["cik_str"])
def match(s):
    k=key(s)
    if not k: return None
    if len(ix.get(k,()))==1: return next(iter(ix[k]))
    c={x for kk,v in ix.items() if len(k)>=2 and len(kk)>=2 and (kk[:len(k)]==k or k[:len(kk)]==kk) for x in v}
    return next(iter(c)) if len(c)==1 else None
q=[r for r in A if r["mat"]<"2030"]; L={}
for r in q: L.setdefault(r["cusip"][:6],[]).append(r)
m={}
for l,rs in L.items():
    c=match(rs[0]["title"])
    if c: m[l]=c
json.dump({"m":m,"nm":{str(c):nm[c] for c in m.values()}},open(S+"map.json","w"))
print("issuers",len(L),"matched",len(m))
for t in("CCC","B","BB"):
    x=[r for r in q if r["tier"]==t]; print(t,"issuers",len({r["cusip"][:6] for r in x}),"matched",len({r["cusip"][:6] for r in x if r["cusip"][:6] in m}),"par %.0f%%"%(100*sum(r["par"] for r in x if r["cusip"][:6] in m)/sum(r["par"] for r in x)))
f=lambda t:t.split(" REGD")[0][:26]
print("PREFIX/loose matches:",[(f(L[l][0]["title"]),nm[c][1][:26]) for l,c in m.items() if key(L[l][0]["title"])!=key(nm[c][1])])
print("UNMATCHED:"," | ".join(f"{L[l][0]['tier']}:{l}:{f(L[l][0]['title'])}" for l in L if l not in m))
