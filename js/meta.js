// 1.1 – allt runt fallen: kuriosa och samlingar, portierns rockar, prestationer (också i Game Center), uppdrag,
// marknadsfesten (händelsen som lanserar Marknaden) och det som styrs utan nytt bygge (live.json på webben).
import { S, persist, addRP, giveCoat, knows, today, kop } from './state.js';
import { CASES, allCases, doneIn } from './files.js';
import { TOWNSFOLK, TRAITS, CAST, RANKS, MASTER } from './data.js';
import { gcAchieve, gcScore } from './gamecenter.js';
import { WEB } from './config.js';

const st8 = (h) => { try { window.stats8?.h(h); } catch { /* ingen statistik */ } };

// ---------- kuriosa: en liten skatt gömd i varje fall på Marknaden ----------
export const CURIOS = {
  curio_marble: ['Glass marble', 'Glaskula'], curio_thimble: ['Silver thimble', 'Fingerborg'], curio_soldier: ['Tin soldier', 'Tennsoldat'], curio_top: ['Spinning top', 'Snurra'],
  curio_dice: ['Pair of dice', 'Tärningspar'], curio_snowglobe: ['Snow globe', 'Snöglob'], curio_whistle: ['Tin whistle', 'Visselpipa'], curio_coin: ['Lucky coin', 'Lyckomynt'],
};
export function findCurio(id) { if (!CURIOS[id] || S.curios[id]) return false; S.curios[id] = today(); persist(); st8('kuriosa'); return true; }
export const curioCount = () => Object.keys(CURIOS).filter((k) => S.curios[k]).length;

// ---------- rockarna ----------
export const COATS = {
  green: { name: ['Porter\'s green', 'Portierns gröna'], how: ['Yours from the first night.', 'Din sedan första natten.'] },
  wine: { name: ['Lantern wine', 'Lyktröd'], how: ['Complete the Lantern Quarter trophies.', 'Samla alla troféer i Lyktkvarteren.'] },
  navy: { name: ['Harbor navy', 'Hamnblå'], how: ['Complete the Harbor trophies.', 'Samla alla troféer i Hamnen.'] },
  plum: { name: ['Market plum', 'Marknadsplommon'], how: ['Complete the Market trophies.', 'Samla alla troféer på Marknaden.'] },
  amber: { name: ['Curio amber', 'Bärnsten'], how: ['Find all eight curios.', 'Hitta alla åtta kuriosa.'] },
  teal: { name: ['Brass-button teal', 'Blågrön med mässing'], how: ['Comes with the Starter Kit.', 'Följer med Startpaketet.'], product: 'starter' },
  ivory: { name: ['Regatta ivory', 'Regattavit'], how: ['In the Tailor\'s Trunk.', 'Finns i Skräddarens koffert.'], product: 'coats' },
  scarlet: { name: ['Parade scarlet', 'Paradröd'], how: ['In the Tailor\'s Trunk.', 'Finns i Skräddarens koffert.'], product: 'coats' },
  midnight: { name: ['Midnight', 'Midnatt'], how: ['In the Tailor\'s Trunk.', 'Finns i Skräddarens koffert.'], product: 'coats' },
};

// ---------- samlingar: en komplett samling ger en rock och luppar ----------
export const COLLECTIONS = [
  { id: 'lantern', name: ['Lantern Quarter trophies', 'Lyktkvarterens troféer'], district: 'lantern', coat: 'wine', lupps: 2 },
  { id: 'harbor', name: ['Harbor trophies', 'Hamnens troféer'], district: 'harbor', coat: 'navy', lupps: 3 },
  { id: 'market', name: ['Market trophies', 'Marknadens troféer'], district: 'market', coat: 'plum', lupps: 3 },
  { id: 'curios', name: ['Market curios', 'Marknadens kuriosa'], coat: 'amber', lupps: 5 },
];
export function colItems(col) {
  if (col.district) return CASES[col.district].map((cs) => ({ spr: cs.trophy, have: !!S.solved[cs.id], name: cs.trophyName }));
  return Object.entries(CURIOS).map(([k, name]) => ({ spr: k, have: !!S.curios[k], name }));
}
export const colDone = (col) => { const it = colItems(col); return it.length > 0 && it.every((i) => i.have); };
// → samlingar som blev kompletta nu (belöningen är redan utdelad)
export function checkCollections() {
  const out = [];
  for (const col of COLLECTIONS) {
    if (S.col[col.id] || !colDone(col)) continue;
    S.col[col.id] = today(); S.lupps += col.lupps; giveCoat(col.coat); st8('samling_' + col.id);
    out.push(col);
  }
  if (out.length) persist();
  return out;
}

// ---------- stadsborna som samling (1.2): komplett = alla sex kännetecken antecknade. 10 ger en lupp, alla ger tre ----------
export const folkFull = (w) => TRAITS.every((t) => knows(w, t));
export const folkFullCount = () => TOWNSFOLK.filter(folkFull).length;
const FOLK_STEG = [[10, 1], [TOWNSFOLK.length, 3]];
// → [{ n, lupps }] för stegen som nåddes nu (lupparna är redan utdelade)
export function checkFolk() {
  const n = folkFullCount(), out = [];
  for (const [at, lupps] of FOLK_STEG) if (n >= at && !S.folk?.[at]) { (S.folk ||= {})[at] = today(); S.lupps += lupps; out.push({ n: at, lupps }); st8('stadsbor_' + at); }
  if (out.length) persist();
  return out;
}

// ---------- siffror ----------
export const flawless = () => Object.values(S.solved).filter((q) => q.perfect).length + Object.values(S.daily).filter((q) => q.perfect).length;
const dailies = () => Object.keys(S.daily).length;
const folkKnown = () => TOWNSFOLK.reduce((a, w) => a + TRAITS.filter((t) => knows(w, t)).length, 0);
const newFolkKnown = () => TOWNSFOLK.filter((w) => CAST[w].since).reduce((a, w) => a + TRAITS.filter((t) => S.known[w]?.[t]).length, 0);
const marketFlawless = () => CASES.market.filter((cs) => S.solved[cs.id]?.perfect).length;

// ---------- prestationer (id = Game Center-id utan «quillmoor.») ----------
export const ACH = [
  { id: 'first_case', pts: 20, name: ['Night Porter', 'Nattportier'], desc: ['Solve your first case.', 'Lös ditt första fall.'], p: () => [Math.min(1, Object.keys(S.solved).length + dailies()), 1] },
  { id: 'lantern_done', pts: 60, name: ['Lanterns Lit', 'Lyktorna tända'], desc: ['Solve every case in the Lantern Quarter.', 'Lös alla fall i Lyktkvarteren.'], p: () => [doneIn('lantern'), CASES.lantern.length] },
  { id: 'harbor_done', pts: 90, name: ['Harbor Master', 'Hamnens mästare'], desc: ['Solve every case in the Harbor.', 'Lös alla fall i Hamnen.'], p: () => [doneIn('harbor'), CASES.harbor.length] },
  { id: 'market_done', pts: 100, name: ['Honest Scales', 'Ärliga vågar'], desc: ['Solve every case at the Market.', 'Lös alla fall på Marknaden.'], p: () => [doneIn('market'), CASES.market.length] },
  { id: 'market_flawless', pts: 60, name: ['Not a Thread Wrong', 'Inte en tråd fel'], desc: ['Solve a Market case flawlessly.', 'Lös ett fall på Marknaden felfritt.'], p: () => [Math.min(1, marketFlawless()), 1] },
  { id: 'flawless5', pts: 50, name: ['Sharp Eyes', 'Skarpa ögon'], desc: ['Solve 5 cases flawlessly.', 'Lös 5 fall felfritt.'], p: () => [Math.min(5, flawless()), 5] },
  { id: 'flawless20', pts: 100, name: ['Gold Seal', 'Guldsigillet'], desc: ['Solve 20 cases flawlessly.', 'Lös 20 fall felfritt.'], p: () => [Math.min(20, flawless()), 20] },
  { id: 'streak7', pts: 60, name: ['A Week of Knocks', 'En vecka av knackningar'], desc: ['Solve the daily case 7 days in a row.', 'Lös dagens fall 7 dagar i rad.'], p: () => [Math.min(7, S.streak.best), 7] },
  { id: 'streak30', pts: 100, name: ['Lantern Never Out', 'Lyktan slocknar aldrig'], desc: ['Solve the daily case 30 days in a row.', 'Lös dagens fall 30 dagar i rad.'], p: () => [Math.min(30, S.streak.best), 30] },
  { id: 'daily10', pts: 50, name: ['Regular at the Inkhorn', 'Stamgäst på Bläckhornet'], desc: ['Solve 10 daily cases.', 'Lös 10 dagsfall.'], p: () => [Math.min(10, dailies()), 10] },
  { id: 'daily50', pts: 100, name: ['Talk of the Town', 'Hela stans samtalsämne'], desc: ['Solve 50 daily cases.', 'Lös 50 dagsfall.'], p: () => [Math.min(50, dailies()), 50] },
  { id: 'curios_all', pts: 70, name: ['Magpie', 'Skata'], desc: ['Find all eight curios at the Market.', 'Hitta alla åtta kuriosa på Marknaden.'], p: () => [curioCount(), 8] },
  { id: 'folk_all', pts: 60, name: ['Knows Everyone', 'Känner alla'], desc: ['Fill in every note about the townsfolk.', 'Fyll i alla anteckningar om stadsborna.'], p: () => [folkKnown(), TOWNSFOLK.length * TRAITS.length] },
  { id: 'rank_master', pts: 80, name: ['Master Detective', 'Mästerdetektiv'], desc: ['Reach the highest rank.', 'Nå den högsta rangen.'], p: () => [Math.min(S.rp, RANKS[MASTER].at), RANKS[MASTER].at] },
];
// → prestationer som togs nu. Skickar också framsteg och topplistor till Game Center (tyst, väntar aldrig).
export function checkAch() {
  const out = [];
  for (const a of ACH) {
    const [n, tot] = a.p();
    if (!S.ach[a.id] && tot > 0 && n >= tot) { S.ach[a.id] = today(); out.push(a); st8('prest_' + a.id); }
    if (tot > 0) gcAchieve(a.id, S.ach[a.id] ? 100 : Math.floor(Math.min(99, n * 100 / tot)));
  }
  if (out.length) persist();
  gcScore('rang', S.rp); if (S.streak.best > 0) gcScore('svit', S.streak.best); if (flawless() > 0) gcScore('felfria', flawless());
  return out;
}
export const achCount = () => ACH.filter((a) => S.ach[a.id]).length;

// ---------- uppdrag för Marknaden: hämtas ut för hand under Mål ----------
export const MISSIONS = [
  { id: 'visit', name: ['Follow the lanterns', 'Följ lyktorna'], desc: ['Open the Market on the town map.', 'Öppna Marknaden på stadskartan.'], lupps: 1, p: () => [S.ny.market ? 1 : 0, 1] },
  { id: 'm1', name: ['First night at the Market', 'Första natten på Marknaden'], desc: ['Solve the first Market case. It is free.', 'Lös Marknadens första fall. Det är gratis.'], rp: 10, p: () => [Math.min(1, doneIn('market')), 1] },
  { id: 'curio3', name: ['Pocket treasures', 'Skatter i fickan'], desc: ['Find 3 curios hidden in Market scenes.', 'Hitta 3 kuriosa gömda i Marknadens scener.'], lupps: 2, p: () => [Math.min(3, curioCount()), 3] },
  { id: 'newfolk', name: ['New faces', 'Nya ansikten'], desc: ['Note 8 traits of the Market folk.', 'Anteckna 8 kännetecken hos Marknadens folk.'], lupps: 1, p: () => [Math.min(8, newFolkKnown()), 8] },
  { id: 'm4', name: ['Halfway down the lane', 'Halvvägs genom gränden'], desc: ['Solve 4 Market cases.', 'Lös 4 fall på Marknaden.'], rp: 15, lupps: 1, p: () => [Math.min(4, doneIn('market')), 4] },
  { id: 'hard', name: ['One answer each', 'Ett svar var'], desc: ['Solve a Market case flawlessly.', 'Lös ett fall på Marknaden felfritt.'], lupps: 2, p: () => [Math.min(1, marketFlawless()), 1] },
  { id: 'm8', name: ['The scales that lie', 'Vågarna som ljuger'], desc: ['Solve all 8 Market cases.', 'Lös alla 8 fall på Marknaden.'], rp: 30, lupps: 2, p: () => [doneIn('market'), 8] },
];
export const misReady = (m) => { const [n, t] = m.p(); return !S.mis[m.id] && n >= t; };
// → { lupps, rp, rankUp } eller null
export function claimMission(id) {
  const m = MISSIONS.find((q) => q.id === id);
  if (!m || !misReady(m)) return null;
  S.mis[id] = today(); S.lupps += m.lupps || 0;
  const rankUp = m.rp ? addRP(m.rp) : 0;
  persist(); st8('uppdrag_' + id);
  return { lupps: m.lupps || 0, rp: m.rp || 0, rankUp };
}

// ---------- marknadsfesten: händelsen som lanserar Marknaden ----------
// Börjar första gången 1.1 startas och pågår i tio speldygn. Varje dag: lös ett fall, hämta dagens gåva.
// Längden kan ändras utan nytt bygge (live.json: { "fair": { "days": 14 } }).
export const FAIR = { id: 'fair11', name: ['Market Fair', 'Marknadsfesten'], gifts: [{ lupps: 1 }, { rp: 8 }, { lupps: 1 }, { rp: 10 }, { lupps: 2 }, { rp: 10 }, { lupps: 1 }, { rp: 12 }, { lupps: 2 }, { lupps: 3, rp: 15 }], bonusAt: 7, bonus: { lupps: 5 } };
const dayDiff = (a, b) => Math.round((Date.parse(b + 'T12:00:00Z') - Date.parse(a + 'T12:00:00Z')) / 864e5);
export function fairStart() { if (S.ev?.id === FAIR.id) return false; S.ev = { id: FAIR.id, start: today(), done: {}, got: {}, bonus: false }; persist(); st8('fest_start'); return true; }
export function fair() {
  const e = S.ev;
  if (!e || e.id !== FAIR.id) return null;
  const days = Math.max(1, Math.min(FAIR.gifts.length, live.fair?.days | 0 || FAIR.gifts.length)), day = dayDiff(e.start, today());
  const n = Object.keys(e.got).length;
  return { on: day >= 0 && day < days, day, days, left: days - day, n, done: !!e.done[today()], got: !!e.got[today()], ready: day >= 0 && day < days && !!e.done[today()] && !e.got[today()], gift: FAIR.gifts[Math.min(n, FAIR.gifts.length - 1)] };
}
export function fairSolved() { const f = fair(); if (!f?.on || f.done) return false; S.ev.done[today()] = 1; persist(); return true; }
// → { lupps, rp, rankUp, bonus } eller null
export function fairClaim() {
  const f = fair();
  if (!f?.ready) return null;
  const g = f.gift; S.ev.got[today()] = 1; S.lupps += g.lupps || 0;
  let bonus = null;
  if (!S.ev.bonus && Object.keys(S.ev.got).length >= FAIR.bonusAt) { S.ev.bonus = true; S.lupps += FAIR.bonus.lupps; bonus = FAIR.bonus; }
  const rankUp = g.rp ? addRP(g.rp) : 0;
  persist(); st8('fest_gava');
  return { lupps: g.lupps || 0, rp: g.rp || 0, rankUp, bonus };
}

// ---------- något att hämta? (röd prick på Mål) ----------
export const goalsDot = () => !!fair()?.ready || MISSIONS.some(misReady);

// ---------- styrt utan bygge (G4): live.json på webben, sparad lokalt. A/B-variant per installation ----------
const LKEY = 'quillmoor.live';
export const live = (() => { try { return JSON.parse(localStorage.getItem(LKEY) || '{}') || {}; } catch { return {}; } })();
export function loadLive() {
  if (!S.ab) { S.ab = Math.random() < 0.5 ? 'a' : 'b'; persist(); }
  st8('ab_' + S.ab);
  try {
    fetch(WEB + 'live.json?t=' + Math.floor(Date.now() / 36e5), { cache: 'no-store' }).then((r) => (r.ok ? r.json() : null)).then((j) => {
      if (!j || typeof j !== 'object') return;
      for (const k of Object.keys(live)) delete live[k];
      Object.assign(live, j);
      try { localStorage.setItem(LKEY, JSON.stringify(j)); } catch { /* ok */ }
    }).catch(() => {});
  } catch { /* inget nät */ }
}
// startpaketet visas från session 3 (variant a) eller 2 (variant b); live.json kan sätta { "starter": { "session": n } }
export const starterSession = () => { const s = live.starter?.session, v = s && typeof s === 'object' ? s[S.ab] : s; return v | 0 || (S.ab === 'b' ? 2 : 3); };
export const hasBought = () => Object.keys(kop.own).length > 0 || kop.tx.length > 0;
