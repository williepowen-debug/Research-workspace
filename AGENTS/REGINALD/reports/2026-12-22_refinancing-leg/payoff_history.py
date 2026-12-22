# Reads each quarter's FLG par payoffs and VLY maturity outcomes from 8-K Item 2.02 exhibits. Needs a local sec.py with get() (SEC_CONTACT from the ignored setting).
import sys;sys.path.insert(0,'.');exec(open('sec.py').read().split('if __name__')[0])
import html as H
for t,c in(("FLG",910073),("VLY",714310)):
    j=json.loads(get(f"https://data.sec.gov/submissions/CIK{c:010d}.json"))['filings']['recent']
    for i in range(len(j['form'])):
        if j['form'][i]=='8-K' and '2.02' in j['items'][i] and j['filingDate'][i]>='2025-07-01':
            a=j['accessionNumber'][i];b=f"https://www.sec.gov/Archives/edgar/data/{c}/{a.replace('-','')}/"
            print("##",t,j['filingDate'][i],a)
            try: L=[x['name'] for x in json.loads(get(b+"index.json"))['directory']['item'] if x['name'].endswith('.htm') and x['name'][0]!='R']
            except Exception as e: print(e);continue
            for n in L:
                x=re.sub(r'\s+',' ',H.unescape(re.sub(r'<[^>]+>',' ',get(b+n).decode('utf8','replace'))))
                pats=[r"[^.•]{0,140}par payoffs? [^•]{0,200}",r"CRE payoffs at par of[^•]{0,260}"] if t=="FLG" else [r"Outcome for Maturing CRE Loans.{0,220}",r"Commercial Real Estate by Contractual Maturity \(\$mm\).{0,120}"]
                for p in pats:
                    for m in list(re.finditer(p,x,re.I))[:2]: print("  ",n[:28],m[0][:420])
