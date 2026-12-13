// Kontaktark: scenfliken i varje handgjort fall (föremålen utplacerade) → shots/_scener.png
import { chromium } from 'playwright';
import { startServer } from './serve.mjs';
import fs from 'fs';
const PORT = 9300 + Math.floor(Math.random() * 200), srv = await startServer(PORT), br = await chromium.launch();
const pg = await br.newPage({ viewport: { width: 264 * 3, height: 190 * 3 }, deviceScaleFactor: 1 });
await pg.route('**/stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
await pg.route('**/quillmoor.8bitcat.io/**', (r) => r.fulfill({ status: 200, contentType: 'application/json', body: '{"kod":"123456","vanner":[]}' }));
await pg.goto(`http://127.0.0.1:${PORT}/?lang=en&allt=1`);
await pg.waitForFunction(() => window.__qm?.ready, null, { timeout: 20000 });
const ids = await pg.evaluate(() => [...window.__qm.CASES.lantern, ...window.__qm.CASES.harbor].map((c) => c.id));
const bufs = [];
for (const id of ids) {
  await pg.evaluate((id) => { const q = window.__qm; q.S.cur = null; q.openCase([...q.CASES.lantern, ...q.CASES.harbor].find((c) => c.id === id)); }, id);
  for (let i = 0; i < 40; i++) { if (!(await pg.evaluate(() => window.__qm.talking()))) break; await pg.mouse.click(300, 500); await pg.waitForTimeout(60); }
  await pg.waitForTimeout(250);
  bufs.push(await pg.screenshot());
}
await pg.setViewportSize({ width: 264 * 3 * 3, height: 190 * 3 * 6 });
await pg.setContent(`<body style="margin:0;background:#000">${bufs.map((b) => `<img style="display:block;float:left" src="data:image/png;base64,${b.toString('base64')}">`).join('')}</body>`);
await pg.screenshot({ path: 'shots/_scener.png' });
console.log(ids.length, 'scener'); await br.close(); srv.close();
