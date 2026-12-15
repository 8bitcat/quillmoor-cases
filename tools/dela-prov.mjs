import fs from 'node:fs';
// Prov av delningen och «Fler spel»: node tools/dela-prov.mjs [sv|en]
// 1. «Bjud in en vän» och «Dela» (resultat) delar https://apps.apple.com/app/id<appens id> – aldrig en webbsida.
// 2. «Fler spel» läser listan från appar.8bitcat.io/flerspel (riktiga tjänsten), utan det här spelet; ett tryck öppnar
//    App Store. Utan nät visas reservlistan. Bilder i shots/dela-*.png.
import { chromium } from 'playwright';
import { startServer } from './serve.mjs';
const lang = process.argv[2] || 'sv';
const PORT = 8981 + Math.floor(Math.random() * 500);
const srv = await startServer(PORT);
const br = await chromium.launch();
let fel = 0;
const check = (ok, vad, extra = '') => { console.log(`${ok ? '✓' : '✗ FEL'} ${vad}${extra ? ' · ' + extra : ''}`); if (!ok) fel++; };
const APP = 'https://apps.apple.com/app/id6846835917';
const FULT = /8bitcat\.io|github\.io/;

async function sida({ utanNat = false, utanShare = false } = {}) {
  const ctx = await br.newContext({ viewport: { width: 393, height: 852 }, deviceScaleFactor: 2, permissions: ['clipboard-read', 'clipboard-write'] });
  const pg = await ctx.newPage();
  const errs = [], hamtat = [];
  pg.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
  // live.json (1.1) finns på webben först när versionen är pushad: svara med repots egen fil
  await pg.route('**/quillmoor-cases/live.json*', (r) => r.fulfill({ status: 200, contentType: 'application/json', body: fs.readFileSync(new URL('../live.json', import.meta.url), 'utf8') }));
  pg.on('pageerror', (e) => errs.push('PAGEERROR ' + e.message));
  await pg.route('**/stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
  await pg.route('**/quillmoor.8bitcat.io/**', (r) => r.fulfill({ status: 200, contentType: 'application/json', body: '{"kod":"123456","vanner":[]}' }));
  await pg.route('**/appar.8bitcat.io/**', (r) => { hamtat.push(r.request().url()); return utanNat ? r.abort() : r.continue(); });
  if (utanNat) await pg.route('**/*.mzstatic.com/**', (r) => r.abort());
  await pg.addInitScript((utanShare) => {
    window.__delat = []; window.__oppnat = [];
    if (utanShare) { try { delete Navigator.prototype.share; delete Navigator.prototype.canShare; } catch { /* ok */ } }
    else { navigator.canShare = () => true; navigator.share = async (d) => { window.__delat.push({ text: d.text || '', url: d.url || '', title: d.title || '', files: (d.files || []).length }); }; }
    window.open = (u) => { window.__oppnat.push(u); return null; };
  }, utanShare);
  await pg.goto(`http://127.0.0.1:${PORT}/?lang=${lang}&dag=2026-12-14`);
  await pg.waitForFunction(() => window.__qm?.ready, null, { timeout: 120000 });
  for (let i = 0; i < 30; i++) { await pg.mouse.click(200, 400); await pg.waitForTimeout(40); }
  await pg.evaluate(() => { const G = window.__qm.G; G.modal = null; G.go('home'); });
  return { pg, ctx, errs, hamtat };
}

// ---------- 1. delningen, med delningsruta
{
  const { pg, ctx, errs } = await sida();
  await pg.evaluate(async () => { const v = await import('./js/vanner.js'); await v.vanner.reg({ namn: 'Brass Owl', sprak: 'en', rang: 0, streak: 0 }); });
  await pg.waitForFunction(async () => (await import('./js/vanner.js')).vanner.kod(), null, { timeout: 5000 });
  await pg.evaluate(() => window.__qm.G.invite());
  await pg.waitForFunction(() => window.__delat.length > 0, null, { timeout: 5000 });
  let d = (await pg.evaluate(() => window.__delat))[0];
  check(d.url === APP, 'Bjud in en vän: länken är App Store', d.url);
  check(/123456/.test(d.text) && !FULT.test(d.text + d.url), 'Bjud in en vän: koden står i texten, ingen webbsida', JSON.stringify(d.text));
  await pg.evaluate(() => { window.__delat.length = 0; });
  await pg.evaluate(() => { const q = window.__qm; return q.G.share(q.dailyCase('2026-12-14'), { stars: 3, clues: 5, hints: 0, perfect: true, daily: true }); });
  d = (await pg.evaluate(() => window.__delat))[0];
  check(!!d && (d.text + ' ' + d.url).includes(APP) && !FULT.test(d.text + d.url), 'Dela resultat (med bild): App Store-länken', d ? `${d.files} bild · ${JSON.stringify(d.text)}` : 'inget delat');
  check(errs.length === 0, 'inga konsolfel (delning)', errs.join(' | '));
  await ctx.close();
}
// ---------- 2. delningen utan delningsruta: kopieras
{
  const { pg, ctx } = await sida({ utanShare: true });
  await pg.evaluate(async () => { const v = await import('./js/vanner.js'); await v.vanner.reg({ namn: 'Brass Owl', sprak: 'en', rang: 0, streak: 0 }); });
  await pg.waitForFunction(async () => (await import('./js/vanner.js')).vanner.kod(), null, { timeout: 5000 });
  await pg.evaluate(() => window.__qm.G.invite());
  await pg.waitForTimeout(500);
  const urklipp = await pg.evaluate(() => navigator.clipboard.readText());
  check(urklipp.includes(APP) && /123456/.test(urklipp) && !FULT.test(urklipp), 'utan delningsruta: text + App Store-länk kopieras', JSON.stringify(urklipp));
  await pg.screenshot({ path: `shots/dela-${lang}-kopierat.png` });
  await ctx.close();
}
// ---------- 3. Fler spel med nät
for (const utanNat of [false, true]) {
  const { pg, ctx, errs, hamtat } = await sida({ utanNat });
  await pg.evaluate(() => { const q = window.__qm; q.more.load(); q.G.modal = 'more'; q.G.mdata = {}; });
  await pg.waitForFunction(() => !window.__qm.more.busy(), null, { timeout: 8000 });
  await pg.waitForTimeout(utanNat ? 600 : 2500);
  const { list, live } = await pg.evaluate(() => ({ list: window.__qm.more.list(), live: window.__qm.more.live() }));
  const namn = utanNat ? 'utan nät' : 'med nät';
  check(hamtat.some((u) => u.includes('/flerspel?') && u.includes('utan=io.eightbitcat.quillmoor') && u.includes('app=quillmoor-cases')), `Fler spel ${namn}: frågar appar.8bitcat.io/flerspel`, hamtat[0] || '');
  check(live === !utanNat && list.length >= 5, `Fler spel ${namn}: ${utanNat ? 'reservlistan' : 'listan från tjänsten'} visas`, `${list.length} spel`);
  check(list.every((g) => g.url.startsWith('https://apps.apple.com/') && g.id !== '6846835917' && g.bundle !== 'io.eightbitcat.quillmoor'), `Fler spel ${namn}: bara App Store-länkar, spelet självt är inte med`);
  await pg.screenshot({ path: `shots/dela-${lang}-flerspel-${utanNat ? 'utan-nat' : 'nat'}.png` });
  // tryck på första raden (mitt i skärmen, strax under rutans text)
  const p = await pg.evaluate(() => { const v = window.__qm.V, r = document.getElementById('game').getBoundingClientRect(); return { sx: r.width / v.W, sy: r.height / v.H, W: v.W, H: v.H }; });
  for (let y = p.H / 2 - 110; y < p.H / 2 - 40 && !(await pg.evaluate(() => window.__oppnat.length)); y += 12) { await pg.mouse.click(p.W / 2 * p.sx, y * p.sy); await pg.waitForTimeout(150); }
  const o = await pg.evaluate(() => window.__oppnat);
  check(o.length > 0 && o[0] === list[0].url, `Fler spel ${namn}: ett tryck öppnar App Store`, o[0] || 'inget öppnat');
  const riktiga = errs.filter((e) => !(utanNat && /ERR_FAILED|Failed to load resource|net::/.test(e)));
  check(riktiga.length === 0, `inga konsolfel (Fler spel ${namn})`, riktiga.join(' | '));
  await ctx.close();
}
await br.close(); srv.close();
console.log(fel ? `\n${fel} FEL` : '\nALLT OK');
process.exit(fel ? 1 : 0);
