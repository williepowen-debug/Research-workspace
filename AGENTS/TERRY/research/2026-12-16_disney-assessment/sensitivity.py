# Sensitivity of the Sep-17-2027 120/110 put spread (natural $3.90) to TERRY's damage-branch assumptions.
import importlib.util,io,contextlib
spec=importlib.util.spec_from_file_location("m","model.py"); m=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
t=m.T(m.sep); nat=3.90
pay=lambda x:max(120-x,0)-max(110-x,0)
for pcut,med in [(0.10,-0.15),(0.17,-0.15),(0.27,-0.12),(0.30,-0.15)]:
    sim=m.mix(t,pcut,med,0.12)
    ev=sum(pay(x) for x in sim)/len(sim); pw=sum(1 for x in sim if x<=116.10)/len(sim)
    print(f"p_damage {pcut:.2f} median {med:+.2f}: P(DIS<=116.10 on 9/17/27) {pw:.2f}  EV/fill ${100*(ev-nat):+.0f}")
