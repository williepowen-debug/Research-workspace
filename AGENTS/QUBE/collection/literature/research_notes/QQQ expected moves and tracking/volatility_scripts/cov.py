import sys, numpy as np, pandas as pd
import pathlib; root=str(pathlib.Path(__file__).resolve().parents[4])+'/'
# QQQ adjusted OHLC (yfinance multiindex csv)
q=pd.read_csv(root+'volatility/out/ohlc_adjusted.csv',header=[0,1],index_col=0)
q=q.iloc[:, :]
q.index=pd.to_datetime(q.index,errors='coerce'); q=q[q.index.notna()]
Q=pd.DataFrame({k:q[(k,'QQQ')].astype(float) for k in ['Open','High','Low','Close']}).dropna()
n=pd.read_csv(root+'prices/NDX.csv',index_col=0,parse_dates=True)[['Open','High','Low','Close']].astype(float).dropna()
n=n[n.index<='2026-12-02']
def stats(df,name,start,excl=None,ohlc=True):
    c=df['Close']; r=np.log(c).diff()
    o,h,l=np.log(df['Open']),np.log(df['High']),np.log(df['Low']); cl=np.log(c)
    ov=o-cl.shift(1); oc=cl-o; u=h-o; d=l-o
    rs=u*(u-oc)+d*(d-oc)
    f={}
    f['RV20cc']=r.rolling(20).std()
    f['RV63cc']=r.rolling(63).std()
    f['RV252cc']=r.rolling(252).std()
    lam=0.94; v=r.pow(2).ewm(alpha=1-lam,adjust=False).mean(); f['EWMA.94']=np.sqrt(v)
    if ohlc:
        N=20;k=0.34/(1.34+(N+1)/(N-1))
        yz=ov.rolling(N).var()+k*oc.rolling(N).var()+(1-k)*rs.rolling(N).mean()
        f['YZ20']=np.sqrt(yz)
        f['Park20(no gap)']=np.sqrt(((h-l)**2).rolling(N).mean()/(4*np.log(2)))
    F=pd.DataFrame(f).shift(1)  # info to t-1 forecasts day t
    m=r.index>=start
    if excl: m&=~((r.index>=excl[0])&(r.index<=excl[1]))
    rr=r[m]; FF=F[m]
    out=[]
    # unconditional in-sample sd
    s=rr.std(); z=rr/s
    from scipy.stats import kurtosis
    out.append((name,'1d','full-sample sd (in-sample)',len(z),(z.abs()<=1).mean(),(z.abs()<=2).mean(),(z.abs()>3).mean(),kurtosis(z,fisher=True)))
    for col in FF:
        zz=(rr/FF[col]).dropna()
        out.append((name,'1d',col,len(zz),(zz.abs()<=1).mean(),(zz.abs()<=2).mean(),(zz.abs()>3).mean(),kurtosis(zz,fisher=True)))
    # 5-day non-overlapping (Fri-ish): every 5th day, forecast sqrt(5)*daily from day before window
    r5=r.rolling(5).sum()
    idx=np.arange(len(r)); sel=pd.Series(idx%5==0,index=r.index)&pd.Series(m,index=r.index)
    F5=pd.DataFrame(f).shift(5)
    r5s=r5[sel]; s5=r5s.std(); z=r5s/s5
    out.append((name,'5d','full-sample 5d sd (in-sample)',len(z.dropna()),(z.abs()<=1).mean(),(z.abs()<=2).mean(),(z.abs()>3).mean(),kurtosis(z.dropna())))
    for col in F5:
        zz=(r5s/(np.sqrt(5)*F5[col][sel])).dropna()
        out.append((name,'5d',col+' x sqrt5',len(zz),(zz.abs()<=1).mean(),(zz.abs()<=2).mean(),(zz.abs()>3).mean(),kurtosis(zz)))
    # 21d forecast accuracy: realized var next 21 days vs forecast var (MSE on vol, QLIKE)
    rv21f=r.pow(2).rolling(21).mean().shift(-20)  # mean sq ret days t..t+20
    acc=[]
    for col in F:
        fv=F[col]**2; a=pd.concat([rv21f,fv],axis=1).dropna(); a=a[(a.index>=start)]
        if excl: a=a[~((a.index>=excl[0])&(a.index<=excl[1]))]
        y,x=a.iloc[:,0],a.iloc[:,1]
        ql=(y/x-np.log(y/x)-1).mean(); rmse=np.sqrt(((np.sqrt(y)-np.sqrt(x))**2).mean())*np.sqrt(252)
        acc.append((name,col,len(a),ql,rmse))
    return out,acc
res=[];acc=[]
for a in [stats(Q,'QQQ','2004-01-01'),stats(n,'NDX','1986-01-01',('1999-01-01','2003-12-31'),ohlc=False),stats(n,'NDX-1986on-all','1986-01-01',None,ohlc=False)]:
    res+=a[0];acc+=a[1]
pd.set_option('display.width',200)
print(pd.DataFrame(res,columns=['series','h','forecast','n','cov1sd','cov2sd','share>3sd','excess_kurt']).round(4).to_string())
print(pd.DataFrame(acc,columns=['series','forecast','n','QLIKE(21d var)','RMSE vol ann']).round(4).to_string())
# NDX ohlc validity check: share of days with High==Low or Open==prior close
nn=n[n.index>='1986-01-01']; print('NDX days open==prev close share by era:')
for a,b in [('1986','1998'),('1999','2003'),('2004','2026')]:
    s=nn.loc[a:b]; print(a,b, round((s['Open']==s['Close'].shift(1)).mean(),3), round((s['High']==s['Low']).mean(),3))
