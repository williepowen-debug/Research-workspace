"""One-shot CATO review. No network; only /tmp fixtures; owner files untouched."""
import contextlib, csv, hashlib, importlib.util, io, json, subprocess, sys, tempfile
from pathlib import Path
from unittest.mock import patch
sys.dont_write_bytecode=True
PIN='5179caccebc0d6cc4d455559c36d8eb8babf96f0'
ROOT=Path(tempfile.mkdtemp(prefix='cato-otto-review-'))
OUTPUT=Path('/tmp/cato-otto-20261201'); OUTPUT.mkdir(exist_ok=True)
for p in ['scripts/panel_10d.py','scripts/shelf_halt_monitor.py','scripts/severity_divergence.py',
          'scripts/boot.py','scripts/predictions_due.py','scripts/catalyst_countdown.py',
          'workbook/PANEL_10D.tsv','docket/WINTERKORN_MEMORY.md']:
 dest=ROOT/p; dest.parent.mkdir(parents=True,exist_ok=True)
 dest.write_bytes(subprocess.check_output(['git','show',f'{PIN}:AGENTS/OTTO/{p}']))
def module(name):
 s=importlib.util.spec_from_file_location(name,ROOT/'scripts'/f'{name}.py')
 m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def capture(fn,*args):
 out=io.StringIO()
 with contextlib.redirect_stdout(out),contextlib.redirect_stderr(out): rc=fn(*args)
 return rc,out.getvalue()
def run(m,args):
 with patch.object(sys,'argv',[m.__name__]+args):return capture(m.main)
sd=module('severity_divergence'); shelf=module('shelf_halt_monitor'); panel=module('panel_10d'); boot=module('boot'); pred=module('predictions_due')
results={'pin':PIN,'hashes':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in ROOT.rglob('*') if p.is_file()}}
results['panel_args']={str(a):capture(panel.check_args,a)[0] for a in [['--help'],['--dryrun'],['--history','0'],['--history','3','--history','0'],['--only','ZZZ'],['--only','EART','--history','15','--dry-run']]}
results['panel_selftest']=capture(panel.selftest)
(ROOT/'research').mkdir(exist_ok=True)
frozen=ROOT/'research'/'frozen.tsv'
frozen.write_text('\ufeff# preserved evidence\n# Status: FROZEN\na\tb\n')
results['shelf_target_args']={str(a):capture(shelf.parse_args,a)[0][0] for a in [
 ['--write',str(ROOT/'workbook'/'PANEL_10D.tsv')],
 ['--write',str(frozen)],['--year','26'],
 ['--write',str(ROOT/'research'/'new.tsv')]]}
# New shelf error path, prior repair scope: no network and dry-run throughout.
with patch.object(shelf,'detect_convention',side_effect=OSError('simulated source unavailable')):
 results['shelf_all_errors']=run(shelf,[])
# Existing annual-vintage hits cannot distinguish continued access from a later halt.
with patch.object(shelf,'detect_convention',return_value='fake'),patch.object(shelf,'probe_shelf',return_value=['2026-1']):
 results['shelf_annual_hit_only']=run(shelf,['--year','2026'])
rows=list(csv.DictReader((ROOT/'workbook/PANEL_10D.tsv').open(),delimiter='\t'))
results['real_sdt']=run(sd,['--manheim','2.0']) # owner-recorded October input, no fresh market claim
results['real_sdt_endpoints']={d:[x[0] for x in sd.load()[d][-(sd.WINDOW_MONTHS+1):]] for d in sd.DEALS}
# Start with preserved real producer rows; introduce explicit controlled counterexamples.
base=[]
for d in sd.DEALS:
 rs=sorted([r.copy() for r in rows if r['deal']==d and r['status']=='OK'],key=lambda r:r['collection_period'])[-13:]
 for i,r in enumerate(rs):
  r['recovery_pct']=str(27-3*i/12); r['dq_60plus_pct']='10'
 base+=rs
fixture=ROOT/'workbook'/'fixture.tsv'
def fixture_run(rs,args):
 with fixture.open('w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0].keys(),delimiter='\t'); w.writeheader(); w.writerows(rs)
 with patch.object(sd,'LEDGER',fixture):return run(sd,args)
results['sdt_valid_control']=fixture_run(base,['--manheim','0'])
results['sdt_missing_manheim']=fixture_run(base,[])
results['sdt_nan_manheim']=fixture_run(base,['--manheim','nan'])
# Shift the oldest observation back two months: still 13 rows, but a common calendar gap.
gap=[r.copy() for r in base]
for r in gap:
 if r['collection_period']==base[0]['collection_period']:
  r['collection_period']='2025-08-01/2025-08-31'; r['filing_date']='2025-09-30'
results['sdt_gapped_window']=fixture_run(gap,['--manheim','0'])
# One deal ends a month earlier, with its own 13-row window.
stale=[r.copy() for r in base]
for r in stale:
 if r['deal']==sd.DEALS[-1]:
  yy,mm=map(int,r['collection_period'][:7].split('-')); mm-=1
  if mm==0: yy-=1;mm=12
  r['collection_period']=f'{yy}-{mm:02d}-01/{yy}-{mm:02d}-28'
  r['filing_date']=f'{yy}-{mm:02d}-28'
results['sdt_mixed_endpoints']=fixture_run(stale,['--manheim','0'])
# Run the real prediction scanner against a missing file, then use its actual output in boot.
with patch.object(pred,'PRED_TSV',ROOT/'thesis'/'does-not-exist.tsv'):
 missing=run(pred,[])
results['predictions_missing']=missing
with patch.object(boot,'BOOT_SEQUENCE',[boot.BOOT_SEQUENCE[0]]),patch.object(boot,'STALENESS',ROOT/'absent-checker'),patch.object(boot,'run',return_value=(missing[0],missing[1],0.0)):
 results['boot_missing_predictions']=run(boot,['--no-price'])
assert results['panel_selftest'][0]==0
assert results['shelf_all_errors'][0]==1 and 'VERDICT: NO VERDICT' in results['shelf_all_errors'][1]
assert all('VERDICT: CONFIRM' in results[k][1] for k in ['sdt_valid_control','sdt_missing_manheim','sdt_nan_manheim','sdt_gapped_window','sdt_mixed_endpoints'])
assert results['boot_missing_predictions'][0]==0 and 'ran cleanly, no alerts' in results['boot_missing_predictions'][1]
Path('/tmp/cato-otto-20261201/results.json').write_text(json.dumps(results,indent=2))
for k,v in results.items():
 if isinstance(v,list) or isinstance(v,tuple):
  if len(v)==2 and isinstance(v[1],str):
   print(k,'rc=',v[0], '\n'.join(l for l in v[1].splitlines() if any(t in l for t in ['VERDICT:', 'window=', 'NOT supplied','Predictions Due','ran cleanly','CONTROL:', 'selftest:','ERROR:'])))
 else:
  if k!='hashes': print(k,v)
