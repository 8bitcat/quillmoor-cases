// Ett fall: klienten berättar → undersök scenen → förhör → tavlan → anklaga → upplösning → resultat.
// Läget för det pågående fallet ligger i S.cur, så att man kan lämna och komma tillbaka.
import { V, PAL, rect, panel, scene as drawScene, item, icon, portrait, glint, assets, fillPat, glow, img } from './gfx.js';
import { text, para, textW, wrap, LINE } from './font.js';
import { hit, button, iconButton } from './ui.js';
import { G, talk, talking, say1, nameOf } from './app.js';
import { L } from './i18n.js';
import { CAST, TRAITS, TRAIT_NAME, TRAIT_VAL, rankName } from './data.js';
import { fits, whyNot, firstName, SPOTS } from './cases.js';
import { S, persist, knows, learn, addRP, bumpStreak, today, markDay, streakNow, nextRank } from './state.js';
import { nextIn, caseLocked } from './files.js';
import { play, music, ambience } from './sound.js';
import { findCurio, curioCount } from './meta.js';
import { block } from './ui.js';

const AMB = { inn: 'amb_inne', clockshop: 'amb_inne', bakery: 'amb_inne', library: 'amb_inne', townhall: 'amb_inne', lighthouse: 'amb_hamn', warehouse: 'amb_hamn', quay: 'amb_hamn', street: 'amb_natt', square: 'amb_natt', garden: 'amb_natt', market: 'amb_natt', puppet: 'amb_inne', teller: 'amb_inne' };
let cs = null, tab = 'scene', sel = 0, pick = null, info = null, acc = { who: null, clues: [] }, fx = [], boardT = 0, offered = false, result = null, lastThread = null;
// 1.2: när varje tråd fästes (röda blinkar bara en stund), ledtråden som flyger till raden, skakningen vid fel
// anklagelse, raden som säger varför anklagelsen inte höll och tiden för senaste flikbytet
let threadT = {}, fly = null, shake = null, accNote = null, tabT = -9;
const hard = () => !!(cs?.hard || S.cur?.hard);
export const currentCase = () => cs;
const cur = () => S.cur;
const found = (c) => cur().found.includes(c);
const clueIds = () => Object.keys(cs.clues);

export function startCase(c, replay = false) {
  cs = c;
  if (!S.cur || S.cur.id !== c.id) S.cur = { id: c.id, found: [], seen: [], shown: {}, links: {}, struck: [], miss: 0, hints: 0, wrong: 0, phase: 'intro', replay, t0: Date.now(), hard: !!(c.daily && S.hard && !c.hard) };
  persist();
  tab = 'scene'; sel = 0; pick = null; acc = { who: null, clues: [] }; fx = []; boardT = 0; offered = false; result = null; lastThread = null;
  info = null; threadT = {}; fly = null; shake = null; accNote = null; tabT = -9;
  // guiden: första fallet, första gången (eller när man ber om den i inställningarna). Proven kör utan, om de inte ber om den.
  guide = c.id === 'l1' && !S.seen.guide && (!window.__prov || window.__guide) ? { i: 0 } : null;
  if (guide) G.st8('guide_start');
  G.go('case');
  music('utredning'); ambience(AMB[c.scene] || 'amb_natt');
  if (cur().phase === 'intro') { play('knack'); talk(c.intro, () => { cur().phase = 'play'; persist(); G.st8(S.seen.firstCase ? 'fall_start' : 'forsta_fall_start'); G.st8('start_' + (c.practice ? 'ovning' : c.daily ? 'dag' : c.id)); info = { title: L(['Look around', 'Se dig omkring']), body: L(['Tap things in the scene. Clues glimmer in gold.', 'Tryck på saker i scenen. Ledtrådar glimmar i guld.']) }; }); }
}
export function leaveCase() { G.talkTop = null; persist(); music('meny'); ambience('amb_natt'); G.go('home'); }

// ---------- scenen ----------
// En fast sak som inte finns i scenens bild (t.ex. «hyllan» i bageriet) ställs som ett föremål på en ledig plats.
const STAND_IN = { shelf: 'coat_hook', lamp: 'candlestick', table: 'stool', desk: 'book_stack', crate: 'crate_small', barrel: 'barrel_small', sack: 'sack', counter: 'basket', rope: 'rope_knot', clock: 'pocketwatch', window: 'broken_glass', door: 'key' };
const WANT = { shelf: 'wall', lamp: 'table', table: 'table', desk: 'table', counter: 'table' };
function settle(c) {
  const sc = assets.scenes[c.scene];
  if (!sc?.spots || c.settled) return;
  c.settled = true;
  const free = sc.spots.filter((p) => !c.objects.some((o) => o.at === p.id));
  for (const o of c.objects) {
    if (SPOTS.includes(o.at) || sc.fixtures?.some((f) => f.id === o.at)) continue;
    const want = WANT[o.at] || 'floor';
    let i = free.findIndex((p) => p.on === want); if (i < 0) i = free.findIndex((p) => p.on !== 'wall'); if (i < 0) i = 0;
    const p = free.splice(i, 1)[0];
    if (!p) continue;
    o.spr ||= STAND_IN[o.at] || (o.clue && c.clues[o.clue].spr) || 'crate_small';
    o.at = p.id;
  }
}
function placeOf(o, ox, y0) {
  const sc = assets.scenes[cs.scene];
  if (SPOTS.includes(o.at)) {
    const sp = sc?.spots?.find((s) => s.id === o.at), i = SPOTS.indexOf(o.at);
    const x = sp ? sp.x : 40 + i * 30, y = sp ? sp.y : (i % 2 ? 126 : 112);
    return { x: ox + x - 12, y: y0 + y - 24, w: 24, h: 24, cx: ox + x, cy: y0 + y - 12 };
  }
  const f = sc?.fixtures?.find((k) => k.id === o.at);
  if (f) return { x: ox + f.x, y: y0 + f.y, w: f.w, h: f.h, cx: ox + f.x + (f.w >> 1), cy: y0 + f.y + (f.h >> 1) };
  // den fasta saken finns inte i den här bilden: lägg tryckytan längs väggen
  const k = cs.objects.filter((q) => !SPOTS.includes(q.at)).indexOf(o);
  return { x: ox + 44 + k * 62, y: y0 + 22, w: 30, h: 30, cx: ox + 59 + k * 62, cy: y0 + 37, ghost: true };
}
function examine(o, p) {
  const st = cur();
  if (!st.seen.includes(o.at)) st.seen.push(o.at);
  info = { title: L(o.name), body: L(o.text), spr: o.spr };
  if (o.clue && !found(o.clue)) {
    st.found.push(o.clue);
    info.clue = true;
    play('ledtrad');
    fx.push({ kind: 'burst', x: p.cx, y: p.cy, t: G.t });
    fly = { id: o.clue, x: p.cx, y: p.cy, t: G.t };
    G.st8(st.found.length === 1 && !S.seen.firstClue ? 'forsta_ledtrad' : null);
    S.seen.firstClue = 1;
    if (st.found.length === clueIds().length && !guide) setTimeout(() => say1(L(['All clues found. Time to question the suspects.', 'Alla ledtrådar hittade. Dags att förhöra de misstänkta.'])), 900);
  } else if (o.curio && findCurio(o.curio)) {
    // 1.1: en kuriosa till samlingen (ingen ledtråd, bara en liten skatt)
    info.clue = true; play('trofe');
    fx.push({ kind: 'burst', x: p.cx, y: p.cy, t: G.t });
    say1(L(['Curio for your collection! {0}/8', 'Kuriosa till samlingen! {0}/8'], curioCount()), 'good');
  } else play('tick');
  persist();
}
function drawSceneTab(c, x, y, w, h) {
  const { ox } = drawScene(c, cs.scene, x, y, w, G.t);
  const st = cur();
  c.save(); c.beginPath(); c.rect(x, y, w, 136); c.clip();
  settle(cs);
  // stora ytor först, så att små saker som ligger framför dem går att trycka på
  const order = cs.objects.map((o) => [o, placeOf(o, ox, y)]).sort((q, r) => r[1].w * r[1].h - q[1].w * q[1].h);
  for (const [o, p] of order) {
    if (o.spr && SPOTS.includes(o.at)) {
      rect(c, p.x + 5, p.y + 22, 14, 2, 'rgba(10,9,20,0.35)');
      item(c, o.spr, p.x, p.y);
    } else if (p.ghost) { rect(c, p.x + 10, p.y + 10, 10, 10, 'rgba(242,177,52,0.25)'); }
    const unseen = !st.seen.includes(o.at), fresh = o.clue && !found(o.clue);
    if (fresh) { glow(c, p.cx, p.cy, 11 + Math.sin(G.t * 3 + p.cx) * 2, '#f2b134', 0.9); glint(c, p.cx + 6, p.cy - 6, G.t + p.cx * 0.07); glint(c, p.cx - 7, p.cy + 4, G.t * 0.8 + p.cy * 0.05 + 0.4); } else if (unseen && Math.floor(G.t * 1.5 + p.cx * 0.1) % 4 === 0) rect(c, p.cx, p.cy - 2, 1, 1, PAL.gold0);
    if (st.hintAt === o.at && fresh) { const r = 14 + Math.sin(G.t * 6) * 3; c.strokeStyle = PAL.gold1; c.lineWidth = 1; c.strokeRect(Math.round(p.cx - r) + 0.5, Math.round(p.cy - r) + 0.5, Math.round(r * 2), Math.round(r * 2)); }
    hit(p.x - 3, p.y - 3, p.w + 6, p.h + 6, () => examine(o, p), { quiet: true });
    if (fresh && (!GR.find || (o.spr && SPOTS.includes(o.at) && !GR.find.spot))) GR.find = { x: p.x - 3, y: p.y - 3, w: p.w + 6, h: p.h + 6, fn: () => examine(o, p), spot: !!(o.spr && SPOTS.includes(o.at)) };
  }
  for (const f of fx) { const a = G.t - f.t; if (a < 0.6) for (let i = 0; i < 8; i++) { const an = i * Math.PI / 4, d = a * 40; rect(c, f.x + Math.cos(an) * d, f.y + Math.sin(an) * d, 2, 2, i % 2 ? PAL.gold0 : PAL.gold2); } }
  fx = fx.filter((f) => G.t - f.t < 0.6);
  c.restore();
  // list under scenen
  rect(c, x, y + 136, w, 2, PAL.night0);
  // ledtrådsraden
  const ids = clueIds(), ty = y + 142;
  // två rader: ledtrådarna och hur många av scenens saker man har tittat på (också det som inte är ledtrådar)
  text(c, L(['Clues {0}/{1}', 'Ledtrådar {0}/{1}'], st.found.length, ids.length), x + 6, ty + 3, { color: PAL.gold1 });
  { const sett = cs.objects.filter((o) => st.seen.includes(o.at)).length; text(c, L(['Seen {0}/{1}', 'Sett {0}/{1}'], sett, cs.objects.length), x + 6, ty + 15, { color: sett < cs.objects.length ? PAL.fog2 : PAL.teal0 }); }
  const flying = fly && G.t - fly.t < 0.35 ? fly : (fly = null);
  ids.forEach((id, i) => {
    const sx = x + w - 6 - (ids.length - i) * 28, onWay = flying?.id === id, has = found(id) && !onWay;
    if (onWay) { flying.tx = sx + 13; flying.ty = ty + 13; }
    rect(c, sx, ty, 26, 26, PAL.night0); rect(c, sx + 1, ty + 1, 24, 24, has ? PAL.parch1 : PAL.night2);
    if (has) { item(c, cs.clues[id].spr, sx + 1, ty + 1); hit(sx, ty, 26, 26, () => { info = { title: L(cs.clues[id].name), body: L(cs.clues[id].note), spr: cs.clues[id].spr, clue: true }; }); } else text(c, '?', sx + 13, ty + 9, { align: 'c', color: PAL.night3 });
  });
  // textrutan
  const by = ty + 32, bh = Math.max(60, h - (by - y) - 4);
  panel(c, x + 4, by, w - 8, bh, 'parch');
  if (info) {
    text(c, info.title, x + 12, by + 7, { color: info.clue ? PAL.gold4 : PAL.red3 });
    if (info.clue) { const tw = textW(info.title); icon(c, 'check', x + 14 + tw, by + 3); }
    para(c, info.body, x + 12, by + 20, w - 24, { color: PAL.night1 });
  }
  // ledtråden på väg från scenen till sin ruta i raden (0,35 s, mjuk inbromsning)
  if (flying?.tx != null) { const k = (G.t - flying.t) / 0.35, e = 1 - (1 - k) * (1 - k); item(c, cs.clues[flying.id].spr, Math.round(flying.x + (flying.tx - flying.x) * e) - 12, Math.round(flying.y + (flying.ty - flying.y) * e - Math.sin(k * Math.PI) * 10) - 12); }
  // anteckningsboken: det man hittat hittills
  const used = info ? 20 + wrap(info.body, w - 24).length * LINE + 6 : 6;
  let ny = by + used;
  if (bh - used > 30 && st.found.length) {
    rect(c, x + 12, ny, w - 24, 1, PAL.parch2); ny += 5;
    text(c, L(['Notebook', 'Anteckningar']), x + 12, ny, { color: PAL.parch4 }); ny += LINE + 1;
    for (const id of st.found) {
      const lines = wrap(L(cs.clues[id].note), w - 36);
      if (ny + lines.length * LINE > by + bh - 4) break;
      rect(c, x + 13, ny + 3, 3, 3, PAL.gold3);
      lines.forEach((ln, i) => text(c, ln, x + 20, ny + i * LINE, { color: PAL.parch4 }));
      ny += lines.length * LINE + 1;
    }
  }
}

// ---------- förhör ----------
let asking = null; // 'vem:ledtråd' medan frågan ställs
function showClue(s, id) {
  const st = cur(), list = (st.shown[s.who] ||= []);
  if (list.includes(id)) { react(s, id); return; }
  if (list.length >= (hard() ? 1 : 2)) { say1(L(['{0} will not answer more questions tonight.', '{0} svarar inte på fler frågor i kväll.'], firstName(s.who)), 'bad'); play('fel'); return; }
  list.push(id); persist(); react(s, id);
}
function react(s, id) {
  const cl = cs.clues[id], r = s.react?.[id], f = fits(cs, id, s.who);
  const nervous = s.who === cs.culprit && f === 1;
  music('forhor');
  asking = s.who + ':' + id;
  talk([['you', L(['What do you say about this? {0}.', 'Vad säger du om det här? {0}.'], L(cl.name))], [s.who, r || s.shrug, r ? (nervous ? 'nervous' : f === 0 ? 'happy' : 'neutral') : 'neutral']], () => {
    asking = null;
    music('utredning');
    if (r && cl.trait && learn(s.who, cl.trait)) { play('sida'); say1(L(['Noted: {0} – {1}: {2}', 'Antecknat: {0} – {1}: {2}'], firstName(s.who), L(TRAIT_NAME[cl.trait]).toLowerCase(), L(TRAIT_VAL[CAST[s.who][cl.trait]]))); }
  });
}
function suspectCards(c, x, y, w, onTap, selWho, o = {}) {
  const st = cur(), cw = Math.floor((w - 16) / 3);
  cs.suspects.forEach((s, i) => {
    // fel anklagelse: kortet skakar i 0,3 s och får en röd ram som blinkar
    const sk = shake && shake.who === s.who ? G.t - shake.t : 9;
    const cx = x + 4 + i * (cw + 4) + (sk < 0.3 ? Math.round(Math.sin(sk * 70) * 2) : 0), on = selWho === s.who;
    const out = st.struck.includes(s.who) || Object.values(st.links).some((l) => l[s.who] === 0);
    panel(c, cx, y, cw, 74, on ? 'parch' : 'dark');
    const px = cx + ((cw - 48) >> 1);
    rect(c, px - 1, y + 4, 50, 50, PAL.night0); rect(c, px, y + 5, 48, 48, on ? PAL.teal3 : PAL.night1);
    const blink = (G.t * 0.6 + i * 1.3) % 3.4 < 0.12;
    portrait(c, s.who, blink ? 'blink' : o.expr?.(s.who) || 'neutral', px, y + 5);
    if (out) { c.save(); c.globalAlpha = 0.55; rect(c, px, y + 5, 48, 48, PAL.night1); c.restore(); icon(c, st.struck.includes(s.who) ? 'lupp' : 'cross', px + 30, y + 6); }
    text(c, firstName(s.who), cx + cw / 2, y + 58, { align: 'c', color: on ? PAL.night1 : PAL.parch0 });
    if (on) rect(c, cx + 6, y + 70, cw - 12, 1, PAL.red2);
    if (sk < 0.6 && Math.floor(sk * 10) % 2 === 0) { c.strokeStyle = PAL.red1; c.lineWidth = 2; c.strokeRect(cx + 1, y + 1, cw - 2, 72); }
    hit(cx, y, cw, 74, () => onTap(s, i));
  });
  return 78;
}
function drawSuspectsTab(c, x, y, w, h) {
  const st = cur();
  // guiden: visa ledtråden för någon som har något att säga om den, så att första förhöret ger en anteckning
  if (guide && guide.k === 'show' && !guide.sel) { guide.sel = 1; const j = cs.suspects.findIndex((q) => st.found.some((id) => q.react?.[id])); if (j >= 0) sel = j; }
  const s = cs.suspects[sel];
  y += 4;
  y += suspectCards(c, x, y, w, (q, i) => { sel = i; play('sida'); }, s.who);
  const bh = h - 82 - 4;
  panel(c, x + 4, y, w - 8, bh, 'parch');
  const ix = x + 12, iw = w - 24;
  text(c, CAST[s.who].name, ix, y + 7, { color: PAL.red3 });
  text(c, L(CAST[s.who].job), ix + iw, y + 7, { align: 'r', color: PAL.parch3 });
  let ty = y + 21;
  const n = para(c, '“' + L(s.says) + '”', ix, ty, iw, { color: PAL.night1 });
  ty += n * LINE + 5;
  rect(c, ix, ty, iw, 1, PAL.parch2); ty += 5;
  // det man vet om personen
  TRAITS.forEach((tr, i) => {
    const col = i % 2, row = i >> 1, tx = ix + col * Math.floor(iw / 2), yy = ty + row * LINE;
    const k = knows(s.who, tr);
    text(c, L(TRAIT_NAME[tr]) + ':', tx, yy, { color: PAL.parch4 });
    text(c, k ? L(TRAIT_VAL[CAST[s.who][tr]]) : '?', tx + textW(L(TRAIT_NAME[tr]) + ': '), yy, { color: k ? PAL.night1 : PAL.parch3 });
  });
  ty += 3 * LINE + 4;
  rect(c, ix, ty, iw, 1, PAL.parch2); ty += 5;
  const maxShow = hard() ? 1 : 2, left = maxShow - (st.shown[s.who]?.length || 0);
  text(c, L(['Show a clue', 'Visa en ledtråd']), ix, ty, { color: PAL.red3 });
  for (let i = 0; i < maxShow; i++) { rect(c, ix + iw - 8 - i * 9, ty + 1, 6, 6, PAL.night0); rect(c, ix + iw - 7 - i * 9, ty + 2, 4, 4, i < left ? PAL.gold2 : PAL.parch2); }
  ty += 12;
  if (!st.found.length) para(c, L(['Find a clue in the scene first.', 'Hitta en ledtråd i scenen först.']), ix, ty + 4, iw, { color: PAL.parch4 });
  st.found.forEach((id, i) => {
    const sx = ix + i * 30, shown = st.shown[s.who]?.includes(id);
    const down = hit(sx, ty, 28, 28, () => showClue(s, id));
    if (i === Math.max(0, st.found.findIndex((q) => s.react?.[q]))) GR.show = { x: sx, y: ty, w: 28, h: 28, fn: () => showClue(s, id), who: s.who };
    rect(c, sx, ty + (down ? 1 : 0), 28, 28, PAL.night0); rect(c, sx + 1, ty + 1 + (down ? 1 : 0), 26, 26, shown ? PAL.parch2 : PAL.white);
    item(c, cs.clues[id].spr, sx + 2, ty + 2 + (down ? 1 : 0));
    if (shown) icon(c, 'check', sx + 14, ty + 14);
  });
  // svaren hittills: det den misstänkte har sagt om ledtrådarna
  ty += 34;
  // svaret skrivs upp först när samtalet är slut, annars står det där innan den misstänkte har sagt det
  const said = (st.shown[s.who] || []).filter((id) => !(talking() && asking === s.who + ':' + id));
  if (said.length && ty + 30 < y + bh) {
    rect(c, ix, ty, iw, 1, PAL.parch2); ty += 5;
    text(c, L(['Answers', 'Svar']), ix, ty, { color: PAL.red3 }); ty += LINE + 2;
    for (const id of said) {
      const lines = wrap('“' + L(s.react?.[id] || s.shrug) + '”', iw - 30);
      const rows = Math.max(lines.length * LINE, 26);
      if (ty + rows > y + bh - 4) break;
      rect(c, ix, ty, 26, 26, PAL.parch3); rect(c, ix + 1, ty + 1, 24, 24, PAL.parch0);
      item(c, cs.clues[id].spr, ix + 1, ty + 1);
      lines.forEach((ln, i) => text(c, ln, ix + 30, ty + 2 + i * LINE, { color: PAL.parch4 }));
      ty += rows + 4;
    }
  } else if (!said.length && st.found.length && ty + 30 < y + bh) {
    para(c, st.hard ? L(['Hard mode: each suspect answers only one clue. Choose with care.', 'Svårt läge: varje misstänkt svarar bara på en ledtråd. Välj med omsorg.']) : cs.hard ? L(['At the Market each suspect answers only one clue. Choose with care.', 'På Marknaden svarar varje misstänkt bara på en ledtråd. Välj med omsorg.']) : L(['Each suspect answers two clues. Their answers reveal traits for your notebook.', 'Varje misstänkt svarar på två ledtrådar. Svaren avslöjar kännetecken till din anteckningsbok.']), ix, ty, iw, { color: PAL.parch3 });
  }
}

// ---------- tavlan ----------
function pxLine(c, x0, y0, x1, y1, col) {
  x0 = Math.round(x0); y0 = Math.round(y0); x1 = Math.round(x1); y1 = Math.round(y1);
  const dx = Math.abs(x1 - x0), dy = -Math.abs(y1 - y0), sx = x0 < x1 ? 1 : -1, sy = y0 < y1 ? 1 : -1;
  let e = dx + dy; c.fillStyle = col;
  for (let n = 0; n < 600; n++) { c.fillRect(x0, y0, 1, 1); if (x0 === x1 && y0 === y1) break; const e2 = 2 * e; if (e2 >= dy) { e += dy; x0 += sx; } if (e2 <= dx) { e += dx; y0 += sy; } }
}
function link(id, s) {
  const st = cur(), f = fits(cs, id, s.who), cl = cs.clues[id], n = firstName(s.who);
  if (f === null) { play('fel'); info = { title: L(cl.name), body: L(['This says nothing about {0}. The pin will not hold.', 'Det här säger ingenting om {0}. Nålen fäster inte.'], n) }; return; }
  const had = st.links[id]?.[s.who] != null;
  (st.links[id] ||= {})[s.who] = f;
  lastThread = { id, who: s.who, t: G.t }; threadT[id + ':' + s.who] = G.t;
  if (cl.trait) learn(s.who, cl.trait);
  if (f === 1) { play('nal'); play('trad', 0.7); info = { title: L(['It fits {0}', 'Det passar på {0}'], n), body: L(cl.note), good: true }; } else {
    // en tråd som guiden ber om räknas inte som felsteg, annars kan första fallet aldrig bli felfritt
    play('motsagelse'); if (!had && !guide) st.miss++;
    info = { title: L(['Contradiction!', 'Motsägelse!']), body: L(whyNot(cs, id, s.who)), bad: true };
  }
  persist();
}
function drawBoardTab(c, x, y, w, h, dt) {
  const st = cur();
  const GP = guide ? guidePair() : null;
  boardT += dt;
  // guiden väljer ledtrådskortet själv, så att spelaren bara behöver trycka på den misstänkte
  if (GP && !pick && !Object.keys(st.links).length) pick = { id: GP.id };
  fillPat(c, 'cork', x, y, w, h);
  rect(c, x, y, w, 3, PAL.wood4); rect(c, x, y + h - 3, w, 3, PAL.wood4); rect(c, x, y, 3, h, PAL.wood4); rect(c, x + w - 3, y, 3, h, PAL.wood4);
  const cw = Math.floor((w - 20) / 3), py = y + 10;
  const anchors = {};
  cs.suspects.forEach((s, i) => {
    const cx = x + 6 + i * (cw + 4), px = cx + ((cw - 48) >> 1);
    const out = st.struck.includes(s.who) || Object.values(st.links).some((l) => l[s.who] === 0);
    // fotografi med vit kant, lite snett
    rect(c, px - 3, py + 1, 54, 66, 'rgba(10,9,20,0.4)'); rect(c, px - 4, py - 1, 54, 66, PAL.white); rect(c, px - 1, py + 2, 48, 48, PAL.night2);
    portrait(c, s.who, out ? 'happy' : s.who === pick?.hover ? 'nervous' : 'neutral', px - 1, py + 2);
    text(c, firstName(s.who), px + 23, py + 53, { align: 'c', color: PAL.night1 });
    rect(c, px + 21, py - 3, 4, 4, PAL.red3); rect(c, px + 22, py - 3, 2, 2, PAL.red1);
    if (out) { pxLine(c, px + 2, py + 5, px + 44, py + 47, PAL.red2); pxLine(c, px + 3, py + 5, px + 45, py + 47, PAL.red2); pxLine(c, px + 44, py + 5, px + 2, py + 47, PAL.red2); pxLine(c, px + 45, py + 5, px + 3, py + 47, PAL.red2); }
    anchors[s.who] = { x: px + 23, y: py + 64 };
    if (GP && GP.who === s.who) GR.pin = { x: px - 4, y: py - 1, w: 54, h: 66, fn: () => { if (pick) link(pick.id, s); }, who: s.who };
    hit(px - 4, py - 1, 54, 66, () => { if (pick) link(pick.id, s); else { info = { title: firstName(s.who), body: L(['Choose a clue below first, then a suspect.', 'Välj först en ledtråd här nedanför, sedan en misstänkt.']) }; } }, { quiet: true });
  });
  // ledtrådskorten
  const ids = st.found, n = Math.max(1, ids.length), cardW = Math.min(36, Math.floor((w - 12) / n)), cy = y + Math.max(118, Math.min(h - 100, 150));
  const startX = x + Math.round((w - n * cardW) / 2);
  const cardPos = {};
  ids.forEach((id, i) => { cardPos[id] = { x: startX + i * cardW + (cardW >> 1), y: cy + ((i % 2) * 6) }; });
  // trådarna
  for (const [id, m] of Object.entries(st.links)) for (const [who, f] of Object.entries(m)) {
    const a = cardPos[id], b = anchors[who];
    if (!a || !b) continue;
    const fresh = lastThread && lastThread.id === id && lastThread.who === who ? Math.min(1, (G.t - lastThread.t) * 4) : 1;
    const ex = a.x + (b.x - a.x) * fresh, ey = a.y + (b.y - a.y) * fresh;
    // en röd tråd blinkar i 1,5 s när den fästs och lyser sedan stilla
    const age = G.t - (threadT[id + ':' + who] ?? -9), col = f ? PAL.gold2 : (age < 1.5 && Math.floor(age * 6) % 2 ? PAL.red1 : PAL.red2);
    // när ett kort är valt tonas de andra kortens trådar ned, så att nystanet går att läsa
    const dim = pick && pick.id !== id;
    if (dim) { c.save(); c.globalAlpha = 0.22; }
    pxLine(c, a.x + 1, a.y + 1, ex + 1, ey + 1, 'rgba(10,9,20,0.5)'); pxLine(c, a.x, a.y, ex, ey, col);
    if (dim) c.restore();
    if (!f && !dim && age < 1.5) glow(c, (a.x + b.x) / 2, (a.y + b.y) / 2, 10, '#e06a4f', 0.8);
  }
  ids.forEach((id) => {
    const p = cardPos[id], on = pick?.id === id, yy = p.y + (on ? -3 : 0);
    rect(c, p.x - 13, yy + 2, 28, 30, 'rgba(10,9,20,0.4)');
    rect(c, p.x - 14, yy, 28, 30, on ? PAL.gold1 : PAL.parch0); rect(c, p.x - 13, yy + 1, 26, 28, on ? PAL.white : PAL.parch0);
    item(c, cs.clues[id].spr, p.x - 12, yy + 4);
    rect(c, p.x - 2, yy - 2, 4, 4, PAL.teal3); rect(c, p.x - 1, yy - 2, 2, 2, PAL.teal0);
    hit(p.x - 14, yy, 28, 32, () => { pick = on ? null : { id }; play('sida'); if (!on) info = { title: L(cs.clues[id].name), body: L(cs.clues[id].note) + ' ' + L(['Who does it point to?', 'Vem pekar det på?']) }; }, { quiet: true });
  });
  if (!ids.length) para(c, L(['The board is empty. Find clues in the scene first.', 'Tavlan är tom. Hitta ledtrådar i scenen först.']), x + 12, cy, w - 24, { color: PAL.night0, align: 'c' });
  // lappen med förklaringen
  const by = cy + 46, bh = Math.max(48, h - (by - y) - 8);
  panel(c, x + 8, by, w - 16, bh, 'parch');
  const tip = info || { title: L(['The board', 'Tavlan']), body: L(['Pick a clue, then the suspect it points to. A gold thread fits. A red thread is a contradiction.', 'Välj en ledtråd och sedan den misstänkte den pekar på. Guldtråd passar. Röd tråd är en motsägelse.']) };
  text(c, tip.title, x + 15, by + 6, { color: tip.bad ? PAL.red2 : tip.good ? PAL.gold4 : PAL.red3 });
  para(c, tip.body, x + 15, by + 19, w - 30, { color: PAL.night1 });
  // trådarna hittills, som en lista på lappen
  let ly = by + 19 + wrap(tip.body, w - 30).length * LINE + 5;
  const rows = [];
  for (const id of st.found) for (const s of cs.suspects) { const f = st.links[id]?.[s.who]; if (f != null) rows.push([id, s.who, f]); }
  if (rows.length && ly + 14 < by + bh) {
    rect(c, x + 15, ly, w - 30, 1, PAL.parch2); ly += 5;
    for (const [id, who, f] of rows) {
      if (ly + LINE > by + bh - 4) break;
      rect(c, x + 16, ly + 3, 5, 2, f ? PAL.gold3 : PAL.red2);
      text(c, `${L(cs.clues[id].name)} → ${firstName(who)}`, x + 25, ly, { color: f ? PAL.night1 : PAL.parch4 });
      text(c, f ? '✓' : '✗', x + w - 22, ly, { color: f ? PAL.teal2 : PAL.red2 });
      ly += LINE;
    }
  }
  // kört fast i två minuter: Blot erbjuder en lupp (en gång per fall)
  if (boardT > 120 && !offered && !talking() && !G.modal) { offered = true; G.show('lupp', { stuck: true }); }
}

// ---------- anklaga ----------
function accuse() {
  const st = cur(), s = cs.suspects.find((q) => q.who === acc.who);
  play('anklaga');
  const right = acc.who === cs.culprit, bad = acc.clues.find((id) => fits(cs, id, acc.who) !== 1);
  if (right && !bad) {
    st.phase = 'confess'; persist(); music('forhor');
    talk([['you', L(['It was you, {0}. {1} and {2} leave no doubt.', 'Det var du, {0}. {1} och {2} lämnar inga tvivel.'], firstName(acc.who), L(cs.clues[acc.clues[0]].name), L(cs.clues[acc.clues[1]].name).toLowerCase()), 'happy'], ...cs.confess], finish);
    return;
  }
  shake = { who: acc.who, t: G.t };
  if (right) { st.miss++; persist(); accNote = L(['✗ {0} proves nothing against {1}.', '✗ {0} bevisar inget mot {1}.'], L(cs.clues[bad].name), firstName(acc.who)); G.st8('anklaga_svagt'); talk([[acc.who, L(['Ha! {0} proves nothing against me. Is that all you have?', 'Ha! {0} bevisar ingenting mot mig. Är det allt du har?'], L(cs.clues[bad].name)), 'nervous'], ['you', L(['The instinct may be right, but the proof does not hold. I need two clues that truly point at this person.', 'Känslan kan stämma, men bevisen håller inte. Jag behöver två ledtrådar som verkligen pekar på den här personen.'])]], () => play('miss')); return; }
  st.wrong++; persist(); G.st8('anklaga_fel');
  // säg varför: helst en av de valda ledtrådarna som motsäger personen, annars någon annan man har hittat
  const emot = acc.clues.find((id) => fits(cs, id, acc.who) === 0) || st.found.find((id) => fits(cs, id, acc.who) === 0);
  const varfor = emot ? whyNot(cs, emot, acc.who) : ['Nothing I have found points at this person. I need more clues.', 'Inget jag har hittat pekar på den här personen. Jag behöver fler ledtrådar.'];
  accNote = varfor;
  const forsta = st.wrong === 1;
  talk([[acc.who, s.who && L(['Me? Certainly not! Look again, porter.', 'Jag? Verkligen inte! Titta en gång till, portier.']), 'shock'], ['you', varfor]], () => { play('miss'); acc = { who: null, clues: [] }; if (forsta) say1(L(['A wrong accusation costs a star.', 'En fel anklagelse kostar en stjärna.']), 'bad'); });
}
function drawAccuseTab(c, x, y, w, h) {
  const st = cur();
  y += 4;
  text(c, L(['Who did it?', 'Vem gjorde det?']), x + w / 2, y + 2, { align: 'c', color: PAL.gold1 });
  y += 14;
  y += suspectCards(c, x, y, w, (s) => { acc.who = acc.who === s.who ? null : s.who; accNote = null; play('nal'); }, acc.who, { expr: (who) => (acc.who === who ? 'nervous' : null) });
  const bh = h - 14 - 82 - 4;
  panel(c, x + 4, y, w - 8, bh, 'parch');
  const ix = x + 12, iw = w - 24;
  text(c, L(['Prove it with two clues', 'Bevisa det med två ledtrådar']), ix, y + 7, { color: PAL.red3 });
  const ty = y + 20;
  st.found.forEach((id, i) => {
    const sx = ix + i * 30, on = acc.clues.includes(id);
    const down = hit(sx, ty, 28, 28, () => { if (on) acc.clues = acc.clues.filter((q) => q !== id); else { if (acc.clues.length >= 2) acc.clues.shift(); acc.clues.push(id); } play('nal'); }, { quiet: true });
    rect(c, sx, ty + (down ? 1 : 0), 28, 28, on ? PAL.red2 : PAL.night0); rect(c, sx + 1, ty + 1 + (down ? 1 : 0), 26, 26, on ? PAL.gold0 : PAL.white);
    item(c, cs.clues[id].spr, sx + 2, ty + 2 + (down ? 1 : 0));
  });
  let sy = ty + 34;
  const ready = acc.who && acc.clues.length === 2;
  const line = acc.who
    ? L(['I accuse {0}', 'Jag anklagar {0}'], firstName(acc.who)) + (acc.clues.length ? L([', because of {0}', ', på grund av {0}'], acc.clues.map((id) => L(cs.clues[id].name).toLowerCase()).join(L([' and ', ' och ']))) : '') + (ready ? '.' : ' …')
    : L(['Choose a suspect above.', 'Välj en misstänkt här ovanför.']);
  sy += para(c, line, ix, sy, iw, { color: PAL.night1 }) * LINE + 6;
  if (st.found.length < 2) sy += para(c, L(['You need at least two clues from the scene.', 'Du behöver minst två ledtrådar från scenen.']), ix, sy, iw, { color: PAL.parch4 }) * LINE + 4;
  // varför den förra anklagelsen inte höll (står kvar tills man väljer en ny misstänkt)
  if (accNote && sy + 2 * LINE < y + bh - 36) { const ls = wrap(L(accNote), iw - 8); rect(c, ix - 2, sy - 2, iw + 4, ls.length * LINE + 5, PAL.red2); rect(c, ix - 1, sy - 1, iw + 2, ls.length * LINE + 3, PAL.parch0); ls.forEach((ln, i) => text(c, ln, ix + 3, sy + 1 + i * LINE, { color: PAL.red3 })); }
  button(c, x + 16, y + bh - 33, w - 32, 27, L(['Accuse!', 'Anklaga!']), accuse, { kind: 'red', icon: 'accuse', disabled: !ready });
}

// ---------- upplösning och resultat ----------
function finish() {
  const st = cur(), daily = !!cs.daily, prac = !!cs.practice;
  // övningsfall (1.2): sparas inte bland fallen. Dagens första ger några rangpoäng, resten är bara övning
  if (prac && S.prac?.day !== today()) S.prac = { day: today(), n: 0, k: S.prac?.k | 0 };
  const hadBefore = prac ? (S.prac.n > 0 ? { stars: 3 } : null) : daily ? S.daily[cs.daily] : S.solved[cs.id];
  let stars = 3 - Math.min(2, st.wrong) - (st.hints > 0 ? 1 : 0) - (st.miss >= 3 ? 1 : 0);
  stars = Math.max(1, stars);
  const perfect = stars === 3 && st.miss === 0 && st.hints === 0;
  const rec = { stars, perfect, hints: st.hints, miss: st.miss, wrong: st.wrong, clues: st.found.length, t: Date.now(), sec: Math.round((Date.now() - st.t0) / 1000) };
  if (st.hard) rec.hard = 1;
  const res = { ...rec, daily, prac, first: !hadBefore, rp: 0, parts: [], rp0: S.rp };
  markDay();
  if (!hadBefore) {
    res.parts.push(prac ? [L(['Practice case', 'Övningsfall']), stars * 3] : [L(['Case solved', 'Fallet löst']), stars * 10]);
    if (perfect && !prac) res.parts.push([L(['Flawless', 'Felfritt']), 5]);
    if (st.hard) res.parts.push([L(['Hard mode', 'Svårt läge']), 5]);
    if (daily && cs.daily === today()) {
      const sk = bumpStreak(); res.streak = sk;
      if (sk.n > 1) res.parts.push([L(['{0} days in a row', '{0} dagar i rad'], sk.n), Math.min(10, sk.n)]);
    }
    res.rp = res.parts.reduce((a, p) => a + p[1], 0);
    if (prac) { /* sparas inte */ } else if (daily) S.daily[cs.daily] = rec; else S.solved[cs.id] = rec;
    res.rankUp = addRP(res.rp);
    if (!daily && cs.trophy) res.trophy = cs.trophy;
  } else if (!daily && !prac && stars > (hadBefore.stars || 0)) { S.solved[cs.id] = { ...hadBefore, ...rec }; }
  if (prac) S.prac.n++;
  S.cur = null; S.happy = (S.happy | 0) + 1;
  const firstWin = !S.seen.firstCase;
  S.seen.firstCase = 1;
  persist();
  result = { ...res, t: G.t, firstWin };
  G.st8(firstWin ? 'forsta_vinst' : daily ? 'dagsfall_lost' : 'fall_lost'); G.st8('lost_' + (prac ? 'ovning' : daily ? 'dag' : cs.id)); G.st8('stjarnor_' + stars); if (st.hard) G.st8('svart_lost');
  if (cs.id === 'l1') G.st8('intro_klar');
  if (cs.id === 'l8' && res.first) G.st8('lykt_klar');
  play('lost'); music(null);
  G.onSolved?.(cs, result);
}
function drawResult(c, x, y, w, h) {
  const a = G.t - result.t;
  fillPat(c, 'night', 0, 0, V.W, V.H);
  drawScene(c, cs.scene, x, y, w, G.t);
  rect(c, x, y, w, 136, 'rgba(18,17,31,0.55)');
  // sigillet slår ner
  const sy = y + 30, drop = Math.max(0, 1 - a * 5);
  const sx = x + w / 2 - 16;
  if (a > 0.2 && a < 0.26 && !result.stamped) { result.stamped = true; play('sigill'); }
  drawSeal(c, sx, sy - drop * 30, result.perfect);
  text(c, L(['CASE CLOSED', 'FALLET LÖST']), x + w / 2, y + 74, { align: 'c', color: PAL.gold1, scale: 2, outline: PAL.night0 });
  text(c, L(cs.title), x + w / 2, y + 100, { align: 'c', color: PAL.parch0, outline: PAL.night0 });
  // stjärnorna landar en i taget med en liten studs
  for (let i = 0; i < 3; i++) { const b = a - (0.5 + i * 0.25); if (b > 0) text(c, i < result.stars ? '★' : '☆', x + w / 2 - 30 + i * 22, y + 116 + (b < 0.1 ? -Math.round((1 - b / 0.1) * 9) : b < 0.17 ? 2 : b < 0.24 ? -1 : 0), { color: i < result.stars ? PAL.gold2 : PAL.fog1, scale: 2, outline: PAL.night0 }); }
  let py = y + 144;
  panel(c, x + 6, py, w - 12, h - 150 - 35, 'parch');
  const ix = x + 16, iw = w - 32;
  py += 8;
  text(c, L(['{0} clues · {1} hints · {2} missteps', '{0} ledtrådar · {1} tips · {2} felsteg'], result.clues, result.hints, result.miss), x + w / 2, py, { align: 'c', color: PAL.parch4 });
  py += 15;
  if (result.first) {
    // poängraderna skrivs ut en i taget, summan räknas upp och stapeln visar vägen till nästa rang
    const t0 = 1.3, n0 = result.parts.length, tSum = t0 + n0 * 0.22, kSum = Math.max(0, Math.min(1, (a - tSum) / 0.6));
    result.parts.forEach(([label, n], i) => { if (a > t0 + i * 0.22) { if ((result.rows | 0) <= i) { result.rows = i + 1; play('tick'); } text(c, label, ix, py, { color: PAL.night1 }); text(c, '+' + n, ix + iw, py, { align: 'r', color: PAL.teal2 }); } py += LINE; });
    rect(c, ix, py, iw, 1, PAL.parch2); py += 3;
    text(c, L(['Rank points', 'Rangpoäng']), ix, py, { color: PAL.red3 }); text(c, '+' + Math.round(result.rp * kSum), ix + iw, py, { align: 'r', color: PAL.red3 }); py += LINE + 1;
    { const nx = nextRank(), from = nx ? nx.from : 0, at = nx ? nx.at : 1, f0 = nx && !result.rankUp ? (result.rp0 - from) / (at - from) : 0, f1 = nx ? (S.rp - from) / (at - from) : 1, f = Math.max(0, Math.min(1, f0 + (f1 - f0) * kSum));
      rect(c, ix, py, iw, 5, PAL.night0); rect(c, ix + 1, py + 1, iw - 2, 3, PAL.parch2); rect(c, ix + 1, py + 1, Math.round((iw - 2) * f), 3, PAL.gold2); py += 7;
      text(c, nx ? L(['{0} p to {1}', '{0} p till {1}'], nx.need, rankName(nx.i)) : L(['Top rank reached', 'Högsta rangen nådd']), ix + iw, py, { align: 'r', color: PAL.parch4 }); py += LINE + 3; }
    if (result.trophy) { item(c, result.trophy, ix, py); para(c, L(['New for the office: {0}', 'Nytt till kontoret: {0}'], L(cs.trophyName)), ix + 20, py + 3, iw - 20, { color: PAL.night1 }); py += 20; }
    if (result.streak?.froze) { icon(c, 'freeze', ix, py - 3); para(c, L(['Your weekly freeze saved the streak!', 'Veckans frysskydd räddade sviten!']), ix + 20, py + 1, iw - 20, { color: PAL.blue2 }); py += 16; }
  } else para(c, L(['Solved again, just for practice. No new rank points.', 'Löst igen, bara för övnings skull. Inga nya rangpoäng.']), ix, py, iw, { color: PAL.night1 });
  // vad stjärnorna gavs för: tre rader, en per stjärna, och vad ett felsteg är
  const by0 = y + h - 31 - 12;
  if (by0 - py > 4 * LINE + 8) {
    rect(c, ix, py, iw, 1, PAL.parch2); py += 4;
    const rader = [[!result.wrong, ['Right at the first accusation', 'Rätt vid första anklagelsen']], [!result.hints, ['No magnifier used', 'Ingen lupp använd']], [result.miss < 3, ['Fewer than 3 missteps', 'Färre än 3 felsteg']]];
    for (const [ok, tx] of rader) { text(c, ok ? '★' : '☆', ix, py, { color: ok ? PAL.gold3 : PAL.parch3 }); text(c, L(tx), ix + 11, py, { color: ok ? PAL.night1 : PAL.parch4 }); py += LINE; }
    { const m = Math.floor(result.sec / 60), s2 = String(result.sec % 60).padStart(2, '0'); if (result.sec > 0 && result.sec < 3600) text(c, `${m}:${s2}`, ix + iw, py - 3 * LINE, { align: 'r', color: PAL.parch4 }); }
    py += para(c, L(['Missteps: red threads and proof that does not hold.', 'Felsteg: röda trådar och bevis som inte håller.']), ix, py, iw, { color: PAL.parch3 }) * LINE + 2;
  }
  // den skyldige, sist på bladet
  if (by0 - py > 64) {
    py += 4; rect(c, ix, py, iw, 1, PAL.parch2); py += 6;
    rect(c, ix - 1, py - 1, 50, 50, PAL.night0); rect(c, ix, py, 48, 48, PAL.night2);
    portrait(c, cs.culprit, a % 4 < 2 ? 'nervous' : 'happy', ix, py);
    text(c, L(['It was {0}', 'Det var {0}'], CAST[cs.culprit].name), ix + 56, py + 2, { color: PAL.red3 });
    const last = cs.confess?.filter((l) => l[0] === cs.culprit).pop();
    if (last) { const ls = wrap('“' + L(last[1]) + '”', iw - 56).slice(0, Math.max(1, Math.floor((by0 - py - 16) / LINE))); ls.forEach((ln, i) => text(c, ln, ix + 56, py + 15 + i * LINE, { color: PAL.parch4 })); }
  }
  // knapparna: dela (alla fall), nästa fall i mappen eller ett övningsfall, och hem. 27 enheter höga = 45 punkter
  const by = y + h - 30;
  const leave = (then) => { const r = result; result = null; G.talkTop = null; music('meny'); ambience('amb_natt'); G.go('home'); G.after = then || null; G.afterResult?.(cs, r); if (!G.modal && G.after) { const f = G.after; G.after = null; f(); } };
  const nx = !cs.daily && !cs.practice ? nextIn(cs.district) : null, next = nx && !caseLocked(nx) ? nx : null, more = (cs.daily || cs.practice) && !!G.practice;
  let bx = x + 8, bw = w - 16;
  button(c, bx, by, 30, 27, '', () => G.share?.(cs, result), { kind: 'teal', icon: 'share' }); bx += 34; bw -= 34;
  if (next || more) {
    const hw = Math.max(48, textW(L(['Home', 'Hem'])) + 16);
    button(c, bx, by, bw - hw - 4, 27, next ? L(['Next case', 'Nästa fall']) : L(['One more case', 'Ett fall till']), () => leave(() => { if (next) { G.st8('nasta_fall'); G.openCase?.(next); } else G.practice?.('resultat'); }), { kind: 'gold', icon: !next && G.practiceLeft?.() === 0 ? 'lock' : 'door' });
    button(c, bx + bw - hw, by, hw, 27, L(['Home', 'Hem']), () => leave(), { kind: 'parch' });
  } else button(c, bx, by, bw, 27, L(['Continue', 'Fortsätt']), () => leave(), { kind: 'gold' });
}
export function drawSeal(c, x, y, gold) {
  const src = img(assets.ui[gold ? 'seal_gold' : 'seal']);
  if (src) { c.drawImage(src, Math.round(x), Math.round(y)); return; }
  const a = gold ? PAL.gold2 : PAL.red2, b = gold ? PAL.gold4 : PAL.red3;
  rect(c, x + 6, y + 2, 20, 28, b); rect(c, x + 2, y + 6, 28, 20, b); rect(c, x + 7, y + 4, 18, 24, a); rect(c, x + 4, y + 7, 24, 18, a);
  rect(c, x + 15, y + 9, 2, 14, PAL.white); rect(c, x + 12, y + 11, 8, 2, PAL.white);
}

// ---------- luppen (tips) ----------
export function useLupp(kind) {
  const st = cur();
  if (!cs || !st || S.lupps < 1) return false;
  if (kind === 'clue') {
    const o = cs.objects.find((q) => q.clue && !found(q.clue));
    if (!o) return false;
    st.hintAt = o.at; tab = 'scene';
    info = { title: L(['Blot purrs', 'Blot spinner']), body: L(['The magnifier glints over something you missed. Look where the gold frame is.', 'Luppen glimmar över något du missat. Titta där guldramen är.']) };
  } else {
    const inn = cs.suspects.filter((s) => s.who !== cs.culprit && !st.struck.includes(s.who) && !Object.values(st.links).some((l) => l[s.who] === 0));
    if (!inn.length) return false;
    st.struck.push(inn[0].who);
    info = { title: L(['Blot sniffs', 'Blot nosar']), body: L(['Through the magnifier it is plain: {0} had nothing to do with it.', 'Genom luppen syns det tydligt: {0} hade ingenting med saken att göra.'], firstName(inn[0].who)) };
  }
  S.lupps--; st.hints++; persist(); play('lupp'); G.st8('lupp_' + (kind === 'clue' ? 'ledtrad' : 'stryk')); if (S.lupps === 0) G.st8('luppar_slut');
  return true;
}
export const luppChoices = () => {
  const st = cur();
  if (!cs || !st) return { clue: false, suspect: false };
  return { clue: cs.objects.some((q) => q.clue && !found(q.clue)), suspect: cs.suspects.some((s) => s.who !== cs.culprit && !st.struck.includes(s.who) && !Object.values(st.links).some((l) => l[s.who] === 0)) };
};

// ---------- hela skärmen ----------
const TABS = [['scene', ['Scene', 'Scen']], ['suspects', ['Suspects', 'Förhör']], ['board', ['Board', 'Tavlan']], ['accuse', ['Accuse', 'Anklaga']]];
export function drawCase(c, dt) {
  if (!cs || (!S.cur && !result)) { G.go('home'); return; }
  const x = V.cx, w = V.cw, top = V.top;
  fillPat(c, 'night', 0, 0, V.W, V.H);
  if (result) { drawResult(c, x, top + 4, w, V.H - top - V.bot - 8); return; }
  const st = cur();
  // huvudraden
  iconButton(c, x + 4, top + 2, 'back', () => G.show('pause'), { size: 20 });
  const label = (cs.practice ? L(['Practice case', 'Övningsfall']) : cs.daily ? L(['Daily case {0}', 'Dagens fall {0}'], cs.n) : L(['Case {0}', 'Fall {0}'], cs.n)) + (st.hard ? ' · ' + L(['Hard mode', 'Svårt läge']) : '');
  text(c, label, x + 30, top + 2, { color: PAL.fog2 });
  text(c, L(cs.title), x + 30, top + 13, { color: PAL.gold1 });
  iconButton(c, x + w - 26, top + 2, 'lupp', () => G.show('lupp'), { size: 20, badge: S.lupps });
  const y0 = top + 26, tabH = 30, h = V.H - V.bot - tabH - y0;
  G.talkTop = tab === 'scene' ? y0 + 136 + 34 : null;
  if (st.phase === 'intro' || st.phase === 'confess') {
    drawScene(c, cs.scene, x, y0, w, G.t);
    rect(c, x, y0 + 136, w, 2, PAL.night0);
    if (st.phase === 'confess' && !talking()) finish();
    return;
  }
  if (tab === 'scene') drawSceneTab(c, x, y0, w, h);
  else if (tab === 'suspects') drawSuspectsTab(c, x, y0, w, h);
  else if (tab === 'board') drawBoardTab(c, x, y0, w, h, dt);
  else drawAccuseTab(c, x, y0, w, h);
  // flikbyte: en kort toning över innehållet
  { const k = (G.t - tabT) / 0.1; if (k < 1) rect(c, x, y0, w, h, `rgba(18,17,31,${(0.6 * (1 - k)).toFixed(3)})`); }
  // flikraden
  const ty = V.H - V.bot - tabH, tw = Math.floor(w / 4);
  rect(c, 0, ty, V.W, tabH + V.bot, PAL.night0); rect(c, 0, ty, V.W, 1, PAL.night3);
  TABS.forEach(([id, name], i) => {
    const tx = x + i * tw, on = tab === id;
    if (on) { rect(c, tx + 2, ty + 1, tw - 4, tabH - 2, PAL.night2); rect(c, tx + 2, ty + 1, tw - 4, 2, PAL.gold2); }
    icon(c, id, tx + (tw >> 1) - 8, ty + 3);
    text(c, L(name), tx + (tw >> 1), ty + 19, { align: 'c', color: on ? PAL.gold1 : PAL.fog1 });
    const dot = (id === 'suspects' && st.found.length > 0 && !Object.keys(st.shown).length) || (id === 'board' && st.found.length >= 2 && !Object.keys(st.links).length) || (id === 'accuse' && Object.values(st.links).some((l) => Object.values(l).includes(1)) && Object.values(st.links).some((l) => Object.values(l).includes(0)));
    if (dot && !on) { rect(c, tx + (tw >> 1) + 6, ty + 3, 5, 5, PAL.night0); rect(c, tx + (tw >> 1) + 7, ty + 4, 3, 3, PAL.red1); }
    const go = () => { if (tab !== id) { tab = id; info = null; pick = null; boardT = 0; tabT = G.t; play('sida'); } };
    GR['tab_' + id] = { x: tx, y: ty, w: tw, h: tabH, fn: go };
    hit(tx, ty, tw, tabH + V.bot, go, { quiet: true });
  });
  if (guide) drawGuide(c);
  for (const k in GR) delete GR[k];
}
// ---------- guiden: sex steg i första fallet. Spelaren trycker på det som pekas ut för att komma vidare ----------
let guide = null;
const GR = {};   // ytorna som guiden kan peka på, anmälda av flikarna varje bildruta
export const guideOn = () => !!guide;
export function endGuide(skipped) { if (!guide) return; guide = null; S.seen.guide = 1; persist(); G.st8(skipped ? 'guide_hoppad' : 'guide_klar'); }
// ett par (ledtråd, misstänkt) som ger en röd tråd, så att guiden kan visa en motsägelse
function guidePair() {
  const st = cur();
  for (const want of [0, 1]) for (const id of st.found) for (const s of cs.suspects) if (fits(cs, id, s.who) === want) return { id, who: s.who };
  return null;
}
const GSTEPS = [
  { k: 'find', at: 'find', done: (st) => st.found.length > 0, txt: () => ['Tap the thing that glimmers in gold.', 'Tryck på det som glimmar i guld.'] },
  { k: 'suspects', at: 'tab_suspects', done: () => tab !== 'scene', txt: () => ['A clue! Now tap Suspects.', 'En ledtråd! Tryck nu på Förhör.'] },
  { k: 'show', at: 'show', done: (st) => Object.keys(st.shown).length > 0, txt: () => ['Tap the clue to show it to {0}.', 'Tryck på ledtråden för att visa den för {0}.'], arg: () => firstName(GR.show?.who || cs.suspects[sel].who) },
  { k: 'board', at: 'tab_board', done: () => tab === 'board' || tab === 'accuse', txt: () => ['Answers go in your notebook. Now tap Board.', 'Svaren hamnar i anteckningsboken. Tryck nu på Tavlan.'] },
  { k: 'pin', at: 'pin', done: (st) => Object.keys(st.links).length > 0, txt: () => ['The clue card is picked. Tap {0} to pin a thread.', 'Ledtrådskortet är valt. Tryck på {0} för att fästa en tråd.'], arg: () => firstName(GR.pin?.who || cs.suspects[0].who) },
  { k: 'scene', at: 'tab_scene', done: () => tab === 'scene', txt: () => ['Gold thread fits, red thread rules out. Tap Scene and find the rest. Accuse when one suspect is left.', 'Guldtråd passar, röd tråd utesluter. Tryck på Scen och hitta resten. Anklaga när en misstänkt återstår.'] },
];
function drawGuide(c) {
  if (talking() || G.modal) return;
  const st = cur();
  while (guide.i < GSTEPS.length && GSTEPS[guide.i].done(st)) { guide.i++; G.st8('guide_' + guide.i); }
  // sista steget lämnar spelaren i scenen, där resten av ledtrådarna finns
  if (guide.i >= GSTEPS.length) { endGuide(false); info = { title: L(['Look around', 'Se dig omkring']), body: L(['Find the other clues, rule out two suspects and accuse with two clues that fit. Good luck, porter!', 'Hitta de andra ledtrådarna, uteslut två misstänkta och anklaga med två ledtrådar som passar. Lycka till, portier!']) }; return; }
  const g = GSTEPS[guide.i], r = g.at ? GR[g.at] : null, dim = 'rgba(12,11,24,0.66)';
  guide.r = r ? { x: r.x, y: r.y, w: r.w, h: r.h } : null; guide.k = g.k;
  if (g.at && !r) return;   // ytan finns inte i den här bildrutan (t.ex. mitt i ett flikbyte)
  const lines = wrap(L(g.txt(), g.arg ? g.arg() : ''), V.cw - 44), ph = lines.length * LINE + 30, pw = V.cw - 24, px = V.cx + 12;
  let py;
  if (r) {
    // allt utom det utpekade tonas ned och tar inte emot tryck
    rect(c, 0, 0, V.W, r.y, dim); rect(c, 0, r.y + r.h, V.W, V.H - r.y - r.h, dim); rect(c, 0, r.y, r.x, r.h, dim); rect(c, r.x + r.w, r.y, V.W - r.x - r.w, r.h, dim);
    block(); hit(0, 0, V.W, V.H, null, { quiet: true });
    hit(r.x, r.y, r.w, r.h, r.fn);
    const pu = 1 + Math.round(Math.abs(Math.sin(G.t * 4)) * 2);
    c.strokeStyle = PAL.gold1; c.lineWidth = 1; c.strokeRect(Math.round(r.x - pu) + 0.5, Math.round(r.y - pu) + 0.5, Math.round(r.w + pu * 2) - 1, Math.round(r.h + pu * 2) - 1);
    glow(c, r.x + r.w / 2, r.y + r.h / 2, Math.max(r.w, r.h) * 0.8, '#f2b134', 0.9);
    const below = r.y + r.h / 2 < V.H / 2, bob = Math.round(Math.sin(G.t * 6) * 2), ax = Math.round(r.x + r.w / 2);
    py = below ? Math.min(V.H - V.bot - ph - 6, r.y + r.h + 20) : Math.max(V.top + 28, r.y - ph - 20);
    // pilen mot ytan
    for (let i = 0; i < 5; i++) rect(c, ax - i, (below ? r.y + r.h + 4 + i : r.y - 5 - i) + bob, i * 2 + 1, 1, PAL.gold1);
  } else {
    rect(c, 0, 0, V.W, V.H, dim); block(); hit(0, 0, V.W, V.H, null, { quiet: true });
    py = Math.round(V.H / 2 - ph / 2);
  }
  panel(c, px, py, pw, ph + (r ? 0 : 26), 'parch');
  text(c, L(['Guide {0}/{1}', 'Guide {0}/{1}'], guide.i + 1, GSTEPS.length), px + 8, py + 6, { color: PAL.red3 });
  lines.forEach((ln, i) => text(c, ln, px + 8, py + 19 + i * LINE, { color: PAL.night1 }));
  if (r) { const sk = L(['Skip', 'Hoppa över']), sw = textW(sk) + 12; button(c, px + pw - sw - 4, py + 2, sw, 16, sk, () => endGuide(true), { kind: 'dark', id: 'guide_skip' }); } else button(c, px + 30, py + ph - 4, pw - 60, 22, L(['Got it', 'Jag förstår']), () => endGuide(false), { kind: 'gold' });
}
export const _play = { get tab() { return tab; }, set tab(v) { tab = v; }, get result() { return result; }, get guide() { return guide ? { i: guide.i, k: guide.k, r: guide.r } : null; }, finish };
