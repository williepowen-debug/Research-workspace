"""Second companion cut (written after days.py showed insurers KIE -9.2% and consumer lenders falling with KRE):
life insurers vs P&C, alternative / private-credit managers, payment and crypto names. Same window, Yahoo closes."""
import numpy as np, yfinance as yf
G={'life':['MET','PRU','LNC','CRBG','EQH','BHF'],'pc':['TRV','ALL','CB','PGR','HIG'],'alt_mgr':['APO','BX','KKR','ARES','OWL','BLK'],
   'crypto_eq':['COIN','MSTR','HOOD'],'pay':['V','MA','PYPL'],'mortgage_reit':['AGNC','NLY','STWD','BXMT'],'card':['AXP','DFS','SYF','COF']}
allt=sorted({t for v in G.values() for t in v}|{'KRE'})
c=yf.download(allt,start='2026-11-20',end='2026-12-12',auto_adjust=False,progress=False)['Close']
r=np.log(c).diff()*100; w=r.loc['2026-11-30':'2026-12-11']; w=w[w['KRE'].notna()]
days=['2026-11-30','2026-12-03','2026-12-09','2026-12-11','2026-12-10']
for g,ts in G.items():
    ts=[t for t in ts if t in w and w[t].notna().sum()>5]
    m=w[ts].mean(1)
    print(f"{g:14s} window {m.sum():+6.2f} | "+' '.join(f"{d[5:]} {m.loc[d]:+.2f}" for d in days)+f" | names {ts}")
print(f"{'KRE':14s} window {w['KRE'].sum():+6.2f} | "+' '.join(f"{d[5:]} {w['KRE'].loc[d]:+.2f}" for d in days))
