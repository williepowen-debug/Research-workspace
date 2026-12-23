import sys,json,re,datetime as dt,collections,time
S="/tmp/claude-1000/s/489905437038/scratchpad/"; sys.path.insert(0,S); from sec import g
from concurrent.futures import ThreadPoolExecutor
A=json.load(open(S+"bonds.json")); M=json.load(open(S+"map.json")); T=json.loads(open(S+"tick.json").read())
tk={v["ticker"]:(v["cik_str"],v["title"]) for v in T.values()}
H=dict(p.split(":") for p in """071734:BHC 55342U:MPT 428040:HTZ 126307:OPTU 521088:LDI 20451R:CODI 38431A:EAF 12543D:CYH 131477:CLMT 45174H:IHRT 50201D:LILA 91740P:USAC 24665F:DKL 02406P:AXL 451102:IEP 44409M:HPP 57164P:VAC 18064P:CLVT 81282U:PRKS 716964:ONIT 62922L:NGL 43284M:HGV 98372M:XHR 88830M:TWI 20679L:CNDT 913229:UWMC 62886H:NCLH 038522:ARMK 573334:MMLP 893830:RIG 40390D:HLF 039653:ACA 91835H:VRRM 857691:RRR 20848V:CCSI 81105D:SSP 74168R:PRMB 98981B:GTM 12769G:CZR 367398:GTES 92922P:WTI 64083Y:CTOS 20752T:VSAT 68245X:QSR 013092:ACI 01309Q:ACI 47216F:JAZZ 398905:GPI 538034:LYV 28415L:ESTC 513075:LAMR 37954F:GLP 524660:LEG 70932M:PFSI 38016L:GDDY 57665R:MTCH 77311W:RKT 96950G:WSC 96949V:WSC 98313R:WYNN 225310:CACC 1248EP:CHTR 95081Q:WCC 00109L:ADT 105340:BDN 432833:HLT 44701Q:HUN 05352T:AVTR 749571:RHP 40410K:FUL 76135C:REZI 013822:AA 159864:CRL 92676X:VIK 01879N:ARLP 65342Q:XIFR 87265H:TPH 896522:TRN 222070:COTY 775631:RBC 00253P:AIR 38528U:LOPE 315289:FGPR 124857:PSKY 17027N:CHO 21979L:CODQL""".split())
miss=[t for t in H.values() if t not in tk]; print("tickers not found",miss)
m={k:v for k,v in M["m"].items()}; m.update({k:tk[t][0] for k,t in H.items() if t in tk}); m["70478J"]=1381531; m.setdefault("126307",1702780)
rank={"BB":0,"B":1,"CCC":2}; C={}
for r in A:
    if r["mat"]>="2030": continue
    c=m.get(r["cusip"][:6])
    if not c: continue
    d=C.setdefault(c,dict(cik=c,tier="BB",bonds=[])); d["bonds"].append((r["mat"],r["cpn"],round(r["px"],1),r["tier"],r["par"]))
    if rank[r["tier"]]>rank[d["tier"]]: d["tier"]=r["tier"]
allq=[r for r in A if r["mat"]<"2030"]
for t in rank: x=[r for r in allq if r["tier"]==t]; print(t,"issuers",len({r["cusip"][:6] for r in x}),"mapped",len({r["cusip"][:6] for r in x if r["cusip"][:6] in m}),"face %.0f%%"%(100*sum(r["par"] for r in x if r["cusip"][:6] in m)/sum(r["par"] for r in x)))
D=lambda s:dt.date.fromisoformat(s)
def ttm(F,tags):
    best=None
    for tag in tags:
        u=[x for x in F.get(tag,{}).get("units",{}).get("USD",[]) if "start" in x and x["form"][:4] in("10-K","10-Q")]
        if not u: continue
        e=max(x["end"] for x in u); by={}
        for x in sorted(u,key=lambda x:x["filed"]): by[(x["start"],x["end"])]=x["val"]
        yr=[k for k in by if 350<=(D(k[1])-D(k[0])).days<=380]
        if not yr: continue
        fy=max(yr,key=lambda k:k[1]); v=by[fy]; end=fy[1]
        ytd=[k for k in by if abs((D(k[0])-D(fy[1])).days-1)<=6 and k[1]>fy[1]]
        if ytd:
            k=max(ytd,key=lambda k:k[1]); L=(D(k[1])-D(k[0])).days
            pr=[p for p in by if abs((D(k[0])-D(p[0])).days-365)<=8 and abs((D(p[1])-D(p[0])).days-L)<=8]
            if pr: v=v+by[k]-by[pr[0]]; end=k[1]
        if best is None or end>best[1]: best=(v,end,tag)
    return best
def inst(F,tags):
    b=None
    for t in tags:
        u=[x for x in F.get(t,{}).get("units",{}).get("USD",[]) if x["form"][:4] in("10-K","10-Q")]
        if u:
            x=max(u,key=lambda x:(x["end"],x["filed"]))
            if b is None or x["end"]>b[1]: b=(x["val"],x["end"],t)
    return b
P="LongTermDebtMaturitiesRepaymentsOfPrincipal"
def one(c):
    d=C[c]
    try:
        s=json.loads(g(f"https://data.sec.gov/submissions/CIK{int(c):010d}.json")); d["name"]=s["name"]; d["sic"]=s["sic"]; d["tick"]=(s["tickers"] or [""])[0]
        F=json.loads(g(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{int(c):010d}.json"))["facts"].get("us-gaap",{})
        d["op"]=ttm(F,["OperatingIncomeLoss"]); d["pti"]=ttm(F,["IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest","IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments"])
        d["da"]=ttm(F,["DepreciationDepletionAndAmortization","DepreciationAmortizationAndAccretionNet","DepreciationAndAmortization","DepreciationDepletionAndAmortizationIncludingDiscontinuedOperations"])
        d["int"]=ttm(F,["InterestExpense","InterestExpenseNonoperating","InterestExpenseDebt","InterestAndDebtExpense","InterestIncomeExpenseNonoperatingNet","InterestIncomeExpenseNet"])
        d["ip"]=ttm(F,["InterestPaidNet","InterestPaid"]); d["cfo"]=ttm(F,["NetCashProvidedByUsedInOperatingActivities","NetCashProvidedByUsedInOperatingActivitiesContinuingOperations"])
        d["cx"]=ttm(F,["PaymentsToAcquirePropertyPlantAndEquipment","PaymentsToAcquireProductiveAssets","PaymentsToAcquireOilAndGasPropertyAndEquipment"])
        d["debt"]=inst(F,["DebtInstrumentCarryingAmount","LongTermDebt","DebtLongtermAndShorttermCombinedAmount","LongTermDebtNoncurrent","LongTermDebtAndCapitalLeaseObligationsIncludingCurrentMaturities","LongTermDebtAndCapitalLeaseObligations","SeniorNotes"])
        d["cash"]=inst(F,["CashAndCashEquivalentsAtCarryingValue","CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents"])
        d["mt"]={k:inst(F,[P+k]) for k in("InNextTwelveMonths","InYearTwo","InYearThree","InYearFour","InYearFive")}
    except Exception as e: d["err"]=repr(e)[:80]
t0=time.time()
with ThreadPoolExecutor(6) as p: list(p.map(one,list(C)))
json.dump(list(C.values()),open(S+"fin.json","w")); print("companies",len(C),"errors",sum("err" in d for d in C.values()),round(time.time()-t0),"s")
for k in("op","da","int","cfo","ip","cx","debt"): print(k,sum(1 for d in C.values() if d.get(k)),end="; ")
print("maturity table",sum(1 for d in C.values() if d.get("mt",{}).get("InYearTwo")))
