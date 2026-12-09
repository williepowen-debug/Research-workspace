import importlib.util, sys
sys.dont_write_bytecode = True
def load(n, p):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
v6 = load("v6", "cr_v5.py"); v5 = load("v5h", "cr_v4.py")
names_v5 = {n for n, _ in v5.FIXTURES}
new = [n for n, _ in v6.FIXTURES if n not in names_v5]
# re-evaluate the new fixtures' INPUTS under v5's classifier by rebinding the module globals the expressions use
src = open("cr_v5.py", encoding="utf-8").read()
start = src.index("FIXTURES = [")
end = src.index("\n]\n", start) + 3
g = dict(vars(v6)); g.update({k: getattr(v5, k) for k in ("classify_self_consumer", "self_hits_split")})
exec(src[start:end], g)
res = dict(g["FIXTURES"])
fail = [n for n in new if not res[n]]
print(f"new fixtures: {len(new)}; FAIL on v5 code: {len(fail)}; pass on v5 code: {len(new) - len(fail)}")
for n in new: print(("FAIL " if not res[n] else "pass ") + n)
