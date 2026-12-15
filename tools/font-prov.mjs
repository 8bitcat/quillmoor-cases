// Provbild av pixeltypsnittet på alla 15 språk: node tools/font-prov.mjs  → shots/font-prov.png
// Visar en mening per språk med språkets alla specialtecken, så att accenterna kan granskas med ögat.
import { chromium } from 'playwright';
import { startServer } from './serve.mjs';
const PORT = 9800 + Math.floor(Math.random() * 100);
const srv = await startServer(PORT), br = await chromium.launch();
const pg = await br.newPage({ viewport: { width: 760, height: 620 }, deviceScaleFactor: 2 });
const errs = []; pg.on('pageerror', (e) => errs.push(e.message));
await pg.goto(`http://127.0.0.1:${PORT}/tools/tom.html`).catch(() => {});
await pg.setContent('<canvas id="c" width="380" height="310" style="width:760px;height:620px;image-rendering:pixelated;background:#f3e6c8"></canvas>');
const rader = [
  'sv  Åke såg en räv på ön. ÅÄÖ åäö é',
  'de  Größe, Übung, Äpfel, Öl: „Schöne Grüße“ ÄÖÜ ß',
  'fr  Où est l’œuf de la reine? Ça, déjà vu! À É È Ê Ç Î Ô Û ë ï ù œ Œ',
  'es  ¿Dónde está el niño? ¡Aquí! Á É Í Ó Ú Ñ ü ñ',
  'it  Perché è così? Più città, già lì. À È É Ì Ò Ù',
  'pt  Não, coração! Você já pôs três pães? Ã Õ Á Â Ê Ó Ô Ú Ç à',
  'nl  Eén reünie, twee ideeën, geïnd. Ë Ï é',
  'nb  Blåbærsyltetøy på kjøkkenet. Æ Ø Å æ ø å',
  'da  Rødgrød med fløde på Ærø. Æ Ø Å æ ø å',
  'fi  Yöllä näin kääpiön pöydällä. Ä Ö ä ö',
  'pl  Zażółć gęślą jaźń. Ą Ć Ę Ł Ń Ó Ś Ź Ż ą ć ę ł ń ó ś ź ż',
  'tr  Işık, ağaç, şeker, çiçek, gözlük, İstanbul. Ç Ğ İ I Ö Ş Ü ç ğ ı i ö ş ü',
  'id  Siapa yang mengambil jam saku itu?',
  'cs  Příliš žluťoučký kůň úpěl ďábelské ódy. Á Č Ď É Ě Í Ň Ó Ř Š Ť Ú Ů Ý Ž ď ť',
  'en  The quick brown fox jumps over the lazy dog. “Quotes” – it’s 100% fine!',
];
const res = await pg.evaluate(async (rader) => {
  const f = await import('/js/font.js'); const c = document.getElementById('c').getContext('2d');
  const saknas = new Set();
  rader.forEach((r, i) => { for (const ch of r) if (!f.known(ch)) saknas.add(ch); f.text(c, r, 6, 8 + i * 20, { color: '#1b1a2e' }); f.text(c, r.slice(4).toUpperCase(), 6, 18 + i * 20, { color: '#8a2a2a' }); for (const ch of r.toUpperCase()) if (!f.known(ch)) saknas.add(ch); });
  return [...saknas].join(' ');
}, rader);
await pg.screenshot({ path: 'shots/font-prov.png' });
console.log(errs.length ? 'FEL: ' + errs.join(' | ') : res ? 'saknade tecken: ' + res : '✓ alla tecken finns');
await br.close(); srv.close();
