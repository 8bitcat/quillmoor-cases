// Fallens logik. Ett fall har tre misstänkta och 4–6 ledtrådar. Varje ledtråd säger om var och en av de misstänkta:
//   1 = passar (pekar på personen) · 0 = motsäger (utesluter personen) · null = säger ingenting.
// En ledtråd med `trait` (t.ex. { trait: 'boots', val: 'big' }) räknas ut ur stadsbornas kännetecken (data.js).
// Ett giltigt fall har EXAKT en misstänkt som ingen ledtråd motsäger – den skyldige – och minst två ledtrådar
// som pekar på den skyldige. validate() kontrollerar det, både för handgjorda och genererade fall.
import { CAST, TRAIT_VAL } from './data.js';
import { nm } from './i18n.js';

export const FIXTURES = ['window', 'door', 'fireplace', 'counter', 'shelf', 'clock', 'desk', 'crate', 'barrel', 'lamp', 'oven', 'stairs', 'ladder', 'curtain', 'portrait', 'globe', 'lens', 'telescope', 'rope', 'sack', 'table'];
export const SCENES = ['inn', 'clockshop', 'bakery', 'library', 'townhall', 'lighthouse', 'warehouse', 'street', 'square', 'garden', 'quay', 'market', 'puppet', 'teller'];
export const SPOTS = ['s1', 's2', 's3', 's4', 's5', 's6', 's7'];

export function fits(cs, clueId, who) {
  const cl = cs.clues[clueId];
  if (!cl) return null;
  if (cl.fits && who in cl.fits) return cl.fits[who];
  if (cl.trait) return CAST[who]?.[cl.trait] === cl.val ? 1 : 0;
  return null;
}
const first = (n) => String(n).split(' ')[0];
export const firstName = (who) => first(Array.isArray(CAST[who].name) ? CAST[who].name[0] : CAST[who].name);
// varför en ledtråd motsäger en misstänkt
// motsägelsen för ett kännetecken (t = boots/hand/…, val = figurens värde, n = förnamn)
export function WHYNOT(t, val, n) {
  const v = TRAIT_VAL[val];
  return ({
    boots: [`${n}'s boots are ${v[0]}. These prints don't match.`, `${n} har ${v[1]} stövlar. Avtrycken stämmer inte.`],
    hand: [`${n} is ${v[0]}. This was done with the other hand.`, `${n} är ${v[1]}. Det här gjordes med andra handen.`],
    height: [`${n} is ${v[0]}. That doesn't fit what happened here.`, `${n} är ${v[1]}. Det passar inte med det som hände här.`],
    hair: [`${n}'s hair is ${v[0]}. This hair is another colour.`, `${n} har ${v[1]} hår. Det här hårstrået har en annan färg.`],
    habit: [`${n} ${v[0] === 'peppermints' ? 'is always sucking peppermints' : v[0]}. This points to someone else.`, `${n} ${v[1] === 'pepparmint' ? 'suger alltid på pepparmint' : v[1]}. Det här pekar på någon annan.`],
    sub: [`${n} carries traces of ${v[0]}, not this.`, `${n} bär spår av ${v[1]}, inte det här.`],
  })[t];
}
export function whyNot(cs, clueId, who) {
  const cl = cs.clues[clueId];
  if (cl.no?.[who]) return cl.no[who];
  if (cl.trait) {
    return nm((n) => WHYNOT(cl.trait, CAST[who][cl.trait], n), firstName(who));
  }
  return ['That does not fit.', 'Det stämmer inte.'];
}

export function validate(cs, known = {}) {
  const err = [];
  const two = (v, what, max) => {
    if (!Array.isArray(v) || v.length !== 2 || !v[0] || !v[1]) { err.push(`${what}: text saknas på engelska eller svenska`); return; }
    if (max) v.forEach((s, i) => { if (s.length > max) err.push(`${what}: ${i ? 'sv' : 'en'} är ${s.length} tecken (högst ${max})`); });
  };
  const sus = (cs.suspects || []).map((s) => s.who);
  if (sus.length !== 3 || new Set(sus).size !== 3) err.push('ska ha tre olika misstänkta');
  for (const w of [...sus, cs.client]) if (!CAST[w]) err.push(`okänd figur: ${w}`);
  if (sus.includes(cs.client)) err.push('klienten får inte vara misstänkt');
  if (!sus.includes(cs.culprit)) err.push('den skyldige är inte bland de misstänkta');
  if (!SCENES.includes(cs.scene)) err.push(`okänd scen: ${cs.scene}`);
  two(cs.title, 'title', 28);
  const ids = Object.keys(cs.clues || {});
  if (ids.length < 4 || ids.length > 6) err.push(`ska ha 4–6 ledtrådar (har ${ids.length})`);
  const clean = sus.filter((w) => !ids.some((c) => fits(cs, c, w) === 0));
  if (clean.length !== 1 || clean[0] !== cs.culprit) err.push(`exakt en misstänkt får vara utan motsägelse och det ska vara den skyldige (utan motsägelse: ${clean.join(', ') || 'ingen'})`);
  const proof = ids.filter((c) => fits(cs, c, cs.culprit) === 1);
  if (proof.length < 2) err.push(`minst två ledtrådar ska peka på den skyldige (har ${proof.length})`);
  for (const c of ids) {
    const cl = cs.clues[c];
    two(cl.name, `clue ${c} name`, 24); two(cl.note, `clue ${c} note`, 110);
    if (!cl.spr) err.push(`clue ${c}: spr saknas`);
    else if (known.items && !known.items.has(cl.spr)) err.push(`clue ${c}: okänd bild ${cl.spr}`);
    if (!sus.some((w) => fits(cs, c, w) !== null)) err.push(`clue ${c}: säger ingenting om någon`);
    for (const w of sus) if (fits(cs, c, w) === 0 && !cl.trait) two(cl.no?.[w], `clue ${c} no.${w}`, 120);
    if ((cs.objects || []).filter((o) => o.clue === c).length !== 1) err.push(`clue ${c}: ska hittas på exakt ett ställe i scenen`);
  }
  const at = new Set();
  for (const o of cs.objects || []) {
    if (at.has(o.at)) err.push(`två saker på samma ställe: ${o.at}`);
    at.add(o.at);
    const spot = SPOTS.includes(o.at);
    if (!spot && !FIXTURES.includes(o.at)) err.push(`okänt ställe: ${o.at}`);
    if (spot && !o.spr) err.push(`saken på ${o.at} saknar bild (spr)`);
    if (o.spr && known.items && !known.items.has(o.spr)) err.push(`okänd bild ${o.spr}`);
    if (o.clue && !cs.clues[o.clue]) err.push(`okänd ledtråd ${o.clue}`);
    if (o.curio && (o.clue || o.spr !== o.curio || !/^curio_/.test(o.curio) || !spot)) err.push(`kuriosan på ${o.at}: ska stå på en plats (s1–s7), ha spr = curio och inte vara en ledtråd`);
    two(o.name, `object ${o.at} name`, 24); two(o.text, `object ${o.at} text`, 170);
  }
  if ((cs.objects || []).length < ids.length + 1) err.push('scenen ska ha minst en sak som inte är en ledtråd');
  for (const s of cs.suspects || []) {
    two(s.says, `suspect ${s.who} says`, 170); two(s.shrug, `suspect ${s.who} shrug`, 120);
    for (const [c, r] of Object.entries(s.react || {})) { if (!cs.clues[c]) err.push(`suspect ${s.who}: react på okänd ledtråd ${c}`); two(r, `suspect ${s.who} react ${c}`, 170); }
  }
  for (const [k, lines] of [['intro', cs.intro], ['confess', cs.confess]]) {
    if (!Array.isArray(lines) || lines.length < 2) { err.push(`${k}: minst två repliker`); continue; }
    lines.forEach((ln, i) => { if (!CAST[ln[0]]) err.push(`${k}[${i}]: okänd talare ${ln[0]}`); two(ln[1], `${k}[${i}]`, 170); });
  }
  return err;
}
