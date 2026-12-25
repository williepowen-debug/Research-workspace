import json,subprocess,re
T="AGENTS/WALTER/tools/batch_manifest.py"
def run(*a):
    r=subprocess.run(["python3",T,*a],capture_output=True,text=True); 
    if r.returncode: print("RC",r.returncode,a[:3],r.stdout[-300:],r.stderr[-300:])
    return r.stdout
def batch(rows,src):
    o=run("--open",str(len(rows)),"--source",src); b=re.search(r"BM-\d{8}-\d+",o).group(0)
    for i,d,r in rows: run("--item",b,str(i),d,r)
    print(b,len(rows),run("--close",b).strip()[-200:])
D="AGENTS/WALTER/research/2026-12-25_evening-boot/"
batch(json.load(open(D+"disp-40214e9.json")),"Research-Intake data/2026-12-25/news.json at 40214e9 (11:38Z version), all titles read (7e(h))")
batch(json.load(open(D+"disp-fe50e09.json")),"Research-Intake data/2026-12-25/news.json at fe50e09 (20:35Z version), all titles read (7e(h))")
batch([(1,"NO-ACTION","enterprise AI commentary 2136356771535167664"),(2,"FOLD","SIG-W-20261225-004 row 9 2136419698929520965"),(3,"FOLD","SIG-W-20261225-004 row 9, unverified 2136443475977703892"),(4,"NO-ACTION","Google product tips 2135763894199050439"),(5,"NO-ACTION","AI method boast, no content 2136115233475465623"),(6,"FOLD","SIG-W-20261225-004 titles only 2136196433393168831")],"X bookmarks scan 2026-12-25T22:53Z, 6 items")
g=[("DISPATCH","SIG-W-20261225-003 UKMTO 270 1a2adb4a350d6bd2"),("FOLD","SIG-W-20261225-003 UKMTO weekly overview 21 1a2acdba6e435de7"),("FOLD","SIG-W-20261225-004 row 1 Japanese bond alert 1a2ad94f986862a1"),("FOLD","SIG-W-20261225-004 rows 7-8 CRE alert 1a2ad94eedc42a38"),("NO-ACTION","CRE alert 1a2ad94efceaba69"),("NO-ACTION","Regional Bank alert 1a2adc639eb0683f"),("FOLD","SIG-W-20261225-004 row 4 Distressed asset alert 1a2adc7ab22cbde3"),("NO-ACTION","HOA failure alert 1a2aea61443bed48"),("NO-ACTION","western alliance alert 1a2ad4b7b78711bd"),("NO-ACTION","bank ozk alert 1a2ad4b4d301fb94"),("NO-ACTION","KRE alert 1a2ad4a0b97c77fe"),("NO-ACTION","Valley National alert 1a2ad94f7a4d1fa7")]
g+=[("NO-ACTION","Sun Sentinel, subject and snippet only "+x) for x in ["1a2aeba9170542f5","1a2ae1319ce34264","1a2ade11b6568678","1a2ad92fdf57c298","1a2ad7361292ae8c","1a2ad2e089908d68"]]
batch([(i,d,r) for i,(d,r) in enumerate(g,1)],"Gmail listed senders after 2026-12-24T21:35Z, 18 threads")
