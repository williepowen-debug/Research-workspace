import json,subprocess,re
T="AGENTS/WALTER/tools/batch_manifest.py";C="SIG-W-20261226-003";D="AGENTS/WALTER/research/2026-12-26_morning-boot/"
it=json.load(open('/home/willi/Research-Intake/data/2026-12-26/news.json'))['items']
m={}
for i in (54,55,57,59): m[i]=("FOLD",C+" row 4")
m[56]=("FOLD",C+" row 5"); m[98]=m[102]=("FOLD",C+" row 1"); m[63]=("FOLD",C+" row 6"); m[42]=("FOLD",C+" row 7"); m[50]=("FOLD",C+" row 8"); m[82]=("FOLD",C+" row 9")
m[64]=("KILL","April 22 2026 event restamped Dec 25; no December restart found")
m[62]=("DUP","SIG-W-20261224-004 row 5"); m[38]=("NO-ACTION","Reuters 63.9B yuan / 108 deals dates from about Dec 9; already in ZHAO workbook KB")
for i in (68,69): m[i]=("DUP","SIG-W-20261225-005")
for i in (70,71,72,74): m[i]=("DUP","SIG-W-20261225-003 (UKMTO 270)")
m[73]=("DUP","SIG-W-20261225-003 (Ras Isa)"); 
for i in (87,88,89): m[i]=("DUP","SIG-W-20261222-017")
m[45]=("KILL","Nov 12 item, 44 days old"); m[7]=("KILL","Oct 6 item"); 
m[46]=("NO-ACTION","TITLE ONLY; source not reviewed: GPU rental blog"); m[47]=("NO-ACTION","TITLE ONLY; source not reviewed: Broadcom capex commentary")
rows=[(i,)+m.get(i,("NO-ACTION","title read, no position, gate or watched theme: "+x['title'][:70])) for i,x in enumerate(it,1)]
def run(*a):
    r=subprocess.run(["python3",T,*a],capture_output=True,text=True)
    if r.returncode: print("RC",a[:3],r.stdout[-300:],r.stderr[-300:])
    return r.stdout
def batch(rows,src):
    o=run("--open",str(len(rows)),"--source",src); b=re.search(r"BM-\d{8}-\d+",o).group(0)
    for i,d,r in rows: run("--item",b,str(i),d,r)
    print(b,len(rows),run("--close",b).strip()[-160:])
batch(rows,"Research-Intake data/2026-12-26/news.json (11:02Z collection), all titles read (7e(h))")
X=[("2136529407447802077"),("2136550556600856927"),("2136609142748205226"),("2136630677772902534"),("2136633129691419126"),("2136622139864224243"),("2136571560794505624"),("2136488847928078785"),("2136625564333023669"),("2136528670713926020")]
json.dump(X,open(D+"xids.json","w"))
g=["Commercial real estate alert 1a2b2bad3357270a","CRE alert 1a2b2bacb2881d4f","Japanese bond alert 1a2b2bac9a005eb0 (JGB plan already 20261225-004 row 1)","Valley National alert 1a2b2bac96c2a00c","Sun Sentinel, subject and snippet only 1a2b2a870d52bac8","KRE alert 1a2b27e036fb965a","western alliance alert 1a2b275a1e5d1e5a","bank ozk alert 1a2b27442815fbd0"]
batch([(i,"NO-ACTION",r) for i,r in enumerate(g,1)],"Gmail listed senders after 2026-12-25T22:50Z, 8 threads")
