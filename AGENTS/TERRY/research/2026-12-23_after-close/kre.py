"""KRE: chance of at least one daily close at or under $60.00 in 5 sessions from $61.01, no drift; barrier shifted for daily closes (0.5826*sigma*sqrt(dt))."""
from math import *
N=lambda x:.5*(1+erf(x/sqrt(2)))
for v in(.17,.20,.25,.27):
    s=v*sqrt(5/252); d=.5826*v*sqrt(1/252); print(f"vol {v:.2f}: {2*N((log(60/61.01)-d)/s):.2f}")
