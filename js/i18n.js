// Språk: 15 stycken. All text i koden är par [engelska, svenska]; L() väljer. {0}, {1} byts mot argument.
// De övriga 13 språken ligger i js/lang/<kod>.js som en tabell { "engelsk text": "översättning" } (byggs av
// tools/sprak.mjs ur lang/<kod>/*.json). Saknas en rad visas engelskan.
// Text som byggs med namn i (dagens fall, «X har stora stövlar») görs med nm(): paret får då en mall (p.t) där
// namnen är {0}, {1} …, så att tabellen bara behöver mallen.
const KEY = 'quillmoor.sprak';
export const LANGS = ['en', 'sv', 'de', 'fr', 'es', 'it', 'pt', 'nl', 'nb', 'da', 'fi', 'pl', 'tr', 'id', 'cs'];
export const LANG_NAMES = { en: 'English', sv: 'Svenska', de: 'Deutsch', fr: 'Français', es: 'Español', it: 'Italiano', pt: 'Português', nl: 'Nederlands', nb: 'Norsk', da: 'Dansk', fi: 'Suomi', pl: 'Polski', tr: 'Türkçe', id: 'Bahasa Indonesia', cs: 'Čeština' };
const norm = (s) => { const k = String(s || '').toLowerCase().split(/[-_]/)[0]; return k === 'no' || k === 'nn' ? 'nb' : k === 'in' ? 'id' : k; };
function pick() {
  try { const q = norm(new URLSearchParams(location.search).get('lang')); if (LANGS.includes(q)) return q; } catch { /* ok */ }
  try { const s = localStorage.getItem(KEY); if (LANGS.includes(s)) return s; } catch { /* ok */ }
  const nav = typeof navigator !== 'undefined' ? [...(navigator.languages || []), navigator.language] : [];
  for (const n of nav) { const k = norm(n); if (LANGS.includes(k)) return k; }
  return 'en';
}
export let LANG = typeof window !== 'undefined' ? pick() : 'en';
let D = null;   // tabellen för språket som visas (inte en/sv)
// Hämtar språkets tabell. Går det inte (filen saknas) visas engelska.
export async function loadLang() {
  if (LANG === 'en' || LANG === 'sv') { D = null; return; }
  try { D = (await import(`./lang/${LANG}.js`)).default || null; } catch { D = null; }
  if (!D) LANG = 'en';
}
export async function setLang(l) {
  const ny = LANGS.includes(l) ? l : 'en', forr = LANG;
  LANG = ny; await loadLang();
  if (LANG !== ny && forr !== ny) { LANG = forr; await loadLang(); return false; }
  try { localStorage.setItem(KEY, LANG); } catch { /* ok */ }
  return true;
}
// rader som saknas i tabellen (för proven: window.__miss)
function miss(k) { try { if (typeof window !== 'undefined' && window.__miss) window.__miss.add(k); } catch { /* ok */ } }
export function L(p, ...a) {
  let s;
  if (!Array.isArray(p)) s = String(p ?? '');
  else if (LANG === 'sv') s = p[1];
  else if (LANG === 'en' || !D) s = p[0];
  else if (p.t) {
    s = D[p.t[0]];
    if (s == null) { miss(p.t[0]); s = p[0]; } else p.t[1].forEach((v, i) => { s = s.split(`{${i}}`).join(Array.isArray(v) ? L(v) : String(v)); });
  } else { s = D[p[0]]; if (s == null) { miss(p[0]); s = p[0]; } }
  a.forEach((v, i) => { s = s.split(`{${i}}`).join(String(v)); });
  return s;
}
// Par med namn i: nm((n) => [`${n} was on the ferry.`, `${n} var på färjan.`], 'Ada'). Mallen blir «{0} was on the ferry.»
// Ett argument som är ett par ([en, sv]) översätts när texten visas; funktionen får då paret och väljer själv [0]/[1].
export function nm(fn, ...args) {
  const p = fn(...args);
  p.t = [fn(...args.map((v, i) => (Array.isArray(v) ? [`{${i}}`, `{${i}}`] : `{${i}}`)))[0], args];
  return p;
}
