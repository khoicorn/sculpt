"""p15: v3.12 free machines + pink palette. Injects a probe into a copy of index.html, runs headless Chrome,
prints check results and saves screenshots. Usage: python -I -X utf8 p15_machines.py <repo> <outdir>"""
import json, re, shutil, subprocess, sys
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
work = out / 'site'; work.mkdir(parents=True, exist_ok=True)
for f in ['manifest.json', 'icon-192.png', 'icon-512.png', 'icon-maskable-512.png']:
    shutil.copy(repo / f, work / f)

HEAD = """<script>window.__w=[];window.__e=[];const __cw=console.warn,__ce=console.error;
console.warn=(...a)=>{__w.push(a.join(' '));__cw(...a)};console.error=(...a)=>{__e.push(a.join(' '));__ce(...a)};
addEventListener('error',e=>__e.push('error: '+e.message));</script>"""
PROBE = r"""<script>
setTimeout(() => {
  const R = [], ok = (name, cond, got) => R.push((cond ? 'PASS ' : 'FAIL ') + name + (cond ? '' : ' :: ' + JSON.stringify(got)));
  const alts = id => (EX[id].alts || []).map(a => a.hk);
  const eq = (a, b) => JSON.stringify(a) === JSON.stringify(b);
  ok('mon_legpress alts', eq(alts('mon_legpress'), ['hacksq', 'gobletsq', 'anglepress']), alts('mon_legpress'));
  ok('thu_alp alts', eq(alts('thu_alp'), ['hacksq', 'legpress', 'gobletsq']), alts('thu_alp'));
  ok('mon_kickm alts', eq(alts('mon_kickm'), ['gluteext', 'kick', 'slthrust']), alts('mon_kickm'));
  ok('thu_rdl alts', eq(alts('thu_rdl'), ['kstrdl', 'pullthrough', 'legcurl']), alts('thu_rdl'));
  ['hacksq', 'gluteext', 'legcurl'].forEach(hk => {
    const d = HKDEF[hk];
    ok(hk + ' def', !!d && d.guide.setup.length === 3 && d.guide.avoid.length === 3, d);
    ok(hk + ' figure', !!MOVES[hk] && moveSVG(hk, true).includes('class="mv"'), hk);
    ok(hk + ' tags', TAGS[hk] && TAGS[hk].pl === 'Machine' && TAGS[hk].p === 'Glutes', TAGS[hk]);
    ok(hk + ' cues 3-8 words', d.guide.setup.concat(d.guide.avoid).every(c => { const n = c.split(/\s+/).length; return n >= 3 && n <= 8; }), d.guide);
  });
  ok('kcal hacksq BIG', kcGroup('hacksq') === 'BIG', kcGroup('hacksq'));
  ok('kcal gluteext LIFT', kcGroup('gluteext') === 'LIFT', kcGroup('gluteext'));
  ok('kcal legcurl LIFT', kcGroup('legcurl') === 'LIFT', kcGroup('legcurl'));
  ok('hacksq cap 30', HKDEF.hacksq.max === 30, HKDEF.hacksq.max);
  const cs = getComputedStyle(document.documentElement);
  ok('token --acc pink', cs.getPropertyValue('--acc').trim().toUpperCase() === '#FF4FA3', cs.getPropertyValue('--acc'));
  ok('token --acc2 lilac', cs.getPropertyValue('--acc2').trim().toUpperCase() === '#C3A6FF', cs.getPropertyValue('--acc2'));
  ok('body bg plum', getComputedStyle(document.body).backgroundColor === 'rgb(13, 10, 14)', getComputedStyle(document.body).backgroundColor);
  ok('CSSV helper', CSSV('--line').toUpperCase() === '#2C2330', CSSV('--line'));
  
  ok('app version', APP_VER === '3.12.0', APP_VER);
  /* Add sheet: Glutes > Machine lists the 3 new moves */
  S.view = 'thu'; addCat = 'Glutes'; renderAdd();
  const addHtml = document.getElementById('addBox') ? document.getElementById('addBox').innerHTML : document.body.innerHTML;
  ['hacksq', 'gluteext', 'legcurl'].forEach(hk => ok('add sheet has ' + hk, addHtml.includes('data-addhk="' + hk + '"'), ''));
  /* swap sheet renders the new first alt */
  renderSwap(EX.mon_legpress);
  ok('swap sheet shows Hack Squat', document.body.innerHTML.includes('Hack Squat'), '');
  ok('no alt dropped warnings', !__w.some(w => w.includes('alt dropped')), __w);
  ok('no console errors', __e.length === 0, __e);
  const shot = new URLSearchParams(location.search).get('shot');
  if (shot === 'gla') { S.view = 'mon'; render(); scrollTo(0, 0); }
  else if (shot === 'swap') { S.view = 'mon'; render(); openSwap(EX.mon_legpress); }
  else if (shot === 'add') { S.view = 'thu'; render(); addCat = 'Glutes'; renderAdd(); openModal('mAdd'); }
  else if (shot === 'figs') {
    const keys = ['hacksq', 'anglepress', 'gluteext', 'glutemach', 'legcurl', 'proney'];
    const box = document.createElement('div');
    box.style.cssText = 'position:fixed;inset:0;z-index:999;background:var(--bg);display:grid;grid-template-columns:repeat(2,220px);gap:10px;padding:10px;color:var(--text);font:12px Inter';
    box.innerHTML = keys.map(k => `<div><div style="width:210px;height:210px;border:1px solid var(--line-2)">${moveSVG(k, false)}</div>${k}</div>`).join('');
    document.body.appendChild(box);
  }
  const pre = document.createElement('pre'); pre.id = 'probe'; pre.textContent = JSON.stringify(R); document.body.appendChild(pre);
}, 600);
</script>"""

s = (repo / 'index.html').read_text(encoding='utf-8')
s = s.replace('<head>', '<head>' + HEAD, 1)
i = s.rfind('</body>'); s = s[:i] + PROBE + s[i:]
(work / 'index.html').write_text(s, encoding='utf-8')
url = (work / 'index.html').as_uri()
prof = out / 'prof'
base = [CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', f'--user-data-dir={prof}', '--virtual-time-budget=4000']

dom = subprocess.run(base + ['--window-size=412,900', '--dump-dom', url], capture_output=True, text=True, encoding='utf-8', timeout=120).stdout
m = re.search(r'<pre id="probe">(.*?)</pre>', dom, re.S)
res = json.loads(m.group(1).replace('&quot;', '"').replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')) if m else ['FAIL probe did not run']
for r in res: print(r)
print('PASS', sum(r.startswith('PASS') for r in res), 'FAIL', sum(r.startswith('FAIL') for r in res))

for shot, h in [('gla', 1500), ('swap', 1100), ('add', 1100), ('figs', 760)]:
    png = out / f'shot_{shot}.png'
    subprocess.run(base + [f'--window-size=412,{h}', f'--screenshot={png}', url + '?shot=' + shot], capture_output=True, timeout=120)
    print('shot', png, png.exists())
