import sys,re,html; sys.path.insert(0,"/tmp/claude-1000/s/489905437038/scratchpad"); from sec import g
from concurrent.futures import ThreadPoolExecutor
def txt(u):
    t=g(u); t=re.sub(r"(?s)<ix:header.*?</ix:header>"," ",t); return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)))
J=[("JELD 8-K","https://www.sec.gov/Archives/edgar/data/1674335/000119312526472333/",None,None),
("JELD 10-Q","https://www.sec.gov/Archives/edgar/data/1674335/000167433526000141/jeld-20260926.htm",r"2027 (Senior )?Notes|liquidity needs|Senior Notes due 2027",4),
("OPTU 10-Q","https://www.sec.gov/Archives/edgar/data/1702780/000170278026000074/optu-20260930.htm",r"substantial doubt|going concern|chapter 11|matur\w+ (in|on) (April|2027)",6),
("LILA 10-Q","https://www.sec.gov/Archives/edgar/data/1712184/000171218426000162/lila-20260930.htm",r"substantial doubt|LPR.{0,80}(maturit|refinanc|restructur|liability management|forbearance)",6),
("MPT 10-Q","https://www.sec.gov/Archives/edgar/data/1287865/000119312526451995/mpt-20260930.htm",r"2027 (notes|maturit)|due 2027|October 2027",5),
("LDI 10-Q","https://www.sec.gov/Archives/edgar/data/1831631/000183163126000116/ldi-20260930.htm",r"2027 Senior Notes|Senior Notes due 2027|exchange offer",4),
("MERC 10-Q list","https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=1333274&type=8-K&count=8&output=atom",None,None),
("FLL 10-Q","https://www.sec.gov/Archives/edgar/data/891482/000089148226000050/fll-20260930x10q.htm",r"substantial doubt|refinanc",5)]
def f(j):
    n,u,p,k=j
    try:
        if n=="JELD 8-K":
            i=g(u); L=re.findall(r'href="([^"]+d168719[^"]*8k[^"]*\.htm)"',i); t=txt("https://www.sec.gov"+L[0]); return n,[t[:6500]]
        t=txt(u)
        if p is None: return n,re.findall(r"20\d\d-\d\d-\d\d|items?.{0,60}",t)[:16]
        o=[];last=-999
        for m in re.finditer(p,t):
            if m.start()-last>900: o.append(t[max(0,m.start()-350):m.start()+550]); last=m.start()
            if len(o)>=k: break
        return n,o
    except Exception as e: return n,[repr(e)[:200]]
if __name__=="__main__":
  with ThreadPoolExecutor(3) as p:
      for n,o in p.map(f,J):
          print("\n#####",n); [print("-",x) for x in o]
