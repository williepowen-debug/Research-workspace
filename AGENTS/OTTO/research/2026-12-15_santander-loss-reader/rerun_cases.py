"""main() end to end on a COPY of the ledger, exhibits from the cache, controls stubbed PASS."""
import sys, shutil, hashlib, importlib.util, csv, io, contextlib
from pathlib import Path
W=Path("/tmp/claude-1000/s/807729970336/scratchpad"); L=Path("/home/willi/Research-workspace/AGENTS/OTTO/workbook/PANEL_10D.tsv")
s=importlib.util.spec_from_file_location("p","/home/willi/Research-workspace/AGENTS/OTTO/scripts/panel_10d.py"); p=importlib.util.module_from_spec(s); s.loader.exec_module(p)
rows=[r for r in csv.DictReader(L.open(),delimiter="\t",quoting=csv.QUOTE_NONE)]
last=[r for r in rows if r["deal"]=="SDART 2024-1"][-1]; U=last["source_url"]
raw=(W/"ex"/(hashlib.sha1(U.encode()).hexdigest()+".html")).read_text(); T=p.flatten(raw)
p.run_control=lambda:True; p.run_seasoning_control=lambda:True
acc=U.split("/")[-2]
def run(name, txt, date=None, url=U, args=(), boom=False):
    led=W/"led.tsv"; shutil.copy(L,led); p.LEDGER=led
    p.deal_filings=lambda *a,**k:([(date or last["filing_date"],"1383094",acc)],"x")
    def et(c,a):
        if boom: raise RuntimeError("x")
        return txt,url
    p.exhibit_text=et; sys.argv=["panel_10d.py","--only","SDART 2024-1",*args]
    b=io.StringIO()
    with contextlib.redirect_stdout(b): rc=p.main()
    new=[r for r in csv.DictReader(led.open(),delimiter="\t",quoting=csv.QUOTE_NONE)]
    ch=[(a["collection_period"],k,a[k],c[k]) for a,c in zip(rows,new) for k in a if a[k]!=c[k] and k!="run_ts"]
    print(f"== {name}: rc={rc} rows={len(new)} changed={ch}"); print("\n".join(x for x in b.getvalue().splitlines() if "⚠ " in x[:6] or x.startswith("       "))) 
print(L, hashlib.sha1(L.read_bytes()).hexdigest())
run("clean re-read",T)
noratio=T.replace("10.42","—"); assert noratio!=T
run("CATO blank re-read",noratio)
run("CATO blank, --accept-blanks",noratio,args=["--accept-blanks"])
run("CATO rounding 167,806,000.00",T.replace("167,720,297.14","167,806,000.00"))
run("amendment with blank",noratio,date="2026-12-28",url=U.replace(acc,"000119312526499999"))
run("fetch error",T,boom=True)
run("nothing readable","garbage")
print(L, hashlib.sha1(L.read_bytes()).hexdigest())
