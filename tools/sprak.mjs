// Språken (15 st). Koden har all text som par [engelska, svenska]; de övriga 13 språken är tabeller med engelskan som nyckel.
//   node tools/sprak.mjs utdrag          → lang/_kalla/<del>.json: allt som ska översättas [{ id, en, (sv), max, ctx }]
//   node tools/sprak.mjs bygg [kod …]    lang/<kod>/<del>.json ({ "<id>": "översättning" }, samma filnamn som i _kalla) → js/lang/<kod>.js
//   node tools/sprak.mjs koll [kod …]    saknade rader, fel platshållare ({0}), tecken som typsnittet saknar, för långa rader
// Delarna: ui (skärmar, butik, guide, notiser), dag (dagens fall, byggs ur mallar), lantern, harbor, market (fallen).
import fs from 'fs'; import path from 'path'; import { fileURLToPath, pathToFileURL } from 'url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
globalThis.localStorage = { getItem: () => null, setItem() {} }; globalThis.location = { search: '' }; globalThis.window = {};
const imp = (f) => import(pathToFileURL(path.join(ROOT, f)));
const { LANGS } = await imp('js/i18n.js');
const NYA = LANGS.filter((l) => l !== 'en' && l !== 'sv');
const [cmd = 'koll', ...arg] = process.argv.slice(2);
const KALLA = path.join(ROOT, 'lang', '_kalla');

// ---------- utdrag ----------
async function utdrag() {
  const delar = { ui: new Map(), dag: new Map(), lantern: new Map(), harbor: new Map(), market: new Map() };
  const sedd = new Set();
  const add = (del, en, sv, max, ctx) => { if (typeof en !== 'string' || !en.trim() || sedd.has(en)) return; sedd.add(en); delar[del].set(en, { k: en, sv, max, ctx }); };
  const { CAST } = await imp('js/data.js');
  const vem = (w) => (CAST[w] ? `${Array.isArray(CAST[w].name) ? CAST[w].name[0] : CAST[w].name} (${CAST[w].job?.[0] || 'the player, night porter at the Inkhorn Inn'})` : w);
  // 1. fallen: gå igenom varje fall, med gräns per fält (samma gränser som tools/fallkoll.mjs)
  for (const [fil, del] of [['l1', 'lantern'], ['lantern', 'lantern'], ['harbor', 'harbor'], ['market', 'market']]) {
    const m = await imp(`js/cases/${fil}.js`);
    for (const cs of Object.values(m).flatMap((v) => (Array.isArray(v) ? v : [v]))) {
      if (!cs || !cs.id) continue;
      const T = `case ${cs.id} "${cs.title[0]}"`;
      const two = (v, max, ctx) => { if (Array.isArray(v) && v.length === 2 && typeof v[0] === 'string') add(del, v[0], v[1], max, `${T}: ${ctx}`); };
      two(cs.title, 30, 'case title');
      for (const k of ['intro', 'confess', 'outro', 'epilogue']) for (const ln of cs[k] || []) two(ln[1], 170, `${k} dialogue, spoken by ${vem(ln[0])}`);
      for (const o of cs.objects || []) { two(o.name, 24, 'name of a thing in the scene (short label)'); two(o.text, 170, 'what the porter sees when tapping it'); }
      for (const [id, cl] of Object.entries(cs.clues || {})) { two(cl.name, 24, 'clue name (short label on a card)'); two(cl.note, 110, 'notebook line for the clue'); for (const [w, t] of Object.entries(cl.no || {})) two(t, 120, `why this clue rules out ${vem(w)}`); }
      for (const s of cs.suspects || []) { two(s.says, 170, `first statement of suspect ${vem(s.who)}`); two(s.shrug, 120, `${vem(s.who)} when shown a clue that means nothing to them`); for (const t of Object.values(s.react || {})) two(t, 170, `${vem(s.who)} reacts to a clue`); }
      // allt annat i fallet som är ett par (t.ex. lappar, trofétexter)
      (function walk(v, stig) {
        if (Array.isArray(v)) { if (v.length === 2 && typeof v[0] === 'string' && typeof v[1] === 'string' && /[a-zA-Z]/.test(v[0]) && (v[0] !== v[1] || / /.test(v[0]))) two(v, 170, stig); else v.forEach((x) => walk(x, stig)); } else if (v && typeof v === 'object') for (const [k, x] of Object.entries(v)) walk(x, `${stig}.${k}`);
      })(cs, 'other text');
    }
  }
  // 2. dagens fall: mallarna
  const gen = await imp('js/gen.js'), cases = await imp('js/cases.js'), { TRAIT_VAL } = await imp('js/data.js');
  for (const [en, sv, ctx] of gen.dynText()) add('dag', en, sv, Math.max(170, en.length + 20), `daily case: ${ctx}`);
  const traits = { boots: ['big', 'small'], hand: ['left', 'right'], height: ['tall', 'short'], hair: [...new Set(Object.values(CAST).map((c) => c.hair).filter(Boolean))], habit: [...new Set(Object.values(CAST).map((c) => c.habit).filter(Boolean))], sub: [...new Set(Object.values(CAST).map((c) => c.sub).filter(Boolean))] };
  for (const [t, vals] of Object.entries(traits)) for (const v of vals) { if (!TRAIT_VAL[v]) continue; const p = cases.WHYNOT(t, v, '{0}'); add('dag', p[0], p[1], 120, 'why a clue rules a suspect out; {0} is a first name'); }
  // 3. koden: alla par ['…', '…'] i js/*.js (inte fallen, inte språktabellerna)
  const STR = String.raw`'(?:[^'\\\n]|\\.)*'|"(?:[^"\\\n]|\\.)*"|` + '`(?:[^`\\\\$]|\\\\.)*`';
  const RE = new RegExp(`\\[\\s*(${STR})\\s*,\\s*(${STR})\\s*\\]`, 'g');
  for (const f of fs.readdirSync(path.join(ROOT, 'js')).filter((x) => x.endsWith('.js'))) {
    const src = fs.readFileSync(path.join(ROOT, 'js', f), 'utf8');
    const del = f === 'gen.js' ? 'dag' : 'ui';
    for (const m of src.matchAll(RE)) {
      let en, sv; try { en = new Function('return ' + m[1])(); sv = new Function('return ' + m[2])(); } catch { continue; }
      if (en === sv && /^[a-z0-9_\-.]*$/.test(en)) continue;   // nycklar, inte text
      if (!/[A-Za-z]/.test(en)) continue;
      const rad = src.slice(0, m.index).split('\n').length;
      const kort = Math.max(en.length, sv.length) <= 12;
      // orden under startskärmens sex ikoner har 36 enheter var: högst åtta tecken
      const ikon = f === 'screens.js' && ['Gift', 'Goals', 'Office', 'Friends', 'Shop', 'More'].includes(en) && /btns = \[\['gift'/.test(src.split('\n')[rad - 1] || '');
      add(del, en, sv, ikon ? 8 : del === 'dag' ? Math.max(170, en.length + 20) : Math.ceil(Math.max(en.length, sv.length) * 1.3) + (kort ? 6 : 4), `${f}:${rad}${ikon ? ' (label under a home screen icon, max 8 characters, abbreviate if needed)' : ''}`);
    }
  }
  // 4. butiken: köpens namn, Game Center, händelsen och serverns pushtexter (egna id:n, läses av app/tools och servern)
  const butik = [];
  const b = (id, en, sv, max, ctx) => butik.push({ id, en, sv, max, ctx });
  const iap = fs.readFileSync(path.join(ROOT, 'app/tools/asc-iap.mjs'), 'utf8');
  for (const m of iap.matchAll(/sku: PFX \+ '(\w+)'[\s\S]*?'en-US': (\[[^\]]*\]), sv: (\[[^\]]*\])/g)) { const en = new Function('return ' + m[2])(), sv = new Function('return ' + m[3])(); b(`iap.${m[1]}.name`, en[0], sv[0], 30, 'in-app purchase name in the App Store (hard limit 30)'); b(`iap.${m[1]}.desc`, en[1], sv[1], 45, 'in-app purchase description in the App Store (hard limit 45)'); }
  const gc = JSON.parse(fs.readFileSync(path.join(ROOT, 'app/gamecenter.json'), 'utf8'));
  for (const l of gc.leaderboards) { b(`gc.lb.${l.id}.name`, l.namn.en, l.namn.sv, 30, 'Game Center leaderboard name (hard limit 30)'); b(`gc.lb.${l.id}.unit`, l.enhet.en.trim(), l.enhet.sv.trim(), 14, 'unit after a score, plural, e.g. "250 points"'); b(`gc.lb.${l.id}.unit1`, l.enhetEtt.en.trim(), l.enhetEtt.sv.trim(), 14, 'unit after the score 1, singular'); }
  for (const a of gc.achievements) { b(`gc.ach.${a.id}.name`, a.namn.en, a.namn.sv, 30, 'Game Center achievement title (hard limit 30)'); b(`gc.ach.${a.id}.desc`, a.fore.en, a.fore.sv, 200, 'achievement description'); }
  b('event.name', 'The Market Fair', 'Marknadsfesten', 30, 'App Store in-app event name (hard limit 30, no emoji)');
  b('event.short', 'A new district: eight harder cases', 'Nytt kvarter: åtta svårare fall', 50, 'event short description (hard limit 50)');
  b('event.long', 'The Market opens with eight new cases and four new townsfolk. Solve cases during the fair for gifts. First one is free.', 'Marknaden öppnar med åtta nya fall och fyra nya bybor. Lös fall under festen och få gåvor. Första fallet är gratis.', 120, 'event long description (hard limit 120)');
  b('push.van', "{0} solved today's case. Hints used: {1}. Can you beat that?", '{0} löste dagens fall med {1} tips. Klarar du det?', 150, 'push notification; {0} is a friend nickname, {1} a number');
  b('push.tillbaka', "There's a knock at the door – a new case is waiting at the Inkhorn.", 'Det knackar på dörren – ett nytt fall väntar på Bläckhornet.', 150, 'push notification to a player who has been away');
  b('push.nyhet', 'New district open! The fog has lifted over the Market: eight new cases, and the first one is free.', 'Ny stadsdel öppen! Dimman har lättat över Marknaden: åtta nya fall, och det första är gratis.', 150, 'push notification about the new district');
  fs.mkdirSync(KALLA, { recursive: true });
  let n = 0, tecken = 0;
  for (const f of fs.readdirSync(KALLA)) fs.rmSync(path.join(KALLA, f));
  const ids = new Set();
  for (const [del, m] of Object.entries(delar)) {
    const a = [...m.values()].map((r) => { let id = hash(r.k); while (ids.has(id)) id += 'x'; ids.add(id); return del === 'ui' ? { id, en: r.k, sv: r.sv, max: r.max, ctx: r.ctx } : { id, en: r.k, max: r.max, ctx: r.ctx }; });
    n += a.length; tecken += a.reduce((s, x) => s + x.en.length, 0);
    const N = Math.ceil(a.length / 140), per = Math.ceil(a.length / N);
    for (let i = 0; i < N; i++) fs.writeFileSync(path.join(KALLA, `${del}${N > 1 ? '-' + (i + 1) : ''}.json`), JSON.stringify(a.slice(i * per, (i + 1) * per), null, 1) + '\n');
    console.log(`  ${del}: ${a.length} rader i ${N} filer, ${a.reduce((s, x) => s + x.en.length, 0)} tecken`);
  }
  fs.writeFileSync(path.join(KALLA, 'butik.json'), JSON.stringify(butik, null, 1) + '\n'); console.log(`  butik: ${butik.length} rader (App Store, Game Center, push – inte i spelets tabell)`);
  console.log(`✓ lang/_kalla: ${n} rader, ${tecken} tecken engelska`);
}
const kalla = () => Object.fromEntries(fs.readdirSync(KALLA).filter((f) => f.endsWith('.json')).map((f) => [f.replace('.json', ''), JSON.parse(fs.readFileSync(path.join(KALLA, f), 'utf8'))]));
function hash(s) { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return (h >>> 0).toString(36); }
const ph = (s) => (String(s).match(/\{\d\}/g) || []).sort().join('');

// ---------- koll + bygg ----------
async function koll(koder, bygg) {
  const { known } = await imp('js/font.js');
  const K = kalla(); let felTot = 0;
  for (const kod of koder) {
    const tab = {}, fel = [], varn = [];
    for (const [del, rader] of Object.entries(K)) {
      const fil = path.join(ROOT, 'lang', kod, del + '.json');
      let t = {}; if (fs.existsSync(fil)) { try { t = JSON.parse(fs.readFileSync(fil, 'utf8')); } catch (e) { fel.push(`${del}.json går inte att läsa: ${e.message}`); } } else fel.push(`${del}.json saknas`);
      let saknas = 0;
      for (const r of rader) {
        const v = t[r.id]; r.k = r.en;
        if (typeof v !== 'string' || !v.trim()) { saknas++; continue; }
        if (ph(v) !== ph(r.k)) { fel.push(`${del}: platshållare skiljer: «${r.k.slice(0, 50)}» → «${v.slice(0, 50)}»`); continue; }
        const okand = del === 'butik' ? [] : [...new Set([...v.replace(/\{\d\}/g, '')].filter((ch) => ch !== ' ' && ch !== '\n' && !known(ch)))];
        if (okand.length) { fel.push(`${del}: tecken saknas i typsnittet (${okand.join(' ')}): «${v.slice(0, 50)}»`); continue; }
        if (/\n/.test(v) !== /\n/.test(r.k)) varn.push(`${del}: radbrytning skiljer: «${r.k.slice(0, 40)}»`);
        if (del === 'butik' && [...v].length > r.max) { fel.push(`butik: ${r.id} är ${[...v].length} tecken (högst ${r.max}): «${v}»`); continue; }
        if ([...v].length > r.max) varn.push(`${del}: ${[...v].length} tecken (högst ${r.max}): «${v.slice(0, 60)}»`);
        if (del !== 'butik') tab[r.k] = v;
      }
      if (saknas) fel.push(`${del}: ${saknas} av ${rader.length} rader saknas`);
    }
    const antal = Object.keys(tab).length, alla = Object.values(K).reduce((s, a) => s + a.length, 0);
    console.log(`${fel.length ? '✗' : '✓'} ${kod}: ${antal}/${alla} rader, ${fel.length} fel, ${varn.length} för långa/varningar`);
    for (const f of fel.slice(0, 12)) console.log('   - ' + f);
    if (arg.includes('--langa')) for (const f of varn.slice(0, 40)) console.log('   ~ ' + f);
    felTot += fel.length;
    if (bygg && antal) {
      fs.mkdirSync(path.join(ROOT, 'js', 'lang'), { recursive: true });
      fs.writeFileSync(path.join(ROOT, 'js', 'lang', kod + '.js'), `// ${kod}: byggd av tools/sprak.mjs ur lang/${kod}/*.json – ändra där och bygg om.\nexport default ${JSON.stringify(tab)};\n`);
    }
  }
  if (felTot) process.exitCode = 1;
  if (bygg) serverTexter();
}
// serverns pushtexter (server/src/texter.js) ur lang/<kod>/butik.json – alla språk som har filen, inte bara de som byggdes nu
function serverTexter() {
  const ut = { van: {}, tillbaka: {}, nyhet: {} };
  for (const kod of NYA) {
    const fil = path.join(ROOT, 'lang', kod, 'butik.json'); if (!fs.existsSync(fil)) continue;
    let t; try { t = JSON.parse(fs.readFileSync(fil, 'utf8')); } catch { continue; }
    for (const typ of Object.keys(ut)) { const v = t['push.' + typ]; if (typeof v === 'string' && v.trim() && [...v].length <= 150) ut[typ][kod] = v.trim(); }
  }
  fs.writeFileSync(path.join(ROOT, 'server', 'src', 'texter.js'), `// Byggd av tools/sprak.mjs bygg ur lang/<kod>/butik.json (push.*) – ändra där och bygg om.\nexport const PUSH = ${JSON.stringify(ut, null, 1)};\n`);
  console.log(`✓ server/src/texter.js: ${Object.keys(ut.van).length} språk`);
}
const koder = arg.filter((a) => !a.startsWith('--'));
if (cmd === 'utdrag') await utdrag();
else if (cmd === 'bygg') await koll(koder.length ? koder : NYA, true);
else await koll(koder.length ? koder : NYA, false);
