# BROCK 12/21: CABO 30-completed-close average through Fri 12/18 and the close today (12/21) needed to put the 30-close average under $2.64 (yfinance vendor closes, not official NYSE). Run from repo root.
import yfinance as yf, warnings, numpy as np; warnings.filterwarnings('ignore')
s=yf.download('CABO',period='4mo',interval='1d',auto_adjust=False,progress=False)['Close'].squeeze().dropna()
s=s[s.index<='2026-12-18']
w=s.iloc[-30:]; print('window',w.index[0].date(),'->',w.index[-1].date(),'n',len(w),'avg30',round(w.mean(),4),'sum',round(w.sum(),4))
print(s.iloc[-12:].round(3).to_string())
# close today X such that mean(w[1:]+[X]) < 2.64
need=2.64*30-w.iloc[1:].sum(); print('drops out next:',w.index[0].date(),round(w.iloc[0],3),'| close 12/21 needed for avg<2.64: <',round(need,3))
for flat in (2.45,2.20,2.00,1.80):
    vals=list(w); k=0
    while np.mean(vals)>=2.64 and k<40: vals=vals[1:]+[flat]; k+=1
    print('flat',flat,'sessions to <2.64:',k if k<40 else 'never in 40')
