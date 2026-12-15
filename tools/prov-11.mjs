// Provar 1.1-skärmarna i webbläsare (Playwright) och sparar bilder i shots/11-*.png.
//   node tools/prov-11.mjs [sv|en]
// En spelare som uppdaterat från 1.0 (sparning med lösta fall): «Nytt»-rutan, kartan med Marknaden, butiken med de
// nya köpen, mål (fest, uppdrag, utmärkelser), samlingar och garderob, kontoret med vitrinen, startpaketet.
import { chromium } from 'playwright';
import { startServer } from './serve.mjs';
const lang = process.argv[2] === 'sv' ? 'sv' : 'en';
const PORT = 9100 + Math.floor(Math.random() * 300);
const srv = await startServer(PORT);
const br = await chromium.launch();
const ctx = await br.newContext({ viewport: { width: 393, height: 852 }, deviceScaleFactor: +(process.env.DSF || 3) });
const pg = await ctx.newPage();
const errs = []; let fel = 0;
pg.on('console', (m) => { if (m.type() === 'error' && !/404|Failed to load resource/.test(m.text())) errs.push(m.text()); });
pg.on('pageerror', (e) => errs.push('PAGEERROR ' + e.message));
await pg.route('**/stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
await pg.route('**/quillmoor.8bitcat.io/**', (r) => r.fulfill({ status: 200, contentType: 'application/json', body: '{"kod":"123456","vanner":[]}' }));
await pg.route('**/appar.8bitcat.io/**', (r) => r.abort());
await pg.route('**/live.json*', (r) => r.fulfill({ status: 200, contentType: 'application/json', body: '{}' }));
const solved = {}; for (const id of ['l1', 'l2', 'l3', 'l4', 'l5', 'l6', 'l7', 'l8', 'h1', 'h2']) solved[id] = { stars: 3, perfect: id !== 'l3', hints: 0, miss: 0, clues: 5, t: 1 };
await pg.addInitScript(([solved]) => {
  if (!localStorage.getItem('quillmoor.save')) localStorage.setItem('quillmoor.save', JSON.stringify({ v: 1, rp: 270, lupps: 4, solved, daily: { '2026-12-14': { stars: 3, perfect: true } }, streak: { n: 2, last: '2026-12-14', best: 4, freeze: '' }, gift: { i: 2, last: '' }, known: { ada: { boots: 1 } }, days: ['2026-12-13', '2026-12-14', '2026-12-15'], seen: { firstCase: 1, firstClue: 1, guide: 1 }, ses: 5 }));
}, [solved]);
const shot = async (n) => { await pg.waitForTimeout(350); await pg.screenshot({ path: `shots/11-${lang}-${n}.png` }); };
const ev = (f, a) => pg.evaluate(f, a);
const ok = (v, vad) => { if (v) console.log('✓ ' + vad); else { fel++; console.log('✗ ' + vad); } };
await pg.goto(`http://127.0.0.1:${PORT}/?lang=${lang}&notch=1&testkop=1`);
await pg.waitForFunction(() => window.__qm?.ready, null, { timeout: 120000 });
await pg.waitForTimeout(500);
ok(await ev(() => window.__qm.G.modal === 'news'), '«Nytt»-rutan visas för den som uppdaterat'); await shot('01-nytt');
ok(await ev(() => window.__qm.CASES.market.length) === 8, 'Marknaden har åtta fall');
await ev(() => { const q = window.__qm; q.G.close(); q.G.queue.length = 0; q.G.modal = null; }); await shot('02-start');
await ev(() => window.__qm.G.go('map')); await shot('03-karta');
await ev(() => window.__qm.G.show('district', 'market')); await shot('04-marknaden');
await ev(() => { const q = window.__qm; q.G.close(); q.S.offer = { t: Date.now() }; q.G.show('shop', { mark: 'market' }); }); await shot('05-butik');
await ev(() => { const q = window.__qm; q.G.close(); q.G.show('offer'); }); await shot('06-startpaket');
await ev(() => { const q = window.__qm; q.G.close(); q.S.ev.done[new Date().toLocaleDateString('sv-SE')] = 1; q.openGoals('fair'); }); await shot('07-fest');
await ev(() => window.__qm.openGoals('missions')); await shot('08-uppdrag');
await ev(() => { window.__qm.checkAch(); window.__qm.openGoals('awards'); }); await shot('09-utmarkelser');
const col = await ev(() => { const q = window.__qm; q.G.close(); q.S.solved.m1 = { stars: 3, perfect: true }; q.S.curios.curio_marble = 1; q.S.curios.curio_dice = 1; const c = q.checkCollections().map((x) => x.id); q.applyCoat(); q.G.show('collections'); return c; });
ok(col.includes('lantern'), 'Lyktkvarterens samling blir komplett och ger rocken: ' + col); await shot('10-samlingar');
await ev(() => { const s = window.__qm; s.S.coat = 'wine'; s.applyCoat(); s.G.close(); s.G.go('office'); }); await shot('11-kontor');
// första Marknadsfallet är gratis och går att öppna utan köp
const m = await ev(() => { const q = window.__qm; if (!q.CASES.market.length) return { screen: 'case', hard: true }; delete q.S.solved.m1; q.G.go('home'); q.openCase(q.CASES.market[0]); return { screen: q.G.screen, hard: q.CASES.market[0].hard }; });
ok(m.screen === 'case' && m.hard, 'Marknadens första fall öppnas (svårare regler)');
for (let i = 0; i < 40 && (await ev(() => window.__qm.talking())); i++) { await pg.mouse.click(200, 600); await pg.waitForTimeout(80); }
await shot('12-fall-marknaden');
if (errs.length) { fel++; console.log('FEL I KONSOLEN:\n' + [...new Set(errs)].join('\n')); }
console.log(fel ? `${fel} fel` : 'alla 1.1-skärmar provade utan fel');
await br.close(); srv.close(); process.exit(fel ? 1 : 0);
