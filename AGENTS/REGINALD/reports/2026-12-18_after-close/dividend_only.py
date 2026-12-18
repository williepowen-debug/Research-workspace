"""Of the paths where KRE closes under 60.00 in the 8 sessions to 12/31 with a 0.41 dividend off from session 1,
how often is the FIRST such close carried by the dividend alone (close + 0.41 at or above 60.00)?"""
import yfinance as yf, datetime as dt
px=yf.download('KRE',start='2006-06-01',end='2026-12-19',auto_adjust=False,progress=False)['Close']['KRE'].dropna()
adj=px.values; P=float(adj[-1]); N=8; D=0.41; L=60.0
print('pulled',dt.datetime.now().strftime('%F %T'),'last',px.index[-1].date(),round(P,2))
def run(name,ok):
    n=f=only=d1=d1only=0
    for i in range(12,len(adj)-N):
        if not ok(i): continue
        n+=1; first=None
        for k in range(1,N+1):
            c=round(P*adj[i+k]/adj[i]-D,2)
            if c<L: first=(k,c); break
        if first:
            f+=1; o=round(first[1]+D,2)>=L; only+=o
            if first[0]==1: d1+=1; d1only+=o
    print(f'{name}: starts {n}, fires {f/n:.0%}, first fire carried by the dividend alone {only/n:.0%} of starts; on 12/21 fires {d1/n:.0%}, dividend alone {d1only/n:.0%}')
yr=px.index.year
run('all since 2006',lambda i:True); run('since 2023',lambda i:yr[i]>=2023)
run('after a 12-session fall of 10% or more',lambda i:adj[i]/adj[i-12]<=0.9)
run('same, since 2010',lambda i:adj[i]/adj[i-12]<=0.9 and yr[i]>=2010)
