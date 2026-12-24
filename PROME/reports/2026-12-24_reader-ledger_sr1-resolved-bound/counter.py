"""Reader's counterexamples. Read-only on the repo; fixtures under this directory."""
import importlib.util,os,sys,subprocess,datetime as dt,collections,re,shutil,copy
S=os.path.dirname(os.path.abspath(__file__)); R="/home/willi/Research-workspace"
sys.path[:0]=[R+"/scripts",R+"/AGENTS/DAEDALUS/scripts"]
import prediction_ledger as V, prediction_move as M, scorecard as SC, dark_window_check as DW
def load(n):
    sp=importlib.util.spec_from_file_location(n,f"{S}/{n}.py"); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
O,N=load("old"),load("new"); bk=O.load_bucket()
MARK="before 2026-12-24 (date in Prediction, Outcome or Notes)"
print("## CX1 validator vs reader, Status KILLED (historical word), Outcome x")
head="\t".join(V.COLUMNS)
def row(**k):
    b=dict(ID="X-1",Date_Made="2026-11-01",Prediction="p",Confidence="40%",Timeframe="t",Resolve_By="",Resolution_Criteria="c",Status="KILLED",Date_Resolved="",Outcome="x",If_Falsified_Action="",Notes=""); b.update(k); return "\t".join(b[c] for c in V.COLUMNS)
for c in [MARK,"before 2026-12-24","Before 2026-12-24 (x)"," before 2026-12-24","before  2026-12-24","before 2026-12-25 (x)","before 2026-11-01","before2026-12-24","2026-12-24","2026-12-23","2026-12-11 (before the close)","by 2026-12-24","prior to 2026-12-24","on or before 2026-12-24","pre-2026-12-24","<2026-12-24","≤ 2026-12-24","~before 2026-12-24","(before 2026-12-24)","not before 2026-12-20","RESOLVED 2026-12-11","12/11/2026",""]:
    st,due,bad,n,leg=V.check(head+"\n"+row(Date_Resolved=c),dt.date(2026,12,24))
    print(f"  {c!r:62} validator legacy={leg} defects={[b[5:45] for b in bad]} | old={O.resolved_cell(c) if hasattr(O,'resolved_cell') else O.parse_iso(c)} new={N.resolved_cell(c)}")
print("## CX2 mover applied (in memory) to every registry ledger: who gets the marker, and what each reader then says")
import io
tot=collections.Counter()
for path,sc,oc,dc,ds,k in N.registry_full():
    t=open(f"{R}/{path}",encoding="utf8",errors="replace").read()
    first=next(l for l in t.split("\n") if l.strip() and not l.startswith("#")).split("\t")
    if first==V.COLUMNS: print("  in form:",path,"markers",t.count("\t"+MARK)); continue
    try: new,n,mp,ex=M.convert(t)
    except SystemExit as e: print("  mover refuses",path,str(e)[:90]); continue
    m=new.count("\t"+MARK+"\t")
    if not m: continue
    def rd(mod,text):
        save=mod.norm_rows,mod.registry_full
        def nr(p,lines=None):
            if lines is not None: lines.extend(mod.row_lines(text))
            return mod.split_ledger(text)
        mod.norm_rows=nr; mod.registry_full=lambda:[(path,sc,oc,dc,ds,k)]
        out=mod.read_all(bk)[0]; mod.norm_rows,mod.registry_full=save; return {r["id"]:r for r in out}
    a=rd(N,t); bO=rd(O,new); bN=rd(N,new)
    lost=[i for i in a if a[i]["resolved"] and i in bN and not bN[i]["resolved"]]
    inv=[i for i in bO if str(bO[i]["resolved"])=="2026-12-24"]
    print("  would mark",m,path,"| date col reg:",dc,ds,"| old reader would invent 12-24 on",len(inv),"| new reader:",sum(1 for r in bN.values() if str(r["resolved"])=="2026-12-24"),"| had an Outcome-cell date before the move, none after:",len(lost),lost[:6],"| class changed",[i for i in a if i in bN and a[i]["bucket"]!=bN[i]["bucket"]][:5])
print("## CX3 DAEDALUS scorecard.py and dark_window_check.py on the marker")
print("  scorecard.parse_iso(marker) =",SC.parse_iso(MARK)," dark_window grade_date(marker) =",DW.grade_date(MARK))
print("  VIOLET registered in LEDGERS.tsv:", "AGENTS/VIOLET" in open(R+"/AGENTS/DAEDALUS/scorecards/LEDGERS.tsv").read())
print("## CX4 fixture git repo: history path, marker committed then exact day filled")
F=S+"/fx"; shutil.rmtree(F,ignore_errors=True); os.makedirs(F+"/AGENTS/VIOLET/workbook"); p="AGENTS/VIOLET/workbook/PREDICTIONS.tsv"
env=dict(os.environ,GIT_AUTHOR_NAME="x",GIT_AUTHOR_EMAIL="x@x",GIT_COMMITTER_NAME="x",GIT_COMMITTER_EMAIL="x@x")
def g(*a,d=None):
    e=dict(env); 
    if d: e["GIT_AUTHOR_DATE"]=e["GIT_COMMITTER_DATE"]=d
    subprocess.run(("git","-C",F)+a,check=True,env=e,capture_output=True)
g("init","-q")
def put(d,**k):
    open(F+"/"+p,"w").write(head+"\n"+row(**k)+"\n"); g("add",p); g("commit","-qm",d,d=d+"T15:00:00-05:00")
def run(tag,steps):
    shutil.rmtree(F+"/.git"); g("init","-q")
    for d,k in steps: put(d,**k)
    for mod in (O,N):
        mod.ROOT=F; h=mod.file_history(p,"Status","Outcome",bk); v=h["X-1"]; last=steps[-1][1]
        res=(mod.resolved_cell if hasattr(mod,"resolved_cell") else mod.parse_iso)(last["Date_Resolved"])
        t=mod.timing(v,.4,res,"x"); print("  ",tag,mod.__name__,"decided",[x[3] for x in v],"dates",[str(x[7]) for x in v],"->",t["cls"],"known",t["known"]); mod.ROOT=R
op=dict(Status="OPEN",Date_Resolved="")
run("typed: open, HIT+marker 12/23, filled 12/11 on 12/26",[("2026-12-01",op),("2026-12-23",dict(Status="HIT",Date_Resolved=MARK)),("2026-12-26",dict(Status="HIT",Date_Resolved="2026-12-11"))])
run("typed, first committed 12/24 with marker only (born)",[("2026-12-24",dict(Status="HIT",Date_Resolved=MARK))])
run("typed, open 12/20, closed+marker 12/28",[("2026-12-20",op),("2026-12-28",dict(Status="HIT",Date_Resolved=MARK))])
run("unmapped word + marker",[("2026-12-01",op),("2026-12-23",dict(Status="HELD",Date_Resolved=MARK))])
run("unmapped word + marker, then graded HIT+true day",[("2026-12-01",op),("2026-12-23",dict(Status="HELD",Date_Resolved=MARK)),("2026-12-30",dict(Status="HIT",Date_Resolved="2026-12-11"))])
run("reworded to 40% AFTER marker",[("2026-12-01",dict(op,Confidence="60%")),("2026-12-23",dict(Status="HELD",Confidence="60%",Date_Resolved=MARK)),("2026-12-26",dict(Status="HIT",Confidence="40%",Date_Resolved=MARK))])
print("## C8 simulation on a copy of VIOLET")
t=open(R+"/"+p,encoding="utf8").read(); L=t.split("\n"); fill={"VIO-PRED-07":"2026-12-02","VIO-PRED-12":"2026-12-11","VIO-PRED-13":"2026-12-11","F-B":"2026-12-11","VIO-FOMC-0916-L2":"2026-09-16"}
out=[]
for l in L:
    c=l.split("\t")
    if c[0] in fill: assert c[8]==MARK; c[8]=fill[c[0]]
    out.append("\t".join(c))
new="\n".join(out); open(S+"/VIOLET_sim.tsv","w").write(new)
print("  validator real:",V.check(t,dt.date(2026,12,24))[0::1],"\n  validator sim :",V.check(new,dt.date(2026,12,24)))
rec=N.git_records(bk) if False else {}
full=(p,"Status","Outcome","Date_Resolved","COLUMN","extra")
for (rid,v) in N.file_history(p,"Status","Outcome",bk).items(): rec[("VIOLET",rid)]=v
def rd(text):
    s=N.norm_rows,N.registry_full; N.norm_rows=lambda q,lines=None:N.split_ledger(text) if lines is None else (lines.extend(N.row_lines(text)),N.split_ledger(text))[1]; N.registry_full=lambda:[full]; o=N.read_all(bk)[0]; N.norm_rows,N.registry_full=s; return o
for x,y in zip(rd(t),rd(new)):
    if x["resolved"] is None and "PRED-14" in x["id"]: continue
    ta=N.timing(rec[("VIOLET",x["id"])],x["p"],x["resolved"],x["outcome"]); 
    vs=list(rec[("VIOLET",x["id"])]); lv=list(vs[-1]); dec=N.is_decided(y["bucket"] if y["bucket"]!="OPEN" else None,y["status"],y["resolved"]); lv[0]+=86400; lv[3]=dec; lv[7]=y["resolved"] if dec else None
    tb=N.timing(vs+[tuple(lv)],y["p"],y["resolved"],y["outcome"])
    print("  ",x["id"],x["bucket"],"| resolved",x["resolved"],"->",y["resolved"],"| scored" if x["p"] and x["bucket"] in N.CALL else "| unscored","| timing",ta["cls"],ta["known"],"value",ta["value_date"],"->",tb["cls"],tb["known"],"| other cells same",all(x[k]==y[k] for k in x if k!="resolved"))
