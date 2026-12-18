import re,sys
src=open('/home/willi/Research-workspace/AGENTS/REGINALD/reports/2026-12-18_after-close/grade_settled.py').read()
head=src.split('if "--selftest" in sys.argv')[0]
ns={}; exec(compile(head,'g','exec'),ns)
for v in (60.00,59.99,59.9900016784668,59.995,59.994998931884766,59.9950001,59.999996,59.9949,60.005):
    print(repr(v),'evening grader:',ns['kre_state'](v,v),'| morning monitor round():',round(float(v),2),'->','FIRED' if round(float(v),2)<60 else 'NOT FIRED')
