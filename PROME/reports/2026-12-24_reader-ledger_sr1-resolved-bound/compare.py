"""Old (HEAD) vs new reader: every row, every list, every historical version, every timing record."""
import importlib.util,os,re,sys,collections
S=os.path.dirname(os.path.abspath(__file__))
def load(n):
    sp=importlib.util.spec_from_file_location(n,f"{S}/{n}.py"); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
O,N=load("old"),load("new"); bk=O.load_bucket()
lo,ln=[],[]
ro,do=O.read_all(bk,lo); rn,dn=N.read_all(bk,ln)
print("rows",len(ro),len(rn),"files",len(O.registry_full()),"defects equal",do==dn,"lines equal",lo==ln)
ch=[(a,b) for a,b in zip(ro,rn) if a!=b]
print("rows changed",len(ch))
for a,b in ch: print("  ",a["desk"],a["id"],"|",a["status"][:30],"|",a["bucket"],b["bucket"],"|p",a["p"],b["p"],"|",a["resolved"],b["resolved"],"| other keys changed",[k for k in a if a[k]!=b[k] and k!="resolved"])
key=lambda r:(r["desk"],r["id"],r["path"])
for n in O.listings():
    a=[key(r) for r in O.listings()[n](ro)]; b=[key(r) for r in N.listings()[n](rn)]
    print("list",n,len(a),len(b),"same members",a==b)
print("--- raw date cells, all registry files")
tot=0; odd=[]
for path,sc,oc,dc,ds,k in N.registry_full():
    if not os.path.exists(os.path.join(N.ROOT,path)): print("missing",path); continue
    L=[]; h,rows=N.norm_rows(path,L)
    i=N.col(h,dc,"Date_Resolved","Resolution_Date") if ds=="COLUMN" and dc!="NONE" else None
    if i is None: print("NO date column used:",path,dc,ds); continue
    if h[i]!="Date_Resolved": print("date column",h[i],path,"dc",dc)
    for c,l in zip(rows,L):
        v=c[i].strip() if i<len(c) else ""; tot+=1
        if v and not re.fullmatch(r"20\d\d-\d\d-\d\d",v): odd.append((path,l,c[0],v,O.parse_iso(v),N.resolved_cell(v)))
print("cells",tot,"non-plain",len(odd))
B=re.compile(r"\b(before|by|prior|pre|until|earlier|no later|latest|on or|≤|<|~|circa|approx|after|since|unknown)\b|[≤<~≥>]",re.I)
for o in odd:
    if o[4]!=o[5] or B.search(o[3]): print("  ",o[0],o[1],o[2],repr(o[3][:110]),o[4],o[5])
print("others (no bound word):",collections.Counter(o[0].split('/')[1] for o in odd if not(o[4]!=o[5] or B.search(o[3]))))
print("--- history")
a=O.git_records(bk); b=N.git_records(bk)
print("records",len(a),len(b),"versions",sum(map(len,a.values())),sum(map(len,b.values())),"FIRST_SEEN equal",O.FIRST_SEEN==N.FIRST_SEEN)
for k in a:
    d=[(x[1],x[3],x[7],y[3],y[7]) for x,y in zip(a[k],b[k]) if x!=y]
    if d: print("  hist changed",k,len(d),"of",len(a[k]),str(d[0]))
print("--- timing, every row (scored or not)")
for x,y in zip(ro,rn):
    k=(x["desk"],x["id"])
    t=O.timing(a.get(k,[]),x["p"],x["resolved"],x["outcome"]); u=N.timing(b.get(k,[]),y["p"],y["resolved"],y["outcome"])
    if t!=u: print("  ",k,"scored",x["bucket"] in("HIT","MISS") and x["p"] is not None,{q:(str(t[q]),str(u[q])) for q in t if t[q]!=u[q]})
