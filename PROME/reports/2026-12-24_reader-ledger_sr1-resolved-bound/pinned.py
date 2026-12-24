"""History compare with git pinned to one commit, plus remaining probes."""
import os,sys,re,shutil,collections,datetime as dt
sys.argv=["x"]; S=os.path.dirname(os.path.abspath(__file__))
import importlib.util
def load(n,p=None):
    sp=importlib.util.spec_from_file_location(n,p or f"{S}/{n}.py"); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
R="/home/willi/Research-workspace"; sys.path[:0]=[R+"/scripts",R+"/AGENTS/DAEDALUS/scripts"]
O,N=load("old"),load("new"); bk=O.load_bucket(); PIN=O.git("rev-parse","HEAD").strip()
for m in (O,N):
    g=m.git; m.git=lambda *a,g=g:g(a[0],*a[1:a.index("--")],PIN,*a[a.index("--"):]) if a[0]=="log" else g(*a)
rows=N.read_all(bk)[0]; ro=O.read_all(bk)[0]
a,b=O.git_records(bk),N.git_records(bk)
print("PIN",PIN[:10],"records",len(a),len(b),"versions",sum(map(len,a.values())),sum(map(len,b.values())))
d=[(k,len(a[k])==len(b[k]),sum(x!=y for x,y in zip(a[k],b[k]))) for k in a if a[k]!=b[k]]
print("rows with a changed version:",len(d),{k[0] for k,_,_ in d},"versions changed",sum(n for *_,n in d))
A={(r["desk"],r["id"]):r for r in ro}; tc=0; cls=collections.Counter(); vio=[]
for r in rows:
    k=(r["desk"],r["id"]); q=A[k]
    t=O.timing(a.get(k,[]),q["p"],q["resolved"],q["outcome"]); u=N.timing(b.get(k,[]),r["p"],r["resolved"],r["outcome"])
    if t!=u: tc+=1; print("  timing differs",k,"cls",t["cls"],u["cls"],"known",t["known"],u["known"],"scored",r["bucket"] in N.CALL and r["p"] is not None)
print("rows whose timing record differs",tc,"of",len(rows))
print("render identical:",O.render(ro,[],a,[])==N.render(rows,[],b,[]))
print("scored VIOLET",sum(r["desk"]=="VIOLET" for r in O.scored_calls(ro)),sum(r["desk"]=="VIOLET" for r in N.scored_calls(rows)))
print("## non-plain cells without 'before'")
for path,sc,oc,dc,ds,k in N.registry_full():
    h,rr=N.norm_rows(path); i=N.col(h,dc,"Date_Resolved","Resolution_Date") if ds=="COLUMN" and dc!="NONE" else None
    if i is None: continue
    for c in rr:
        v=c[i].strip() if i<len(c) else ""
        if v and not re.fullmatch(r"20\d\d-\d\d-\d\d",v) and not v.startswith("before"): print("  ",path.split("/")[1],c[0],"|",(c[[x.lower() for x in h].index("status")])[:20],"|",repr(v[:90]),"->",N.resolved_cell(v))
print("## scorecard.py on a scratch tree with HAWK, ZHAO moved by the mover (in scratch)")
import prediction_move as M, scorecard as SC, dark_window_check as DW
F=S+"/sc"; shutil.rmtree(F,ignore_errors=True)
reg=[l for l in open(R+"/AGENTS/DAEDALUS/scorecards/LEDGERS.tsv") if l.startswith("path\t") or "HAWK" in l or "ZHAO" in l]
os.makedirs(F+"/AGENTS"); open(F+"/L.tsv","w").writelines(reg)
for moved in (0,1):
    for p in ("AGENTS/HAWK/thesis/PREDICTIONS.tsv","AGENTS/ZHAO/workbook/PREDICTIONS.tsv"):
        t=open(R+"/"+p,encoding="utf8").read(); os.makedirs(os.path.dirname(F+"/"+p),exist_ok=True)
        open(F+"/"+p,"w").write(M.convert(t)[0] if moved else t)
    SC.ROOT=F; SC.REGISTRY=F+"/L.tsv"
    fn=[v for v in vars(SC).values() if callable(v) and getattr(v,"__doc__",None) and "Registry-driven" in v.__doc__][0]
    res=fn("2026-12-18","2026-12-24")
    for r in res[0]: print("  moved" if moved else "  as is",r["path"],"in_window",r["in_window"],"date_not_seen",r["date_not_seen"])
