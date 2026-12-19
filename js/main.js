// Quillmoor Cases – start och huvudloop.
import { cv, ctx, V, resize, loadAssets, PAL, rect, img } from './gfx.js';
import { text } from './font.js';
import { initInput, begin, end, manim, mute } from './ui.js';
import { G, drawTalk, drawToast, say1, talking } from './app.js';
import { L, LANG, loadLang } from './i18n.js';
import { S, isNew, persist, markDay, rank, streakNow, weeklyLupps, today, owns, startOffer, offerLeft } from './state.js';
import { allCases } from './files.js';
import { checkCollections, checkAch, checkFolk, fairStart, fairSolved, fair, fairClaim, loadLive, starterSession, hasBought, COATS, FAIR } from './meta.js';
import { gcLogin } from './gamecenter.js';
import { RANKS, rankName } from './data.js';
import { drawCase, startCase, currentCase } from './play.js';
import { drawHome, drawMap, drawOffice, drawModal, addCases, CASES, resumeOrDaily, productName, openCase, _more, applyCoat, openGoals, rewardText } from './screens.js';
import { fits } from './cases.js';
import { dailyCase } from './gen.js';
import { unlock, music, ambience, play } from './sound.js';
import { startShop } from './shop.js';
import { startNotify, canAsk } from './notify.js';
import { happyMoment } from './rate.js';
import { startaAppuppdatering, appinfo, vidAppinfo } from './appupdate.js';
import { shareResult, shareInvite } from './share.js';
import { vanner } from './vanner.js';
import { VERSION, STATS_APP } from './config.js';

try { window.stats8?.start(STATS_APP, { version: VERSION, befintlig: false }); } catch { /* ingen statistik */ }
startaAppuppdatering();
const visaInfo = () => appinfo().then((i) => { G.appinfo = [i.app && `app ${i.app}`, i.vantar && `→ ${i.vantar}`].filter(Boolean).join(' '); }).catch(() => {});
visaInfo(); vidAppinfo(visaInfo);

G.img = img;
G.share = (cs, r) => shareResult(cs, r).then((u) => { if (u === 'kopierad') say1(L(['Copied – paste it to a friend.', 'Kopierat – klistra in till en kompis.']), 'good'); return u; });
G.invite = () => { const k = vanner.kod(); if (!k) { say1(L(['No connection to the server right now.', 'Ingen kontakt med servern just nu.']), 'bad'); return; } G.st8('bjud_in'); shareInvite(k).then((u) => { if (u === 'kopierad') say1(L(['Copied – paste it to a friend.', 'Kopierat – klistra in till en kompis.']), 'good'); }); };

// när ett fall är löst: dagens resultat till kompisservern
G.onSolved = (cs, r) => {
  if (r.first || cs.daily) fairSolved();
  if (cs.daily && cs.daily === today() && r.first) vanner.rapportera({ dag: new Date().toISOString().slice(0, 10), stjarnor: r.stars, tips: r.hints, ledtradar: r.clues, tid: r.sec > 0 && r.sec < 3600 ? r.sec : 0, streak: streakNow(), rang: rank() });
};
// efter resultatskärmen: det som låstes upp, i tur och ordning
G.afterResult = (cs, r) => {
  // allt som låstes upp samlas i EN ruta (1.2). Bara en ny rang får sin egen
  const bel = [];
  if (r.trophy) bel.push({ item: r.trophy, title: L(cs.trophyName), body: L(['A new trophy for your office shelf.', 'En ny trofé till hyllan på kontoret.']) });
  if (r.streak?.milestone) bel.push({ icon: 'flame', title: L(['{0} days in a row!', '{0} dagar i rad!'], r.streak.milestone), body: L(['The whole town has noticed. Keep the lantern lit.', 'Hela stan har lagt märke till det. Håll lyktan tänd.']) });
  for (const col of checkCollections()) { applyCoat(); bel.push({ icon: 'collection', title: L(col.name), body: L(['Collection complete! A new coat, {0}, and {1} magnifiers.', 'Samlingen är komplett! En ny rock, {0}, och {1} luppar.'], L(COATS[col.coat].name), col.lupps) }); }
  for (const f of checkFolk()) bel.push({ icon: 'friends', title: L(['{0} townsfolk complete', '{0} stadsbor kompletta'], f.n), body: L(f.lupps > 1 ? ['You know them inside out. {0} magnifiers.', 'Du kan dem utan och innan. {0} luppar.'] : ['You know them inside out. {0} magnifier.', 'Du kan dem utan och innan. {0} lupp.'], f.lupps) });
  // festens gåva för dagen hämtas direkt och står i samma ruta (ingen egen ruta att trycka bort)
  let festRang = 0;
  if (fair()?.ready) { const g = fairClaim(); if (g) { bel.push({ icon: 'gift', title: L(FAIR.name), body: L(["Today's gift: {0}.", 'Dagens gåva: {0}.'], rewardText(g)) + (g.bonus ? ' ' + L(['And the grand prize!', 'Och storvinsten!']) : '') }); festRang = g.rankUp || 0; applyCoat(); } }
  for (const a of checkAch()) bel.push({ icon: 'medal', title: L(a.name), body: L(a.desc) });
  if (bel.length) play(r.trophy ? 'trofe' : r.streak?.milestone ? 'streak' : 'trofe');
  if (bel.length === 1) G.show('reward', bel[0]); else if (bel.length > 1) { G.show('rewards', bel); G.st8('beloningar_' + Math.min(6, bel.length)); }
  const nyRang = r.rankUp || festRang;
  if (nyRang) { play('rang'); G.show('rankup', nyRang); G.st8('rang_' + nyRang); }
  if (r.firstWin && canAsk()) G.show('notis');
  // erbjudanden: Hamnen efter Lyktkvarterens sista fall, licensen vid rangen Kommissarie
  // 1.2: Hamnens första fall är gratis. Efter Lyktkvarterens sista fall pekar vi dit, och köpet erbjuds först efter det
  if (cs.id === 'l8' && r.first && !owns('harbor')) G.show('reward', { icon: 'door', title: L(['The Harbor is open', 'Hamnen är öppen']), body: L(['The first case by the quay is free. Pages are missing from the lighthouse log …', 'Första fallet vid kajen är gratis. Det saknas sidor ur fyrens loggbok …']) });
  else if (cs.id === 'h1' && r.first && !owns('harbor')) G.show('shop', { mark: 'harbor', from: 'efter_h1', pitch: L(['The first night by the quay is on the house. Nine more cases wait in the Harbor …', 'Första natten vid kajen bjuder vi på. Nio fall till väntar i Hamnen …']) });
  else if (cs.id === 'm1' && r.first && !owns('market')) G.show('shop', { mark: 'market', from: 'efter_m1', pitch: L(['The first night at the Market is on the house. Seven more cases wait among the stalls …', 'Första natten på Marknaden bjuder vi på. Sju fall till väntar bland stånden …']) });
  else if (r.rankUp === 2 && !owns('license')) G.show('shop', { mark: 'license', from: 'rang', pitch: L(['An Inspector deserves a licence.', 'En kommissarie förtjänar en licens.']) });
  // startpaketet (G2): en gång, efter en framgång, från tredje sessionen, aldrig för den som redan köpt något
  else if (!r.firstWin && r.first && !hasBought() && !G.queue.some((q) => q[0] === 'shop') && startOffer(starterSession())) G.show('offer');
  // betygsfrågan: bara i ett glatt ögonblick (felfritt fall, trofé eller ny rang), aldrig för en ny spelare
  if (!r.firstWin && r.first && (r.perfect || r.trophy || r.rankUp) && !G.queue.some((q) => q[0] === 'shop') && G.modal !== 'shop') happyMoment(r.rankUp ? 'rang' : r.trophy ? 'trofe' : 'felfritt', S.days.length);
};
G.onScreen = () => {};

// ---------- start ----------
let loadP = 0, ready = false;
resize(); initInput(cv);
window.addEventListener('resize', resize); window.addEventListener('orientationchange', () => setTimeout(resize, 200));
const firstTouch = () => { unlock(); if (ready) music(G.screen === 'case' ? 'utredning' : 'meny'); window.removeEventListener('pointerdown', firstTouch); };
window.addEventListener('pointerdown', firstTouch);

async function boot() {
  await loadLang();   // språkets tabell (inte en/sv) innan något ritas
  const mods = await Promise.all(['l1', 'lantern', 'harbor', 'market'].map((f) => import(`./cases/${f}.js`).catch(() => ({}))));
  for (const m of mods) addCases(Object.values(m).flatMap((v) => (Array.isArray(v) ? v : [v])));
  await loadAssets((p) => { loadP = p; });
  ready = true;
  markDay();
  // 1.1: session, rock, styrning utan bygge, Game Center (tyst), marknadsfesten och «Nytt» för den som uppdaterat
  S.ses = (S.ses | 0) + 1; applyCoat(); loadLive(); gcLogin().then(() => checkAch()).catch(() => {});
  // «Nytt»: den som kommer från 1.0 ser Marknaden (1.1), den som kommer från 1.1 ser nyheterna i 1.2
  const fran11 = S.ver === '1.1', uppdaterad = !isNew && S.ver !== '1.1' && S.ver !== '1.2' && !!S.seen.firstCase, uppd12 = !isNew && fran11 && !!S.seen.firstCase;
  if (S.ver !== '1.1' && S.ver !== '1.2') { if (isNew) { S.ny.col = 1; } fairStart(); }
  if (S.ver !== '1.2') { S.ver = '1.2'; persist(); }
  persist();
  startShop((k) => { if (k) G.show('reward', { icon: 'check', title: productName(k), body: L(['Thank you! Your purchase is ready.', 'Tack! Ditt köp är klart.']) }); });
  startNotify((djup) => { if (G.screen === 'case' || talking()) return; if (djup === 'marknaden' || (!S.ny.market && S.seen.firstCase && !S.cur && S.daily[today()])) G.go('map'); else resumeOrDaily(); });
  ambience('amb_natt');
  // första starten går rakt in i första fallet (ingen inloggning, inga frågor)
  if (isNew && !S.seen.firstCase && CASES.lantern[0]) { persist(); startCase(CASES.lantern[0]); } else if (uppdaterad && CASES.market.length && !window.__prov) { G.show('news'); G.st8('nytt_visat'); weeklyLupps(); } else if (uppd12 && !window.__prov) { G.show('news', { v: 12 }); G.st8('nytt_12_visat'); weeklyLupps(); } else if (weeklyLupps()) G.show('reward', { icon: 'lupp', title: L(['Weekly magnifiers', 'Veckans luppar']), body: L(['3 lupps from your Detective License.', '3 luppar från din Detektivlicens.']) });
  // djuplänk quillmoor://v/<kod> lägger till en kompis
  try {
    const App = window.Capacitor?.Plugins?.App;
    App?.addListener?.('appUrlOpen', async (e) => { if (/^quillmoor:\/\/marknaden/.test(e?.url || '')) { G.st8('lank_marknaden'); G.modal = null; G.go('map'); return; } const k = vanner.kodUrLank?.(e?.url || ''); if (!k) return; const res = await vanner.laggTill(k); if (res?.ok) { say1(L(['Friend added!', 'Kompis tillagd!'])); G.show('friends'); } });
  } catch { /* ok */ }
}
boot();

let last = performance.now();
function frame(now) {
  const dt = Math.min(0.1, (now - last) / 1000); last = now; G.t += dt;
  ctx.imageSmoothingEnabled = false;
  begin();
  if (!ready) {
    rect(ctx, 0, 0, V.W, V.H, PAL.night1);
    text(ctx, 'QUILLMOOR CASES', V.W / 2, V.H / 2 - 20, { align: 'c', color: PAL.gold2, scale: 2, outline: PAL.night0 });
    const w = 120, x = Math.round(V.W / 2 - w / 2), y = Math.round(V.H / 2 + 14);
    rect(ctx, x, y, w, 6, PAL.night0); rect(ctx, x + 1, y + 1, Math.round((w - 2) * loadP), 4, PAL.gold2);
  } else {
    if (G.screen === 'case') drawCase(ctx, dt); else if (G.screen === 'map') drawMap(ctx); else if (G.screen === 'office') drawOffice(ctx); else drawHome(ctx, dt);
    // skärmbyte: en kort toning i stället för ett tvärt klipp
    if (G.fadeT != null) { const k = (G.t - G.fadeT) / 0.12; if (k < 1) rect(ctx, 0, 0, V.W, V.H, `rgba(18,17,31,${(0.7 * (1 - k)).toFixed(3)})`); else G.fadeT = null; }
    // rutor glider upp 8 enheter på 0,12 s när de öppnas och glider undan när de stängs
    if (G.modal && !talking()) { const k = Math.min(1, (G.t - (G.mt ?? -9)) / 0.12); manim.dy = Math.round((1 - k) * 8); manim.a = k; drawModal(ctx); manim.dy = 0; manim.a = 1; }
    else if (G.ghost && !talking()) { const k = (G.t - G.ghost.t) / 0.1; if (k >= 1) G.ghost = null; else { const m = G.modal, d = G.mdata; G.modal = G.ghost.modal; G.mdata = G.ghost.mdata; G.shopSeen = 1; manim.dy = Math.round(k * 8); manim.a = 1 - k; ctx.save(); ctx.globalAlpha = 1 - k; mute(() => drawModal(ctx)); ctx.restore(); manim.dy = 0; manim.a = 1; G.modal = m; G.mdata = d; G.shopSeen = null; } }
    drawTalk(ctx);
    drawToast(ctx);
  }
  end();
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
// för proven (tools/*.mjs)
window.__qm = { more: _more, G, S, V, CASES, allCases, checkAch, checkCollections, fair, openGoals, applyCoat, currentCase, persist, resumeOrDaily, openCase, talking, fits, dailyCase, get ready() { return ready; } };
