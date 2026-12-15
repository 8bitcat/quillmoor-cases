// Bilder av Marknadens fall i spelet, för granskning: scenen och förhöret i några fall.  node tools/marknad-bilder.mjs [en|sv] [m1 m3 …]
import { chromium } from 'playwright';
import { startServer } from './serve.mjs';
const lang = process.argv[2] || 'en', vilka = process.argv.slice(3).length ? process.argv.slice(3) : ['m1', 'm3', 'm6', 'm8'];
const PORT = 9700 + Math.floor(Math.random() * 200);
const srv = await startServer(PORT), br = await chromium.launch();
const pg = await br.newPage({ viewport: { width: 393, height: 852 }, deviceScaleFactor: 2 });
const errs = []; pg.on('pageerror', (e) => errs.push(e.message)); pg.on('console', (m) => { if (m.type() === 'error' && !/404/.test(m.text())) errs.push(m.text()); });
await pg.route('**/stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
await pg.route('**/quillmoor.8bitcat.io/**', (r) => r.fulfill({ status: 200, contentType: 'application/json', body: '{"kod":"123456","vanner":[]}' }));
await pg.addInitScript(() => { window.__prov = true; });
await pg.goto(`http://127.0.0.1:${PORT}/?lang=${lang}&notch=1&allt=1`);
await pg.waitForFunction(() => window.__qm?.ready, null, { timeout: 20000 });
const ev = (f, a) => pg.evaluate(f, a);
const tap = async (lx, ly) => { const p = await ev(([x, y]) => { const v = window.__qm.V, r = document.getElementById('game').getBoundingClientRect(); return [x * r.width / v.W, y * r.height / v.H]; }, [lx, ly]); await pg.mouse.click(p[0], p[1]); await pg.waitForTimeout(110); };
const skip = async () => { for (let i = 0; i < 80; i++) { if (!(await ev(() => window.__qm.talking()))) { await pg.waitForTimeout(80); if (!(await ev(() => window.__qm.talking()))) return; } await tap(100, 300); } };
for (const id of vilka) {
  await ev((id) => { const q = window.__qm; q.G.modal = null; q.S.cur = null; delete q.S.solved[id]; q.openCase(q.allCases().find((c) => c.id === id)); }, id);
  await pg.waitForTimeout(500); await pg.screenshot({ path: `shots/mk-${lang}-${id}-0-intro.png` });
  await skip();
  await ev(() => { const q = window.__qm, cs = q.currentCase(); q.S.cur.found = Object.keys(cs.clues).slice(0, 2); q.S.cur.seen = cs.objects.filter((o) => q.S.cur.found.includes(o.clue)).map((o) => o.at); });
  await pg.waitForTimeout(500); await pg.screenshot({ path: `shots/mk-${lang}-${id}-1-scen.png` });
  await ev(async () => { const q = window.__qm, cs = q.currentCase(); q.S.cur.found = Object.keys(cs.clues); (await import('./js/play.js'))._play.tab = 'suspects'; });
  await pg.waitForTimeout(500); await pg.screenshot({ path: `shots/mk-${lang}-${id}-2-forhor.png` });
}
console.log(errs.length ? 'FEL: ' + errs.slice(0, 4).join(' | ') : `✓ ${vilka.length} fall fotograferade utan fel`);
await br.close(); srv.close();
