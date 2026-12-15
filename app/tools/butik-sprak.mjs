// Butikstexterna på de 13 nya språken (1.2): läser lang/<kod>/butik.json (id → text, skrivna av översättarna
// enligt docs/OVERSATTNING.md, källan är lang/_kalla/butik.json). Används av asc-iap.mjs, asc-event.mjs,
// tools/gc-bygg.mjs och tools/sprak.mjs (serverns pushtexter). Engelska och svenska står kvar i respektive verktyg.
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
// spelets språkkod → App Store Connects
export const LOC = { de: 'de-DE', fr: 'fr-FR', es: 'es-ES', it: 'it', pt: 'pt-BR', nl: 'nl-NL', nb: 'no', da: 'da', fi: 'fi', pl: 'pl', tr: 'tr', id: 'id', cs: 'cs' };
const KALLA = JSON.parse(fs.readFileSync(path.join(ROOT, 'lang', '_kalla', 'butik.json'), 'utf8'));
// { kod: { id: text } } – bara språk där varje rad finns och håller Apples gräns (annars hoppas språket över med en rad)
export function butik() {
  const ut = {};
  for (const kod of Object.keys(LOC)) {
    const fil = path.join(ROOT, 'lang', kod, 'butik.json');
    if (!fs.existsSync(fil)) continue;
    let t; try { t = JSON.parse(fs.readFileSync(fil, 'utf8')); } catch { console.log(`(butik ${kod}: går inte att läsa, hoppar över)`); continue; }
    const fel = KALLA.filter((r) => typeof t[r.id] !== 'string' || !t[r.id].trim() || [...t[r.id]].length > r.max);
    if (fel.length) { console.log(`(butik ${kod}: ${fel.length} rader saknas eller är för långa, t.ex. ${fel[0].id} – hoppar över språket)`); continue; }
    ut[kod] = Object.fromEntries(KALLA.map((r) => [r.id, t[r.id].trim()]));
  }
  return ut;
}
