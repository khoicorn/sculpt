"""p16: v3.13 no-bench chest/shoulder moves, Dumbbell Upper day, weekly muscle floors. Injects a probe into a copy of
index.html, runs headless Chrome, prints check results and saves screenshots.
Usage: python -I -X utf8 p16_nobench.py <repo> <outdir>"""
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
  const NEW = ['floorpress', 'floorfly', 'svend', 'lhfly', 'pushup', 'wallpress', 'hkpress', 'leanlat', 'slrear', 'ssrow'];
  NEW.forEach(hk => {
    const d = HKDEF[hk], t = TAGS[hk];
    ok(hk + ' def', !!d && d.guide.setup.length === 3 && d.guide.avoid.length >= 2, d);
    ok(hk + ' cues 3-8 words', d.guide.setup.concat(d.guide.avoid).every(c => { const n = c.split(/\s+/).length; return n >= 3 && n <= 8; }), d.guide);
    ok(hk + ' what <= 10 words', d.what.split(/\s+/).length <= 10, d.what);
    ok(hk + ' figure', !!MOVES[hk] && moveSVG(hk, true).includes('class="mv"'), hk);
    ok(hk + ' no bench', noBench(hk), t);
    ok(hk + ' floor max 14', !d.max || d.max <= 14 || !/Mat/.test(d.vn), d.max);
  });
  /* swap lists */
  ok('tue_cpress alts', eq(alts('tue_cpress'), ['chestpress', 'floorpress', 'squeeze', 'pushup', 'kneepush']), alts('tue_cpress'));
  ok('tue_pec alts', eq(alts('tue_pec'), ['incfly', 'squeeze', 'cablefly_lh_l', 'floorfly', 'svend']), alts('tue_pec'));
  ok('tue_spress alts', eq(alts('tue_spress'), ['wallpress', 'dbspress', 'arnold', 'hkpress']), alts('tue_spress'));
  ok('tue_latm alts', eq(alts('tue_latm'), ['latraise', 'leanlat', 'lyinglat', 'cablelat']), alts('tue_latm'));
  ok('tue_face alts', eq(alts('tue_face'), ['slrear', 'reardelt', 'incy', 'dber', 'proney']), alts('tue_face'));
  ok('fri_row alts', eq(alts('fri_row'), ['ssrow', 'csrow', 'dbrow']), alts('fri_row'));
  ok('fri_face alts', eq(alts('fri_face'), ['slrear', 'reardelt', 'incy', 'dber', 'proney']), alts('fri_face'));
  ok('sat_fp alts', eq(alts('sat_fp'), ['slrear', 'reardelt', 'incy', 'dber', 'proney']), alts('sat_fp'));
  ok('fri_fly alts', eq(alts('fri_fly'), ['floorfly', 'lhfly', 'aroundw', 'cablefly_lh_l']), alts('fri_fly'));
  ok('fri_lat alts', eq(alts('fri_lat'), ['leanlat', 'lyinglat', 'cablelat', 'latmach']), alts('fri_lat'));
  /* Dumbbell Upper day */
  const D = DAYS.dbu;
  ok('dbu exists, in ORDER', !!D && ORDER.includes('dbu') && ORDER.length === 10, ORDER);
  ok('dbu cards', eq(D.items.map(it => it.hk), ['floorpress', 'wallpress', 'floorfly', 'slrear', 'ssrow', 'latraise']), D.items.map(it => it.hk));
  ok('dbu sets', eq(D.items.map(it => it.sets), [3, 3, 2, 3, 3, 3]), D.items.map(it => it.sets));
  ok('dbu all moves and alts no bench', D.items.every(it => noBench(it.hk) && (it.alts || []).every(a => noBench(a.hk))), D.items.map(it => [it.hk, (it.alts || []).map(a => a.hk)]));
  ok('dbu duration 45-55 min', durOf('dbu') >= 45 && durOf('dbu') <= 55, durOf('dbu'));
  ok('dbu names', LIFTNAME.dbu === 'DB Upper' && ABBR.dbu === 'DU' && !!EMPH.dbu, [LIFTNAME.dbu, ABBR.dbu, EMPH.dbu]);
  ok('dbu in Friday options', FRIOPT.includes('dbu') && FRIPICK.includes('dbu') && LIFTS.includes('dbu'), '');
  ok('dbu warn next to Push', planWarn(['tue', 'dbu', 'rest', 'rest', 'flex', 'rest', 'rest']).includes('Same muscles 2 days running.'), planWarn(['tue', 'dbu', 'rest', 'rest', 'flex', 'rest', 'rest']));
  ok('Push then Pull no warn', !planWarn(['tue', 'fri', 'rest', 'rest', 'flex', 'rest', 'rest']).includes('Same muscles 2 days running.'), '');
  /* push / pull lists */
  ok('PUSHX/PULLX', PUSHX.includes('wallpress') && PUSHX.includes('hkpress') && PULLX.includes('slrear'), [PUSHX, PULLX]);
  /* weekly floors */
  const k = weekCat(weekStart(), null);
  ok('floors in target', k.T.Chest >= 8 && k.T.Shoulders >= 8 && k.T.Back >= 8 && k.T.Core >= 4 && k.T.Glutes >= 12, k.T);
  S.statTab = 'week'; S.view = 'stats'; render();
  const sh = document.getElementById('main').innerHTML;
  ok('stats shows Low', sh.includes('<em>Low</em>'), '');
  ok('muscle sets above progress', sh.indexOf('Muscle sets') > 0 && sh.indexOf('Muscle sets') < sh.indexOf('Progress'), [sh.indexOf('Muscle sets'), sh.indexOf('Progress')]);
  /* Add sheet: DB Upper lists no-bench moves only; Push day marks them */
  S.view = 'dbu'; addCat = 'Chest'; renderAdd();
  const a1 = document.getElementById('addBox').innerHTML, hks1 = [...a1.matchAll(/data-addhk="([^"]+)"/g)].map(m => m[1]);
  ok('dbu Add sheet no-bench only', hks1.length >= 4 && hks1.every(noBench), hks1);
  S.view = 'tue'; addCat = 'Chest'; renderAdd();
  const a2 = document.getElementById('addBox').innerHTML;
  ok('Push Add sheet marks No bench', a2.includes('No bench · ') && a2.includes('data-addhk="incpress"'), '');
  ok('rules text', document.body.innerHTML.includes('Dumbbells overhead: back on pad or wall.') && document.body.innerHTML.includes('Floor dumbbells: max 14 kg.'), '');
  ok('kcal floorpress LIFT', kcGroup('floorpress') === 'LIFT' && kcGroup('pushup') === 'MAT', [kcGroup('floorpress'), kcGroup('pushup')]);
  ok('app version', APP_VER === '3.13.0', APP_VER);
  ok('no alt dropped warnings', !__w.some(w => w.includes('alt dropped')), __w);
  ok('no console errors', __e.length === 0, __e);
  const shot = new URLSearchParams(location.search).get('shot');
  if (shot === 'dbu') { S.view = 'dbu'; render(); scrollTo(0, 0); }
  else if (shot === 'stats') { S.view = 'stats'; S.statTab = 'week'; render(); scrollTo(0, 0); }
  else if (shot === 'add') { S.view = 'tue'; render(); addCat = 'Chest'; renderAdd(); openModal('mAdd'); }
  else if (shot === 'swap') { S.view = 'tue'; render(); openSwap(EX.tue_spress); }
  else if (shot === 'figs') {
    const keys = NEW.concat(['kneepush', 'dber']);
    const box = document.createElement('div');
    box.style.cssText = 'position:fixed;inset:0;z-index:999;background:var(--bg);display:grid;grid-template-columns:repeat(2,180px);gap:8px;padding:8px;color:var(--text);font:12px Inter';
    box.innerHTML = keys.map(k => `<div><div style="width:150px;height:150px;border:1px solid var(--line-2)">${moveSVG(k, false)}</div>${k}</div>`).join('');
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

for shot, h in [('dbu', 1700), ('stats', 1500), ('add', 1300), ('swap', 1100), ('figs', 760)]:
    png = out / f'p16_{shot}.png'
    subprocess.run(base + [f'--window-size=504,{h}', f'--screenshot={png}', url + '?shot=' + shot], capture_output=True, timeout=120)
    print('shot', png)
