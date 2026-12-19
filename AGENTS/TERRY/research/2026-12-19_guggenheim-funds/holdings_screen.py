import xml.etree.ElementTree as E,re
import sys; D=sys.argv[1]+'/'  # folder holding the N-PORT primary_doc.xml files, see NOTE sources
pat=re.compile(r"walter|\bTWG\b|group 1001|delaware life|gainbridge|clear spring|equitrust|amistad|heritage life|guggenheim|sammons|security benefit|eldridge|dodger|lakers|chelsea|american media|plus power|cadillac|andretti|penske|stonebriar|CBAM|maranon|panagram|palantir|xAI|sponsor|sports|1001|media productions|zinnia|carvana|everly|A24|flexjet|chicago|ABPCI|DLIC|SBL |SAMMONS",re.I)
for t in("GOF","GUG","GBAB"):
    r=E.parse(D+t+"_nport.xml").getroot(); ns={"n":r.tag.split("}")[0][1:]}
    g=lambda e,p:(e.findtext(p,default="",namespaces=ns) or "")
    f=r.find(".//n:fundInfo",ns)
    print("=====",t,{k:g(f,"n:"+k) for k in("totAssets","totLiabs","netAssets")})
    for m in f.findall(".//n:mon1Flow",ns)+f.findall(".//n:mon2Flow",ns)+f.findall(".//n:mon3Flow",ns): print(m.tag.split("}")[1],m.attrib)
    I=r.findall(".//n:invstOrSec",ns); L={};C={};tot=0
    for i in I:
        p=float(g(i,"n:pctVal") or 0); l=g(i,"n:fairValLevel"); L[l]=L.get(l,0)+p
        a=i.find("n:assetConditional",ns); c=g(i,"n:assetCat") or (a.get("desc") if a is not None else"?"); C[c]=C.get(c,0)+p
    print(len(I),"lines; pct by level",{k:round(v,2) for k,v in L.items()}); print("by category",{k:round(v,1) for k,v in sorted(C.items(),key=lambda x:-x[1])[:12]})
    hits=[(float(g(i,"n:pctVal") or 0),float(g(i,"n:valUSD") or 0),g(i,"n:name"),g(i,"n:title"),g(i,"n:fairValLevel")) for i in I if pat.search(g(i,"n:name")+" "+g(i,"n:title"))]
    for h in sorted(hits,reverse=True): print("  %.3f%% $%.0f %s | %s | L%s"%h)
    print(" top 12:"); 
    for h in sorted([(float(g(i,"n:pctVal") or 0),g(i,"n:name"),g(i,"n:title")) for i in I],reverse=True)[:12]: print("   %.2f %s | %s"%h)
