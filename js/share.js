// Delningsbilden för dagens fall: inga avslöjanden (varken skyldig eller ledtrådar), bara resultatet.
// I appen delas bilden med iOS delningsruta (Filesystem + Share); på webben med navigator.share eller som nedladdning.
import { PAL, rect, img, assets, fillPat, glow } from './gfx.js';
import { text } from './font.js';
import { L } from './i18n.js';
import { drawSeal } from './play.js';
import { streakNow } from './state.js';
import { APP_STORE_ID } from './config.js';

// Allt som delas bär appens riktiga App Store-länk (aldrig en webbsida). lank=false ger bara texten (flerspel8.dela
// lägger själv till länken).
export const APP_STORE_URL = `https://apps.apple.com/app/id${APP_STORE_ID}`;
// fallets rubrik på bilden: titeln för stadsdelarnas fall, «Övningsfall» för de extra. Aldrig något som avslöjar lösningen
const rubrik = (cs) => (cs.practice ? L(['Practice case', 'Övningsfall']) : L(cs.title));
export function shareText(cs, r, lank = true) {
  const st = '★'.repeat(r.stars || 0) + '☆'.repeat(3 - (r.stars || 0));
  if (!cs.daily) return L(['Quillmoor Cases – {0}\n{1}\nSolved with {2} clues, {3} hints.\nCan you beat that?', 'Quillmoor Cases – {0}\n{1}\nLöst med {2} ledtrådar, {3} tips.\nKlarar du det?'], rubrik(cs), st, r.clues ?? 0, r.hints ?? 0) + (lank ? `\n${APP_STORE_URL}` : '');
  return L(['Quillmoor Cases – daily case {0}\n{1}\nSolved with {2} clues, {3} hints.\nCan you beat that?', 'Quillmoor Cases – dagens fall {0}\n{1}\nLöst med {2} ledtrådar, {3} tips.\nKlarar du det?'], cs.n, st, r.clues ?? 0, r.hints ?? 0) + (lank ? `\n${APP_STORE_URL}` : '');
}
export function shareCanvas(cs, r) {
  const W = 216, H = 216, k = document.createElement('canvas'); k.width = W; k.height = H;
  const c = k.getContext('2d'); c.imageSmoothingEnabled = false;
  const bg = img(assets.scenes.title?.file);
  if (bg) c.drawImage(bg, 24, 60, 216, 216, 0, 0, W, H); else fillPat(c, 'night', 0, 0, W, H);
  rect(c, 0, 0, W, H, 'rgba(18,17,31,0.62)');
  const logo = img(assets.ui.logo);
  if (logo) c.drawImage(logo, Math.round(W / 2 - logo.width / 2), 8); else text(c, 'QUILLMOOR CASES', W / 2, 20, { align: 'c', scale: 2, color: PAL.gold2, outline: PAL.night0 });
  text(c, cs.daily ? L(['Daily case {0}', 'Dagens fall {0}'], cs.n) : rubrik(cs), W / 2, 74, { align: 'c', color: PAL.parch0, outline: PAL.night0 });
  glow(c, W / 2, 110, 30, '#f2b134', 1.5);
  drawSeal(c, W / 2 - 16, 92, r.perfect);
  for (let i = 0; i < 3; i++) text(c, i < r.stars ? '★' : '☆', W / 2 - 30 + i * 22, 132, { color: i < r.stars ? PAL.gold2 : PAL.fog1, scale: 2, outline: PAL.night0 });
  text(c, L(['Solved with {0} clues, {1} hints', 'Löst med {0} ledtrådar, {1} tips'], r.clues ?? 0, r.hints ?? 0), W / 2, 158, { align: 'c', color: PAL.white, outline: PAL.night0 });
  const sn = streakNow();
  if (sn > 1) text(c, L(['{0} days in a row', '{0} dagar i rad'], sn), W / 2, 172, { align: 'c', color: PAL.gold1, outline: PAL.night0 });
  text(c, L(['Can you beat that?', 'Klarar du det?']), W / 2, 192, { align: 'c', color: PAL.teal0, outline: PAL.night0 });
  const big = document.createElement('canvas'); big.width = W * 5; big.height = H * 5;
  const b = big.getContext('2d'); b.imageSmoothingEnabled = false; b.drawImage(k, 0, 0, W * 5, H * 5);
  return big;
}
export async function shareResult(cs, r) {
  const cv = shareCanvas(cs, r), msg = shareText(cs, r);
  try { window.stats8?.h('dela'); window.stats8?.h(cs.daily ? 'dela_dag' : cs.practice ? 'dela_ovning' : 'dela_fall'); } catch { /* ok */ }
  const P = window.Capacitor?.isNativePlatform?.() ? window.Capacitor.Plugins : null;
  try {
    if (P?.Filesystem && P?.Share) {
      const data = cv.toDataURL('image/png').split(',')[1];
      const f = await P.Filesystem.writeFile({ path: 'quillmoor-case.png', data, directory: 'CACHE' });
      await P.Share.share({ text: msg, files: [f.uri] });
      return true;
    }
    const blob = await new Promise((res) => cv.toBlob(res, 'image/png'));
    const file = new File([blob], 'quillmoor-case.png', { type: 'image/png' });
    if (navigator.canShare?.({ files: [file] })) { await navigator.share({ text: msg, files: [file] }); return true; }
    if (window.flerspel8 && (navigator.share || navigator.clipboard)) { const u = await window.flerspel8.dela({ id: APP_STORE_ID, text: shareText(cs, r, false), titel: 'Quillmoor Cases' }); return u === 'kopierad' ? 'kopierad' : u === 'delad'; }
    const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'quillmoor-case.png'; a.click();
    return true;
  } catch { return false; }
}
// «Bjud in en vän»: koden står i texten och länken går till App Store (flerspel8.dela: Capacitor Share → navigator.share
// → kopiera). Svarar 'delad' | 'kopierad' | 'avbruten'.
export function inviteText(code) {
  return L(['Solve today\'s case with me in Quillmoor Cases! Add me as a friend – my code: {0}', 'Lös dagens fall med mig i Quillmoor Cases! Lägg till mig som kompis – min kod: {0}'], code);
}
export async function shareInvite(code) {
  const text = inviteText(code);
  if (window.flerspel8) return window.flerspel8.dela({ id: APP_STORE_ID, text, titel: 'Quillmoor Cases' });
  try { if (navigator.share) { await navigator.share({ text, url: APP_STORE_URL }); return 'delad'; } await navigator.clipboard.writeText(text + ' ' + APP_STORE_URL); return 'kopierad'; } catch { return 'avbruten'; }
}
