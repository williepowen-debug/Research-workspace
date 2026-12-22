import csv,collections as C,statistics as st,pickle
sub={}
for z in('2026_11','2026_10'):
    for r in csv.DictReader(open(f'x{z}/datasets/sub.tsv',encoding='utf8'),delimiter='\t'):
        if r['period']=='20260930' and r['form'].startswith('10-Q'): sub[r['adsh']]=(r['cik'],r['name'])
AFF=('Affiliat','AFFIL')
D=C.defaultdict(dict); T=C.defaultdict(lambda:C.defaultdict(dict))
for z in('2026_11','2026_10'):
    for l in open(f'nd_{z}.tsv',encoding='utf8',errors='replace'):
        p=l.rstrip('\n').split('\t')
        if len(p)<9 or p[0] not in sub or p[4]!='1' or p[3] not in('20260930','20250930') or p[5]!='USD': continue
        try: v=float(p[8])
        except: continue
        c=sub[p[0]][0]
        if p[6]=='': D[(c,p[3])][p[1]]=v
        elif p[7]=='1' and 'IssuerAffiliationAxis' in p[6]: T[(c,p[3])][p[1]][p[6]]=v
def g(c,d,*tags):
    for t in tags:
        if t in D[(c,d)]: return D[(c,d)][t]
    for t in tags:
        x=T[(c,d)].get(t)
        if x: return sum(x.values())
R=[]
for a,(c,n) in sub.items():
    row=[]
    for d in('20260930','20250930'):
        tii=g(c,d,'GrossInvestmentIncomeOperating','GrossInvestmentIncomeOperatingAndNonoperating','InvestmentIncomeOperating')
        b=g(c,d,'InterestAndDividendIncomeOperatingPaidInKind')
        i=g(c,d,'InterestIncomeOperatingPaidInKind','PaidInKindInterest','PaidInKindInterestIncome','InterestIncomePaidInKind','PaymentInKindInterestIncome'); dv=g(c,d,'DividendIncomeOperatingPaidInKind','PaymentInKindDividendIncome')
        pk=b if b is not None else ((i or 0)+(dv or 0) if (i is not None or dv is not None) else None)
        nii=g(c,d,'InvestmentIncomeOperatingAfterExpenseAndTax','NetInvestmentIncome','InvestmentIncomeNet','InvestmentIncomeOperatingAfterExpenseBeforeTax')
        ie=g(c,d,'InterestExpenseOperating','InterestExpense','InterestExpenseDebt','InterestAndDebtExpense')
        row+=[tii,pk,nii,ie]
    R.append((c,n,*row))
pickle.dump(R,open('pik.pkl','wb'))
ok=[r for r in R if r[2] and r[6] and r[3] is not None and r[7] is not None and r[2]>0 and r[6]>0]
print('10-Q filers',len(R),'usable both',len(ok))
s=lambda k:sum(r[k] for r in ok)
print('TII Q3-26 %.0fM Q3-25 %.0fM  PIK %.0f %.0f  share %.2f%% vs %.2f%%'%(s(2)/1e6,s(6)/1e6,s(3)/1e6,s(7)/1e6,100*s(3)/s(2),100*s(7)/s(6)))
a=[100*r[3]/r[2] for r in ok]; b=[100*r[7]/r[6] for r in ok]
print('median',round(st.median(a),2),round(st.median(b),2),'up',sum(x>y for x,y in zip(a,b)),'down',sum(x<y for x,y in zip(a,b)),'>10%',sum(x>10 for x in a),sum(x>10 for x in b))
for r in sorted(ok,key=lambda r:-r[2])[:34]: print(f"{r[0]:>8} {r[1][:34]:34} TII {r[2]/1e6:7.1f} pik% {100*r[3]/r[2]:5.1f} yr ago {100*r[7]/r[6]:5.1f}")
print('TOP pik%'); 
for r in sorted([r for r in ok if r[2]>1e7],key=lambda r:-r[3]/r[2])[:16]: print(f"{r[0]:>8} {r[1][:34]:34} TII {r[2]/1e6:7.1f} pik% {100*r[3]/r[2]:5.1f} yr ago {100*r[7]/r[6]:5.1f}")
print('missing big:',[(r[1][:25],r[2],r[3],r[6],r[7]) for r in R if r not in ok and (r[2] or 0)>6e7])
