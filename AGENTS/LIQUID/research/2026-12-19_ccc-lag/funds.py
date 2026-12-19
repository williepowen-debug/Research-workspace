"""Traded-fund check: do the market-priced tier funds say the same as the marks? vendor closes + cash distributions."""
import yfinance as yf,warnings; warnings.filterwarnings('ignore')
T=['XCCC','XB','XBB','HYG','JNK','SPHY','SPY','IEI']
h=yf.download(T,start='2026-11-20',end='2026-12-19',auto_adjust=False,actions=True,progress=False)
C,V,X=h['Close'],h['Volume'],h['Dividends']; C.index=[i.strftime('%m/%d') for i in C.index]; X.index=C.index; V.index=C.index
print(C.round(2).to_string()); print(X[(X>0).any(axis=1)].to_string()); print('XCCC volume',V['XCCC'].astype(int).to_dict())
for a,b in (('11/27','12/03'),('12/02','12/15'),('12/03','12/17'),('12/15','12/17'),('12/02','12/17')):
    i=list(C.index); s=slice(i.index(a)+1,i.index(b)+1)
    print(a,'->',b,{t:round(((C[t][b]+X[t].iloc[s].sum())/C[t][a]-1)*100,2) for t in T})
