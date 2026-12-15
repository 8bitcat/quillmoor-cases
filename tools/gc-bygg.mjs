// Bygger app/gamecenter.json ur spelets prestationer (js/meta.js ACH) och topplistorna (js/gamecenter.js GC.lb).
// Bilderna görs av tools/pix/gc_bilder.py (app/gc/<id>.png). Sedan: node app/tools/asc-gamecenter.mjs allt
//   node tools/gc-bygg.mjs
import fs from 'fs'; import path from 'path'; import { fileURLToPath, pathToFileURL } from 'url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
globalThis.localStorage = { getItem: () => null, setItem() {} }; globalThis.location = { search: '' }; globalThis.window = {};
const { ACH } = await import(pathToFileURL(path.join(ROOT, 'js/meta.js')));
const { butik } = await import(pathToFileURL(path.join(ROOT, 'app/tools/butik-sprak.mjs')));
const B = butik();   // 1.2: de 13 övriga språken ur lang/<kod>/butik.json
const two = (p, id, pre = '') => ({ en: p[0], sv: p[1], ...Object.fromEntries(Object.entries(B).map(([kod, t]) => [kod, pre + t[id]])) });
const lb = (id, referens, namn, max, enhet, enhetEtt) => ({ id, referens, namn: two(namn, `gc.lb.${id}.name`), format: 'INTEGER', sort: 'DESC', typ: 'BEST_SCORE', min: 1, max, enhet: two(enhet, `gc.lb.${id}.unit`, ' '), enhetEtt: two(enhetEtt, `gc.lb.${id}.unit1`, ' ') });
const ut = {
  _om: 'Game Center för Quillmoor Cases. Byggs av tools/gc-bygg.mjs ur js/meta.js (ACH) – ändra där och bygg om. Läses av app/tools/asc-gamecenter.mjs (koll | allt). id blir vendorIdentifier quillmoor.<id>.',
  leaderboards: [
    lb('rang', 'Rangpoäng', ['Rank Points', 'Rangpoäng'], 1000000, [' points', ' poäng'], [' point', ' poäng']),
    lb('svit', 'Bästa svit (dagar i rad)', ['Longest Streak', 'Längsta sviten'], 5000, [' days', ' dagar'], [' day', ' dag']),
    lb('felfria', 'Felfria fall', ['Flawless Cases', 'Felfria fall'], 100000, [' cases', ' fall'], [' case', ' fall']),
  ],
  achievements: ACH.map((a) => ({ id: a.id, referens: `${a.name[1]} (${a.id})`, poang: a.pts, dold: false, namn: two(a.name, `gc.ach.${a.id}.name`), fore: two(a.desc, `gc.ach.${a.id}.desc`), efter: two(a.desc, `gc.ach.${a.id}.desc`), bild: `gc/${a.id}.png` })),
};
const sum = ut.achievements.reduce((n, a) => n + a.poang, 0);
if (sum > 1000) throw new Error(`poängsumman ${sum} är över 1000`);
fs.writeFileSync(path.join(ROOT, 'app/gamecenter.json'), JSON.stringify(ut, null, 2) + '\n');
console.log(`✓ app/gamecenter.json: ${ut.leaderboards.length} topplistor, ${ut.achievements.length} prestationer, ${sum} poäng`);
for (const a of ut.achievements) if (!fs.existsSync(path.join(ROOT, 'app', a.bild))) console.log(`  (bild saknas: app/${a.bild} – kör python tools/pix/gc_bilder.py)`);
