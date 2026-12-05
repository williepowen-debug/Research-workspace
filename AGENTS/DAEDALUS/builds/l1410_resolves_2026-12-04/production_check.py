#!/usr/bin/env python3
"""L1410 production check: the patched writer against a TEMP COPY of the live ORCH_LOG. Never writes the live ledger.

    python3 AGENTS/DAEDALUS/builds/l1410_resolves_2026-12-04/production_check.py <repo-root> [--scripts <dir>] [--since 2026-12-01]

1. `check` on the copy (legacy rows stay valid: rc 0 expected).
2. Replay: every row dated >= --since that carries a closeout_v1 block is judged against the rows above it, as the
   writer would have judged it at append time. Prints ACCEPT / REFUSE counts and each refusal's first line.
3. Appends to the copy, through the real `append` path with a temp view: an unrelated launch row (expect rc 0), a receipt
   for that launch without `resolves` (expect rc 2, the refusal carrying the key), then the receipt with the key the
   refusal printed (expect rc 0, and the reader reads the launch ASKED_RECEIPT).
rc 0 when all three hold, 1 otherwise. Live file bytes are hashed before and after and must be identical.
"""
import argparse, contextlib, datetime as dt, hashlib, importlib.util, io, json, os, shutil, sys, tempfile, types
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("root")
ap.add_argument("--scripts", default=None, help="directory holding the orch_log.py under test (default <root>/scripts)")
ap.add_argument("--since", default="2026-12-01")
a = ap.parse_args()
root = Path(a.root).resolve()
scripts = Path(a.scripts).resolve() if a.scripts else root / "scripts"
os.chdir(root)
sys.path.insert(0, str(scripts))
spec = importlib.util.spec_from_file_location("orch_log_under_test", scripts / "orch_log.py")
orch = importlib.util.module_from_spec(spec); spec.loader.exec_module(orch)
oc = orch.orch_closeout
live = root / "PROME" / "state" / "ORCH_LOG.tsv"
live_hash = hashlib.sha256(live.read_bytes()).hexdigest()
now = dt.datetime.now(dt.timezone.utc)
ok = True
print(f"writer under test: {scripts / 'orch_log.py'} sha256 {hashlib.sha256((scripts / 'orch_log.py').read_bytes()).hexdigest()}")
print(f"reader: {oc.__file__} sha256 {hashlib.sha256(Path(oc.__file__).read_bytes()).hexdigest()}")
with tempfile.TemporaryDirectory() as td:
    led, view = os.path.join(td, "ORCH_LOG.tsv"), os.path.join(td, "ORCH_INFLIGHT.md")
    shutil.copyfile(live, led)
    with contextlib.redirect_stdout(io.StringIO()) as out:
        rc, rows = orch.check(led)
    print(f"1. check on the copy: rc {rc}, {len(rows)} rows — {out.getvalue().strip()}")
    ok &= rc == 0
    acc, ref = 0, []
    for i, r in enumerate(rows):
        if r[0] < a.since or oc.MARKER not in r[8]:
            continue
        why = orch.closeout_link_problem(r, rows[:i], now)
        if why:
            ref.append((r, why.split("\n", 1)[0]))
        else:
            acc += 1
    print(f"2. replay of closeout rows dated >= {a.since}: ACCEPT {acc} · REFUSE {len(ref)}")
    for r, why in ref:
        print(f"   REFUSE {r[0]} {r[1]} touch {r[3]}: {why[:230]}")
    with contextlib.redirect_stdout(io.StringIO()):
        orch.write_view(led, view)
    stamp = now.astimezone(dt.timezone(dt.timedelta(hours=-5))).replace(microsecond=0)
    day = stamp.date().isoformat()
    def blk(state, t, **kw):
        b = {"owner": "PROME", "session_id": "l1410-production-check", "touch_at": t.isoformat(), "observed_at": t.isoformat(), "state": state, "ask": "check"}
        if state == "ASKED_RECEIPT":
            b["receipt"] = "check receipt"
        b.update(kw); return b
    def run(touch, b, trig="L1410 production check (temp copy)"):
        r = [day, "L1410-CHECK", "subagent", touch, trig, "", "DELIVERED", "OK", "temp copy closeout_v1=" + json.dumps(b), "", "", "", ""]
        args = types.SimpleNamespace(**dict(zip(orch.COLS, r)), acknowledge_unobserved=None, standalone_closeout=False)
        with contextlib.redirect_stdout(io.StringIO()) as o:
            code = orch.append(args, led, view, _now=now + dt.timedelta(seconds=5))
        return code, o.getvalue(), r
    t0 = stamp - dt.timedelta(seconds=2)
    c1, o1, launch = run("1-SPAWN", blk("ASKED_WORKING", t0))
    c2, o2, _ = run("2-RECEIPT", blk("ASKED_RECEIPT", stamp))
    fix = json.loads(o2.split('"resolves": ', 1)[1].split("\n", 1)[0]) if '"resolves": ' in o2 else None
    c3, o3, _ = run("2-RECEIPT", blk("ASKED_RECEIPT", stamp, resolves=fix or []))
    st = None
    if c3 == 0:
        res, _ = oc.reconcile(oc.read_touches(led, stamp.date()), now + dt.timedelta(seconds=10))
        st = {x["key"]: x["state"] for x in res}.get(oc.touch_key(launch))
    print(f"3. launch rc {c1} · receipt without resolves rc {c2} (refusal carried key: {fix == [oc.touch_key(launch)]}) · receipt with that key rc {c3} · reader state of the launch: {st}")
    if c2 == 2:
        print("   refusal text:\n   " + o2.strip().replace("\n", "\n   "))
    ok &= c1 == 0 and c2 == 2 and fix == [oc.touch_key(launch)] and c3 == 0 and st == "ASKED_RECEIPT"
same = hashlib.sha256(live.read_bytes()).hexdigest() == live_hash
print(f"live ledger bytes unchanged: {same}")
ok &= same
print("L1410 PRODUCTION CHECK " + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
