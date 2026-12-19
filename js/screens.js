// Startskärmen, kartan, kontoret och alla rutor (butik, dagens belöning, kompisar, inställningar, fler spel …).
// Allt ritas i spelets eget formspråk: pergament, mässing, lack och nattblått.
import { V, PAL, rect, panel, scene as drawScene, item, icon, portrait, mini, emote, assets, img, fillPat, glow, fog } from './gfx.js';
import { text, para, textW, wrap, LINE } from './font.js';
import { hit, button, iconButton, modal, scroll, endScroll } from './ui.js';
import { G, say1, nameOf } from './app.js';
import { L, LANG, LANGS, LANG_NAMES, setLang } from './i18n.js';
import { CAST, TOWNSFOLK, TRAITS, TRAIT_NAME, TRAIT_VAL, RANKS, DISTRICTS, MORE, rankName } from './data.js';
import { S, persist, rank, nextRank, streakNow, streakAtRisk, freezeLeft, giftReady, takeGift, GIFTS, today, addDays, knows, owns, PRODUCTS, ORDER, nick, rollNick, kop, hasCoat, wear, offerLeft } from './state.js';
import { CASES, addCases, allCases, doneIn, nextIn, fileLocked, caseLocked, FILES } from './files.js';
import { COLLECTIONS, colItems, colDone, COATS, CURIOS, ACH, achCount, MISSIONS, misReady, claimMission, FAIR, fair, fairClaim, goalsDot, curioCount, folkFull, folkFullCount } from './meta.js';
import { gcShow, gcState } from './gamecenter.js';
import { skin } from './gfx.js';
import { play, soundOn, musicOn, setMusic, setSfx } from './sound.js';
import { startCase, leaveCase, currentCase, useLupp, luppChoices, drawSeal } from './play.js';
import { resetScroll, scrollTo as setScroll } from './ui.js';
import { dailyCase, dayNumber } from './gen.js';
import { buy, restore, priceText, canBuy, available } from './shop.js';
import { notisOn, setNotis, askOnce, declineAsk } from './notify.js';
import { vanner } from './vanner.js';
import { APP_STORE_ID, BUNDLE_ID, STATS_APP, VERSION, WEB } from './config.js';
import { firstName } from './cases.js';

// ---------- fallen ----------
export { CASES, addCases };
export function applyCoat() { skin.you = S.coat && S.coat !== 'green' && hasCoat(S.coat) ? 'you_' + S.coat : null; }
const dailyToday = () => dailyCase(today());
export function openCase(cs) {
  const cur = currentCase();
  if (S.cur && S.cur.id !== cs.id) S.cur = null;
  startCase(cs, cs.daily ? !!S.daily[cs.daily] : !!S.solved[cs.id]);
}
export function resumeOrDaily() {
  if (S.cur) { const cs = S.cur.id.startsWith('d') ? dailyCase(S.cur.id.slice(1)) : /^p\d+$/.test(S.cur.id) ? practiceCase(+S.cur.id.slice(1)) : allCases().find((q) => q.id === S.cur.id); if (cs) { startCase(cs); return; } S.cur = null; }
  openCase(dailyToday());
}
// ---------- övningsfall (1.2): ett nytt genererat fall när dagens är löst. Ett om dagen gratis, fritt med licensen ----------
const practiceCase = (k) => ({ ...dailyCase(addDays('2031-01-01', k)), id: 'p' + k, daily: null, practice: k });
// → -1 = obegränsat (licensen), annars antal gratis som är kvar i dag
export function practiceLeft() { if (owns('license')) return -1; const p = S.prac; return p && p.day === today() && (p.used | 0) >= 1 ? 0 : 1; }
export function startPractice(from) {
  if (practiceLeft() === 0) { G.modal = null; G.show('shop', { mark: 'license', from: 'ovning', pitch: L(['One practice case a day is free. With the Detective License you get as many as you like.', 'Ett övningsfall om dagen är gratis. Med Detektivlicensen får du hur många du vill.']) }); return; }
  if (!S.prac || S.prac.day !== today()) S.prac = { day: today(), n: 0, used: 0, k: S.prac?.k | 0 };
  S.prac.used = (S.prac.used | 0) + 1; S.prac.k++; persist(); G.st8('ovning_start'); G.st8('ovning_' + (from || 'okand')); G.modal = null;
  openCase(practiceCase(S.prac.k));
}
G.practice = startPractice; G.practiceLeft = practiceLeft; G.openCase = (cs) => openCase(cs);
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
function badge(c, i0, x, y) { const i = Math.min(3, i0), num = RANKS[i0]?.num; if (num) { const tw = textW(num) + 4; badgeNum = { num, x: x + 30 - tw, y: y + 22, tw }; } else badgeNum = null; const im = img(assets.ranks[i]); if (im) c.drawImage(im, Math.round(x), Math.round(y)); else { rect(c, x + 4, y + 4, 24, 24, PAL.night0); rect(c, x + 6, y + 6, 20, 20, [PAL.fog1, PAL.wood0, PAL.fog3, PAL.gold2][i]); text(c, String(i + 1), x + 16, y + 12, { align: 'c', color: PAL.night0 }); } if (badgeNum) { rect(c, badgeNum.x, badgeNum.y, badgeNum.tw, 10, PAL.night0); text(c, badgeNum.num, badgeNum.x + 2, badgeNum.y + 1, { color: PAL.gold1 }); } }
let badgeNum = null;
function stars(c, n, x, y, small = true) { for (let i = 0; i < 3; i++) text(c, i < n ? '★' : '☆', x + i * 9, y, { color: i < n ? PAL.gold3 : PAL.parch2 }); }
function countdown() { const d = new Date(), m = new Date(d); m.setHours(24, 0, 0, 0); const s = Math.max(0, Math.floor((m - d) / 1000)); const p = (n) => String(n).padStart(2, '0'); return `${p(Math.floor(s / 3600))}:${p(Math.floor(s / 60) % 60)}:${p(s % 60)}`; }

// ---------- startskärmen ----------
let knockT = 0;
export function drawHome(c, dt) {
  const x = V.cx, w = V.cw, t = G.t;
  rect(c, 0, 0, V.W, V.H, PAL.night1);
  const sc = assets.scenes.title, sh = sc?.h || 300, ph = 163, py = V.H - V.bot - ph - 4;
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
  // katten går in från vänsterkanten, över hela gatan och ut till höger (ingen plötslig start mitt i bilden)
  const bx = x - 20 + ((t * 9) % (w + 40)), by = ay + Math.min(sh - 96, door.y + 22);
  c.save(); c.beginPath(); c.rect(x, 0, w, V.H); c.clip(); mini(c, 'blot', t * 2, bx, by); c.restore();
  // marknadsfesten: vimplar över himlen
  const fr0 = fair();
  if (fr0?.on) { const bim = img(assets.ui.bunting); if (bim) for (let bx2 = x - ((t * 4) % 96 | 0); bx2 < x + w; bx2 += 96) c.drawImage(bim, Math.round(bx2), V.top); }
  // loggan
  const logo = img(assets.ui.logo), ly = V.top + 6 + (fr0?.on ? 8 : 0);
  if (logo) c.drawImage(logo, Math.round(V.W / 2 - logo.width / 2), ly + Math.round(Math.sin(t * 1.2) * 1.5));
  else { text(c, 'QUILLMOOR', V.W / 2, ly + 6, { align: 'c', scale: 3, color: PAL.gold2, outline: PAL.night0 }); text(c, 'CASES', V.W / 2, ly + 36, { align: 'c', scale: 2, color: PAL.parch0, outline: PAL.night0 }); }
  // panelen längst ner
  panel(c, x + 4, py, w - 8, ph, 'dark');
  const ix = x + 10, iw = w - 20;
  // rang och poäng: nästa mål syns alltid
  const r = rank(), nx = nextRank();
  badge(c, r, ix - 2, py + 3);
  hit(ix - 2, py + 3, iw, 34, () => G.go('office'));
  text(c, rankName(r), ix + 34, py + 6, { color: PAL.gold1 });
  bar(c, ix + 34, py + 18, iw - 34 - 62, nx ? (S.rp - nx.from) / (nx.at - nx.from) : 1);
  text(c, nx ? L(['{0} p to {1}', '{0} p till {1}'], nx.need, rankName(nx.i)) : L(['Top rank reached', 'Högsta rangen nådd']), ix + 34, py + 27, { color: PAL.fog2 });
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
  const nl = nextIn('lantern'), total = CASES.lantern.length, nm = nextIn('market');
  button(c, ix, y, iw, 24, nl ? L(['Case files: Lantern Quarter {0}/{1}', 'Fallmappar: Lyktkvarteren {0}/{1}'], doneIn('lantern'), total) : nm && CASES.market.length ? L(['Case files: The Market {0}/{1}', 'Fallmappar: Marknaden {0}/{1}'], doneIn('market'), CASES.market.length) : L(['Case files and town map', 'Fallmappar och stadskarta']), () => G.go('map'), { kind: 'parch', icon: 'map', dot: !S.ny.market && CASES.market.length > 0 });
  y += 30;
  // snabbknapparna
  // varje ikon har sitt ord under sig. Medan startpaketet gäller står nedräkningen under butiken
  const erbj = offerLeft();
  const btns = [['gift', () => G.show('gift'), giftReady(), ['Gift', 'Gåva']], ['mission', () => openGoals(), goalsDot(), ['Goals', 'Mål']], ['office', () => G.go('office'), false, ['Office', 'Kontor']], ['friends', () => G.show('friends'), false, ['Friends', 'Kompisar']], ['shop', () => G.show('shop', erbj > 0 ? { mark: 'starter', from: 'start_erbj' } : { from: 'start' }), erbj > 0, ['Shop', 'Butik']], ['settings', () => G.show('settings'), false, ['More', 'Mer']]];
  const gap = Math.floor((iw - btns.length * 24) / (btns.length - 1));
  btns.forEach(([ic, fn, dot, nm], i) => { const bx2 = ix + i * (24 + gap); iconButton(c, bx2, y, ic, fn, { size: 24, dot, tall: 36 }); const tid = ic === 'shop' && erbj > 0; let ord = L(nm); while (ord.length > 2 && textW(ord) > 24 + gap - 2) ord = ord.slice(0, -2) + '.'; text(c, tid ? hms(erbj).slice(0, 5) : ord, bx2 + 12, y + 27, { align: 'c', color: tid ? PAL.gold1 : PAL.fog2 }); });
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
    const locked = d.product && !owns(d.product), fresh = d.isNew && !S.ny[id] && !d.soon;
    if (d.soon) fog(c, rx - 6, ry - 6, r.w + 12, r.h + 12, G.t * 0.6 + r.x, 0.75);
    const nm = L(d.name), tw = textW(nm) + (d.soon || locked ? 26 : 12), lx = Math.round(rx + r.w / 2 - tw / 2), ly = ry + r.h - 12;
    rect(c, lx, ly, tw, 15, PAL.night0); rect(c, lx + 1, ly + 1, tw - 2, 13, d.soon ? PAL.fog0 : locked ? PAL.wood2 : PAL.teal2);
    if (d.soon || locked) icon(c, 'lock', lx + 1, ly - 1);
    text(c, nm, lx + (d.soon || locked ? 20 : 6), ly + 4, { color: PAL.white });
    if (fresh) icon(c, 'new', lx + tw - 6, ly - 9 + Math.round(Math.sin(G.t * 5) * 1.5));
    if (!d.soon) { const n = doneIn(id), tot = CASES[id].length; text(c, `${n}/${tot}`, rx + r.w / 2, ly + 18, { align: 'c', color: PAL.night1, outline: PAL.parch0 }); }
    hit(rx, ry, r.w, r.h + 16, () => openDistrict(id));
  }
  const py = y0 + sh + 2;
  // nästa fall i varje stadsdel, direkt under kartan. Tre rader ska få plats på en vanlig iPhone
  let ny = py + 4;
  for (const id of (nextIn('lantern') ? ['lantern', 'market', 'harbor'] : ['market', 'harbor', 'lantern'])) {
    if (ny + 33 > V.H - V.bot - 2) break;
    const d = DISTRICTS[id], nxt = nextIn(id), n = doneIn(id), tot = CASES[id].length, locked = fileLocked(id) && (!nxt || caseLocked(nxt));
    if (!tot) continue;
    panel(c, x + 4, ny, w - 8, 33, locked ? 'dark' : 'parch');
    const tc = locked ? PAL.parch0 : PAL.night1;
    if (locked) icon(c, 'lock', x + 12, ny + 8); else if (nxt) item(c, nxt.lost || 'letter', x + 8, ny + 4); else icon(c, 'check', x + 12, ny + 8);
    text(c, `${L(d.name)}  ${n}/${tot}`, x + 38, ny + 5, { color: locked ? PAL.gold1 : PAL.red3 });
    text(c, locked ? (id === 'market' ? L(['Seven more cases at the stalls', 'Sju fall till bland stånden']) : L(['Nine more cases by the quay', 'Nio fall till vid kajen'])) : nxt ? (fileLocked(id) ? L(['Free case: {0}', 'Gratis fall: {0}'], L(nxt.title)) : L(['Next: {0}', 'Nästa: {0}'], L(nxt.title))) : L(['Every case solved', 'Alla fall lösta']), x + 38, ny + 17, { color: tc });
    if (d.isNew && !S.ny[id]) icon(c, 'new', x + w - 26, ny + 2);
    hit(x + 4, ny, w - 8, 33, () => { if (locked || !nxt) openDistrict(id); else { S.ny[id] = 1; openCase(nxt); } });
    ny += 36;
  }
}

// ---------- kontoret ----------
export function drawOffice(c) {
  const x = V.cx, w = V.cw;
  fillPat(c, 'night', 0, 0, V.W, V.H);
  const y0 = header(c, L(['Your office', 'Ditt kontor']), () => G.go('home'));
  const { ox } = drawScene(c, 'office', x, y0, w, G.t);
  const sc = assets.scenes.office, sh = sc?.h || 160;
  const all = allCases();
  all.forEach((cs, i) => {
    if (!S.solved[cs.id] || !cs.trophy) return;
    const k = +cs.trophy.split('_')[1] - 1;
    if (k >= 18) return;   // Marknadens troféer står i vitrinen under bilden
    const sl = sc?.slots?.[k] || { x: 30 + (k % 6) * 36, y: 22 + Math.floor(k / 6) * 34 };
    item(c, cs.trophy, ox + sl.x, y0 + sl.y);
    if (S.solved[cs.id].perfect && Math.floor(G.t * 2 + k) % 5 === 0) rect(c, ox + sl.x + 12, y0 + sl.y + 1, 1, 1, PAL.gold0);
    hit(ox + sl.x - 2, y0 + sl.y - 2, 20, 20, () => say1(L(cs.trophyName) + ' – ' + L(cs.title)));
  });
  let y = y0 + sh + 4;
  const ix = x + 10, iw = w - 20, r = rank(), nx = nextRank();
  // vitrinen: Marknadens åtta troféer
  if (CASES.market.length) {
    panel(c, x + 4, y, w - 8, 26, 'wood');
    icon(c, 'tent', x + 9, y + 5);
    CASES.market.forEach((cs, i) => {
      const tx = x + 32 + i * Math.floor((w - 44) / 8), have = !!S.solved[cs.id];
      rect(c, tx, y + 20, 18, 2, PAL.wood4);
      if (have) { item(c, cs.trophy, tx + 1, y + 4); hit(tx - 1, y + 2, 20, 22, () => say1(L(cs.trophyName) + ' – ' + L(cs.title))); } else { rect(c, tx + 5, y + 10, 8, 10, 'rgba(18,17,31,0.45)'); }
    });
    y += 30;
  }
  panel(c, x + 4, y, w - 8, 92, 'parch');
  hit(x + 4, y, w - 8, 92, () => G.show('stats'));   // siffrorna öppnar kalendern
  badge(c, r, ix, y + 5);
  text(c, rankName(r), ix + 36, y + 8, { color: PAL.red3 });
  text(c, L(['{0} rank points', '{0} rangpoäng'], S.rp), ix + 36, y + 19, { color: PAL.night1 });
  bar(c, ix + 36, y + 31, iw - 44, nx ? (S.rp - nx.from) / (nx.at - nx.from) : 1, PAL.teal1);
  text(c, nx ? L(['Next: {0} at {1} p', 'Nästa: {0} vid {1} p'], rankName(nx.i), nx.at) : L(['You hold the highest rank in Quillmoor.', 'Du har Quillmoors högsta rang.']), ix, y + 43, { color: PAL.parch4 });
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
  y += 28;
  if (y + 24 <= V.H - V.bot) {
    button(c, ix, y, half, 24, L(['Collections', 'Samlingar']), () => G.show('collections'), { kind: 'gold', icon: 'collection', dot: !S.ny.col });
    button(c, ix + half + 6, y, half, 24, L(['Awards', 'Utmärkelser']), () => openGoals('awards'), { kind: 'parch', icon: 'medal' });
  }
  y += 28;
  if (y + 24 <= V.H - V.bot) button(c, ix, y, iw, 24, L(['Calendar and statistics', 'Kalender och statistik']), () => G.show('stats'), { kind: 'parch', icon: 'archive' });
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
  button(c, r.x + 2, r.y + 118, r.w - 4, 22, none ? L(['Get more magnifiers', 'Skaffa fler luppar']) : L(['More magnifiers', 'Fler luppar']), () => { G.modal = 'shop'; G.mdata = { mark: 'lupps8', from: 'lupp' }; }, { kind: none ? 'teal' : 'parch', icon: 'shop' });
};

const PTEXT = {
  license: { name: ['Detective License', 'Detektivlicensen'], desc: ['Every case file, now and to come: Harbor, Market and more. The archive of daily cases and 3 magnifiers a week.', 'Alla fallmappar, nu och framöver: Hamnen, Marknaden och fler. Arkivet med dagsfall och 3 luppar i veckan.'], tag: ['Best value', 'Bäst värde'] },
  market: { name: ['Case File: The Market', 'Fallmapp: Marknaden'], desc: ['Eight harder cases at the night market, and the riddle of the scales that lie.', 'Åtta svårare fall på nattmarknaden, och gåtan med vågarna som ljuger.'], tag: ['New', 'Nytt'] },
  starter: { name: ['Starter Kit', 'Startpaket'], desc: ['6 magnifiers and the teal coat with brass buttons. A one-time welcome price.', '6 luppar och den blågröna rocken med mässingsknappar. Välkomstpris, en gång.'] },
  coats: { name: ['Tailor\'s Trunk', 'Skräddarens koffert'], desc: ['Three coats for the porter: regatta ivory, parade scarlet and midnight.', 'Tre rockar till portiern: regattavit, paradröd och midnatt.'] },
  lupps100: { name: ['Chest of Magnifiers', 'Luppkista'], desc: ['100 magnifiers. Enough for every foggy night this year.', '100 luppar. Räcker till årets alla dimmiga nätter.'] },
  harbor: { name: ['Case File: The Harbor', 'Fallmapp: Hamnen'], desc: ['Ten handmade cases among masts and crates, with the mystery of the lighthouse log.', 'Tio handgjorda fall bland master och lådor, med gåtan om fyrens loggbok.'] },
  lupps8: { name: ['Pouch of Magnifiers', 'Luppask'], desc: ['8 magnifiers. Each shows a missed clue or rules out a suspect.', '8 luppar. Var och en visar en missad ledtråd eller stryker en misstänkt.'], tag: ['Most popular', 'Populärast'] },
};
export const productName = (k) => L(PTEXT[k].name);
let buying = null;
async function doBuy(k) {
  if (buying) return;
  buying = k; G.st8('kop_start'); G.st8('kop_start_' + k);
  const res = await buy(k);
  buying = null;
  if (res === 'cancel') { G.st8('kop_avbrutet'); G.st8('kop_avbrutet_' + k); } else if (res === 'error') G.st8('kop_fel');
  if (res === 'ok') {
    play('kop'); applyCoat();
    const body = { lupps8: L(['8 magnifiers added. You now have {0}.', '8 luppar tillagda. Du har nu {0}.'], S.lupps), lupps100: L(['100 magnifiers added. You now have {0}.', '100 luppar tillagda. Du har nu {0}.'], S.lupps), harbor: L(['The Harbor is open on the town map.', 'Hamnen är öppen på stadskartan.']), market: L(['Every Market case is open on the town map.', 'Alla Marknadens fall är öppna på stadskartan.']), starter: L(['6 magnifiers added, and the teal coat hangs in your wardrobe.', '6 luppar tillagda, och den blågröna rocken hänger i garderoben.']), coats: L(['Three new coats hang in your wardrobe (Office, Collections).', 'Tre nya rockar hänger i garderoben (Kontoret, Samlingar).']), license: L(['Everything is unlocked, and 3 magnifiers arrive every week.', 'Allt är upplåst, och 3 luppar kommer varje vecka.']) }[k];
    G.show('reward', { icon: PRODUCTS[k].icon, title: L(PTEXT[k].name), body });
  } else if (res === 'web') say1(L(['Purchases are made in the iPhone app.', 'Köp görs i iPhone-appen.'])); else if (res === 'pending') say1(L(['Waiting for approval.', 'Väntar på godkännande.'])); else if (res === 'error') say1(L(['The purchase did not go through.', 'Köpet gick inte igenom.']), 'bad');
}
const hms = (ms) => { const s2 = Math.floor(ms / 1000), p = (n) => String(n).padStart(2, '0'); return `${p(Math.floor(s2 / 3600))}:${p(Math.floor(s2 / 60) % 60)}:${p(s2 % 60)}`; };
// det som säljs just nu: startpaketet bara medan erbjudandet gäller, och bara det som App Store listar
const shopList = () => ORDER.filter((k) => (k !== 'starter' || offerLeft() > 0) && (available(k) || (PRODUCTS[k].once && owns(k))));
M.shop = (c, d) => {
  const r = modal(c, 244, 372, L(['Shop', 'Butik']), G.close);
  if (!G.shopSeen) { G.shopSeen = 1; G.st8('butik_oppnad'); G.st8('butik_' + (d.from || (d.mark ? 'erbj_' + d.mark : 'okand'))); if (d.mark) G.st8('erbjudande_visat'); if (d.mark) { const i = shopList().indexOf(d.mark); resetScroll('shop'); if (i > 1) scrollToRow = i; } }
  let y = r.y;
  if (d.pitch) { y += para(c, d.pitch, r.x + 2, y, r.w - 4, { color: PAL.red3, align: 'c' }) * LINE + 4; }
  const list = shopList(), hOf = (k) => (k === 'license' ? 104 : 77), total = list.reduce((a, k) => a + hOf(k) + 4, 0), lh = r.y + r.h - y - 59;
  if (scrollToRow != null) { let off0 = 0; for (let i = 0; i < scrollToRow; i++) off0 += hOf(list[i]) + 4; setScroll('shop', off0); scrollToRow = null; }
  const off = scroll(c, 'shop', r.x, y, r.w, lh, total);
  let yy = y - off;
  for (const k of list) {
    const p = PRODUCTS[k], big = k === 'license', h = hOf(k), own = p.once && owns(k), mark = d.mark === k, T = PTEXT[k];
    if (yy + h > y - 4 && yy < y + lh) {
      panel(c, r.x, yy, r.w - 4, h, big ? 'dark' : 'parch');
      if (mark && Math.floor(G.t * 3) % 2) { c.strokeStyle = PAL.gold2; c.lineWidth = 1; c.strokeRect(r.x + 0.5, yy + 0.5, r.w - 5, h - 1); }
      if (big) drawSeal(c, r.x + 4, yy + 6, true); else if (k === 'starter' || k === 'coats') { rect(c, r.x + 5, yy + 7, 30, 30, PAL.night0); rect(c, r.x + 6, yy + 8, 28, 28, PAL.night2); c.save(); c.beginPath(); c.rect(r.x + 6, yy + 8, 28, 28); c.clip(); portrait(c, k === 'starter' ? 'you_teal' : ['you_ivory', 'you_scarlet', 'you_midnight'][Math.floor(G.t / 1.5) % 3], 'neutral', r.x - 4, yy + 2); c.restore(); } else { rect(c, r.x + 6, yy + 8, 28, 28, PAL.night0); rect(c, r.x + 7, yy + 9, 26, 26, PAL.parch1); icon(c, p.icon, r.x + 12, yy + 14); }
      text(c, L(T.name), r.x + 40, yy + 7, { color: big ? PAL.gold1 : PAL.red3 });
      para(c, L(T.desc), r.x + 40, yy + 19, r.w - 50, { color: big ? PAL.parch0 : PAL.night1 });
      if (T.tag && !own) { const tg = L(T.tag), tw = textW(tg) + 8; rect(c, r.x + r.w - tw - 8, yy - 2, tw, 11, PAL.night0); rect(c, r.x + r.w - tw - 7, yy - 1, tw - 2, 9, PAL.red2); text(c, tg, r.x + r.w - tw - 4, yy, { color: PAL.white }); }
      const bw = 78, bx = r.x + r.w - bw - 10, by2 = yy + h - 31;
      if (k === 'starter' && !own) text(c, L(['Ends in {0}', 'Slutar om {0}'], hms(offerLeft())), r.x + 8, by2 + 9, { color: PAL.red2 });
      // licensen: vad den ersätter (inga priser ändras, raden jämför bara)
      if (big && !own && !owns('harbor') && !owns('market')) para(c, L(['On their own the Harbor and the Market cost {0} + {1}.', 'Var för sig kostar Hamnen och Marknaden {0} + {1}.'], priceText('harbor'), priceText('market')), r.x + 8, by2 + 3, bx - r.x - 14, { color: PAL.gold0 });
      if (own) { icon(c, 'check', bx + 6, by2 + 4); text(c, L(['Unlocked', 'Upplåst']), bx + 24, by2 + 9, { color: big ? PAL.teal0 : PAL.teal2 }); } else button(c, bx, by2, bw, 27, buying === k ? '…' : priceText(k), () => doBuy(k), { kind: big ? 'gold' : 'teal' });
    }
    yy += h + 4;
  }
  endScroll(c);
  const fy = r.y + r.h - 55;
  button(c, r.x + 30, fy, r.w - 60, 27, L(['Restore purchases', 'Återställ köp']), async () => { const n = await restore(); applyCoat(); say1(n === 'web' ? L(['Purchases are made in the iPhone app.', 'Köp görs i iPhone-appen.']) : n === 'error' ? L(['Could not reach the App Store.', 'Kunde inte nå App Store.']) : n > 0 ? L(['Purchases restored.', 'Köpen är återställda.']) : L(['Nothing to restore.', 'Inget att återställa.'])); }, { kind: 'parch', icon: 'restore' });
  para(c, L(['One-time purchases, no subscriptions. No ads, ever.', 'Engångsköp, inga prenumerationer. Aldrig någon reklam.']), r.x + 2, fy + 32, r.w - 4, { color: PAL.parch4, align: 'c' });
};
let scrollToRow = null;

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
  M.reward(c, { rank: i, title: L(['New rank: {0}', 'Ny rang: {0}'], rankName(i)), body: i === 2 ? L(['Quillmoor tips its hat. The Detective License is waiting in the shop.', 'Quillmoor lyfter på hatten. Detektivlicensen väntar i butiken.']) : L(['Quillmoor is starting to talk about you.', 'Quillmoor har börjat prata om dig.']) });
};

M.daily = (c) => {
  const r = modal(c, 210, 184, L(['Today\'s case', 'Dagens fall']), G.close);
  const rec = S.daily[today()], cs = dailyToday();
  drawSeal(c, r.x + r.w / 2 - 16, r.y, rec?.perfect);
  text(c, L(cs.title), r.x + r.w / 2, r.y + 38, { align: 'c', color: PAL.red3 });
  stars(c, rec?.stars || 0, r.x + r.w / 2 - 13, r.y + 50);
  text(c, L(['Next case in {0}', 'Nästa fall om {0}'], countdown()), r.x + r.w / 2, r.y + 66, { align: 'c', color: PAL.night1 });
  const half = (r.w - 6) >> 1;
  button(c, r.x, r.y + 84, half, 22, L(['Share', 'Dela']), () => G.share?.(cs, { ...rec, daily: true }), { kind: 'teal', icon: 'share' });
  button(c, r.x + half + 6, r.y + 84, half, 22, L(['Friends', 'Kompisar']), () => { G.modal = 'friends'; }, { kind: 'parch', icon: 'friends' });
  button(c, r.x, r.y + 111, r.w, 27, L(['One more case', 'Ett fall till']), () => startPractice('dagsruta'), { kind: 'gold', icon: practiceLeft() === 0 ? 'lock' : 'door' });
  button(c, r.x, r.y + 143, r.w, 22, L(['Archive of past cases', 'Arkivet med gamla fall']), () => { G.modal = 'archive'; }, { kind: 'parch', icon: 'archive' });
};

M.district = (c, id) => {
  const d = DISTRICTS[id], list = CASES[id] || [], locked = fileLocked(id);
  const r = modal(c, 240, d.soon ? 120 : 330, L(d.name), G.close);
  let y = r.y + para(c, L(d.blurb), r.x + 2, r.y, r.w - 4, { color: PAL.night1 }) * LINE + 4;
  if (d.soon) { icon(c, 'lock', r.x + r.w / 2 - 8, y + 6); return; }
  if (locked) { button(c, r.x, y, r.w, 27, (id === 'market' ? L(['Unlock the Market', 'Lås upp Marknaden']) : L(['Unlock the Harbor', 'Lås upp Hamnen'])) + ' · ' + priceText(d.product), () => { G.modal = 'shop'; G.mdata = { mark: d.product, from: 'mapp_' + id }; }, { kind: 'gold', icon: 'lock' }); y += 33; }
  const rowH = 30, lh = r.y + r.h - y;
  const off = scroll(c, 'district' + id, r.x, y, r.w, lh, list.length * rowH);
  const nxt = nextIn(id);
  list.forEach((cs, i) => {
    const yy = y + i * rowH - off, rec = S.solved[cs.id], lockedCs = caseLocked(cs), open = !lockedCs && (rec || cs === nxt);
    if (yy < y - rowH || yy > r.y + r.h) return;
    panel(c, r.x, yy, r.w - 4, rowH - 3, open ? 'parch' : 'dark');
    text(c, String(cs.n), r.x + 10, yy + 9, { align: 'c', color: open ? PAL.red3 : PAL.fog1 });
    if (open) { item(c, cs.lost || 'letter', r.x + 18, yy + 1); text(c, L(cs.title), r.x + 46, yy + 5, { color: PAL.night1 }); if (rec) stars(c, rec.stars, r.x + 46, yy + 15); else text(c, lockedCs === false && locked ? L(['Free case', 'Gratis fall']) : L(['New case', 'Nytt fall']), r.x + 46, yy + 15, { color: PAL.teal2 }); if (rec?.perfect) drawSealSmall(c, r.x + r.w - 24, yy + 5); } else { icon(c, 'lock', r.x + 22, yy + 5); text(c, '? ? ?', r.x + 46, yy + 9, { color: PAL.fog1 }); }
    hit(r.x, yy, r.w - 4, rowH - 3, () => { if (open) { G.modal = null; openCase(cs); } else if (lockedCs) { G.modal = 'shop'; G.mdata = { mark: d.product, from: 'last_fall_' + id }; } else say1(L(['Solve the case before this one first.', 'Lös fallet före det här först.'])); });
  });
  endScroll(c);
};
function drawSealSmall(c, x, y) { rect(c, x + 2, y, 8, 12, PAL.gold4); rect(c, x, y + 2, 12, 8, PAL.gold4); rect(c, x + 2, y + 2, 8, 8, PAL.gold2); rect(c, x + 5, y + 3, 2, 6, PAL.white); }

M.folk = (c) => {
  const r = modal(c, 244, 348, L(['Townsfolk', 'Stadsborna']), G.close);
  let y0 = r.y + para(c, L(['What you learn about someone holds in every case.', 'Det du lär dig om någon gäller i alla fall.']), r.x + 2, r.y, r.w - 4, { color: PAL.parch4 }) * LINE + 1;
  // samlingen: en stadsbo är komplett när alla sex kännetecken är antecknade (guldram). 10 ger en lupp, alla ger tre
  text(c, L(['Complete: {0}/{1}', 'Kompletta: {0}/{1}'], folkFullCount(), TOWNSFOLK.length), r.x + 2, y0, { color: PAL.red3 });
  text(c, L(['10 = 1 magnifier · all = 3', '10 = 1 lupp · alla = 3']), r.x + r.w - 6, y0, { align: 'r', color: PAL.parch4 });
  y0 += LINE + 2;
  const rowH = 68, off = scroll(c, 'folk', r.x, y0, r.w, r.y + r.h - y0, TOWNSFOLK.length * rowH);
  TOWNSFOLK.forEach((who, i) => {
    const yy = y0 + i * rowH - off;
    if (yy < y0 - rowH || yy > r.y + r.h) return;
    const full = folkFull(who);
    panel(c, r.x, yy, r.w - 4, rowH - 3, 'parch');
    rect(c, r.x + 3, yy + 3, 50, 50, full ? PAL.gold2 : PAL.night0); rect(c, r.x + 4, yy + 4, 48, 48, PAL.night2);
    portrait(c, who, (G.t * 0.6 + i) % 3.3 < 0.12 ? 'blink' : 'neutral', r.x + 4, yy + 4);
    if (full) icon(c, 'check', r.x + 37, yy + 37);
    text(c, CAST[who].name, r.x + 58, yy + 4, { color: PAL.red3 });
    if (CAST[who].since && !Object.keys(S.known[who] || {}).length) icon(c, 'new', r.x + r.w - 24, yy + 2);
    text(c, L(CAST[who].job), r.x + 58, yy + 14, { color: PAL.parch4 });
    // varje kännetecken med sin rubrik: hår/längd och stövlar/hand i två spalter, vana och spår på egna rader
    TRAITS.forEach((tr, k) => {
      const wide = k >= 4, tx = r.x + 58 + (wide ? 0 : (k % 2) * Math.floor((r.w - 66) / 2)), ty = yy + 25 + (wide ? k - 2 : k >> 1) * 9, kn = knows(who, tr), lab = L(TRAIT_NAME[tr]) + ': ';
      text(c, lab, tx, ty, { color: PAL.parch4 });
      text(c, kn ? L(TRAIT_VAL[CAST[who][tr]]) : '?', tx + textW(lab), ty, { color: kn ? PAL.night1 : PAL.parch3 });
    });
  });
  endScroll(c);
};

M.archive = (c) => {
  const r = modal(c, 236, 330, L(['Archive', 'Arkivet']), G.close);
  const lic = owns('license');
  let y = r.y;
  if (!lic) { y += para(c, L(['Older daily cases open with the Detective License. Today\'s and yesterday\'s cases are always free.', 'Äldre dagsfall öppnas med Detektivlicensen. Dagens och gårdagens fall är alltid gratis.']), r.x + 2, y, r.w - 4, { color: PAL.night1 }) * LINE + 3; button(c, r.x, y, r.w, 22, L(PTEXT.license.name) + ' · ' + priceText('license'), () => { G.modal = 'shop'; G.mdata = { mark: 'license', from: 'arkiv' }; }, { kind: 'gold', icon: 'quill' }); y += 27; }
  const days = Math.min(60, Math.max(1, dayNumber(today()))), rowH = 26, off = scroll(c, 'archive', r.x, y, r.w, r.y + r.h - y, days * rowH);
  for (let i = 0; i < days; i++) {
    const yy = y + i * rowH - off;
    if (yy < y - rowH || yy > r.y + r.h) continue;
    const date = addDays(today(), -i), rec = S.daily[date], open = i <= 1 || lic, cs = dailyCase(date);
    panel(c, r.x, yy, r.w - 4, rowH - 3, open ? 'parch' : 'dark');
    text(c, date.slice(5), r.x + 6, yy + 7, { color: open ? PAL.parch4 : PAL.fog1 });
    text(c, L(cs.title), r.x + 40, yy + 7, { color: open ? PAL.night1 : PAL.fog2 });
    if (rec) stars(c, rec.stars, r.x + r.w - 36, yy + 7); else if (!open) icon(c, 'lock', r.x + r.w - 24, yy + 3);
    hit(r.x, yy, r.w - 4, rowH - 3, () => { if (open) { G.modal = null; if (i === 1) G.st8('gardagens_fall'); openCase(cs); } else { G.modal = 'shop'; G.mdata = { mark: 'license', from: 'arkiv_rad' }; } });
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
    text(c, rankName(f.rang | 0) + (f.streak ? ` · ${f.streak} ` + L(['d', 'd']) : ''), r.x + 18, yy + 15, { color: PAL.parch4 });
    if (f.idag) { stars(c, f.idag.stjarnor | 0, r.x + r.w - 38, yy + 5); text(c, f.idag.tid > 0 ? `${Math.floor(f.idag.tid / 60)}:${String(f.idag.tid % 60).padStart(2, '0')}` : L(['{0} hints', '{0} tips'], f.idag.tips | 0), r.x + r.w - 10, yy + 15, { align: 'r', color: PAL.teal2 }); } else text(c, L(['not yet today', 'inte än i dag']), r.x + r.w - 10, yy + 10, { align: 'r', color: PAL.parch3 });
  });
  endScroll(c);
};

function toggle(c, x, y, w, label, on, fn, ic) {
  icon(c, ic, x, y + 5);
  text(c, label, x + 20, y + 10, { color: PAL.night1 });
  const bx = x + w - 30; hit(x, y, w, 27, fn);
  rect(c, bx, y + 7, 30, 13, PAL.night0); rect(c, bx + 1, y + 8, 28, 11, on ? PAL.teal1 : PAL.parch2);
  rect(c, bx + (on ? 17 : 1), y + 8, 12, 11, PAL.night0); rect(c, bx + (on ? 18 : 2), y + 9, 10, 9, PAL.white);
}
M.settings = (c) => {
  const gc = gcState().available, r = modal(c, 232, Math.min(424, 400 + (gc ? 29 : 0)), L(['Settings', 'Inställningar']), G.close);
  const rows = 4 * 27 + 29 + (8 + (gc ? 1 : 0)) * 29, fot = 26;
  const off = scroll(c, 'settings', r.x, r.y, r.w, r.h - fot, rows), tw = r.w - 8;
  let y = r.y - off;
  toggle(c, r.x + 2, y, tw, L(['Music', 'Musik']), musicOn(), () => setMusic(!musicOn()), musicOn() ? 'music' : 'music_off'); y += 27;
  toggle(c, r.x + 2, y, tw, L(['Sound', 'Ljud']), soundOn(), () => setSfx(!soundOn()), soundOn() ? 'sound' : 'sound_off'); y += 27;
  toggle(c, r.x + 2, y, tw, L(['Reminders', 'Påminnelser']), notisOn(), () => setNotis(!notisOn()), notisOn() ? 'bell' : 'bell_off'); y += 27;
  // svårt läge för dagens fall (1.2): Marknadens regel, ett svar per misstänkt, och 5 rangpoäng extra
  toggle(c, r.x + 2, y, tw, L(['Hard daily cases', 'Svåra dagsfall']), !!S.hard, () => { S.hard = S.hard ? 0 : 1; persist(); G.st8(S.hard ? 'svart_pa' : 'svart_av'); if (S.hard) say1(L(['One answer per suspect in the daily case. 5 extra rank points.', 'Ett svar per misstänkt i dagens fall. 5 rangpoäng extra.'])); }, 'flame'); y += 27;
  // språket: en rad som öppnar listan med alla 15
  { icon(c, 'language', r.x + 2, y + 5); text(c, L(['Language', 'Språk']), r.x + 22, y + 10, { color: PAL.night1 }); const nw = Math.max(70, textW(LANG_NAMES[LANG]) + 16); button(c, r.x + r.w - nw - 6, y + 1, nw, 25, LANG_NAMES[LANG], () => { G.modal = 'lang'; G.st8('sprak_oppnad'); }, { kind: 'teal' }); y += 29; }
  const b = (label, ic, fn, kind = 'parch') => { button(c, r.x, y, tw + 2, 27, label, fn, { kind, icon: ic }); y += 29; };
  b(L(['More games from 8bitcat', 'Fler spel från 8bitcat']), 'more', () => { moreLoad(); G.modal = 'more'; G.st8('fler_spel'); }, 'teal');
  b(L(['Show the guide again', 'Visa guiden igen']), 'info', () => { const l1 = CASES.lantern[0]; if (!l1) return; S.seen.guide = 0; S.cur = null; persist(); G.modal = null; startCase(l1, true); });
  if (gc) b('Game Center', 'podium', () => gcShow('dashboard'));
  b(L(['Restore purchases', 'Återställ köp']), 'restore', async () => { const n = await restore(); applyCoat(); say1(n === 'web' ? L(['Purchases are made in the iPhone app.', 'Köp görs i iPhone-appen.']) : n === 'error' ? L(['Could not reach the App Store.', 'Kunde inte nå App Store.']) : n > 0 ? L(['Purchases restored.', 'Köpen är återställda.']) : L(['Nothing to restore.', 'Inget att återställa.'])); });
  b(L(['Rate the game', 'Betygsätt spelet']), 'rate', () => openUrl(`https://apps.apple.com/app/id${APP_STORE_ID}?action=write-review`));
  b(L(['Reset my code', 'Nollställ min kod']), 'friends', async () => {
    if (G.resetAsk !== Math.floor(G.t / 8)) { G.resetAsk = Math.floor(G.t / 8); say1(L(['Tap again to erase your friend code and friends from the server.', 'Tryck igen för att radera din kompiskod och dina vänner från servern.'])); return; }
    const q = await vanner.nollstall(); G.resetAsk = null;
    say1(q.ok ? L(['Erased. You have a new code.', 'Raderat. Du har fått en ny kod.']) : L(['Could not reach the server. Try again later.', 'Kunde inte nå servern. Försök igen senare.']), q.ok ? 'good' : 'bad');
  });
  b(L(['Privacy', 'Integritet']), 'info', () => openUrl(WEB + 'privacy.html'));
  b(L(['Support', 'Support']), 'info', () => openUrl(WEB + 'support.html'));
  endScroll(c);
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

// ================= 1.1 =================
function openDistrict(id) { if (DISTRICTS[id].isNew && !S.ny[id] && !DISTRICTS[id].soon) { S.ny[id] = 1; persist(); G.st8('ny_' + id); } G.show('district', id); }
let goalsTab = 'fair';
export function openGoals(tabName) { goalsTab = tabName || (fair()?.on ? 'fair' : MISSIONS.some(misReady) || MISSIONS.some((m) => !S.mis[m.id]) ? 'missions' : 'awards'); if (G.modal) { G.modal = 'goals'; G.mdata = null; } else G.show('goals'); }
export const rewardText = (g) => [g.lupps ? L(g.lupps > 1 ? ['{0} magnifiers', '{0} luppar'] : ['{0} magnifier', '{0} lupp'], g.lupps) : '', g.rp ? L(['{0} rank points', '{0} rangpoäng'], g.rp) : ''].filter(Boolean).join(' + ');
function smallBar(c, x, y, w, n, t) { rect(c, x, y, w, 5, PAL.night0); rect(c, x + 1, y + 1, w - 2, 3, PAL.parch2); rect(c, x + 1, y + 1, Math.round((w - 2) * Math.max(0, Math.min(1, t ? n / t : 0))), 3, PAL.teal1); }

// ---------- mål: marknadsfesten, uppdrag och utmärkelser ----------
M.goals = (c) => {
  const r = modal(c, 244, 368, L(['Goals', 'Mål']), G.close);
  const f = fair(), tabs = [['fair', L(['Fair', 'Festen']), !!f?.ready], ['missions', L(['Missions', 'Uppdrag']), MISSIONS.some(misReady)], ['awards', L(['Awards', 'Utmärkelser']), false]];
  const tw = Math.floor((r.w - 8) / 3);
  tabs.forEach(([id, nm, dot], i) => button(c, r.x + i * (tw + 4), r.y, tw, 27, nm, () => { goalsTab = id; }, { kind: goalsTab === id ? 'gold' : 'dark', dot }));
  const y = r.y + 33, h = r.y + r.h - y;
  if (goalsTab === 'fair') {
    const bim = img(assets.ui.bunting); if (bim) for (let bx = r.x; bx < r.x + r.w - 4; bx += 96) c.drawImage(bim, 0, 0, Math.min(96, r.x + r.w - bx), 12, bx, y, Math.min(96, r.x + r.w - bx), 12);
    const st = img(assets.ui.event_stamp); if (st) c.drawImage(st, Math.round(r.x + r.w / 2 - 16), y + 16); else icon(c, 'event', r.x + r.w / 2 - 8, y + 24);
    text(c, L(FAIR.name), r.x + r.w / 2, y + 52, { align: 'c', color: PAL.red3, scale: 1 });
    if (!f) { para(c, L(['The fair opens when the Market does.', 'Festen öppnar när Marknaden gör det.']), r.x + 4, y + 68, r.w - 8, { color: PAL.night1, align: 'c' }); return; }
    if (!f.on) { para(c, L(['The fair has packed up for this time. Thank you for coming! The Market stays open.', 'Festen har packat ihop för den här gången. Tack för att du kom! Marknaden är kvar.']), r.x + 4, y + 68, r.w - 8, { color: PAL.night1, align: 'c' }); return; }
    para(c, L(['The Market is open, and Quillmoor is celebrating. Solve one case a day, any case, and collect a gift at the stalls.', 'Marknaden är öppen, och Quillmoor firar. Lös ett fall om dagen, vilket som helst, och hämta en gåva vid stånden.']), r.x + 4, y + 66, r.w - 8, { color: PAL.night1, align: 'c' });
    text(c, L(['Day {0} of {1}', 'Dag {0} av {1}'], f.day + 1, f.days), r.x + r.w / 2, y + 112, { align: 'c', color: PAL.parch4 });
    // gåvorna i rad
    const n = FAIR.gifts.length, cw = Math.floor((r.w - 4) / 5), gy = y + 126;
    FAIR.gifts.forEach((g, i) => {
      const gx = r.x + (i % 5) * cw, yy = gy + Math.floor(i / 5) * 36, took = i < f.n, now = i === f.n;
      panel(c, gx, yy, cw - 3, 32, now ? 'parch' : 'dark');
      if (now && f.ready) glow(c, gx + cw / 2, yy + 14, 16 + Math.sin(G.t * 4) * 2, '#f2b134', 1.2);
      icon(c, g.lupps ? 'lupp' : 'star', gx + ((cw - 3 - 16) >> 1), yy + 3);
      text(c, [g.lupps ? String(g.lupps) : '', g.rp ? g.rp + 'p' : ''].filter(Boolean).join('+'), gx + (cw - 3) / 2, yy + 21, { align: 'c', color: now ? PAL.night1 : PAL.parch0 });
      if (took) { rect(c, gx + 1, yy + 1, cw - 5, 30, 'rgba(18,17,31,0.6)'); icon(c, 'check', gx + ((cw - 3 - 16) >> 1), yy + 8); }
    });
    const by = gy + 78;
    icon(c, f.done ? 'check' : 'door', r.x + 4, by - 3); text(c, f.done ? L(['Today\'s case is solved', 'Dagens fall är löst']) : L(['Today: solve one case', 'I dag: lös ett fall']), r.x + 24, by + 2, { color: f.done ? PAL.teal2 : PAL.night1 });
    if (f.ready) button(c, r.x + 20, by + 16, r.w - 40, 24, L(['Collect: {0}', 'Hämta: {0}'], rewardText(f.gift)), () => { const g = fairClaim(); if (!g) return; play('gava'); G.modal = null; G.show('reward', { icon: g.lupps ? 'lupp' : 'star', title: L(FAIR.name), body: rewardText(g) + (g.bonus ? ' · ' + L(['Bonus: {0} magnifiers!', 'Bonus: {0} luppar!'], g.bonus.lupps) : '') }); if (g.rankUp) G.show('rankup', g.rankUp); }, { kind: 'gold', icon: 'gift' });
    else if (f.got) para(c, L(['Collected. A new gift is at the stalls tomorrow.', 'Hämtad. En ny gåva finns vid stånden i morgon.']), r.x + 4, by + 20, r.w - 8, { color: PAL.parch4, align: 'c' });
    else button(c, r.x + 20, by + 16, r.w - 40, 24, L(['To the cases', 'Till fallen']), () => { G.modal = null; G.go('map'); }, { kind: 'teal', icon: 'map' });
    if (!S.ev.bonus) text(c, L(['{0}/{1} gifts for a bonus of {2} magnifiers', '{0}/{1} gåvor till en bonus på {2} luppar'], Math.min(f.n, FAIR.bonusAt), FAIR.bonusAt, FAIR.bonus.lupps), r.x + r.w / 2, by + 48, { align: 'c', color: PAL.parch4 });
    return;
  }
  if (goalsTab === 'missions') {
    const rowH = 50, off = scroll(c, 'missions', r.x, y, r.w, h, MISSIONS.length * rowH);
    MISSIONS.forEach((m, i) => {
      const yy = y + i * rowH - off; if (yy < y - rowH || yy > y + h) return;
      const [n, t] = m.p(), got = !!S.mis[m.id], ready = misReady(m);
      panel(c, r.x, yy, r.w - 4, rowH - 3, got ? 'dark' : 'parch');
      text(c, L(m.name), r.x + 8, yy + 6, { color: got ? PAL.fog2 : PAL.red3 });
      text(c, L(m.desc), r.x + 8, yy + 17, { color: got ? PAL.fog1 : PAL.night1 });
      smallBar(c, r.x + 8, yy + 31, 90, n, t); text(c, `${Math.min(n, t)}/${t}`, r.x + 102, yy + 29, { color: got ? PAL.fog1 : PAL.parch4 });
      if (got) icon(c, 'check', r.x + r.w - 26, yy + 26);
      else if (ready) button(c, r.x + r.w - 88, yy + 25, 80, 18, L(['Collect', 'Hämta']), () => { const g = claimMission(m.id); if (!g) return; play('gava'); G.modal = null; G.show('reward', { icon: 'mission', title: L(m.name), body: rewardText(g) }); if (g.rankUp) G.show('rankup', g.rankUp); G.queue.push(['goals', null]); }, { kind: 'gold' });
      else text(c, [m.lupps ? L(m.lupps > 1 ? ['{0} magnifiers', '{0} luppar'] : ['{0} magnifier', '{0} lupp'], m.lupps) : '', m.rp ? m.rp + ' p' : ''].filter(Boolean).join(' + '), r.x + r.w - 10, yy + 29, { align: 'r', color: PAL.teal2 });
    });
    endScroll(c);
    return;
  }
  // utmärkelser
  text(c, L(['{0} of {1} earned', '{0} av {1} tagna'], achCount(), ACH.length), r.x + 2, y + 4, { color: PAL.red3 });
  const gc = gcState().available;
  if (gc) button(c, r.x + r.w - 96, y - 1, 92, 18, 'Game Center', () => gcShow('dashboard'), { kind: 'teal', icon: 'podium' });
  const y2 = y + 20, rowH = 38, off = scroll(c, 'awards', r.x, y2, r.w, r.y + r.h - y2, ACH.length * rowH);
  ACH.forEach((a, i) => {
    const yy = y2 + i * rowH - off; if (yy < y2 - rowH || yy > r.y + r.h) return;
    const [n, t] = a.p(), got = !!S.ach[a.id];
    panel(c, r.x, yy, r.w - 4, rowH - 3, got ? 'parch' : 'dark');
    icon(c, got ? 'medal' : 'lock', r.x + 6, yy + 8);
    text(c, L(a.name), r.x + 28, yy + 5, { color: got ? PAL.red3 : PAL.parch0 });
    text(c, L(a.desc), r.x + 28, yy + 15, { color: got ? PAL.night1 : PAL.fog2 });
    if (!got) { smallBar(c, r.x + 28, yy + 27, 80, n, t); text(c, `${Math.min(n, t)}/${t}`, r.x + 112, yy + 25, { color: PAL.fog1 }); }
  });
  endScroll(c);
};

// ---------- samlingar och garderob ----------
M.collections = (c) => {
  const r = modal(c, 244, 372, L(['Collections', 'Samlingar']), G.close);
  if (!S.ny.col) { S.ny.col = 1; persist(); }
  const colH = (col) => 30 + Math.ceil(colItems(col).length / 8) * 26, coats = Object.keys(COATS), WP = 96, wardH = 22 + Math.ceil(coats.length / 3) * WP;
  const total = COLLECTIONS.filter((q) => colItems(q).length).reduce((a, q) => a + colH(q) + 4, 0) + wardH + 4;
  const off = scroll(c, 'collections', r.x, r.y, r.w, r.h, total);
  let y = r.y - off;
  for (const col of COLLECTIONS) {
    const items = colItems(col); if (!items.length) continue;
    const h = colH(col), done = colDone(col), n = items.filter((q) => q.have).length;
    panel(c, r.x, y, r.w - 4, h, done ? 'parch' : 'dark');
    text(c, L(col.name), r.x + 8, y + 6, { color: done ? PAL.red3 : PAL.gold1 });
    text(c, `${n}/${items.length}`, r.x + r.w - 12, y + 6, { align: 'r', color: done ? PAL.teal2 : PAL.parch0 });
    const cw = Math.floor((r.w - 20) / 8);
    items.forEach((it, i) => {
      const ix = r.x + 8 + (i % 8) * cw, iy = y + 18 + Math.floor(i / 8) * 26, small = String(it.spr).startsWith('trophy');
      rect(c, ix, iy, cw - 2, 24, PAL.night0); rect(c, ix + 1, iy + 1, cw - 4, 22, it.have ? PAL.parch1 : PAL.night2);
      if (it.have) { item(c, it.spr, ix + ((cw - 2 - (small ? 16 : 24)) >> 1), iy + (small ? 4 : 0)); hit(ix, iy, cw - 2, 24, () => say1(L(it.name))); } else text(c, '?', ix + (cw - 2) / 2, iy + 8, { align: 'c', color: PAL.night3 });
    });
    const ry = y + h - 11;
    if (done) { icon(c, 'check', r.x + 6, ry - 6); text(c, L(['Complete: {0} and {1} magnifiers', 'Komplett: {0} och {1} luppar'], L(COATS[col.coat].name), col.lupps), r.x + 24, ry, { color: PAL.teal2 }); } else text(c, L(['Reward: a new coat and {0} magnifiers', 'Belöning: en ny rock och {0} luppar'], col.lupps), r.x + 8, ry, { color: PAL.fog2 });
    y += h + 4;
  }
  // garderoben
  panel(c, r.x, y, r.w - 4, wardH, 'parch');
  icon(c, 'coat', r.x + 6, y + 2); text(c, L(['Wardrobe', 'Garderob']) + ' · ' + L(COATS[S.coat]?.name || COATS.green.name), r.x + 26, y + 7, { color: PAL.red3 });
  const cw = Math.floor((r.w - 16) / 3);
  coats.forEach((k, i) => {
    const cx = r.x + 6 + (i % 3) * cw, cy = y + 20 + Math.floor(i / 3) * WP, have = hasCoat(k), on = S.coat === k, key = k === 'green' ? 'you' : 'you_' + k, px = cx + ((cw - 50) >> 1);
    rect(c, px - 1, cy - 1, 52, 52, on ? PAL.gold2 : PAL.night0); rect(c, px, cy, 50, 50, on ? PAL.gold3 : PAL.parch3); rect(c, px + 1, cy + 1, 48, 48, PAL.night2);
    const real = skin.you; skin.you = null; portrait(c, assets.portraits[key] ? key : 'you', on && (G.t * 0.8) % 3 < 0.15 ? 'blink' : on ? 'happy' : 'neutral', px + 1, cy + 1); skin.you = real;
    // en låst rock syns i sin färg, med ett litet lås i hörnet. Under står namnet och hur man får den
    if (!have) { rect(c, px + 1, cy + 1, 48, 48, 'rgba(18,17,31,0.2)'); rect(c, px + 31, cy + 31, 18, 18, PAL.night0); icon(c, 'lock', px + 32, cy + 31); }
    if (on) icon(c, 'check', px + 34, cy + 34);
    const prod = COATS[k].product, salj = !have && prod && available(prod) && (prod !== 'starter' || offerLeft() > 0);
    const namn = wrap(L(COATS[k].name), cw - 2).slice(0, 1), hur = have ? [] : salj ? [productName(prod), priceText(prod)] : wrap(L(COATS[k].how), cw - 2).slice(0, 3);
    namn.forEach((ln) => text(c, ln, cx + cw / 2, cy + 53, { align: 'c', color: PAL.red3 }));
    hur.slice(0, 3).forEach((ln, q) => text(c, textW(ln) > cw - 2 ? wrap(ln, cw - 2)[0] : ln, cx + cw / 2, cy + 63 + q * 9, { align: 'c', color: salj && q === 1 ? PAL.teal2 : PAL.parch4 }));
    hit(px - 1, cy - 1, 52, WP - 4, () => {
      if (have) { wear(k); applyCoat(); play('sida'); say1(L(COATS[k].name), 'good'); G.st8('rock_' + k); } else if (salj) { G.modal = 'shop'; G.mdata = { mark: prod, from: 'garderob' }; } else say1(L(COATS[k].name) + ': ' + L(COATS[k].how));
    });
  });
  endScroll(c);
};

// ---------- flera belöningar efter ett fall i en enda ruta (1.2). d = [{ icon | item, title, body }] ----------
M.rewards = (c, list) => {
  const rowH = 43, n = Math.min(list.length, 6), r = modal(c, 226, n * rowH + 64, L(['Rewards', 'Belöningar']), G.close);
  list.slice(0, n).forEach((d, i) => {
    const yy = r.y + 2 + i * rowH;
    panel(c, r.x, yy, r.w, rowH - 3, 'parch');
    glow(c, r.x + 16, yy + 16, 14 + Math.sin(G.t * 3 + i) * 2, '#f2b134', 1);
    if (d.item) item(c, d.item, r.x + (d.item.startsWith('trophy') ? 8 : 4), yy + (d.item.startsWith('trophy') ? 8 : 4)); else icon(c, d.icon || 'star', r.x + 8, yy + 8);
    text(c, d.title, r.x + 34, yy + 5, { color: PAL.red3 });
    wrap(d.body || '', r.w - 40).slice(0, 3).forEach((ln, q) => text(c, ln, r.x + 34, yy + 15 + q * 9, { color: PAL.night1 }));
  });
  button(c, r.x + 40, r.y + n * rowH + 4, r.w - 80, 27, 'OK', G.close, { kind: 'gold' });
};

// ---------- kalendern på kontoret (1.2): dagsfallens stjärnor fem veckor bakåt, sviten och snittiden ----------
M.stats = (c) => {
  const r = modal(c, 236, 216, L(['Calendar', 'Kalender']), G.close);
  const t = today(), dow = (new Date(t + 'T12:00:00').getDay() + 6) % 7, start = addDays(t, -dow - 28), cw = Math.floor(r.w / 7), ch = 30;
  for (let i = 0; i < 35; i++) {
    const date = addDays(start, i), x = r.x + (i % 7) * cw, y = r.y + Math.floor(i / 7) * ch, rec = S.daily[date], fut = date > t, idag = date === t;
    rect(c, x, y, cw - 2, ch - 2, idag ? PAL.gold2 : PAL.night0); rect(c, x + 1, y + 1, cw - 4, ch - 4, rec ? PAL.parch0 : fut ? PAL.night2 : PAL.parch2);
    text(c, String(+date.slice(8)), x + 3, y + 3, { color: rec ? PAL.red3 : fut ? PAL.night3 : PAL.parch4 });
    if (rec) for (let q = 0; q < 3; q++) text(c, q < rec.stars ? '★' : '☆', x + 2 + q * 9, y + 15, { color: q < rec.stars ? PAL.gold3 : PAL.parch2 });
  }
  const recs = Object.values(S.daily), tid = recs.filter((q) => q.sec > 0 && q.sec < 3600), snitt = tid.length ? Math.round(tid.reduce((a, q) => a + q.sec, 0) / tid.length) : 0;
  let y = r.y + 5 * ch + 4;
  const rad = (a, b) => { text(c, a, r.x + 2, y, { color: PAL.night1 }); text(c, b, r.x + r.w - 2, y, { align: 'r', color: PAL.red3 }); y += LINE + 1; };
  rad(L(['Daily cases solved', 'Lösta dagsfall']), String(recs.length));
  rad(L(['Streak now', 'Sviten nu']), String(streakNow()));
  rad(L(['Best streak', 'Bästa svit']), String(S.streak.best));
  rad(L(['Flawless daily cases', 'Felfria dagsfall']), String(recs.filter((q) => q.perfect).length));
  rad(L(['Average time', 'Snittid']), snitt ? `${Math.floor(snitt / 60)}:${String(snitt % 60).padStart(2, '0')}` : '–');
};

// ---------- nytt i versionen (visas en gång för den som uppdaterat) ----------
// språkväljaren: alla 15 språk med sina egna namn, två kolumner
M.lang = (c) => {
  const r = modal(c, 232, 252, L(['Language', 'Språk']), () => { G.modal = 'settings'; });
  const bw = Math.floor((r.w - 6) / 2);
  LANGS.forEach((l, i) => {
    const x = r.x + (i % 2) * (bw + 6), y = r.y + 2 + Math.floor(i / 2) * 26;
    button(c, x, y, bw, 22, LANG_NAMES[l], () => { if (l === LANG) { G.modal = 'settings'; return; } setLang(l).then((ok) => { if (ok) { G.st8('sprak_' + l); G.modal = 'settings'; } else say1(L(['Could not load the language.', 'Kunde inte ladda språket.']), 'bad'); }); }, { kind: l === LANG ? 'gold' : 'parch' });
  });
};
M.news = (c, d) => {
  if (d?.v === 12) {   // 1.2: det som kom ur apprapporten
    const r = modal(c, 236, 262, L(['New in Quillmoor', 'Nytt i Quillmoor']), G.close);
    const rows = [
      ['door', ['One more case: a practice case when today\'s case is solved.', 'Ett fall till: ett övningsfall när dagens fall är löst.']],
      ['lock', ['The first case in the Harbor is free, and yesterday\'s daily case too.', 'Första fallet i Hamnen är gratis, och gårdagens dagsfall också.']],
      ['archive', ['A calendar of your daily cases in the office.', 'En kalender över dina dagsfall på kontoret.']],
      ['flame', ['Hard daily cases: switch it on in the settings.', 'Svåra dagsfall: slå på det i inställningarna.']],
      ['medal', ['New ranks beyond Master Detective.', 'Nya ranger efter Mästerdetektiv.']],
    ];
    let y = r.y + 4;
    for (const [ic, tx] of rows) { icon(c, ic, r.x + 4, y + 1); y += Math.max(2, para(c, L(tx), r.x + 26, y, r.w - 30, { color: PAL.night1 })) * LINE + 5; }
    button(c, r.x + 16, r.y + r.h - 29, r.w - 32, 27, 'OK', G.close, { kind: 'gold' });
    return;
  }
  const r = modal(c, 236, 300, L(['New in Quillmoor', 'Nytt i Quillmoor']), G.close);
  const st = img(assets.ui.event_stamp); if (st) c.drawImage(st, Math.round(r.x + r.w / 2 - 16), r.y);
  text(c, L(['The Market is open!', 'Marknaden är öppen!']), r.x + r.w / 2, r.y + 36, { align: 'c', color: PAL.red3 });
  const rows = [
    ['tent', ['Eight new, harder cases at the night market. The first one is free.', 'Åtta nya, svårare fall på nattmarknaden. Det första är gratis.']],
    ['suspects', ['Four new townsfolk: Tilda, Oskar, Mirabel and Bram.', 'Fyra nya stadsbor: Tilda, Oskar, Mirabel och Bram.']],
    ['collection', ['Hidden curios, collections and new coats for the porter.', 'Gömda kuriosa, samlingar och nya rockar till portiern.']],
    ['event', ['Market Fair: a gift every day you solve a case.', 'Marknadsfesten: en gåva varje dag du löser ett fall.']],
    ['medal', ['Missions, awards and Game Center leaderboards.', 'Uppdrag, utmärkelser och topplistor i Game Center.']],
  ];
  let y = r.y + 52;
  for (const [ic, tx] of rows) { icon(c, ic, r.x + 4, y + 1); y += Math.max(2, para(c, L(tx), r.x + 26, y, r.w - 30, { color: PAL.night1 })) * LINE + 5; }
  button(c, r.x + 16, r.y + r.h - 26, r.w - 32, 24, L(['To the Market', 'Till Marknaden']), () => { G.modal = null; G.mdata = null; G.queue.length = 0; G.go('map'); openDistrict('market'); }, { kind: 'gold', icon: 'tent' });
};

// ---------- startpaketet: erbjudandet (en gång, 72 timmar) ----------
M.offer = (c) => {
  const r = modal(c, 220, 232, L(PTEXT.starter.name), G.close);
  if (!G.shopSeen) { G.shopSeen = 1; G.st8('erbjudande_visat'); }
  const px = Math.round(r.x + r.w / 2 - 25);
  glow(c, px + 25, r.y + 26, 36 + Math.sin(G.t * 3) * 2, '#f2b134', 1.2);
  rect(c, px - 1, r.y - 1, 52, 52, PAL.night0); rect(c, px, r.y, 50, 50, PAL.gold3); rect(c, px + 1, r.y + 1, 48, 48, PAL.night2);
  const real = skin.you; skin.you = null; portrait(c, assets.portraits.you_teal ? 'you_teal' : 'you', Math.floor(G.t * 2) % 5 ? 'happy' : 'blink', px + 1, r.y + 1); skin.you = real;
  let y = r.y + 58;
  y += para(c, L(['Well solved, porter! A welcome gift from the Inkhorn:', 'Bra löst, portier! En välkomstgåva från Bläckhornet:']), r.x + 2, y, r.w - 4, { color: PAL.night1, align: 'c' }) * LINE + 4;
  icon(c, 'lupp', r.x + 30, y - 2); text(c, L(['6 magnifiers', '6 luppar']), r.x + 50, y + 3, { color: PAL.red3 }); y += 18;
  icon(c, 'coat', r.x + 30, y - 2); text(c, L(COATS.teal.name), r.x + 50, y + 3, { color: PAL.red3 }); y += 20;
  text(c, L(['Offer ends in {0}', 'Erbjudandet slutar om {0}'], hms(offerLeft())), r.x + r.w / 2, y, { align: 'c', color: PAL.parch4 });
  button(c, r.x + 10, r.y + r.h - 52, r.w - 20, 26, buying === 'starter' ? '…' : priceText('starter'), () => doBuy('starter').then(() => { if (kop.own.starter && G.modal === 'offer') G.close(); }), { kind: 'gold', icon: 'gift' });
  button(c, r.x + 40, r.y + r.h - 22, r.w - 80, 20, L(['Not now', 'Inte nu']), G.close, { kind: 'parch' });
};
