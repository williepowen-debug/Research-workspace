import subprocess,re,pandas as pd,numpy as np,yfinance as yf
def fred(s,n):
    t=subprocess.run(['python3','FORGE/tools/market-data/fetch.py','fred',s,'--periods',str(n)],capture_output=True,text=True,cwd='/home/willi/Research-workspace').stdout
    z=re.findall(r'([0-9,.]+) \((20[0-9-]+)\)',t);return pd.Series({pd.Timestamp(d):float(v.replace(',','')) for v,d in z}).sort_index()
hy=fred('BAMLH0A0HYM2',1000)*100;print('HY n',len(hy),hy.index[0].date())
for thr in (15,20,25,35):
    a=[(hy.iloc[i+1:i+8].max()-hy.iloc[i])>=thr for i in range(len(hy)-7)]
    b=[(hy.iloc[i+1:i+8].max()-hy.iloc[i])>=thr for i in range(len(hy)-7) if 330<=hy.iloc[i]<=400]
    print('max rise in 7 cells >=',thr,round(np.mean(a),3),len(a),'| from 330-400:',round(np.mean(b),3) if b else None,len(b))
e=[(hy.iloc[i+9]-hy.iloc[i])>=-13 for i in range(len(hy)-9)];print('9 cells on, >= -13bp:',round(np.mean(e),3),' from 330-400:',round(np.mean([(hy.iloc[i+9]-hy.iloc[i])>=-13 for i in range(len(hy)-9) if 330<=hy.iloc[i]<=400]),3))
ten=fred('DGS10',1000);sp=fred('SP500',1000)
b=yf.download('BZ=F',start='2023-01-01',progress=False,auto_adjust=False)['Close'].squeeze()
b2=yf.download(['BZG27.NYM','BZH27.NYM'],start='2026-09-01',progress=False,auto_adjust=False)['Close'];print(b2.tail(4).round(2).to_string())
def joint(br):
    q=pd.DataFrame({'t':ten.diff()*100,'s':np.log(sp).diff()*100,'b':np.log(br).diff()*100}).dropna()
    m=(q.b>=1)&(q.s<=-0.5)&(q.t>=2);print(len(q),'days joint',m.sum(),[str(i.date()) for i in q.index[m]][-12:])
    m=m.astype(int);w=m.rolling(7).sum().dropna();print('7-day windows with >=1',round((w>=1).mean(),3),'>=2',round((w>=2).mean(),3))
joint(b2['BZG27.NYM']);joint(b)
q=pd.DataFrame({'t':ten.diff()*100,'b':np.log(b).diff()*100}).dropna()
r=q.b.rolling(16).corr(q.t).dropna();print('16d corr BZ=F v 10Y since',r.index[0].date(),'n',len(r),r.describe().round(2).to_dict(),'share>=0.75',round((r>=.75).mean(),4),'last dates>=.75',[str(i.date()) for i in r.index[r>=.75]][-8:]);print(r.loc['2026-03-01':].resample('ME').mean().round(2).to_dict())
