// Prov av ett språk i spelet: går igenom skärmarna, rutorna, ett handgjort fall och ett dagsfall, tar bilder och
// listar text som saknas i språkets tabell (visas då på engelska).
//   node tools/sprak-prov.mjs de [fi …]     → shots/sprak-<kod>-NN-*.png + shots/sprak-<kod>-ark.png
//   node tools/sprak-prov.mjs --prov        gör en provtabell (varje rad = «@» + engelskan) som js/lang/de.js och kör
//                                           den: all text UTAN @ på bilderna går inte genom tabellen
import { chromium } from 'playwright';
import fs from 'node:fs';
import { execSync } from 'node:child_process';
import { startServer } from './serve.mjs';
let koder = process.argv.slice(2).filter((a) => !a.startsWith('--'));
const PROV = process.argv.includes('--prov');
if (PROV) {
  const tab = {};
  for (const f of fs.readdirSync('lang/_kalla')) for (const r of JSON.parse(fs.readFileSync('lang/_kalla/' + f, 'utf8'))) tab[r.en || r.k] = '@' + (r.en || r.k);
  fs.mkdirSync('js/lang', { recursive: true }); fs.writeFileSync('js/lang/de.js', 'export default ' + JSON.stringify(tab) + ';\n'); koder = ['de'];
}
const PORT = 9400 + Math.floor(Math.random() * 300);
const srv = await startServer(PORT), br = await chromium.launch();
let felTot = 0;
for (const lang of koder) {
  const pg = await br.newPage({ viewport: { width: 393, height: 852 }, deviceScaleFactor: 1 });
  const errs = []; pg.on('pageerror', (e) => errs.push(e.message)); pg.on('console', (m) => { if (m.type() === 'error' && !/404/.test(m.text())) errs.push(m.text()); });
  await pg.route('**/stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
  await pg.route('**/quillmoor.8bitcat.io/**', (r) => r.fulfill({ status: 200, contentType: 'application/json', body: '{"kod":"123456","vanner":[{"namn":"Brass Owl","rang":2,"streak":4,"idag":{"stars":3,"hints":0}}]}' }));
  await pg.route('**/quillmoor-cases/live.json*', (r) => r.fulfill({ status: 200, contentType: 'application/json', body: fs.readFileSync('live.json', 'utf8') }));
  await pg.addInitScript(() => { window.__prov = true; window.__miss = new Set(); });
  await pg.goto(`http://127.0.0.1:${PORT}/?lang=${lang}&notch=1&dag=2027-02-03`);
  await pg.waitForFunction(() => window.__qm?.ready, null, { timeout: 120000 });
  const ev = (f, a) => pg.evaluate(f, a);
  const tap = async (lx, ly) => { const p = await ev(([x, y]) => { const v = window.__qm.V, r = document.getElementById('game').getBoundingClientRect(); return [x * r.width / v.W, y * r.height / v.H]; }, [lx, ly]); await pg.mouse.click(p[0], p[1]); await pg.waitForTimeout(90); };
  const skip = async () => { for (let i = 0; i < 90; i++) { if (!(await ev(() => window.__qm.talking()))) { await pg.waitForTimeout(70); if (!(await ev(() => window.__qm.talking()))) return; } await tap(100, 300); } };
  let n = 0; const bilder = [];
  const bild = async (namn) => { await pg.waitForTimeout(350); const f = `shots/sprak-${lang}-${String(++n).padStart(2, '0')}-${namn}.png`; await pg.screenshot({ path: f }); bilder.push(f); };
  const langOk = await ev(async () => (await import('./js/i18n.js')).LANG);
  if (langOk !== lang) { console.log(`✗ ${lang}: språket laddades inte (visar ${langOk})`); felTot++; await pg.close(); continue; }
  await skip();
  // en spelare en bit in
  await ev(() => { const q = window.__qm; Object.assign(q.S, { rp: 230, lupps: 4, ses: 3 }); q.S.seen.firstCase = 1; q.S.seen.guide = 1; for (const c of q.allCases().filter((c) => c.district === 'lantern')) q.S.solved[c.id] = { stars: 3, perfect: true, hints: 0, miss: 0, clues: 5 }; q.S.solved.h1 = { stars: 2, perfect: false, hints: 1, miss: 1, clues: 5 }; q.S.curios = { curio_marble: 1, curio_dice: 1 }; q.S.offer = { t: Date.now() }; q.S.cur = null; q.checkCollections?.(); q.checkAch?.(); q.G.modal = null; q.G.go('home'); });
  await bild('hem');
  for (const scr of ['map', 'office']) { await ev((s) => { const q = window.__qm; q.G.modal = null; q.G.go(s); }, scr); await bild(scr); }
  await ev(() => { window.__qm.G.go('home'); });
  for (const [m, d] of [['shop', {}], ['offer', {}], ['settings', {}], ['lang', {}], ['news', {}], ['gift', {}], ['friends', {}], ['folk', {}], ['archive', {}], ['collections', {}], ['goals', { tab: 'fair' }], ['goals', { tab: 'missions' }], ['goals', { tab: 'awards' }], ['district', 'market'], ['district', 'harbor'], ['notis', {}], ['lupp', {}], ['rankup', { rank: 2 }], ['reward', { icon: 'lupp', title: 'X', body: 'Y' }]]) {
    await ev(([m, d]) => { const q = window.__qm; q.G.modal = m; q.G.mdata = d; if (d.tab) q.G.goalTab = d.tab; }, [m, d]).catch(() => {});
    await bild(m + (d.tab ? '-' + d.tab : typeof d === 'string' ? '-' + d : ''));
    if (errs.length) break;
  }
  // ett fall: intro, scen, förhör, tavla, anklaga, resultat
  for (const id of ['m1', 'dag']) {
    await ev((id) => { const q = window.__qm; q.G.modal = null; q.S.cur = null; const cs = id === 'dag' ? q.dailyCase('2027-02-03') : q.allCases().find((c) => c.id === id); if (id === 'dag') delete q.S.daily['2027-02-03']; else delete q.S.solved[id]; q.openCase(cs); }, id);
    await bild(id + '-intro'); await skip();
    await ev(async () => { const q = window.__qm, cs = q.currentCase(); q.S.cur.found = Object.keys(cs.clues); q.S.cur.seen = cs.objects.map((o) => o.at); });
    await bild(id + '-scen');
    for (const t of ['suspects', 'board', 'accuse']) {
      await ev(async (t) => { (await import('./js/play.js'))._play.tab = t; }, t);
      if (t === 'suspects') { await pg.waitForTimeout(150); const hs = await ev(() => window.__qm.hits || []); const cl = hs.filter((h) => h.w === 28 && h.h === 28 && h.y > 90).sort((a, b) => a.x - b.x); if (cl[0]) { await tap(cl[0].x + 14, cl[0].y + 14); await bild(id + '-svar'); await skip(); } }
      if (t === 'board') await ev(() => { const q = window.__qm, cs = q.currentCase(), L = {}; for (const k of Object.keys(cs.clues)) for (const s of cs.suspects) { const f = q.fits(cs, k, s.who); if (f != null) (L[k] ||= {})[s.who] = f; } q.S.cur.links = L; });
      await bild(id + '-' + t);
    }
    await ev(async () => { (await import('./js/play.js'))._play.finish(); });
    await pg.waitForTimeout(900); await bild(id + '-erkannande'); await skip(); await pg.waitForTimeout(900); await bild(id + '-resultat');
    await ev(() => { const q = window.__qm; q.G.modal = null; });
  }
  const miss = await ev(() => [...window.__miss]);
  console.log(`${errs.length ? '✗' : '✓'} ${lang}: ${n} bilder, ${miss.length} rader saknas i tabellen${errs.length ? ', FEL: ' + errs.slice(0, 3).join(' | ') : ''}`);
  for (const m of miss.slice(0, 40)) console.log('   saknas: ' + JSON.stringify(m).slice(0, 150));
  if (errs.length) felTot++;
  fs.writeFileSync(`shots/sprak-${lang}-lista.json`, JSON.stringify(bilder));
  await pg.close();
}
await br.close(); srv.close();
// ark per språk (kräver Pillow)
for (const lang of koder) {
  try { execSync(`python -c "from PIL import Image; import json; fs=json.load(open('shots/sprak-${lang}-lista.json')); k=8; W=Image.new('RGB',(k*200,((len(fs)+k-1)//k)*434),'#000'); [W.paste(Image.open(f).convert('RGB').resize((197,427),Image.NEAREST),((i%k)*200,(i//k)*434)) for i,f in enumerate(fs)]; W.save('shots/sprak-${lang}-ark.png')"`, { stdio: 'ignore' }); } catch { /* ingen ark */ }
}
process.exit(felTot ? 1 : 0);
