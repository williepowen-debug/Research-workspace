import json,subprocess,sys
L="/home/willi/Research-Intake"
def items(rev): return json.loads(subprocess.check_output(["git","-C",L,"show",f"{rev}:data/2026-12-25/news.json"]))["items"]
F3="SIG-W-20261225-003";F4="SIG-W-20261225-004"
A={8:"KILL:Oct 2-3 statement restamped",24:None}
def lab(t):
    k=t.lower()
    if "diesel export ban" in k: return ("KILL","Oct 2-3 2026 statement, restamped Dec 24")
    if "colette kress" in k: return ("KILL","Nov 12 item, 43 days old")
    if any(w in k for w in ["jubail","tanker struck by unknown","ukmto reports tanker","ukmto: all crew","ras isa","ukmto reports"]) : return ("DISPATCH",F3)
    if "vessels come under attack in the persian gulf" in k: return ("FOLD",F3)
    if any(w in k for w in ["al-sakhar","kataib hezbollah"]): return ("DUP","SIG-W-20261224-018")
    if "near oman" in k or "off oman" in k: return ("DUP","SIG-W-20261224-001")
    if "off uae coast" in k: return ("DUP","SIG-W-20261224-010")
    if "jazan" in k: return ("DUP","SIG-W-20261221-002")
    if "nebius ai deal" in k or "pallas capital" in k or "189 t. yen" in k or "151 tril" in k or "finland says" in k or "arctic route" in k or "redemptions ease" in k or "redemption pressures" in k or "chip law" in k or "chip controls" in k: return ("FOLD",F4)
    if "sharonai" in k: return ("DUP","SIG-W-20261218-006")
    if "export controls on ai chips" in k: return ("DUP","SIG-W-20261224-021")
    if "grand hyatt seattle" in k: return ("DUP","SIG-W-20261224-017")
    if "kb home" in k: return ("DUP","SIG-W-20261222-017")
    if "artex" in k: return ("DUP","SIG-W-20261215-007")
    if "mimosa" in k: return ("DUP","SIG-W-20261218-009")
    if "spacex" in k: return ("DUP","SIG-W-20261219-009")
    if "pjm" in k and "auction" in k: return ("DUP","SIG-W-20261223-028")
    return ("NO-ACTION","title read, no position, gate or watched theme: "+t[:70])
for rev in sys.argv[1:]:
    it=items(rev); out=[]
    for i,x in enumerate(it,1):
        d,r=lab(x["title"]); out.append((i,d,r))
        if d!="NO-ACTION": print(rev,i,d,r,"|",x["title"][:90])
    json.dump(out,open(f"AGENTS/WALTER/research/2026-12-25_evening-boot/disp-{rev}.json","w"),indent=0)
