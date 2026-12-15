// Nyhetspushen «Ny stadsdel öppen!» till spelare som inte öppnat spelet på två dygn (server/src/index.js, cron).
// Slås på FÖRST när 1.1 är godkänd och ute (annars lovar pushen något som inte finns i appen).
//   node tools/nyhet-push.mjs lage            kampanjen och hur många som kan få den (skickar inget)
//   node tools/nyhet-push.mjs start [dagar]   slå på kampanjen «marknaden» (standard 14 dagar)
//   node tools/nyhet-push.mjs stopp           stäng av
// Testnyckeln läses ur C:\Users\palss\.secrets\quillmoor-test.txt och skrivs aldrig ut.
import fs from 'fs';
const nyckel = fs.readFileSync('C:/Users/palss/.secrets/quillmoor-test.txt', 'utf8').trim();
const [cmd = 'lage', dagar] = process.argv.slice(2);
const post = async (d) => (await fetch('https://quillmoor.8bitcat.io/test/nyhet', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ nyckel, ...d }) })).json();
const r = cmd === 'start' ? await post({ id: 'marknaden', dagar: +dagar || 14 }) : cmd === 'stopp' ? await post({ av: true }) : await post({ torr: true });
const k = r.kampanj;
console.log(k ? `kampanj «${k.id}» ${new Date(k.fran).toISOString().slice(0, 16)} → ${new Date(k.till).toISOString().slice(0, 16)}` : 'ingen kampanj är på', r.vantar != null ? `· ${r.vantar} installationer med pushkod har inte fått den` : '', r.antal != null ? `· ${r.antal} skulle få den i nästa varv` : '', r.ok ? '' : JSON.stringify(r));
