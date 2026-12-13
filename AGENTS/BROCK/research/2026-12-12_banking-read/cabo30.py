# BROCK 12/12: CABO 30-completed-close average through 12/11 and flat-price crossing of the $2.64 line (yfinance vendor closes, not official). Run from repo root.
import yfinance as yf, warnings; warnings.filterwarnings('ignore')
s=yf.download('CABO',period='3mo',interval='1d',auto_adjust=False,progress=False)['Close'].squeeze().dropna()
s=s[s.index<='2026-12-11']
w=s.iloc[-30:]; print('window',w.index[0].date(),'->',w.index[-1].date(),'n',len(w),'avg30',round(w.mean(),3))
print(s.iloc[-8:].round(2).to_string())
# flat-price projection: sessions until avg < 2.64 at flat 3.95 and flat 1.50
import numpy as np
for flat in (3.95,2.00,1.50):
    vals=list(s.iloc[-30:]); k=0
    while np.mean(vals)>=2.64 and k<40: vals=vals[1:]+[flat]; k+=1
    print('flat',flat,'sessions to <2.64:',k if k<40 else 'never in 40')
