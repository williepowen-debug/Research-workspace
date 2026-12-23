import sys,re,json,collections,datetime as dt
import xml.etree.ElementTree as ET
sys.path.insert(0,"/tmp/claude-1000/s/489905437038/scratchpad"); from sec import g
from concurrent.futures import ThreadPoolExecutor
F={"CCC":"000100371526004616","B":"000100371526004612","BB":"000100371526004626"}
def load(k):
    x=ET.fromstring(g(f"https://www.sec.gov/Archives/edgar/data/1879238/{F[k]}/primary_doc.xml")); n={"n":x.tag.split("}")[0][1:]}; R=[]
    for s in x.iterfind(".//n:invstOrSec",n):
        t=lambda a:(s.find(f".//n:{a}",n).text if s.find(f".//n:{a}",n) is not None else None)
        if not t("maturityDt") or t("units")!="PA" or float(t("balance"))<=0: continue
        R.append(dict(tier=k,name=t("name"),title=t("title"),lei=t("lei"),cusip=t("cusip"),cty=t("invCountry"),par=float(t("balance")),px=100*float(t("valUSD"))/float(t("balance")),mat=t("maturityDt"),cpn=float(t("annualizedRt")or 0)))
    return R
with ThreadPoolExecutor(3) as p: A=sum(p.map(load,F),[])
json.dump(A,open("/tmp/claude-1000/s/489905437038/scratchpad/bonds.json","w"))
print(len(A),A[0],A[200]); q=[r for r in A if r["mat"]<"2030"]; print("to 2029",collections.Counter(r["tier"] for r in q),"cusip6",len({r["cusip"][:6] for r in q}),collections.Counter(r["cty"] for r in q).most_common(6))
t=g("https://www.sec.gov/files/company_tickers.json"); open("/tmp/claude-1000/s/489905437038/scratchpad/tick.json","w").write(t); print(len(json.loads(t)))
