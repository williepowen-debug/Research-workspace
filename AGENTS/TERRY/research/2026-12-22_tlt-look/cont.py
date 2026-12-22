"""Does the 20Y keep going after a big one-day move? FRED DGS20 closes since 2022; continuation = same-direction change over next H sessions."""
import sys,statistics as st
sys.path.insert(0,'FORGE/tools/market-data');import fetch
s=sorted((r['date'],float(r['value'])) for r in fetch.fred_fetch('DGS20',limit=20000) if r['value'] not in('.',None,''))
d=[a for a,_ in s];v=[b for _,b in s];i0=next(i for i,x in enumerate(d) if x>='2022-01-01');H=25
def rep(nm,ix,sg):
    c=[sg*(v[i+H]-v[i])*100 for i in ix if i+H<len(v)]
    k=[];[k.append(i) for i in ix if i+H<len(v) and (not k or i-k[-1]>=H)]
    if c:print(f"{nm}: n={len(c)} separate~{len(k)} mean {st.mean(c):+.1f} median {st.median(c):+.0f} same-way {sum(x>0 for x in c)/len(c):.0%} >=10bp further {sum(x>=9.999 for x in c)/len(c):.0%} >=10bp back {sum(x<=-9.999 for x in c)/len(c):.0%}")
R=range(i0,len(v)-H)
for th in(5,8):
    rep(f"up {th}+",[i for i in R if (v[i]-v[i-1])*100>=th-.001],1);rep(f"down {th}+",[i for i in R if (v[i]-v[i-1])*100<=-th+.001],-1)
rep("all days, up sense",list(R),1);rep("all days, down sense",list(R),-1)
t=__import__('json')
t10=sorted((r['date'],float(r['value'])) for r in fetch.fred_fetch('DGS10',limit=20000) if r['value'] not in('.',None,''))
w=dict(t10);x=[i for i in R if d[i]>='2026-01-01' and w.get(d[i],0)>5.0 and w.get(d[i-1],9)>5.0 and w.get(d[i-2],9)<=5.0]
print('second close >5.00 dates 2026',[d[i] for i in x]);rep("10Y second close over 5.00",x,1)
x=[i for i in range(i0,len(v)) if d[i]>='2026-01-01' and w.get(d[i],0)>=5.10 and w.get(d[i-1],9)<5.10];print('10Y closes to 5.10+',[(d[i],round((v[min(i+H,len(v)-1)]-v[i])*100)) for i in x])
