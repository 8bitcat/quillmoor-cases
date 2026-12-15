// Kontrollerar alla handgjorda fall (js/cases/*.js) och ett års dagsfall: exakt en lösning, texter på båda språken,
// längder, kända bilder.   node tools/fallkoll.mjs [--dagar 365]
import fs from 'fs'; import path from 'path'; import { fileURLToPath, pathToFileURL } from 'url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const { validate } = await import(pathToFileURL(path.join(ROOT, 'js/cases.js')));
const spec = fs.readFileSync(path.join(ROOT, 'docs/GRAFIK-SPEC.md'), 'utf8') + '\n' + fs.readFileSync(path.join(ROOT, 'docs/GRAFIK-SPEC-1.1.md'), 'utf8');
const items = new Set();
for (const m of spec.matchAll(/^- (?:Försvunna saker och fynd[^:]*|Spår[^:]*|Rekvisita[^:]*|Kuriosa[^:]*): `([^`]+)`/gms)) m[1].split(/\s+/).forEach((x) => x && items.add(x));
let fel = 0, antal = 0;
const dir = path.join(ROOT, 'js/cases');
const ids = new Set();
for (const f of fs.readdirSync(dir).filter((x) => x.endsWith('.js') && x !== 'index.js')) {
  const mod = await import(pathToFileURL(path.join(dir, f)));
  for (const v of Object.values(mod).flatMap((x) => (Array.isArray(x) ? x : [x]))) {
    if (!v?.id) continue;
    antal++;
    const e = validate(v, { items });
    if (ids.has(v.id)) e.push('id finns redan'); ids.add(v.id);
    if (!/^trophy_\d+$/.test(v.trophy || '')) e.push('trophy saknas'); if (!Array.isArray(v.trophyName)) e.push('trophyName saknas');
    if (e.length) { fel += e.length; console.log(`✗ ${f} ${v.id} «${v.title?.[0]}»\n   - ${e.join('\n   - ')}`); } else console.log(`✓ ${v.id} «${v.title[0]}» / «${v.title[1]}»`);
  }
}
const i = process.argv.indexOf('--dagar');
if (i > 0 && fs.existsSync(path.join(ROOT, 'js/gen.js'))) {
  const { dailyCase } = await import(pathToFileURL(path.join(ROOT, 'js/gen.js')));
  const n = +process.argv[i + 1] || 365; let bad = 0; const culprits = {};
  for (let d = 0; d < n; d++) {
    const dt = new Date(Date.UTC(2026, 11, 13 + d)).toISOString().slice(0, 10);
    const cs = dailyCase(dt), e = validate(cs, { items });
    culprits[cs.suspects.findIndex((s) => s.who === cs.culprit)] = (culprits[cs.suspects.findIndex((s) => s.who === cs.culprit)] || 0) + 1;
    if (e.length) { bad++; fel += e.length; if (bad < 6) console.log(`✗ dagsfall ${dt}\n   - ${e.join('\n   - ')}`); }
  }
  console.log(`dagsfall: ${n - bad}/${n} giltiga, skyldig på plats 1/2/3: ${JSON.stringify(culprits)}`);
}
console.log(`${antal} handgjorda fall, ${fel} fel`);
process.exit(fel ? 1 : 0);
