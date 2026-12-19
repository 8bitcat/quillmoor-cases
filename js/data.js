import { L } from './i18n.js';
// Quillmoors invånare och deras fasta kännetecken. Både de handgjorda fallen och dagens fall (gen.js) bygger på dem,
// så det spelaren lär sig om en stadsbo gäller i alla fall. Texter är par: [engelska, svenska].
// boots: big|small · hand: left|right · height: tall|short · hair · habit: tea|pipe|mint · sub: ämne de bär spår av
export const CAST = {
  ada: { name: 'Ada Brasswick', job: ['clockmaker', 'urmakare'], boots: 'small', hand: 'left', height: 'short', hair: 'auburn', habit: 'tea', sub: 'oil', voice: 'mellan', she: 1 },
  bertil: { name: 'Bertil Saltgrim', job: ['fisherman', 'fiskare'], boots: 'big', hand: 'right', height: 'tall', hair: 'grey', habit: 'pipe', sub: 'fish', voice: 'lag' },
  corvin: { name: 'Corvin Plume', job: ['gentleman of leisure', 'dandy'], boots: 'small', hand: 'right', height: 'tall', hair: 'black', habit: 'mint', sub: 'pomade', voice: 'mellan' },
  dolly: { name: 'Dolly Crumb', job: ['baker', 'bagare'], boots: 'small', hand: 'right', height: 'short', hair: 'blonde', habit: 'tea', sub: 'flour', voice: 'mellan', she: 1 },
  edmund: { name: 'Edmund Vane', job: ['lighthouse keeper', 'fyrvaktare'], boots: 'big', hand: 'left', height: 'tall', hair: 'white', habit: 'pipe', sub: 'lampoil', voice: 'lag' },
  fenna: { name: 'Fenna Moss', job: ['herbalist', 'örtkunnig'], boots: 'small', hand: 'left', height: 'short', hair: 'red', habit: 'tea', sub: 'soil', voice: 'mellan', she: 1 },
  gus: { name: 'Gus Tallow', job: ['lamplighter', 'lykttändare'], boots: 'big', hand: 'right', height: 'tall', hair: 'brown', habit: 'mint', sub: 'soot', voice: 'lag' },
  hattie: { name: 'Hattie Quill', job: ['innkeeper', 'värdshusvärdinna'], boots: 'small', hand: 'right', height: 'short', hair: 'grey', habit: 'tea', sub: 'ink', voice: 'mellan', she: 1 },
  ivo: { name: 'Ivo Marsh', job: ['postman', 'brevbärare'], boots: 'big', hand: 'left', height: 'short', hair: 'brown', habit: 'mint', sub: 'ink', voice: 'mellan' },
  juno: { name: 'Juno Pike', job: ['paper kid', 'tidningsbud'], boots: 'small', hand: 'left', height: 'short', hair: 'black', habit: 'mint', sub: 'ink', voice: 'hog', she: 1 },
  mayor: { name: 'Ottoline Pompf', job: ['mayor', 'borgmästare'], boots: 'small', hand: 'right', height: 'short', hair: 'white', habit: 'tea', sub: 'perfume', voice: 'mellan', she: 1 },
  rook: { name: 'Rook Hobble', job: ['constable', 'konstapel'], boots: 'big', hand: 'right', height: 'short', hair: 'black', habit: 'pipe', sub: 'wax', voice: 'lag' },
  sable: { name: 'Sable Finch', job: ['librarian', 'bibliotekarie'], boots: 'small', hand: 'left', height: 'tall', hair: 'black', habit: 'tea', sub: 'ink', voice: 'mellan', she: 1 },
  marlow: { name: 'Marlow Brine', job: ['ferry captain', 'färjekapten'], boots: 'big', hand: 'left', height: 'tall', hair: 'white', habit: 'pipe', sub: 'tar', voice: 'lag' },
  nell: { name: 'Nell Thistle', job: ['fruit seller', 'frukthandlare'], boots: 'big', hand: 'right', height: 'tall', hair: 'brown', habit: 'mint', sub: 'juice', voice: 'mellan', she: 1 },
  percy: { name: 'Percy Lark', job: ['street musician', 'gatumusikant'], boots: 'small', hand: 'right', height: 'tall', hair: 'red', habit: 'mint', sub: 'rosin', voice: 'hog' },
  // 1.1 – Marknadens folk
  tilda: { name: 'Tilda Wick', job: ['chandler', 'ljusstöpare'], boots: 'small', hand: 'right', height: 'tall', hair: 'blonde', habit: 'tea', sub: 'tallow', voice: 'mellan', she: 1, since: '1.1' },
  oskar: { name: 'Oskar Ferrule', job: ['umbrella maker', 'paraplymakare'], boots: 'big', hand: 'left', height: 'short', hair: 'grey', habit: 'mint', sub: 'glue', voice: 'lag', since: '1.1' },
  mirabel: { name: 'Mirabel Fig', job: ['fortune teller', 'spåkvinna'], boots: 'small', hand: 'left', height: 'tall', hair: 'auburn', habit: 'pipe', sub: 'spice', voice: 'mellan', she: 1, since: '1.1' },
  bram: { name: 'Bram Kettle', job: ['puppeteer', 'dockspelare'], boots: 'big', hand: 'right', height: 'short', hair: 'red', habit: 'tea', sub: 'paint', voice: 'lag', since: '1.1' },
  you: { name: ['You', 'Du'], job: ['night porter', 'nattportier'], voice: 'mellan' },
  blot: { name: 'Blot', job: ['the inn cat', 'värdshusets katt'], voice: 'hog' },
};
export const TOWNSFOLK = Object.keys(CAST).filter((k) => k !== 'you' && k !== 'blot');
// hår och längd syns på figuren och är kända från början; resten lär man sig i fallen
export const TRAITS = ['hair', 'height', 'boots', 'hand', 'habit', 'sub'];
export const VISIBLE = ['hair', 'height'];
export const TRAIT_NAME = {
  hair: ['Hair', 'Hår'], height: ['Height', 'Längd'], boots: ['Boots', 'Stövlar'], hand: ['Hand', 'Hand'], habit: ['Habit', 'Vana'], sub: ['Traces', 'Spår'],
};
export const TRAIT_VAL = {
  big: ['big', 'stora'], small: ['small', 'små'], left: ['left-handed', 'vänsterhänt'], right: ['right-handed', 'högerhänt'],
  tall: ['tall', 'lång'], short: ['short', 'kort'],
  auburn: ['auburn', 'kastanj'], grey: ['grey', 'grått'], black: ['black', 'svart'], blonde: ['blonde', 'blont'], white: ['white', 'vitt'], red: ['red', 'rött'], brown: ['brown', 'brunt'],
  tea: ['drinks tea', 'dricker te'], pipe: ['smokes a pipe', 'röker pipa'], mint: ['peppermints', 'pepparmint'],
  oil: ['clock oil', 'klockolja'], fish: ['fish scales', 'fiskfjäll'], pomade: ['hair pomade', 'hårpomada'], flour: ['flour', 'mjöl'], lampoil: ['lamp oil', 'lampolja'],
  soil: ['garden soil', 'jord'], soot: ['soot', 'sot'], ink: ['ink', 'bläck'], perfume: ['rose perfume', 'rosenparfym'], wax: ['moustache wax', 'mustaschvax'],
  tar: ['tar', 'tjära'], juice: ['fruit juice', 'fruktsaft'], rosin: ['rosin', 'harts'],
  tallow: ['candle tallow', 'stearin'], glue: ['bone glue', 'benlim'], spice: ['spice dust', 'kryddamm'], paint: ['red paint', 'röd färg'],
};

export const RANKS = [
  { at: 0, name: ['Apprentice', 'Lärling'] },
  { at: 80, name: ['Lookout', 'Spanare'] },
  { at: 250, name: ['Inspector', 'Kommissarie'] },
  { at: 600, name: ['Master Detective', 'Mästerdetektiv'] },
  // 1.2: efter högsta rangen fortsätter stegen med samma märke och en siffra
  { at: 1000, name: ['Master Detective', 'Mästerdetektiv'], num: 'II' },
  { at: 1500, name: ['Master Detective', 'Mästerdetektiv'], num: 'III' },
  { at: 2200, name: ['Master Detective', 'Mästerdetektiv'], num: 'IV' },
  { at: 3000, name: ['Master Detective', 'Mästerdetektiv'], num: 'V' },
];
export const MASTER = 3;   // första steget av högsta rangen (prestationen, märket)
export const rankName = (i) => { const r = RANKS[Math.max(0, Math.min(RANKS.length - 1, i | 0))]; return L(r.name) + (r.num ? ' ' + r.num : ''); };
export function rankOf(rp) { let i = 0; RANKS.forEach((r, k) => { if (rp >= r.at) i = k; }); return i; }

export const DISTRICTS = {
  lantern: { name: ['Lantern Quarter', 'Lyktkvarteren'], blurb: ['Cobbled lanes around the Inkhorn. Eight cases and the riddle of the ink-stained letters.', 'Kullerstensgränder kring Bläckhornet. Åtta fall och gåtan med de bläckfläckade breven.'], free: true },
  harbor: { name: ['The Harbor', 'Hamnen'], blurb: ['Ten cases among masts and crates, and the secret of the lighthouse log.', 'Tio fall bland master och lådor, och hemligheten i fyrens loggbok.'], product: 'harbor', freeN: 1 },
  market: { name: ['The Market', 'Marknaden'], blurb: ['The fog has lifted over the night market. Eight harder cases, and the riddle of the scales that lie.', 'Dimman har lättat över nattmarknaden. Åtta svårare fall, och gåtan med vågarna som ljuger.'], product: 'market', freeN: 1, isNew: '1.1' },
  castle: { name: ['Castle Hill', 'Slottsbacken'], blurb: ['The fog has not lifted here yet. New cases arrive in a coming update.', 'Dimman har inte lättat här än. Nya fall kommer i en uppdatering.'], soon: true },
};

// smeknamn för kompislistan (ingen textinmatning, inga riktiga namn)
export const NICK_A = ['Foggy', 'Brass', 'Inky', 'Quiet', 'Lantern', 'Salty', 'Copper', 'Velvet', 'Midnight', 'Clever', 'Misty', 'Golden', 'Pepper', 'Harbor', 'Candle', 'Marble'];
export const NICK_B = ['Owl', 'Sleuth', 'Magpie', 'Fox', 'Raven', 'Otter', 'Badger', 'Moth', 'Heron', 'Tabby', 'Gull', 'Hound', 'Wren', 'Lynx', 'Beetle', 'Sparrow'];

// «Fler spel från 8bitcat»: RESERVLISTAN utan nät. Rutan läser annars listan från appar.8bitcat.io/flerspel
// (js/flerspel8.js: App Store direkt, bara spel som är ute, uppdateras av sig själv). Ikonerna: img/more/<id>.jpg.
export const MORE = [
  { id: '6818844405', b: 'io.eightbitcat.pixelcity', sv: 'Pixelcity: Familj & husdjur', en: 'Pixelcity: Life Sim' },
  { id: '6844266864', b: 'io.eightbitcat.sifferkriget', sv: 'Add & Conquer', en: 'Add & Conquer' },
  { id: '6845627013', b: 'io.eightbitcat.kurvkungen', sv: 'Kurvkungen', en: 'Kurvkungen' },
  { id: '6845551031', b: 'io.eightbitcat.flodstaden', sv: 'Survive the Sea', en: 'Survive the Sea' },
  { id: '6843474604', b: 'io.eightbitcat.moondust', sv: 'Moon Dust Inc', en: 'Moon Dust Inc' },
  { id: '6843512242', b: 'io.eightbitcat.eldvakt', sv: 'Last Fire: Survive the Night', en: 'Last Fire: Survive the Night' },
  { id: '6839119728', b: 'io.eightbitcat.mobilfabriken', sv: 'Mobilfabriken: Tycoon', en: 'Smartphone Empire: Tycoon' },
  { id: '6840295031', b: 'io.eightbitcat.imperium', sv: 'Imperium: Lagar & Nationer', en: 'Imperium: Laws & Nations' },
  { id: '6843678986', b: 'io.eightbitcat.jupiterincident.lite', sv: '2011 Jupiter Incident Lite', en: '2011 Jupiter Incident Lite' },
];
