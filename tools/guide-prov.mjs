// Prov av guiden i första fallet (grundregel 1c: spelaren gör för att komma framåt).
//   node tools/guide-prov.mjs [en|sv]   → shots/guide-<språk>-N.png
// Varje steg som pekar på något: ett tryck UTANFÖR ytan får inte flytta guiden, ett tryck PÅ ytan ska göra det.
// Sedan: «Hoppa över» stänger guiden, och «Visa guiden igen» i inställningarna startar den på nytt.
import { chromium } from 'playwright';
import fs from 'node:fs';
import { startServer } from './serve.mjs';
const lang = process.argv[2] || 'en';
const PORT = 9300 + Math.floor(Math.random() * 300);
const srv = await startServer(PORT);
const br = await chromium.launch();
const pg = await br.newPage({ viewport: { width: 393, height: 852 }, deviceScaleFactor: 2 });
const errs = []; let fel = 0;
pg.on('console', (m) => { if (m.type() === 'error' && !/404/.test(m.text())) errs.push(m.text()); });
pg.on('pageerror', (e) => errs.push('PAGEERROR ' + e.message));
await pg.route('**/stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
await pg.route('**/quillmoor.8bitcat.io/**', (r) => r.fulfill({ status: 200, contentType: 'application/json', body: '{"kod":"123456","vanner":[]}' }));
await pg.goto(`http://127.0.0.1:${PORT}/?lang=${lang}&notch=1`);
await pg.waitForFunction(() => window.__qm?.ready, null, { timeout: 120000 });
const ev = (f, a) => pg.evaluate(f, a);
const tap = async (lx, ly) => { const p = await ev(([x, y]) => { const v = window.__qm.V, r = document.getElementById('game').getBoundingClientRect(); return [r.left + x * r.width / v.W, r.top + y * r.height / v.H]; }, [lx, ly]); await pg.mouse.click(p[0], p[1]); await pg.waitForTimeout(140); };
const g = () => ev(async () => (await import('./js/play.js'))._play.guide);
const skip = async () => { for (let i = 0; i < 80; i++) { if (!(await ev(() => window.__qm.talking()))) { await pg.waitForTimeout(80); if (!(await ev(() => window.__qm.talking()))) return; } await tap(100, 300); } };
const ok = (v, t) => { console.log(`${v ? '✓' : '✗'} ${t}`); if (!v) fel++; };
fs.mkdirSync('shots', { recursive: true });
const vanta = async (k) => { for (let i = 0; i < 40; i++) { const s = await g(); if (s && s.k === k && (s.r || k === 'end')) return s; await skip(); await pg.waitForTimeout(120); } return g(); };

await skip();
let n = 0;
for (const k of ['find', 'suspects', 'show', 'board', 'pick', 'pin', 'accuse']) {
  const s = await vanta(k);
  if (!s || s.k !== k || !s.r) { ok(false, `steg ${k}: guiden pekar inte (${JSON.stringify(s)})`); break; }
  await pg.waitForTimeout(250); await pg.screenshot({ path: `shots/guide-${lang}-${++n}-${k}.png` });
  // utanför: ett hörn av skärmen långt från ytan och från textrutan
  const V = await ev(() => ({ ...window.__qm.V }));
  const ux = s.r.x + s.r.w / 2 > V.W / 2 ? V.cx + 6 : V.cx + V.cw - 6, uy = s.r.y > V.H / 2 ? V.top + 40 : V.H - V.bot - 40;
  await tap(ux, uy); await tap(ux, uy);
  const s2 = await g();
  ok(s2 && s2.k === k, `steg ${n} ${k}: tryck utanför gör ingenting`);
  await tap(s.r.x + s.r.w / 2, s.r.y + s.r.h / 2);
  await pg.waitForTimeout(300); await skip();
  let s3 = await g(); for (let i = 0; i < 15 && s3 && s3.k === k; i++) { await pg.waitForTimeout(150); await skip(); s3 = await g(); }
  ok(s3 && s3.k !== k, `steg ${n} ${k}: tryck på det utpekade går vidare (→ ${s3?.k})`);
}
const slut = await vanta('end');
ok(slut?.k === 'end', 'sista steget förklarar och har knappen «Jag förstår»');
await pg.waitForTimeout(200); await pg.screenshot({ path: `shots/guide-${lang}-${++n}-end.png` });
// knappen ligger i mitten under texten: hitta den via tryckytorna
await ev(() => { window.__prov = true; }); await pg.waitForTimeout(120);
const hs = await ev(() => window.__qm.hits || []);
const knapp = hs.filter((h) => h.h === 22).pop();
if (knapp) await tap(knapp.x + knapp.w / 2, knapp.y + knapp.h / 2);
ok((await g()) === null && (await ev(() => window.__qm.S.seen.guide)) === 1, 'guiden är klar och sparad som sedd');
// «Visa guiden igen» i inställningarna, och sedan «Hoppa över»
await ev(() => { window.__prov = false; const q = window.__qm; q.S.seen.firstCase = 1; q.S.cur = null; q.G.go('home'); q.G.modal = 'settings'; q.G.mdata = {}; });
await ev(() => { window.__prov = true; }); await pg.waitForTimeout(300);
await pg.screenshot({ path: `shots/guide-${lang}-${++n}-installningar.png` });
const txt = lang === 'sv' ? 'Visa guiden igen' : 'Show the guide again';
const rad = await ev((t) => (window.__qm.labels || []).find((l) => l.t === t) || null, txt);
let startad = false;
if (rad) { await tap(rad.x + 10, rad.y + 4); }
else { // ingen etikettlista: prova inställningarnas knappar uppifrån och ned tills guiden startar
  const kn = (await ev(() => window.__qm.hits || [])).filter((h) => h.w > 100 && h.h >= 18 && h.h <= 26).sort((a, b) => a.y - b.y);
  await ev(() => { window.__prov = false; window.__guide = true; });
  for (const k of kn) { await tap(k.x + k.w / 2, k.y + k.h / 2); await pg.waitForTimeout(250); if (await ev(async () => !!(await import('./js/play.js'))._play.guide || window.__qm.talking())) { startad = true; break; } if (!(await ev(() => window.__qm.G.modal === 'settings'))) { await ev(() => { const q = window.__qm; q.G.modal = 'settings'; q.G.mdata = {}; }); await pg.waitForTimeout(150); } }
}
await ev(() => { window.__prov = false; }); await skip();
const om = await vanta('find');
ok(om?.k === 'find', '«Visa guiden igen» i inställningarna startar guiden från början');
// Hoppa över: knappen uppe till höger i guidens textruta
await ev(() => { window.__prov = true; window.__guide = true; }); await pg.waitForTimeout(150);
const hs2 = await ev(() => window.__qm.hits || []);
const hopp = hs2.filter((h) => h.h === 14).pop();
if (hopp) await tap(hopp.x + hopp.w / 2, hopp.y + hopp.h / 2);
ok((await g()) === null, '«Hoppa över» stänger guiden');
ok(errs.length === 0, `inga fel i konsolen${errs.length ? ': ' + errs.slice(0, 3).join(' | ') : ''}`);
console.log(fel ? `GUIDEPROV: ${fel} FEL` : 'GUIDEPROV GODKÄNT');
await br.close(); srv.close(); process.exit(fel ? 1 : 0);
