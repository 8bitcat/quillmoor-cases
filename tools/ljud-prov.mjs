// Ljudprov: låtsas vara Capacitors filserver på iPhone, som svarar ljudfiler med status 0 (ok = false) fast filen kom.
// Ljuden och musiken ska ändå avkodas (js/sound.js loadBuf). Utan rättningen avkodas ingen fil och provet faller.
//   node tools/ljud-prov.mjs
import { chromium } from 'playwright';
import { startServer } from './serve.mjs';
const PORT = 9500 + Math.floor(Math.random() * 400);
const srv = await startServer(PORT);
const br = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
const pg = await br.newPage({ viewport: { width: 393, height: 852 } });
await pg.route('**/stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
await pg.route('**/quillmoor.8bitcat.io/**', (r) => r.fulfill({ status: 200, contentType: 'application/json', body: '{"kod":"123456","vanner":[]}' }));
await pg.addInitScript(() => {
  window.__prov = true;
  window.__ljud = { hamtade: [], status0: 0, avkodade: 0, fel: 0 };
  const f0 = window.fetch.bind(window);
  window.fetch = async (u, o) => {
    const r = await f0(u, o);
    if (!/\.(m4a|mp3|wav|ogg)(\?|$)/.test(String(u))) return r;
    window.__ljud.hamtade.push(String(u)); window.__ljud.status0++;
    return new Proxy(r, { get(t, k) { if (k === 'ok') return false; if (k === 'status') return 0; const v = t[k]; return typeof v === 'function' ? v.bind(t) : v; } });
  };
  for (const C of [window.AudioContext, window.webkitAudioContext]) {
    if (!C || C.prototype.__lp) continue;
    const d0 = C.prototype.decodeAudioData; C.prototype.__lp = true;
    C.prototype.decodeAudioData = function (...a) { const p = d0.apply(this, a); p.then((b) => { if (b && b.length > 0) window.__ljud.avkodade++; }, () => { window.__ljud.fel++; }); return p; };
  }
});
await pg.goto(`http://127.0.0.1:${PORT}/?lang=en&notch=1&allt=1`);
await pg.waitForFunction(() => window.__qm?.ready, null, { timeout: 20000 });
// några tryck väcker ljudet (preload + musik)
for (let i = 0; i < 4; i++) { await pg.mouse.click(196, 500 + i * 40); await pg.waitForTimeout(400); }
await pg.waitForTimeout(6000);
const l = await pg.evaluate(() => window.__ljud);
await br.close(); srv.close();
const musik = l.hamtade.filter((u) => /music/.test(u)).length, sfx = l.hamtade.filter((u) => /sfx/.test(u)).length;
console.log(`hämtade ljudfiler med status 0: ${l.status0} (ljud ${sfx}, musik ${musik}) · avkodade: ${l.avkodade} · avkodningsfel: ${l.fel}`);
const ok = l.status0 >= 20 && l.avkodade === l.status0 && l.fel === 0 && musik >= 1;
console.log(ok ? 'LJUDPROV GODKÄNT' : 'LJUDPROV UNDERKÄNT');
process.exit(ok ? 0 : 1);
