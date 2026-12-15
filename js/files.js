// Fallmapparna: alla handgjorda fall per stadsdel. (Egen modul så att både skärmarna och målen kan läsa dem.)
import { S, owns } from './state.js';
import { DISTRICTS } from './data.js';

export const CASES = { lantern: [], harbor: [], market: [] };
export const FILES = Object.keys(CASES);
export function addCases(list) { for (const cs of list) if (cs?.id && CASES[cs.district]) CASES[cs.district].push(cs); for (const k in CASES) CASES[k].sort((a, b) => a.n - b.n); }
export const allCases = () => FILES.flatMap((k) => CASES[k]);
export const doneIn = (d) => CASES[d].filter((cs) => S.solved[cs.id]).length;
export const nextIn = (d) => CASES[d].find((cs) => !S.solved[cs.id]) || null;
// en stadsdel med köp kan bjuda på sina första fall (Marknaden: fall 1), resten kräver fallmappen eller licensen
export const fileLocked = (d) => !!DISTRICTS[d].product && !owns(DISTRICTS[d].product);
export const caseLocked = (cs) => fileLocked(cs.district) && cs.n > (DISTRICTS[cs.district].freeN || 0);
