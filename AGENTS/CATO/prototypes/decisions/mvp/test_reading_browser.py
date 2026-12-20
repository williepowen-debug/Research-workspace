"""Opt-in Chrome smoke test using synthetic terms, clipboard and replies only."""
from pathlib import Path
import tempfile
from unittest.mock import patch

import app
import test_wq639
from test_desk_browser import run_browser

SCRIPT = r'''<script>(async()=>{
const checks=[],check=(name,value)=>checks.push({name,pass:!!value});
try{
  for(let i=0;!model&&i<180;i++)await new Promise(r=>setTimeout(r,50));
  const c=model.cards.find(x=>x.wq_id==='901'),a=$('card-901.queue');
  check('Short question and full wording',a.querySelector('h2').textContent==='Adopt the schedule?'&&a.querySelector('details').textContent.includes('Literal'));
  check('Conditions visible',a.querySelector('.cautions').innerText.includes('Only after review.'));
  check('No sync implied', $('sync-time').innerText.includes('No fetch'));
  check('Matching chat preserved',a.innerText.includes('confirm this same answer'));
  check('Fits viewport '+innerWidth,document.documentElement.scrollWidth<=innerWidth&&innerWidth<=EXPECTED_WIDTH&&innerWidth>=EXPECTED_WIDTH-24);
  $('overview').querySelector('button').click();
  check('Jump targets decision',document.activeElement===a);
  let writes=[],calls=[],latest=model;
  api=async(path,body)=>{calls.push([path,body]);return latest};
  Object.defineProperty(navigator,'clipboard',{value:{writeText:async text=>writes.push(text)}});
  $('conditions-901.queue').value='private unsaved change';
  await a.querySelector('.copy').onclick();
  check('Review excludes private fields',writes[0].includes('REVIEW ONLY')&&writes[0].includes('A2 · Alternative')&&!writes[0].includes('Exact caveat')&&!writes[0].includes('private unsaved'));
  openReply(c);$('review').click();
  check('No default choice',!$('review-dialog').open&&!pending);
  chooseOption('A2');$('note').value='Only on request.\nNo reminders.';$('review').click();
  const button=$('review-body').querySelector('.copy');
  check('Complete terms and draft preview',$('review-dialog').open&&$('review-body').innerText.includes('Literal')&&$('review-body').innerText.includes('Only after review.'));
  await button.onclick();
  check('Draft retains ID and wording',writes[1].includes('DRAFT ONLY')&&writes[1].includes('A2 · Alternative\nChange the day.\nNo scope change.')&&writes[1].includes($('note').value)&&writes[1].includes('Only after review.'));
  latest={...model,cards:[{...c,hash:'changed'}]};await button.onclick();
  check('Stale terms refused',writes.length===2&&$('review-body').innerText.includes('record changed'));
  latest=model;navigator.clipboard.writeText=async()=>{throw Error('Denied')};
  await button.onclick();
  const manual=$('review-body').querySelector('.manual');
  check('Manual fallback selected',!manual.hidden&&manual.value===writes[1]&&manual.selectionEnd===manual.value.length);
  $('back').click();$('action').value='defer';$('action').onchange();$('revisit').value='After the review';$('review').click();
  await $('review-body').querySelector('.copy').onclick();
  const later=$('review-body').querySelector('.manual').value;
  check('Defer preserves return condition and drops choice',later.includes('Revisit\nAfter the review')&&!later.includes('Alternative'));
  check('Read only',calls.length===5&&calls.every(([path,body])=>path==='/api/display'&&body===undefined));
  $('back').click();$('cancel').click();window.scrollTo(0,0);
}catch(error){check(String(error),false)}
const out=add('pre',JSON.stringify(checks),document.body);out.id='test-results';out.hidden=true;
})();</script>'''


def main():
    f = test_wq639.CardTests()
    f.setUp()
    try:
        f.text = f.text.replace("A: one task", "**Adopt the schedule?** A: one task")
        f.put(app.QUEUE, f.text)
        f.commit(publish=True)
        spec = f.spec()
        spec["choices"].append(dict(id="A2", label="Alternative", meaning="Change the day.",
                                    consequence="No scope change."))
        f.spec = lambda: spec
        f.install()
        work = Path(tempfile.mkdtemp(prefix="cato-reading-", dir="/mnt/c/Users/willi/AppData/Local/Temp"))
        print("Fixtures", work, flush=True)
        with patch("app.accepted", return_value=(True, "")):
            desk = app.Desk(f.repo, Path(f.tmp.name) / "browser", True)
            runs = [run_browser(desk, SCRIPT.replace("EXPECTED_WIDTH", str(w)), work, "reading-" + str(w), w) for w in (1440, 620)]
        return int(any(len(run["checks"]) != 14 or not all(c["pass"] for c in run["checks"]) for run in runs))
    finally:
        f.doCleanups()


if __name__ == "__main__":
    raise SystemExit(main())
