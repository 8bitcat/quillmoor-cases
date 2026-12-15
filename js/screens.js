// Startskärmen, kartan, kontoret och alla rutor (butik, dagens belöning, kompisar, inställningar, fler spel …).
// Allt ritas i spelets eget formspråk: pergament, mässing, lack och nattblått.
import { V, PAL, rect, panel, scene as drawScene, item, icon, portrait, mini, emote, assets, img, fillPat, glow, fog } from './gfx.js';
import { text, para, textW, wrap, LINE } from './font.js';
import { hit, button, iconButton, modal, scroll, endScroll } from './ui.js';
import { G, say1, nameOf } from './app.js';
import { L, LANG, setLang } from './i18n.js';
import { CAST, TOWNSFOLK, TRAITS, TRAIT_NAME, TRAIT_VAL, RANKS, DISTRICTS, MORE } from './data.js';
import { S, persist, rank, nextRank, streakNow, streakAtRisk, freezeLeft, giftReady, takeGift, GIFTS, today, addDays, knows, owns, PRODUCTS, ORDER, nick, rollNick } from './state.js';
import { play, soundOn, musicOn, setMusic, setSfx } from './sound.js';
import { startCase, leaveCase, currentCase, useLupp, luppChoices, drawSeal } from './play.js';
import { dailyCase, dayNumber } from './gen.js';
import { buy, restore, priceText, canBuy } from './shop.js';
import { notisOn, setNotis, askOnce, declineAsk } from './notify.js';
import { vanner } from './vanner.js';
import { APP_STORE_ID, BUNDLE_ID, STATS_APP, VERSION, WEB } from './config.js';
import { firstName } from './cases.js';

// ---------- fallen ----------
export const CASES = { lantern: [], harbor: [] };
export function addCases(list) { for (const cs of list) if (cs?.id && CASES[cs.district]) CASES[cs.district].push(cs); for (const k in CASES) CASES[k].sort((a, b) => a.n - b.n); }
const doneIn = (d) => CASES[d].filter((cs) => S.solved[cs.id]).length;
const nextIn = (d) => CASES[d].find((cs) => !S.solved[cs.id]) || null;
const dailyToday = () => dailyCase(today());
export function openCase(cs) {
  const cur = currentCase();
  if (S.cur && S.cur.id !== cs.id) S.cur = null;
  startCase(cs, cs.daily ? !!S.daily[cs.daily] : !!S.solved[cs.id]);
}
export function resumeOrDaily() {
  if (S.cur) { const cs = S.cur.id.startsWith('d') ? dailyCase(S.cur.id.slice(1)) : [...CASES.lantern, ...CASES.harbor].find((q) => q.id === S.cur.id); if (cs) { startCase(cs); return; } S.cur = null; }
  openCase(dailyToday());
}
const openUrl = (u) => { try { window.open(u, '_blank'); } catch { /* ok */ } };

// ---------- gemensamt ----------
function header(c, title, onBack) {
  const x = V.cx, w = V.cw, y = V.top + 2;
  rect(c, 0, 0, V.W, y + 24, PAL.night0); rect(c, 0, y + 24, V.W, 1, PAL.night3);
  iconButton(c, x + 4, y, 'back', onBack, { size: 20 });
  text(c, title, x + w / 2, y + 6, { align: 'c', color: PAL.gold1 });
  return y + 26;
}
function bar(c, x, y, w, f, col = PAL.gold2) { rect(c, x, y, w, 6, PAL.night0); rect(c, x + 1, y + 1, w - 2, 4, PAL.night2); rect(c, x + 1, y + 1, Math.round((w - 2) * Math.max(0, Math.min(1, f))), 4, col); rect(c, x + 1, y + 1, Math.round((w - 2) * Math.max(0, Math.min(1, f))), 1, PAL.gold0); }
function badge(c, i, x, y) { const im = img(assets.ranks[i]); if (im) c.drawImage(im, Math.round(x), Math.round(y)); else { rect(c, x + 4, y + 4, 24, 24, PAL.night0); rect(c, x + 6, y + 6, 20, 20, [PAL.fog1, PAL.wood0, PAL.fog3, PAL.gold2][i]); text(c, String(i + 1), x + 16, y + 12, { align: 'c', color: PAL.night0 }); } }
function stars(c, n, x, y, small = true) { for (let i = 0; i < 3; i++) text(c, i < n ? '★' : '☆', x + i * 9, y, { color: i < n ? PAL.gold3 : PAL.parch2 }); }
function countdown() { const d = new Date(), m = new Date(d); m.setHours(24, 0, 0, 0); const s = Math.max(0, Math.floor((m - d) / 1000)); const p = (n) => String(n).padStart(2, '0'); return `${p(Math.floor(s / 3600))}:${p(Math.floor(s / 60) % 60)}:${p(s % 60)}`; }

// ---------- startskärmen ----------
let knockT = 0;
export function drawHome(c, dt) {
  const x = V.cx, w = V.cw, t = G.t;
  rect(c, 0, 0, V.W, V.H, PAL.night1);
  const sc = assets.scenes.title, sh = sc?.h || 300, ph = 150, py = V.H - V.bot - ph - 4;
  // bilden skjuts ner så att gatan möter panelen; himlen ovanför fylls med bildens översta rad
  const ay = Math.max(0, py - sh + 70);
  const { ox } = drawScene(c, 'title', x, ay, w, t);
  const tim = img(sc?.file);
  if (ay > 0) { if (tim) c.drawImage(tim, 0, 0, tim.width, 1, ox, 0, tim.width, ay); else rect(c, x, 0, w, ay, PAL.night2); }
  if (V.cx > 0) { fillPat(c, 'night', 0, 0, V.cx, V.H); fillPat(c, 'night', V.cx + w, 0, V.W - V.cx - w, V.H); }
  // besökaren som knackar på dörren när dagens fall väntar, och katten Blot som stryker förbi
  const door = sc?.door || { x: 132, y: 214 }, daily = dailyToday(), solved = !!S.daily[today()];
  if (!solved) {
    mini(c, daily.client, t, ox + door.x, ay + door.y);
    if (Math.floor(t * 2) % 2) emote(c, 'exclaim', ox + door.x + 4, ay + door.y - 42);
    knockT += dt; if (knockT > 14) { knockT = 0; if (!G.modal) play('knack', 0.35); }
  }
  const bx = ox + 40 + ((t * 9) % 240), by = ay + Math.min(sh - 96, door.y + 22);
  mini(c, 'blot', t * 2, bx, by);
  // loggan
  const logo = img(assets.ui.logo), ly = V.top + 6;
  if (logo) c.drawImage(logo, Math.round(V.W / 2 - logo.width / 2), ly + Math.round(Math.sin(t * 1.2) * 1.5));
  else { text(c, 'QUILLMOOR', V.W / 2, ly + 6, { align: 'c', scale: 3, color: PAL.gold2, outline: PAL.night0 }); text(c, 'CASES', V.W / 2, ly + 36, { align: 'c', scale: 2, color: PAL.parch0, outline: PAL.night0 }); }
  // panelen längst ner
  panel(c, x + 4, py, w - 8, ph, 'dark');
  const ix = x + 10, iw = w - 20;
  // rang och poäng: nästa mål syns alltid
  const r = rank(), nx = nextRank();
  badge(c, r, ix - 2, py + 3);
  hit(ix - 2, py + 3, iw, 34, () => G.go('office'));
  text(c, L(RANKS[r].name), ix + 34, py + 6, { color: PAL.gold1 });
  bar(c, ix + 34, py + 18, iw - 34 - 62, nx ? (S.rp - nx.from) / (nx.at - nx.from) : 1);
  text(c, nx ? L(['{0} p to {1}', '{0} p till {1}'], nx.need, L(RANKS[nx.i].name)) : L(['Top rank reached', 'Högsta rangen nådd']), ix + 34, py + 27, { color: PAL.fog2 });
  const sn = streakNow();
  icon(c, 'flame', ix + iw - 58, py + 3); text(c, String(sn), ix + iw - 41, py + 8, { color: sn ? PAL.gold1 : PAL.fog1 });
  icon(c, 'lupp', ix + iw - 27, py + 3); text(c, String(S.lupps), ix + iw - 10, py + 8, { color: PAL.teal0 });
  if (streakAtRisk() && !solved) text(c, L(['streak at risk', 'sviten i fara']), ix + iw, py + 20, { align: 'r', color: PAL.red0 });
  // dagens fall: den stora knappen
  let y = py + 40;
  const cur = S.cur;
  const lab = cur ? L(['Continue the case', 'Fortsätt fallet']) : solved ? L(['Today\'s case solved', 'Dagens fall löst']) : L(['Today\'s case', 'Dagens fall']);
  button(c, ix, y, iw, 30, lab, () => { if (solved && !cur) G.show('daily'); else resumeOrDaily(); }, { kind: solved && !cur ? 'teal' : 'gold', icon: solved && !cur ? 'check' : 'door', dot: !solved && !cur });
  y += 33;
  text(c, solved && !cur ? L(['Next case in {0}', 'Nästa fall om {0}'], countdown()) : L(['No. {0} · {1}', 'Nr {0} · {1}'], daily.n, L(daily.title)), x + w / 2, y, { align: 'c', color: PAL.fog2 });
  y += 13;
  const nl = nextIn('lantern'), total = CASES.lantern.length;
  button(c, ix, y, iw, 24, nl ? L(['Case files: Lantern Quarter {0}/{1}', 'Fallmappar: Lyktkvarteren {0}/{1}'], doneIn('lantern'), total) : L(['Case files and town map', 'Fallmappar och stadskarta']), () => G.go('map'), { kind: 'parch', icon: 'map' });
  y += 30;
  // snabbknapparna
  const btns = [['gift', () => G.show('gift'), giftReady()], ['office', () => G.go('office')], ['suspects', () => G.show('folk')], ['friends', () => G.show('friends')], ['shop', () => G.show('shop')], ['settings', () => G.show('settings')]];
  const gap = Math.floor((iw - btns.length * 24) / (btns.length - 1));
  btns.forEach(([ic, fn, dot], i) => iconButton(c, ix + i * (24 + gap), y, ic, fn, { size: 24, dot }));
}

// ---------- kartan ----------
const FALLBACK_D = { lantern: { x: 86, y: 110, w: 90, h: 70 }, harbor: { x: 60, y: 200, w: 140, h: 70 }, castle: { x: 80, y: 20, w: 100, h: 70 }, market: { x: 170, y: 100, w: 80, h: 80 } };
export function drawMap(c) {
  const x = V.cx, w = V.cw;
  fillPat(c, 'night', 0, 0, V.W, V.H);
  const y0 = header(c, L(['Quillmoor', 'Quillmoor']), () => G.go('home'));
  const { ox } = drawScene(c, 'map', x, y0, w, G.t);
  const sc = assets.scenes.map, sh = sc?.h || 300;
  for (const [id, d] of Object.entries(DISTRICTS)) {
    const r = sc?.districts?.[id] || FALLBACK_D[id], rx = ox + r.x, ry = y0 + r.y;
    const locked = d.product && !owns(d.product);
    if (d.soon) fog(c, rx - 6, ry - 6, r.w + 12, r.h + 12, G.t * 0.6 + r.x, 0.75);
    const nm = L(d.name), tw = textW(nm) + (d.soon || locked ? 26 : 12), lx = Math.round(rx + r.w / 2 - tw / 2), ly = ry + r.h - 12;
    rect(c, lx, ly, tw, 15, PAL.night0); rect(c, lx + 1, ly + 1, tw - 2, 13, d.soon ? PAL.fog0 : locked ? PAL.wood2 : PAL.teal2);
    if (d.soon || locked) icon(c, 'lock', lx + 1, ly - 1);
    text(c, nm, lx + (d.soon || locked ? 20 : 6), ly + 4, { color: PAL.white });
    if (!d.soon) { const n = doneIn(id), tot = CASES[id].length; text(c, `${n}/${tot}`, rx + r.w / 2, ly + 18, { align: 'c', color: PAL.night1, outline: PAL.parch0 }); }
    hit(rx, ry, r.w, r.h + 16, () => G.show('district', id));
  }
  const py = y0 + sh + 2;
  if (py < V.H - V.bot - 20) para(c, L(['Tap a district to open its case file.', 'Tryck på en stadsdel för att öppna dess fallmapp.']), x + 10, py + 6, w - 20, { color: PAL.fog2, align: 'c' });
  // nästa fall i varje öppen stadsdel, direkt under kartan
  let ny = py + 24;
  for (const id of ['lantern', 'harbor']) {
    if (ny + 40 > V.H - V.bot - 4) break;
    const d = DISTRICTS[id], locked = d.product && !owns(d.product), nxt = nextIn(id), n = doneIn(id), tot = CASES[id].length;
    if (!tot) continue;
    panel(c, x + 4, ny, w - 8, 36, locked ? 'dark' : 'parch');
    const tc = locked ? PAL.parch0 : PAL.night1;
    if (locked) icon(c, 'lock', x + 12, ny + 10); else if (nxt) item(c, nxt.lost || 'letter', x + 8, ny + 6); else icon(c, 'check', x + 12, ny + 10);
    text(c, `${L(d.name)}  ${n}/${tot}`, x + 38, ny + 6, { color: locked ? PAL.gold1 : PAL.red3 });
    text(c, locked ? L(['Ten cases by the quay', 'Tio fall vid kajen']) : nxt ? L(['Next: {0}', 'Nästa: {0}'], L(nxt.title)) : L(['Every case solved', 'Alla fall lösta']), x + 38, ny + 18, { color: tc });
    hit(x + 4, ny, w - 8, 36, () => { if (locked || !nxt) G.show('district', id); else openCase(nxt); });
    ny += 40;
  }
}

// ---------- kontoret ----------
export function drawOffice(c) {
  const x = V.cx, w = V.cw;
  fillPat(c, 'night', 0, 0, V.W, V.H);
  const y0 = header(c, L(['Your office', 'Ditt kontor']), () => G.go('home'));
  const { ox } = drawScene(c, 'office', x, y0, w, G.t);
  const sc = assets.scenes.office, sh = sc?.h || 160;
  const all = [...CASES.lantern, ...CASES.harbor];
  all.forEach((cs, i) => {
    if (!S.solved[cs.id] || !cs.trophy) return;
    const k = +cs.trophy.split('_')[1] - 1, sl = sc?.slots?.[k] || { x: 30 + (k % 6) * 36, y: 22 + Math.floor(k / 6) * 34 };
    item(c, cs.trophy, ox + sl.x, y0 + sl.y);
    if (S.solved[cs.id].perfect && Math.floor(G.t * 2 + k) % 5 === 0) rect(c, ox + sl.x + 12, y0 + sl.y + 1, 1, 1, PAL.gold0);
    hit(ox + sl.x - 2, y0 + sl.y - 2, 20, 20, () => say1(L(cs.trophyName) + ' – ' + L(cs.title)));
  });
  let y = y0 + sh + 4;
  const ix = x + 10, iw = w - 20, r = rank(), nx = nextRank();
  panel(c, x + 4, y, w - 8, 92, 'parch');
  badge(c, r, ix, y + 5);
  text(c, L(RANKS[r].name), ix + 36, y + 8, { color: PAL.red3 });
  text(c, L(['{0} rank points', '{0} rangpoäng'], S.rp), ix + 36, y + 19, { color: PAL.night1 });
  bar(c, ix + 36, y + 31, iw - 44, nx ? (S.rp - nx.from) / (nx.at - nx.from) : 1, PAL.teal1);
  text(c, nx ? L(['Next: {0} at {1} p', 'Nästa: {0} vid {1} p'], L(RANKS[nx.i].name), nx.at) : L(['You hold the highest rank in Quillmoor.', 'Du har Quillmoors högsta rang.']), ix, y + 43, { color: PAL.parch4 });
  const solved = Object.keys(S.solved).length, perfect = Object.values(S.solved).filter((q) => q.perfect).length + Object.values(S.daily).filter((q) => q.perfect).length;
  const known = TOWNSFOLK.reduce((a, wh) => a + TRAITS.filter((tr) => knows(wh, tr)).length, 0), tot = TOWNSFOLK.length * TRAITS.length;
  text(c, L(['Trophies {0}/{1}', 'Troféer {0}/{1}'], solved, all.length), ix, y + 57, { color: PAL.night1 });
  text(c, L(['Daily cases {0}', 'Dagsfall {0}'], Object.keys(S.daily).length), ix + iw, y + 57, { align: 'r', color: PAL.night1 });
  text(c, L(['Flawless {0}', 'Felfria {0}'], perfect), ix, y + 68, { color: PAL.night1 });
  text(c, L(['Best streak {0}', 'Bästa svit {0}'], S.streak.best), ix + iw, y + 68, { align: 'r', color: PAL.night1 });
  text(c, L(['Townsfolk notes {0}%', 'Anteckningar om stadsborna {0}%'], Math.round(known * 100 / tot)), ix, y + 79, { color: PAL.night1 });
  y += 97;
  const half = (iw - 6) >> 1;
  button(c, ix, y, half, 24, L(['Townsfolk', 'Stadsborna']), () => G.show('folk'), { kind: 'teal', icon: 'suspects' });
  button(c, ix + half + 6, y, half, 24, L(['Archive', 'Arkivet']), () => G.show('archive'), { kind: 'parch', icon: 'archive' });
}

// ---------- rutorna ----------
const M = {};
export function drawModal(c) { M[G.modal]?.(c, G.mdata || {}); }

M.pause = (c) => {
  const r = modal(c, 170, 116, L(['Paused', 'Paus']), G.close, 'dark');
  button(c, r.x + 4, r.y + 4, r.w - 8, 24, L(['Continue', 'Fortsätt']), G.close, { kind: 'gold', icon: 'play' });
  button(c, r.x + 4, r.y + 34, r.w - 8, 24, L(['Settings', 'Inställningar']), () => { G.modal = 'settings'; }, { kind: 'dark', icon: 'settings' });
  button(c, r.x + 4, r.y + 64, r.w - 8, 24, L(['To the Inkhorn', 'Till Bläckhornet']), () => { G.modal = null; leaveCase(); }, { kind: 'dark', icon: 'door' });
};

M.lupp = (c, d) => {
  const r = modal(c, 200, 164, L(['The magnifier', 'Luppen']), G.close);
  portrait(c, 'blot', Math.floor(G.t * 0.8) % 4 ? 'neutral' : 'blink', r.x, r.y - 2);
  para(c, d.stuck ? L(['Stuck? Blot can lend you a magnifier.', 'Kört fast? Blot kan låna dig en lupp.']) : L(['A magnifier shows what you missed. Every case can be solved without one.', 'En lupp visar det du missat. Varje fall går att lösa utan.']), r.x + 52, r.y + 2, r.w - 54, { color: PAL.night1 });
  icon(c, 'lupp', r.x + 52, r.y + 36); text(c, L(['You have {0}', 'Du har {0}'], S.lupps), r.x + 70, r.y + 41, { color: PAL.red3 });
  const ch = luppChoices(), none = S.lupps < 1;
  const use = (k) => { if (useLupp(k)) G.close(); };
  button(c, r.x + 2, r.y + 58, r.w - 4, 24, L(['Show a missed clue', 'Visa en missad ledtråd']), () => use('clue'), { kind: 'gold', icon: 'scene', disabled: none || !ch.clue });
  button(c, r.x + 2, r.y + 86, r.w - 4, 24, L(['Rule out a suspect', 'Stryk en misstänkt']), () => use('suspect'), { kind: 'gold', icon: 'suspects', disabled: none || !ch.suspect });
  button(c, r.x + 2, r.y + 118, r.w - 4, 22, none ? L(['Get more magnifiers', 'Skaffa fler luppar']) : L(['More magnifiers', 'Fler luppar']), () => { G.modal = 'shop'; G.mdata = { mark: 'lupps8' }; }, { kind: none ? 'teal' : 'parch', icon: 'shop' });
};

const PTEXT = {
  license: { name: ['Detective License', 'Detektivlicensen'], desc: ['Every case file, now and to come, the whole archive of past daily cases and 3 magnifiers every week.', 'Alla fallmappar, nu och framöver, hela arkivet med gamla dagsfall och 3 luppar varje vecka.'] },
  harbor: { name: ['Case File: The Harbor', 'Fallmapp: Hamnen'], desc: ['Ten handmade cases among masts and crates, with the mystery of the lighthouse log.', 'Tio handgjorda fall bland master och lådor, med gåtan om fyrens loggbok.'] },
  lupps8: { name: ['Pouch of Magnifiers', 'Luppask'], desc: ['8 magnifiers. Each shows a missed clue or rules out a suspect.', '8 luppar. Var och en visar en missad ledtråd eller stryker en misstänkt.'] },
};
export const productName = (k) => L(PTEXT[k].name);
let buying = null;
async function doBuy(k) {
  if (buying) return;
  buying = k;
  const res = await buy(k);
  buying = null;
  if (res === 'ok') { play('kop'); G.show('reward', { icon: PRODUCTS[k].icon, title: L(PTEXT[k].name), body: k === 'lupps8' ? L(['8 magnifiers added. You now have {0}.', '8 luppar tillagda. Du har nu {0}.'], S.lupps) : k === 'harbor' ? L(['The Harbor is open on the town map.', 'Hamnen är öppen på stadskartan.']) : L(['Everything is unlocked, and 3 magnifiers arrive every week.', 'Allt är upplåst, och 3 luppar kommer varje vecka.']) }); } else if (res === 'web') say1(L(['Purchases are made in the iPhone app.', 'Köp görs i iPhone-appen.'])); else if (res === 'pending') say1(L(['Waiting for approval.', 'Väntar på godkännande.'])); else if (res === 'error') say1(L(['The purchase did not go through.', 'Köpet gick inte igenom.']), 'bad');
}
M.shop = (c, d) => {
  const r = modal(c, 240, 318, L(['Shop', 'Butik']), G.close);
  let y = r.y;
  if (d.pitch) { y += para(c, d.pitch, r.x + 2, y, r.w - 4, { color: PAL.red3, align: 'c' }) * LINE + 4; }
  for (const k of ORDER) {
    const p = PRODUCTS[k], big = k === 'license', h = big ? 84 : 66, own = p.once && owns(k), mark = d.mark === k;
    panel(c, r.x, y, r.w, h, big ? 'dark' : 'parch');
    if (mark && Math.floor(G.t * 3) % 2) { c.strokeStyle = PAL.gold2; c.lineWidth = 1; c.strokeRect(r.x + 0.5, y + 0.5, r.w - 1, h - 1); }
    if (big) { drawSeal(c, r.x + 4, y + 6, true); } else { rect(c, r.x + 6, y + 8, 28, 28, PAL.night0); rect(c, r.x + 7, y + 9, 26, 26, PAL.parch1); icon(c, p.icon, r.x + 12, y + 14); }
    text(c, L(PTEXT[k].name), r.x + 40, y + 7, { color: big ? PAL.gold1 : PAL.red3 });
    para(c, L(PTEXT[k].desc), r.x + 40, y + 19, r.w - 46, { color: big ? PAL.parch0 : PAL.night1 });
    const bw = 78, bx = r.x + r.w - bw - 6, by2 = y + h - 24;
    if (own) { icon(c, 'check', bx + 6, by2 + 1); text(c, L(['Unlocked', 'Upplåst']), bx + 24, by2 + 6, { color: big ? PAL.teal0 : PAL.teal2 }); } else button(c, bx, by2, bw, 20, buying === k ? '…' : priceText(k), () => doBuy(k), { kind: big ? 'gold' : 'teal' });
    y += h + 4;
  }
  button(c, r.x + 30, y + 2, r.w - 60, 20, L(['Restore purchases', 'Återställ köp']), async () => { const n = await restore(); say1(n === 'web' ? L(['Purchases are made in the iPhone app.', 'Köp görs i iPhone-appen.']) : n === 'error' ? L(['Could not reach the App Store.', 'Kunde inte nå App Store.']) : n > 0 ? L(['Purchases restored.', 'Köpen är återställda.']) : L(['Nothing to restore.', 'Inget att återställa.'])); }, { kind: 'parch', icon: 'restore' });
  para(c, L(['One-time purchases, no subscriptions. Purchases follow your Apple account. No ads, ever.', 'Engångsköp, inga prenumerationer. Köpen följer ditt Apple-konto. Aldrig någon reklam.']), r.x + 2, y + 28, r.w - 4, { color: PAL.parch4, align: 'c' });
};

M.gift = (c) => {
  const r = modal(c, 232, 226, L(['Daily reward', 'Dagens belöning']), G.close);
  const sn = streakNow(), ready = giftReady(), at = S.gift.i % 7;
  icon(c, 'flame', r.x + 2, r.y - 2); text(c, L(['{0} days in a row', '{0} dagar i rad'], sn), r.x + 20, r.y + 3, { color: PAL.red3 });
  icon(c, 'freeze', r.x + r.w - 18, r.y - 2); text(c, freezeLeft() ? L(['freeze ready', 'frysskydd redo']) : L(['freeze used', 'frysskydd använt']), r.x + r.w - 20, r.y + 3, { align: 'r', color: PAL.blue2 });
  const cw = Math.floor((r.w - 12) / 4), chh = 62;
  GIFTS.forEach((g, i) => {
    const row = i < 4 ? 0 : 1, col = i < 4 ? i : i - 4, wide = i === 6, cx = r.x + col * (cw + 4), cy = r.y + 18 + row * (chh + 4), ww = wide ? cw * 2 + 4 : cw;
    const took = i < at || (!ready && i === ((at + 6) % 7) && at === 0 && S.gift.i > 0), now = ready && i === at;
    panel(c, cx, cy, ww, chh, now ? 'parch' : 'dark');
    if (now) glow(c, cx + ww / 2, cy + 30, 22 + Math.sin(G.t * 4) * 2, '#f2b134', 1.2);
    text(c, L(['Day {0}', 'Dag {0}'], i + 1), cx + ww / 2, cy + 5, { align: 'c', color: now ? PAL.red3 : PAL.fog2 });
    icon(c, g.lupps ? 'lupp' : 'star', cx + ww / 2 - 8, cy + 20);
    text(c, [g.lupps ? `${g.lupps} ${L(g.lupps > 1 ? ['magnifiers', 'luppar'] : ['magnifier', 'lupp'])}` : '', g.rp ? `${g.rp} p` : ''].filter(Boolean).join(' + '), cx + ww / 2, cy + 42, { align: 'c', color: now ? PAL.night1 : PAL.parch0 });
    if (took) { rect(c, cx + 1, cy + 1, ww - 2, chh - 2, 'rgba(18,17,31,0.6)'); icon(c, 'check', cx + ww / 2 - 8, cy + 22); }
  });
  const by2 = r.y + 18 + 2 * (chh + 4) + 2;
  if (ready) button(c, r.x + 20, by2, r.w - 40, 24, L(['Collect', 'Ta emot']), () => { const g = takeGift(); if (!g) return; play('gava'); G.st8('gava'); G.modal = null; G.show('reward', { icon: g.lupps ? 'lupp' : 'star', title: L(['Day {0}', 'Dag {0}'], g.day), body: [g.lupps ? L(['{0} magnifiers', '{0} luppar'], g.lupps) : '', g.rp ? L(['{0} rank points', '{0} rangpoäng'], g.rp) : ''].filter(Boolean).join(' + ') }); if (g.rankUp) G.show('rankup', g.rankUp); }, { kind: 'gold', icon: 'gift' });
  else para(c, L(['Come back tomorrow for the next card. A missed day never takes anything away.', 'Kom tillbaka i morgon för nästa kort. En missad dag tar aldrig bort något.']), r.x + 4, by2 + 2, r.w - 8, { color: PAL.parch4, align: 'c' });
};

M.reward = (c, d) => {
  const r = modal(c, 190, 132, null, G.close);
  const cx = r.x + r.w / 2;
  for (let i = 0; i < 10; i++) { const a = G.t * 1.5 + i * 0.63, rr = 34 + Math.sin(G.t * 3 + i) * 4; rect(c, cx + Math.cos(a) * rr, r.y + 24 + Math.sin(a) * rr * 0.5, 2, 2, i % 2 ? PAL.gold2 : PAL.teal1); }
  glow(c, cx, r.y + 24, 26, '#f2b134', 1.3);
  if (d.item) item(c, d.item, cx - (d.item.startsWith('trophy') ? 8 : 12), r.y + 14); else if (d.rank != null) badge(c, d.rank, cx - 16, r.y + 8); else icon(c, d.icon || 'star', cx - 8, r.y + 16);
  text(c, d.title, cx, r.y + 46, { align: 'c', color: PAL.red3 });
  para(c, d.body || '', r.x + 4, r.y + 59, r.w - 8, { color: PAL.night1, align: 'c' });
  button(c, r.x + 40, r.y + r.h - 22, r.w - 80, 22, 'OK', G.close, { kind: 'gold' });
};
M.rankup = (c, i) => {
  M.reward(c, { rank: i, title: L(['New rank: {0}', 'Ny rang: {0}'], L(RANKS[i].name)), body: i === 2 ? L(['Quillmoor tips its hat. The Detective License is waiting in the shop.', 'Quillmoor lyfter på hatten. Detektivlicensen väntar i butiken.']) : L(['Quillmoor is starting to talk about you.', 'Quillmoor har börjat prata om dig.']) });
};

M.daily = (c) => {
  const r = modal(c, 210, 150, L(['Today\'s case', 'Dagens fall']), G.close);
  const rec = S.daily[today()], cs = dailyToday();
  drawSeal(c, r.x + r.w / 2 - 16, r.y, rec?.perfect);
  text(c, L(cs.title), r.x + r.w / 2, r.y + 38, { align: 'c', color: PAL.red3 });
  stars(c, rec?.stars || 0, r.x + r.w / 2 - 13, r.y + 50);
  text(c, L(['Next case in {0}', 'Nästa fall om {0}'], countdown()), r.x + r.w / 2, r.y + 66, { align: 'c', color: PAL.night1 });
  const half = (r.w - 6) >> 1;
  button(c, r.x, r.y + 84, half, 22, L(['Share', 'Dela']), () => G.share?.(cs, { ...rec, daily: true }), { kind: 'teal', icon: 'share' });
  button(c, r.x + half + 6, r.y + 84, half, 22, L(['Friends', 'Kompisar']), () => { G.modal = 'friends'; }, { kind: 'parch', icon: 'friends' });
  button(c, r.x, r.y + 110, r.w, 22, L(['Archive of past cases', 'Arkivet med gamla fall']), () => { G.modal = 'archive'; }, { kind: 'parch', icon: 'archive' });
};

M.district = (c, id) => {
  const d = DISTRICTS[id], list = CASES[id] || [], locked = d.product && !owns(d.product);
  const r = modal(c, 240, d.soon ? 120 : 330, L(d.name), G.close);
  let y = r.y + para(c, L(d.blurb), r.x + 2, r.y, r.w - 4, { color: PAL.night1 }) * LINE + 4;
  if (d.soon) { icon(c, 'lock', r.x + r.w / 2 - 8, y + 6); return; }
  if (locked) { button(c, r.x, y, r.w, 24, L(['Unlock the Harbor', 'Lås upp Hamnen']) + ' · ' + priceText(d.product), () => { G.modal = 'shop'; G.mdata = { mark: d.product }; }, { kind: 'gold', icon: 'lock' }); y += 30; }
  const rowH = 30, lh = r.y + r.h - y;
  const off = scroll(c, 'district' + id, r.x, y, r.w, lh, list.length * rowH);
  const nxt = nextIn(id);
  list.forEach((cs, i) => {
    const yy = y + i * rowH - off, rec = S.solved[cs.id], open = !locked && (rec || cs === nxt);
    panel(c, r.x, yy, r.w - 4, rowH - 3, open ? 'parch' : 'dark');
    text(c, String(cs.n), r.x + 10, yy + 9, { align: 'c', color: open ? PAL.red3 : PAL.fog1 });
    if (open) { item(c, cs.lost || 'letter', r.x + 18, yy + 1); text(c, L(cs.title), r.x + 46, yy + 5, { color: PAL.night1 }); if (rec) stars(c, rec.stars, r.x + 46, yy + 15); else text(c, L(['New case', 'Nytt fall']), r.x + 46, yy + 15, { color: PAL.teal2 }); if (rec?.perfect) drawSealSmall(c, r.x + r.w - 24, yy + 5); } else { icon(c, 'lock', r.x + 22, yy + 5); text(c, '? ? ?', r.x + 46, yy + 9, { color: PAL.fog1 }); }
    hit(r.x, yy, r.w - 4, rowH - 3, () => { if (open) { G.modal = null; openCase(cs); } else if (locked) { G.modal = 'shop'; G.mdata = { mark: d.product }; } else say1(L(['Solve the case before this one first.', 'Lös fallet före det här först.'])); });
  });
  endScroll(c);
};
function drawSealSmall(c, x, y) { rect(c, x + 2, y, 8, 12, PAL.gold4); rect(c, x, y + 2, 12, 8, PAL.gold4); rect(c, x + 2, y + 2, 8, 8, PAL.gold2); rect(c, x + 5, y + 3, 2, 6, PAL.white); }

M.folk = (c) => {
  const r = modal(c, 244, 340, L(['Townsfolk', 'Stadsborna']), G.close);
  const y0 = r.y + para(c, L(['What you learn about someone holds in every case.', 'Det du lär dig om någon gäller i alla fall.']), r.x + 2, r.y, r.w - 4, { color: PAL.parch4 }) * LINE + 3;
  const rowH = 58, off = scroll(c, 'folk', r.x, y0, r.w, r.y + r.h - y0, TOWNSFOLK.length * rowH);
  TOWNSFOLK.forEach((who, i) => {
    const yy = y0 + i * rowH - off;
    if (yy < y0 - rowH || yy > r.y + r.h) return;
    panel(c, r.x, yy, r.w - 4, rowH - 3, 'parch');
    rect(c, r.x + 3, yy + 3, 50, 50, PAL.night0); rect(c, r.x + 4, yy + 4, 48, 48, PAL.night2);
    portrait(c, who, (G.t * 0.6 + i) % 3.3 < 0.12 ? 'blink' : 'neutral', r.x + 4, yy + 4);
    text(c, CAST[who].name, r.x + 58, yy + 5, { color: PAL.red3 });
    text(c, L(CAST[who].job), r.x + 58, yy + 15, { color: PAL.parch4 });
    TRAITS.forEach((tr, k) => { const col = k % 2, row = k >> 1, tx = r.x + 58 + col * Math.floor((r.w - 66) / 2), ty = yy + 26 + row * 9; const kn = knows(who, tr); icon8(c, tr, tx, ty); text(c, kn ? L(TRAIT_VAL[CAST[who][tr]]) : '?', tx + 2, ty, { color: kn ? PAL.night1 : PAL.parch2 }); });
  });
  endScroll(c);
};
function icon8() { /* kännetecknen skrivs som text; raden är för smal för ikoner */ }

M.archive = (c) => {
  const r = modal(c, 236, 330, L(['Archive', 'Arkivet']), G.close);
  const lic = owns('license');
  let y = r.y;
  if (!lic) { y += para(c, L(['Past daily cases open with the Detective License. Today\'s case is always free.', 'Gamla dagsfall öppnas med Detektivlicensen. Dagens fall är alltid gratis.']), r.x + 2, y, r.w - 4, { color: PAL.night1 }) * LINE + 3; button(c, r.x, y, r.w, 22, L(PTEXT.license.name) + ' · ' + priceText('license'), () => { G.modal = 'shop'; G.mdata = { mark: 'license' }; }, { kind: 'gold', icon: 'quill' }); y += 27; }
  const days = Math.min(60, Math.max(1, dayNumber(today()))), rowH = 26, off = scroll(c, 'archive', r.x, y, r.w, r.y + r.h - y, days * rowH);
  for (let i = 0; i < days; i++) {
    const yy = y + i * rowH - off;
    if (yy < y - rowH || yy > r.y + r.h) continue;
    const date = addDays(today(), -i), rec = S.daily[date], open = i === 0 || lic, cs = dailyCase(date);
    panel(c, r.x, yy, r.w - 4, rowH - 3, open ? 'parch' : 'dark');
    text(c, date.slice(5), r.x + 6, yy + 7, { color: open ? PAL.parch4 : PAL.fog1 });
    text(c, L(cs.title), r.x + 40, yy + 7, { color: open ? PAL.night1 : PAL.fog2 });
    if (rec) stars(c, rec.stars, r.x + r.w - 36, yy + 7); else if (!open) icon(c, 'lock', r.x + r.w - 24, yy + 3);
    hit(r.x, yy, r.w - 4, rowH - 3, () => { if (open) { G.modal = null; openCase(cs); } else { G.modal = 'shop'; G.mdata = { mark: 'license' }; } });
  }
  endScroll(c);
};

// kompisar: sexsiffrig kod, smeknamn ur en fast lista, ingen inloggning
let fr = { list: null, t: -99, code: '', busy: false, entering: false };
M.friends = (c) => {
  const r = modal(c, 240, 336, L(['Friends', 'Kompisar']), () => { fr.entering = false; G.close(); });
  if (G.t - fr.t > 20 && !fr.busy) { fr.t = G.t; fr.busy = true; vanner.reg({ namn: nick(), sprak: LANG, rang: rank(), streak: streakNow() }).then(() => vanner.lista(today())).then((l) => { fr.list = l?.vanner || vanner.cachad?.()?.vanner || fr.list || []; fr.busy = false; }).catch(() => { fr.busy = false; }); }
  const kod = vanner.kod();
  let y = r.y;
  panel(c, r.x, y, r.w, 56, 'dark');
  text(c, L(['Your code', 'Din kod']), r.x + 8, y + 6, { color: PAL.fog2 });
  text(c, kod ? kod.slice(0, 3) + ' ' + kod.slice(3) : '· · ·', r.x + 8, y + 18, { scale: 2, color: PAL.gold1 });
  text(c, nick(), r.x + 8, y + 42, { color: PAL.parch0 });
  iconButton(c, r.x + r.w - 52, y + 30, 'restore', () => { rollNick(); fr.t = -99; }, { size: 20 });
  iconButton(c, r.x + r.w - 26, y + 30, 'share', () => G.invite?.(), { size: 20, on: true });
  y += 60;
  if (fr.entering) {
    text(c, L(['Enter a friend\'s code', 'Skriv en kompis kod']), r.x + r.w / 2, y + 2, { align: 'c', color: PAL.red3 });
    const shown = (fr.code + '------').slice(0, 6);
    text(c, shown.slice(0, 3) + ' ' + shown.slice(3), r.x + r.w / 2, y + 14, { align: 'c', scale: 2, color: PAL.night1 });
    const kw = Math.floor((r.w - 8) / 3), kh = 24;
    ['1', '2', '3', '4', '5', '6', '7', '8', '9', '<', '0', 'OK'].forEach((k, i) => {
      const kx = r.x + (i % 3) * (kw + 4), ky = y + 38 + Math.floor(i / 3) * (kh + 3);
      button(c, kx, ky, kw, kh, k, async () => {
        if (k === '<') fr.code = fr.code.slice(0, -1);
        else if (k === 'OK') {
          if (fr.code.length !== 6) return;
          const res = await vanner.laggTill(fr.code);
          if (res?.ok) { fr.list = res.vanner || fr.list; fr.entering = false; fr.code = ''; play('gava'); say1(L(['Friend added!', 'Kompis tillagd!'])); G.st8('kompis'); } else { play('fel'); say1(res?.fel === 'kod' ? L(['No detective has that code.', 'Ingen detektiv har den koden.']) : res?.fel === 'egen' ? L(['That is your own code.', 'Det är din egen kod.']) : L(['Could not reach the server.', 'Kunde inte nå servern.']), 'bad'); }
        } else if (fr.code.length < 6) fr.code += k;
      }, { kind: k === 'OK' ? (fr.code.length === 6 ? 'gold' : 'dark') : 'parch' });
    });
    button(c, r.x + 40, y + 38 + 4 * (kh + 3) + 2, r.w - 80, 20, L(['Cancel', 'Avbryt']), () => { fr.entering = false; fr.code = ''; }, { kind: 'dark' });
    return;
  }
  button(c, r.x, y, r.w, 22, L(['Add a friend with a code', 'Lägg till kompis med kod']), () => { fr.entering = true; fr.code = ''; }, { kind: 'teal', icon: 'friends' });
  y += 27;
  const list = fr.list || vanner.cachad?.()?.vanner || [];
  if (!list.length) { para(c, fr.busy && !fr.list ? L(['Looking for your friends …', 'Letar efter dina kompisar …']) : L(['No friends yet. Share your code, and you will see each other\'s result on the daily case.', 'Inga kompisar än. Dela din kod, så ser ni varandras resultat på dagens fall.']), r.x + 6, y + 8, r.w - 12, { color: PAL.parch4, align: 'c' }); return; }
  const rowH = 30, off = scroll(c, 'friends', r.x, y, r.w, r.y + r.h - y, list.length * rowH);
  list.forEach((f, i) => {
    const yy = y + i * rowH - off;
    panel(c, r.x, yy, r.w - 4, rowH - 3, 'parch');
    rect(c, r.x + 6, yy + 10, 6, 6, PAL.night0); rect(c, r.x + 7, yy + 11, 4, 4, f.inne ? PAL.teal1 : PAL.parch2);
    text(c, f.namn || '?', r.x + 18, yy + 5, { color: PAL.night1 });
    text(c, L(RANKS[Math.min(3, f.rang | 0)].name) + (f.streak ? ` · ${f.streak} ` + L(['d', 'd']) : ''), r.x + 18, yy + 15, { color: PAL.parch4 });
    if (f.idag) { stars(c, f.idag.stjarnor | 0, r.x + r.w - 38, yy + 5); text(c, L(['{0} hints', '{0} tips'], f.idag.tips | 0), r.x + r.w - 10, yy + 15, { align: 'r', color: PAL.teal2 }); } else text(c, L(['not yet today', 'inte än i dag']), r.x + r.w - 10, yy + 10, { align: 'r', color: PAL.parch3 });
  });
  endScroll(c);
};

function toggle(c, x, y, w, label, on, fn, ic) {
  icon(c, ic, x, y + 2);
  text(c, label, x + 20, y + 7, { color: PAL.night1 });
  const bx = x + w - 30, down = hit(x, y, w, 20, fn);
  rect(c, bx, y + 4, 30, 13, PAL.night0); rect(c, bx + 1, y + 5, 28, 11, on ? PAL.teal1 : PAL.parch2);
  rect(c, bx + (on ? 17 : 1), y + 5, 12, 11, PAL.night0); rect(c, bx + (on ? 18 : 2), y + 6, 10, 9, PAL.white);
}
M.settings = (c) => {
  const r = modal(c, 232, 347, L(['Settings', 'Inställningar']), G.close);
  let y = r.y;
  toggle(c, r.x + 2, y, r.w - 4, L(['Music', 'Musik']), musicOn(), () => setMusic(!musicOn()), musicOn() ? 'music' : 'music_off'); y += 23;
  toggle(c, r.x + 2, y, r.w - 4, L(['Sound', 'Ljud']), soundOn(), () => setSfx(!soundOn()), soundOn() ? 'sound' : 'sound_off'); y += 23;
  toggle(c, r.x + 2, y, r.w - 4, L(['Reminders', 'Påminnelser']), notisOn(), () => setNotis(!notisOn()), notisOn() ? 'bell' : 'bell_off'); y += 23;
  toggle(c, r.x + 2, y, r.w - 4, L(['Svenska', 'Svenska']), LANG === 'sv', () => setLang(LANG === 'sv' ? 'en' : 'sv'), 'language'); y += 27;
  const b = (label, ic, fn, kind = 'parch') => { button(c, r.x, y, r.w, 22, label, fn, { kind, icon: ic }); y += 25; };
  b(L(['More games from 8bitcat', 'Fler spel från 8bitcat']), 'more', () => { moreLoad(); G.modal = 'more'; G.st8('fler_spel'); }, 'teal');
  b(L(['Restore purchases', 'Återställ köp']), 'restore', async () => { const n = await restore(); say1(n === 'web' ? L(['Purchases are made in the iPhone app.', 'Köp görs i iPhone-appen.']) : n === 'error' ? L(['Could not reach the App Store.', 'Kunde inte nå App Store.']) : n > 0 ? L(['Purchases restored.', 'Köpen är återställda.']) : L(['Nothing to restore.', 'Inget att återställa.'])); });
  b(L(['Rate the game', 'Betygsätt spelet']), 'rate', () => openUrl(`https://apps.apple.com/app/id${APP_STORE_ID}?action=write-review`));
  b(L(['Reset my code', 'Nollställ min kod']), 'friends', async () => {
    if (G.resetAsk !== Math.floor(G.t / 8)) { G.resetAsk = Math.floor(G.t / 8); say1(L(['Tap again to erase your friend code and friends from the server.', 'Tryck igen för att radera din kompiskod och dina vänner från servern.'])); return; }
    const q = await vanner.nollstall(); G.resetAsk = null;
    say1(q.ok ? L(['Erased. You have a new code.', 'Raderat. Du har fått en ny kod.']) : L(['Could not reach the server. Try again later.', 'Kunde inte nå servern. Försök igen senare.']), q.ok ? 'good' : 'bad');
  });
  b(L(['Privacy', 'Integritet']), 'info', () => openUrl(WEB + 'privacy.html'));
  b(L(['Support', 'Support']), 'info', () => openUrl(WEB + 'support.html'));
  text(c, `Quillmoor Cases ${VERSION}${G.appinfo ? ' · ' + G.appinfo : ''}`, r.x + r.w / 2, r.y + r.h - 12, { align: 'c', color: PAL.parch3 });
  text(c, '8bitcat', r.x + r.w / 2, r.y + r.h - 23, { align: 'c', color: PAL.parch3 });
};

// «Fler spel»: listan kommer från appar.8bitcat.io/flerspel (flerspel8.hamta: våra spel som är ute i App Store, utan
// det här spelet, sparad 12 h). Utan nät visas den inbyggda reservlistan (data.js MORE) med spelets egna ikoner.
const moreReserv = () => MORE.filter((g) => g.id !== APP_STORE_ID).map((g) => ({ id: g.id, bundle: g.b, namn: g[LANG] || g.en || g.sv, ikon: `img/more/${g.id}.jpg`, url: `https://apps.apple.com/app/id${g.id}?pt=129555837&ct=${STATS_APP}-flerspel&mt=8` }));
let moreList = null, moreBusy = false;
function moreLoad() {
  if (moreBusy || !window.flerspel8) return;
  moreBusy = true;
  window.flerspel8.hamta({ app: STATS_APP, bundle: BUNDLE_ID, reserv: moreReserv() })
    .then((l) => { moreList = Array.isArray(l) && l.length ? l.filter((g) => g && g.id && /^https:\/\/apps\.apple\.com\//.test(g.url || '') && /^https:/.test(g.ikon || '') && g.bundle !== BUNDLE_ID && String(g.id) !== APP_STORE_ID) : null; })
    .catch(() => { moreList = null; }).finally(() => { moreBusy = false; });
}
export const _more = { list: () => (moreList?.length ? moreList : moreReserv()), live: () => !!moreList?.length, load: moreLoad, busy: () => moreBusy };
const moreIcons = {};
function moreIcon(g) {
  if (!(g.id in moreIcons)) {
    moreIcons[g.id] = null;
    const lokal = `img/more/${g.id}.jpg`, fjarr = /^https:\/\//.test(g.ikon || '') ? g.ikon.replace(/\/\d+x\d+bb\./, '/120x120bb.') : null;
    const i = new Image();
    i.onload = () => { moreIcons[g.id] = i; };
    i.onerror = () => { if (fjarr && !i.src.endsWith(lokal)) { i.removeAttribute('crossorigin'); i.src = lokal; } };
    if (fjarr) i.crossOrigin = 'anonymous';
    i.src = fjarr || lokal;
  }
  return moreIcons[g.id];
}
M.more = (c) => {
  const r = modal(c, 236, 330, L(['More games', 'Fler spel']), G.close);
  const list = moreList?.length ? moreList : moreReserv();
  const y0 = r.y + para(c, L(['Other games from 8bitcat. A tap opens the App Store.', 'Andra spel från 8bitcat. Ett tryck öppnar App Store.']), r.x + 2, r.y, r.w - 4, { color: PAL.parch4 }) * LINE + 3;
  const rowH = 38, off = scroll(c, 'more', r.x, y0, r.w, r.y + r.h - y0, list.length * rowH);
  list.forEach((g, i) => {
    const yy = y0 + i * rowH - off;
    if (yy < y0 - rowH || yy > r.y + r.h) return;
    panel(c, r.x, yy, r.w - 4, rowH - 3, 'parch');
    const im = moreIcon(g);
    rect(c, r.x + 3, yy + 2, 30, 30, PAL.night0);
    if (im) { c.save(); c.imageSmoothingEnabled = true; c.drawImage(im, r.x + 4, yy + 3, 28, 28); c.restore(); }
    para(c, g.namn, r.x + 38, yy + 6, r.w - 64, { color: PAL.night1 });
    icon(c, 'play', r.x + r.w - 24, yy + 9);
    hit(r.x, yy, r.w - 4, rowH - 3, () => { G.st8('fler_spel_tryck'); openUrl(g.url); });
  });
  endScroll(c);
};

// spelets egen ruta före Apples fråga om notiser (efter första lösta fallet)
M.notis = (c) => {
  const r = modal(c, 214, 172, L(['A knock a day', 'En knackning om dagen']), null);
  portrait(c, 'hattie', Math.floor(G.t * 2) % 2 ? 'talk' : 'happy', r.x, r.y);
  para(c, L(['Well solved! A new case knocks on the Inkhorn\'s door every day. Shall I let you know when it does?', 'Bra löst! Ett nytt fall knackar på Bläckhornets dörr varje dag. Ska jag säga till när det gör det?']), r.x + 52, r.y + 2, r.w - 54, { color: PAL.night1 });
  para(c, L(['At most one reminder a day. You can turn it off in the settings.', 'Högst en påminnelse om dagen. Du kan stänga av det i inställningarna.']), r.x + 2, r.y + 76, r.w - 4, { color: PAL.parch4, align: 'c' });
  button(c, r.x, r.y + r.h - 50, r.w, 24, L(['Yes, remind me', 'Ja, påminn mig']), () => { G.close(); askOnce(); }, { kind: 'gold', icon: 'bell' });
  button(c, r.x + 30, r.y + r.h - 22, r.w - 60, 20, L(['Not now', 'Inte nu']), () => { declineAsk(); G.close(); }, { kind: 'parch' });
};
