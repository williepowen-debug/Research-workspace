"""SHADE 2026-12-12: does the 11/27->12/11 life fall sort by sponsor tie (variable a, classification fixed in the record
before this run) and by the annuity-dominant proxy (variable d, categorical, labelled a proxy)?"""
import json, sys
from scipy.stats import mannwhitneyu, spearmanr, pointbiserialr
o=json.load(open(sys.argv[1]))['names']
U=['MET','PRU','LNC','CRBG','EQH','BHF','PFG','JXN','FG','VOYA','CNO','GL','AFL','UNM']
SP={'CRBG':1,'FG':1,'JXN':1,'LNC':1}           # a: sponsor own/stake/strategic-IMA tie (BHF handled both ways)
AN={'BHF':1,'JXN':1,'CRBG':1,'EQH':1,'FG':1,'LNC':1}  # d proxy: annuities the dominant liability/sales line
def run(label, U, cls, measure, bhf=None):
    xs=[]; ys=[]
    for t in U:
        c=cls.get(t,0)
        if t=='BHF' and bhf is not None: c=bhf
        xs.append(c); ys.append(o[t][measure] if '/' not in measure else o[t][measure.split('/')[0]][measure.split('/')[1]])
    yes=[y for x,y in zip(xs,ys) if x]; no=[y for x,y in zip(xs,ys) if not x]
    rho,p=spearmanr(xs,ys); mw=mannwhitneyu(yes,no,alternative='less')
    print(f"{label:34s} {measure:22s} n={len(U)} yes={len(yes)} med_yes={sorted(yes)[len(yes)//2]:+6.2f} med_no={sorted(no)[len(no)//2]:+6.2f} rho={rho:+.2f} p2={p:.3f} MW_one_sided_p={mw.pvalue:.3f}")
for m in ['log_window','resid_window','daily_resid/2026-12-10','daily_resid/2026-12-11']:
    run('a sponsor (BHF=no)',U,SP,m,bhf=0)
    run('a sponsor (BHF=yes, pending buyout)',U,SP,m,bhf=1)
    U2=[t for t in U if t not in ('BHF','PFG')]
    run('a sponsor ex BHF,PFG',U2,SP,m)
    run('d annuity-dominant proxy',U,AN,m)
    run('d annuity proxy ex BHF,PFG',U2,AN,m)
    print()
# overlap check: a and d share members
print('a&d overlap:',sorted(set(SP)&set(AN)),'| a only:',sorted(set(SP)-set(AN)),'| d only:',sorted(set(AN)-set(SP)))
