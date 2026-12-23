#!/usr/bin/env python3
"""BOND join, DOCKET line 1838. Reads the two delivered tables and applies COMPARISON_SPEC.md section 8.
Part 1 = AS WRITTEN (the registered result). Part 2 = POST-HOC readings, each chosen after both results were seen.
Nothing in either desk's table is recomputed; the leave-one-bank-out step subtracts rows of REGINALD's bank_detail.tsv.
Run from the repo root: python3 AGENTS/BOND/analysis/2026-12-23_bank-vs-securitized/join.py
"""
import csv, collections
RD="AGENTS/REGINALD/reports/2026-12-23_bank-vs-securitized/"
SF="AGENTS/CREED/research/data/2026-12-23_bank-vs-securitized_S.tsv"
rd=lambda p:list(csv.DictReader(open(p),delimiter="\t"))
F=lambda x:None if x in("",None) else float(x)
CELLS=[f"{g}-{t}" for g in("NYC","FL","CA","TX","DC") for t in("MF","NOO")]
S={(r["cell"].replace(" ","-"),r["date"],r["variant"]):r for r in rd(SF)}
CH={(r["cell"],r["variant"]):r for r in rd(RD+"changes.tsv")}
CO={(r["cell"],r["variant"]):r for r in rd(RD+"conditions.tsv")}
def bank(c,v):
    r,k=CH[c,v],CO[c,v]
    return dict(n=int(r["banks"]),bal=F(r["balance_musd_2026q3"]),b1=F(r["b1_chg_pt"]),b1d=F(r["b1_chg_musd"]),e1=F(r["e1_chg_pt"]),e1d=F(r["e1_chg_musd"]),
                mod=F(r["mod_chg_pt"]),modd=F(r["mod_chg_musd"]),e2=F(k["e2_chg_pt"]))
def step1(c,sv="primary"):
    a,b=S.get((c,"2025",sv)),S.get((c,"2026",sv))
    if not b: a,b=S[c,"2025","primary"],S[c,"2026","primary"]
    B=bank(c,"primary"); s,d=F(b["s1_pct"]),F(b["s1_pct"])-F(a["s1_pct"])
    if int(b["loans"])<20 or F(b["balance_musd"])<500 or B["n"]<5 or B["bal"]<1000: return "THIN"
    return "TEST" if s>=5 or (d>=1.0 and F(b["s1_musd"])>F(a["s1_musd"])) else "CALM"
def step2(x,skip_e2=False):
    if x["b1"]>=.50 and x["b1d"]>0: return "VISIBLE"
    if (x["e2"] is not None and x["e2"]>=1) or (x["e1"]>=.25 and x["e1d"]>0) or (x["mod"]>=.25 and x["modd"]>0): return "HIDDEN"
    if x["b1"]<=.10 and x["e1"]<=.10 and x["mod"]<=.10 and (skip_e2 or (x["e2"] is not None and x["e2"]<=.50)): return "COPING"
    return "UNCLEAR"
BAD={"VISIBLE","HIDDEN"}
# leave-one-bank-out (post-hoc)
DET=collections.defaultdict(list)
for r in rd(RD+"bank_detail.tsv"):
    if r["group"]=="LOCAL" and r["in_primary"]=="yes": DET[r["cell"]].append(r)
def loo(c):
    out=[]
    for x in DET[c]:
        K=[r for r in DET[c] if r is not x]
        t=lambda y,*k:sum(float(r[f"{q}_{y}"]) for r in K for q in k)
        d=lambda *k:(100*t("26",*k)/t("26","bal")-100*t("25",*k)/t("25","bal"), t("26",*k)-t("25",*k))
        b,e,m=d("na","pd90","mod"),d("e1"),d("mod")
        out.append((x["bank"],dict(b1=b[0],b1d=b[1],e1=e[0],e1d=e[1],mod=m[0],modd=m[1],e2=None)))
    return out
def grade(c,sv="primary",same_dir=False,keep_e2=False,void_small=False,anybank=False,june=False):
    s=step1(c,sv)
    if s!="TEST": return s,""
    P=bank(c,"desk_all_local_june_modified" if june else "primary"); r=step2(P)
    alts=[]
    for v in("ex_largest","ex_growth_over_25pct","ex_banc_of_california"):
        if (c,v) in CH:
            x=bank(c,v)
            if void_small and x["n"]<5: continue
            alts.append((v,step2(x,keep_e2 and x["e2"] is None and P["e2"] is not None)))
    if anybank: alts+=[("without "+n,step2(x,P["e2"] is not None)) for n,x in loo(c)]
    diff=[(v,a) for v,a in alts if a!=r and not(same_dir and a in BAD and r in BAD)]
    if diff and r!="UNCLEAR": return "UNCLEAR",f"was {r}; "+"; ".join(f"{v}->{a}" for v,a in diff[:4])
    return r,""
def overall(g):
    T=[c for c in g if g[c][0] not in("THIN","CALM")]; n=len(T)
    bad=[c for c in T if g[c][0] in BAD]; cop=[c for c in T if g[c][0]=="COPING"]; unc=[c for c in T if g[c][0]=="UNCLEAR"]
    v=("UNINFORMATIVE (line 1)" if n<5 else "CONTRADICTED" if len(bad)>=3 and len({c.split("-")[0] for c in bad})>=2 and len(bad)>=n/3
       else "SUPPORTED" if len(cop)>=2*n/3 and len(bad)<=1 else "LOCAL TROUBLE" if bad else "UNINFORMATIVE (line 5)" if len(unc)>=n/2 else "MIXED")
    return v,n,len(bad),len(cop),len(unc)
if __name__=="__main__":
    R=[("AS WRITTEN",{}),("1 June figures for blanks (primary read only; reruns unchanged)",dict(june=True)),
       ("2 void a rerun under 5 banks",dict(void_small=True)),("3 lost E2 is not a changed result",dict(keep_e2=True)),
       ("5 any single bank, not only the largest",dict(anybank=True)),("6 VISIBLE<->HIDDEN is not a changed result",dict(same_dir=True)),
       ("5+6",dict(anybank=True,same_dir=True)),("C modification only if serviced",dict(sv="check_modified_only_if_serviced")),
       ("C2 no modification leg",dict(sv="check_no_modification_leg")),("S same trusts",dict(sv="trusts_both_dates")),("S no hotels",dict(sv="noo_ex_hotel")),("S under $25M",dict(sv="under_25m")),
       ("ALL: 1,2,3,5,6,C",dict(june=True,void_small=True,keep_e2=True,anybank=True,same_dir=True,sv="check_modified_only_if_serviced"))]
    for name,kw in R:
        g={c:grade(c,**kw) for c in CELLS}
        print("\n##",name,"=>",overall(g)); 
        for c in CELLS: print("  ",c,*g[c])
    print("\n## leave-one-out: results that differ from the primary, E2 treated as unchanged")
    for c in CELLS:
        p=step2(bank(c,"primary"),True); q=loo(c)
        print(c,"primary",p,[(n,step2(x,True),round(x["b1"],3),round(x["e1"],3),round(x["e1d"],1),round(x["mod"],3)) for n,x in q if step2(x,True)!=p])
    print("\n## B1 split, primary and all-130"); tot=collections.Counter()
    B={(r["cell"],r["date"][:4],r["variant"]):r for r in rd(RD+"B.tsv")}
    for v in("primary","desk_all_local_june_modified"):
        for c in CELLS:
            a,b=B[c,"2025",v],B[c,"2026",v]
            for k in("nonaccrual_musd","pd90_musd","modified_musd","e1_musd","balance_musd","nco_ytd_musd"):
                for y,r in((25,a),(26,b)): tot[v,k,y]+=F(r[k]) or 0
            late=lambda r:F(r["nonaccrual_musd"])+F(r["pd90_musd"])
            print(v[:8],c,"late+nonaccrual pt",round(100*late(b)/F(b["balance_musd"])-100*late(a)/F(a["balance_musd"]),3),"$",round(late(b)-late(a),1),"nco",a["nco_ytd_musd"],b["nco_ytd_musd"])
        print({(k,y):round(tot[v,k,y],1) for k in("nonaccrual_musd","pd90_musd","modified_musd","e1_musd","balance_musd","nco_ytd_musd") for y in(25,26)})
