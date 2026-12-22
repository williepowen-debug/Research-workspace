import pickle
R=pickle.load(open('pik.pkl','rb'))
ok=[r for r in R if r[2] and r[4] and r[5] and r[6] and r[8] and r[9]]
s=lambda k:sum(r[k] for r in ok)
print(len(ok),'TII',s(2)/1e9,s(6)/1e9,'NII',s(4)/1e9,s(8)/1e9,'IntExp',s(5)/1e9,s(9)/1e9,'NII+IE / IE',(s(4)+s(5))/s(5),(s(8)+s(9))/s(9))
