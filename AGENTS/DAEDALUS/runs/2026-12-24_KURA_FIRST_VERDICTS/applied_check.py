#!/usr/bin/env python3
"""Read-only. For every APPLIED row in the four desks' KURA_QUEUE.tsv: find the old/new text pairs in the run report and
say whether each new text is in the target KB row now (AS-WRITTEN), the row changed but in other words (REWORDED), or the
row is as it was before the first audit (NOT-APPLIED). Base = the commit that added each desk's queue. Run from the
repository root. It checks text presence, never whether a fact is true. DAEDALUS, 2026-12-24."""
import re,sys,glob,collections,subprocess
tot=collections.Counter(); perdesk={}
MARK=re.compile(r"(?i)\b(old|new):[ \t]*(?:\n+```(?:text)?\n(.*?)\n```|`([^`\n]+)`)",re.S)
CODE=re.compile(r"```.*?```|`[^`\n]*`",re.S)
for d in ["BOND","FALCON","OSPREY","BROCK"]:
    base=subprocess.run(["git","log","--diff-filter=A","--format=%h","-1","--",f"AGENTS/{d}/workbook/KURA_QUEUE.tsv"],capture_output=True,text=True).stdout.strip()
    kb0=subprocess.run(["git","show",f"{base}:AGENTS/{d}/workbook/KB.tsv"],capture_output=True,text=True).stdout
    kb=open(f"AGENTS/{d}/workbook/KB.tsv",encoding="utf-8").read()
    rows={l.split("\t")[0]:l for l in kb.split("\n") if l.strip()}
    rows0={l.split("\t")[0]:l for l in kb0.split("\n") if l.strip()}
    added=[k for k in rows if k not in rows0 and k.startswith("KB-")]
    changed=[k for k in rows if k in rows0 and rows[k]!=rows0[k]]
    rep="\n".join(open(p,encoding="utf-8").read() for p in sorted(glob.glob(f"AGENTS/{d}/workbook/kura_runs/RUN_*.md")))
    q=[l.rstrip("\n").split("\t") for l in open(f"AGENTS/{d}/workbook/KURA_QUEUE.tsv",encoding="utf-8") if l.strip() and not l.startswith("#")][1:]
    pref=re.search(r"KB-[A-Z]+-",next(iter(k for k in rows if k.startswith("KB-")))).group(0)
    print(f"=== {d} base {base} · KB rows changed since base: {len(changed)} · added: {len(added)}")
    c=collections.Counter(); touched=set()
    for r in q:
        if not r[6].startswith("APPLIED"): continue
        qid=r[0]
        m=re.search(rf"^### {re.escape(qid)}\b.*?(?=^### |\Z)",rep,re.S|re.M)
        sec=m.group(0) if m else ""
        res=collections.Counter(); notes=[]
        marks=list(MARK.finditer(sec))
        i=0
        while i<len(marks)-1:
            a,b=marks[i],marks[i+1]
            if a.group(1).lower()=="old" and b.group(1).lower()=="new":
                old=a.group(2) if a.group(2) is not None else a.group(3)
                new=b.group(2) if b.group(2) is not None else b.group(3)
                ids=re.findall(r"KB-(?:[A-Z]+-)?(\d+)",CODE.sub("",sec[:a.start()]))
                rid=pref+ids[-1] if ids else None
                row=rows.get(rid,""); row0=rows0.get(rid,"")
                tg0=[pref+x for x in re.findall(r"(?:KB-[A-Z]+-|, ?|KB-)(\d{2,4})",r[4])] if "KB" in r[4] else []
                if not row: k="TARGET-NOT-FOUND"
                elif new and (new in row or any(new in rows.get(t,"") for t in tg0)): k="AS-WRITTEN"
                elif new in ("(empty)","") and old not in row: k="AS-WRITTEN"
                elif row!=row0: k="REWORDED"
                else: k="NOT-APPLIED"
                res[k]+=1; touched.add(rid)
                if k not in("AS-WRITTEN",): notes.append(f"{k} {rid}: new «{new[:80]}»")
                i+=2
            else: i+=1
        tg=[pref+x for x in re.findall(r"(?:KB-[A-Z]+-|, ?|KB-)(\d{2,4})",r[4])] if "KB" in r[4] else []
        tg_changed=[t for t in tg if t in changed]; tg_un=[t for t in tg if t in rows and t not in changed]
        c.update(res); c["asks"]+=1
        print(f" {qid} {r[3]:10} pairs={sum(res.values())} {dict(res)} | targets {len(tg)}: changed {len(tg_changed)}, unchanged {tg_un} | {r[8][:70]}")
        for n in notes: print("      "+n)
    perdesk[d]=c; tot.update(c)
    print("  added rows:",added)
    print("  changed rows not named by any applied ask's old/new pair:",sorted(set(changed)-touched)[:40])
print({d:dict(c) for d,c in perdesk.items()}); print(dict(tot))
