"""SHADE 2026-12-12: GAAP balance-sheet exposure proxies for US life writers from SEC companyfacts (XBRL, as filed).
Contact via scripts/sec_contact.py (gitignored setting; never printed). One request per company, paced.
Proxies only: XBRL does not tag private placements, affiliation or Level 3 totals consistently."""
import json, sys, time, urllib.request, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / 'scripts'))
from sec_contact import sec_ua
H={'User-Agent': sec_ua(), 'Accept-Encoding': 'identity'}
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=30) as r: return json.load(r)
NAMES=['MET','PRU','LNC','CRBG','EQH','BHF','PFG','JXN','FG','VOYA','CNO','GL','AFL','UNM']
EXTRA={'ATHENE':1527469}
TAGS={'investments':['Investments'],
 'mortgage_loans':['MortgageLoansOnRealEstate','MortgageLoansOnRealEstateCommercialAndConsumerNet','LoansAndLeasesReceivableNetReportedAmount'],
 'other_invested':['OtherInvestments','OtherLongTermInvestments','AlternativeInvestment','LimitedPartnershipInterestsAmount'],
 'equity_method':['EquityMethodInvestments'],
 'afs_debt':['AvailableForSaleSecuritiesDebtSecurities'],
 'equity':['StockholdersEquity'],
 'policyholder_deposits':['PolicyholderContractDeposits','PolicyholderFunds'],
 'fhlb_advances':['AdvancesFromFederalHomeLoanBanks','FederalHomeLoanBankAdvances'],
 'funds_withheld_liab':['FundsHeldUnderReinsuranceAgreementsLiability']}
tick=get('https://www.sec.gov/files/company_tickers.json'); time.sleep(0.3)
cik={v['ticker']:v['cik_str'] for v in tick.values()}
out={}
for t in NAMES+list(EXTRA):
    c=EXTRA.get(t) or cik.get(t)
    if not c: out[t]={'error':'no cik'}; continue
    try: f=get(f'https://data.sec.gov/api/xbrl/companyfacts/CIK{int(c):010d}.json')
    except Exception as e: out[t]={'error':type(e).__name__+' '+str(e)[:80]}; continue
    time.sleep(0.3); g=f.get('facts',{}).get('us-gaap',{}); row={'cik':c}
    for k,cands in TAGS.items():
        best=None
        for tag in cands:
            for x in g.get(tag,{}).get('units',{}).get('USD',[]):
                if x.get('form') in ('10-Q','10-K') and 'end' in x and (best is None or (x['end'],x['filed'])>(best[1],best[3])):
                    best=(x['val'],x['end'],tag,x['filed'],x.get('accn'))
        if best: row[k]={'val_musd':round(best[0]/1e6,1),'end':best[1],'tag':best[2],'filed':best[3],'accn':best[4]}
    out[t]=row
json.dump(out,open(sys.argv[1],'w'),indent=1)
for t,r in out.items():
    if 'error' in r: print(t,r['error']); continue
    def v(k): return f"{r[k]['val_musd']:>10,.0f}@{r[k]['end'][2:]}" if k in r else ' '*10+'—'+' '*8
    print(f"{t:7s}"+' '.join(v(k) for k in TAGS))
