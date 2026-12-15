// Dagens fall: byggs ur en logikmall och datumet, så att alla spelare får samma fall samma dag.
// Mallen: tre misstänkta, en skyldig. Fyra spår bygger på den skyldiges kännetecken (stövlar, hand, längd, hår, vana,
// ämne) och utesluter var och en av de oskyldiga minst en gång – helst så att inget enskilt spår räcker. Ett femte
// spår är ett alibi för en av de oskyldiga. validate() (cases.js) kontrollerar att exakt en misstänkt passar.
import { CAST, TOWNSFOLK } from './data.js';
import { validate, firstName } from './cases.js';
import { nm } from './i18n.js';

function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
const hash = (s) => { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; };

// försvunna saker: bild, titel, hur klienten säger det
const LOST = [
  ['pocketwatch', ['The Wandering Watch', 'Klockan på vift'], ['my pocket watch', 'min fickklocka']],
  ['pumpkin', ['The Prize Pumpkin', 'Den prisade pumpan'], ['my prize pumpkin', 'min prisade pumpa']],
  ['mayorhat', ['The Hat That Left', 'Hatten som gick'], ['my best hat', 'min finaste hatt']],
  ['pie', ['The Vanishing Pie', 'Pajen som försvann'], ['my plum pie', 'min plommonpaj']],
  ['key', ['The Brass Key', 'Mässingsnyckeln'], ['my brass key', 'min mässingsnyckel']],
  ['lantern', ['The Lost Lantern', 'Den borttappade lyktan'], ['my storm lantern', 'min stormlykta']],
  ['book', ['The Borrowed Book', 'Den lånade boken'], ['my favourite book', 'min älsklingsbok']],
  ['accordion', ['The Quiet Accordion', 'Det tysta dragspelet'], ['my accordion', 'mitt dragspel']],
  ['medal', ['The Missing Medal', 'Medaljen som saknas'], ['my regatta medal', 'min regattamedalj']],
  ['weathervane', ['The Weathervane', 'Vindflöjeln'], ['my weathervane', 'min vindflöjel']],
  ['bell', ['The Silent Bell', 'Den tysta klockan'], ['my shop bell', 'min butiksklocka']],
  ['letter', ['The Unread Letter', 'Det olästa brevet'], ['an important letter', 'ett viktigt brev']],
  ['map', ['The Old Map', 'Den gamla kartan'], ['my old sea map', 'mitt gamla sjökort']],
  ['teapot', ['The Teapot Affair', 'Tekannans gåta'], ['my blue teapot', 'min blå tekanna']],
  ['cup', ['The Silver Cup', 'Silverpokalen'], ['my silver cup', 'min silverpokal']],
  ['violin', ['The Stolen Tune', 'Den stulna melodin'], ['my violin', 'min fiol']],
  ['painting', ['The Empty Frame', 'Den tomma ramen'], ['my little painting', 'min lilla tavla']],
  ['ring', ['The Ring', 'Ringen'], ['my signet ring', 'min signetring']],
  ['spyglass', ['The Spyglass', 'Kikaren'], ['my spyglass', 'min kikare']],
  ['cheese', ['The Great Cheese', 'Den stora osten'], ['a whole wheel of cheese', 'en hel ost']],
  ['compass', ['The Lost Compass', 'Kompassen på villovägar'], ['my compass', 'min kompass']],
  ['music_box', ['The Music Box', 'Speldosan'], ['my music box', 'min speldosa']],
  ['candlestick', ['The Candlestick', 'Ljusstaken'], ['my silver candlestick', 'min silverljusstake']],
  ['umbrella', ['The Umbrella', 'Paraplyet'], ['my good umbrella', 'mitt bra paraply']],
  ['birdcage', ['The Empty Cage', 'Den tomma buren'], ['my birdcage', 'min fågelbur']],
  ['bottle_ship', ['The Ship in a Bottle', 'Flaskskeppet'], ['my ship in a bottle', 'mitt flaskskepp']],
  ['stamp_album', ['The Stamp Album', 'Frimärksalbumet'], ['my stamp album', 'mitt frimärksalbum']],
  ['fishing_rod', ['The Lucky Rod', 'Det lyckosamma spöet'], ['my lucky fishing rod', 'mitt lyckospö']],
];
// 1.1: Marknadens folk, platser och saker kommer in i dagens fall från det här datumet. Före det byggs fallen exakt
// som i 1.0, så att alla (även de som inte hunnit uppdatera) får samma fall samma dag och arkivet inte ändras.
export const NEW_FROM = '2027-01-18';
const LOST_NEW = [
  ['scales', ['The Crooked Scales', 'Den sneda vågen'], ['my brass scales', 'min mässingsvåg']],
  ['puppet', ['The Runaway Puppet', 'Dockan som rymde'], ['my best marionette', 'min bästa marionett']],
  ['honey_jar', ['The Honey Jar', 'Honungsburken'], ['my jar of heather honey', 'min burk ljunghonung']],
  ['crystal_ball', ['The Clouded Crystal', 'Den grumliga kulan'], ['my crystal ball', 'min kristallkula']],
  ['carpet', ['The Rolled Rug', 'Den hoprullade mattan'], ['my best rug', 'min finaste matta']],
  ['spice_box', ['The Spice Box', 'Kryddskrinet'], ['my spice box', 'mitt kryddskrin']],
  ['cashbox', ['The Cash Box', 'Kassaskrinet'], ['my cash box', 'mitt kassaskrin']],
];
const PLACE_NEW = { market: ['at the night market', 'på nattmarknaden'], puppet: ['in the puppet wagon', 'i dockteatervagnen'], teller: ['in the fortune tent', 'i spåtältet'] };
const PLACE = {
  inn: ['in the Inkhorn taproom', 'i Bläckhornets skänkrum'], clockshop: ['in the clock shop', 'i urmakeriet'], bakery: ['in the bakery', 'i bageriet'],
  library: ['in the library', 'på biblioteket'], townhall: ['in the town hall', 'i rådhuset'], lighthouse: ['up in the lighthouse', 'uppe i fyren'],
  warehouse: ['in the harbor warehouse', 'i hamnmagasinet'], street: ['in Lantern Lane', 'i Lyktgränd'], square: ['on the square', 'på torget'],
  garden: ['by the greenhouse', 'vid växthuset'], quay: ['on the quay', 'på kajen'],
};
// spår efter kännetecken: bild, namn, vad man ser, anteckning
const T = {
  boots: {
    big: ['prints_big', ['Large boot prints', 'Stora stövelavtryck'], ['Heavy prints, deep in the dust. Whoever walked here has big feet.', 'Tunga avtryck, djupt i dammet. Den som gick här har stora fötter.'], ['The culprit wears big boots.', 'Den skyldige har stora stövlar.']],
    small: ['prints_small', ['Small boot prints', 'Små stövelavtryck'], ['Neat little prints with narrow heels. Small boots.', 'Prydliga små avtryck med smala klackar. Små stövlar.'], ['The culprit wears small boots.', 'Den skyldige har små stövlar.']],
  },
  hand: {
    left: ['rope_knot', ['Left-handed knot', 'Vänsterknop'], ['The cord was retied afterwards, and the knot turns the wrong way round. A left-handed knot.', 'Snöret har knutits om efteråt, och knopen går åt fel håll. En vänsterhänt knop.'], ['The culprit is left-handed.', 'Den skyldige är vänsterhänt.']],
    right: ['ribbon', ['Cut ribbon', 'Avklippt band'], ['The ribbon was snipped clean, and the cut slants the way a right hand cuts.', 'Bandet är rent avklippt, och snittet lutar som när en högerhand klipper.'], ['The culprit is right-handed.', 'Den skyldige är högerhänt.']],
  },
  height: {
    tall: ['candle_stub', ['Snuffed candle', 'Släckt ljus'], ['The candle on the high bracket was pinched out. No chair was moved. Someone tall did that.', 'Ljuset på den höga hållaren är släckt med fingrarna. Ingen stol har flyttats. Det gjorde någon lång.'], ['The culprit is tall.', 'Den skyldige är lång.']],
    short: ['stool', ['Dragged stool', 'Framdragen pall'], ['A stool has been dragged over, with scuff marks on the seat. Someone needed the extra height.', 'En pall har dragits fram, med skrapmärken på sitsen. Någon behövde komma högre upp.'], ['The culprit is short.', 'Den skyldige är kort.']],
  },
  habit: {
    tea: ['tea_cup', ['Cup of tea', 'Tekopp'], ['A cup of tea, half drunk and still lukewarm. Somebody made themselves at home.', 'En tekopp, halvt urdrucken och fortfarande ljummen. Någon gjorde sig hemmastadd.'], ['The culprit drinks tea.', 'Den skyldige dricker te.']],
    pipe: ['pipe_ash', ['Pipe ash', 'Piptobak'], ['A small heap of pipe ash, knocked out against the edge. It still smells of smoke.', 'En liten hög aska ur en pipa, utknackad mot kanten. Den luktar fortfarande rök.'], ['The culprit smokes a pipe.', 'Den skyldige röker pipa.']],
    mint: ['peppermint', ['Peppermint wrapper', 'Pepparmintspapper'], ['A striped sweet wrapper that smells of peppermint. Fresh.', 'Ett randigt karamellpapper som luktar pepparmint. Färskt.'], ['The culprit eats peppermints.', 'Den skyldige äter pepparmint.']],
  },
  sub: {
    oil: ['oil_stain', ['Clock oil', 'Klockolja'], ['A drop of thin golden oil, the kind used on tiny gears.', 'En droppe tunn gyllene olja, sådan man smörjer små kugghjul med.']],
    fish: ['fish_scales', ['Fish scales', 'Fiskfjäll'], ['A few silver fish scales, glinting like tiny coins.', 'Några silvriga fiskfjäll som glimmar som små mynt.']],
    pomade: ['pomade_tin', ['Lavender pomade', 'Lavendelpomada'], ['A greasy thumbprint that smells of lavender. Hair pomade.', 'Ett fett tumavtryck som luktar lavendel. Hårpomada.']],
    flour: ['flour', ['Dusting of flour', 'Mjöldamm'], ['A white handprint. Flour, fine as fog.', 'Ett vitt handavtryck. Mjöl, fint som dimma.']],
    lampoil: ['lampoil_can', ['Lamp oil', 'Lampolja'], ['A smear of heavy lamp oil. It smells like the lighthouse stairs.', 'En fläck tjock lampolja. Det luktar som trappan i fyren.']],
    soil: ['soil', ['Garden soil', 'Trädgårdsjord'], ['Crumbs of dark, rich soil with a bit of root in it.', 'Smulor av mörk, fet jord med en liten rot i.']],
    soot: ['soot', ['Soot smudge', 'Sotfläck'], ['A black smudge of soot at about shoulder height.', 'En svart sotfläck ungefär i axelhöjd.']],
    ink: ['ink_blot', ['Ink blot', 'Bläckplump'], ['A fresh blot of ink, and half an inky fingerprint beside it.', 'En färsk bläckplump, och ett halvt bläckigt fingeravtryck bredvid.']],
    perfume: ['perfume_bottle', ['Rose perfume', 'Rosenparfym'], ['The air here still smells of roses. Expensive ones.', 'Luften här luktar fortfarande rosor. Dyra rosor.']],
    wax: ['wax_drip', ['Moustache wax', 'Mustaschvax'], ['A dab of stiff wax with one black hair in it. Moustache wax.', 'En klick styvt vax med ett svart hårstrå i. Mustaschvax.']],
    tar: ['tar_smear', ['Smear of tar', 'Tjärfläck'], ['A sticky black smear of tar, the kind they use on boat hulls.', 'En kladdig svart tjärfläck, sådan man stryker båtskrov med.']],
    juice: ['juice_stain', ['Fruit juice', 'Fruktsaft'], ['A sticky red stain. Plum juice, by the smell.', 'En kladdig röd fläck. Plommonsaft, av lukten att döma.']],
    rosin: ['rosin_dust', ['Rosin dust', 'Hartsdamm'], ['A dusting of pale rosin, the kind musicians use.', 'Ett stråk av blek harts, sådan musiker använder.']],
    tallow: ['tallow_drip', ['Candle tallow', 'Stearindroppe'], ['A hardened drip of pale tallow. It was still soft an hour ago.', 'En stelnad droppe blek stearin. Den var mjuk för en timme sedan.']],
    glue: ['glue_pot', ['Bone glue', 'Benlim'], ['A sticky amber thread of bone glue, the kind that holds umbrella ribs.', 'En kladdig bärnstensgul tråd av benlim, sådant som håller paraplyspröt.']],
    spice: ['spice_dust', ['Spice dust', 'Kryddamm'], ['A pinch of red-gold dust. Cinnamon, clove and something secret.', 'En nypa rödgult damm. Kanel, nejlika och något hemligt.']],
    paint: ['paint_smear', ['Red paint', 'Röd färg'], ['A smear of bright red paint, the kind on a puppet\'s cheeks.', 'En fläck klarröd färg, sådan som dockor har på kinderna.']],
  },
};
const HAIR = { auburn: ['an auburn', 'ett kastanjebrunt'], grey: ['a grey', 'ett grått'], black: ['a black', 'ett svart'], blonde: ['a blonde', 'ett blont'], white: ['a white', 'ett vitt'], red: ['a red', 'ett rött'], brown: ['a brown', 'ett brunt'] };
const HAIRTEXT = (v) => [`${HAIR[v][0][0].toUpperCase() + HAIR[v][0].slice(1)} hair, caught on a splinter. It was not here this morning.`, `${HAIR[v][1][0].toUpperCase() + HAIR[v][1].slice(1)} hårstrå som fastnat på en sticka. Det fanns inte här i morse.`];
const HAIRNOTE = (v) => [`The culprit has ${HAIR[v][0].replace(/^an? /, '')} hair.`, `Den skyldige har ${HAIR[v][1].replace(/^ett /, '')} hår.`];
const SUBS = ['oil', 'fish', 'pomade', 'flour', 'lampoil', 'soil', 'soot', 'ink', 'perfume', 'wax', 'tar', 'juice', 'rosin', 'tallow', 'glue', 'spice', 'paint'];
const SUBNOTE = (v) => [`The culprit carries traces of ${({ oil: 'clock oil', fish: 'fish scales', pomade: 'hair pomade', flour: 'flour', lampoil: 'lamp oil', soil: 'garden soil', soot: 'soot', ink: 'ink', perfume: 'rose perfume', wax: 'moustache wax', tar: 'tar', juice: 'fruit juice', rosin: 'rosin', tallow: 'candle tallow', glue: 'bone glue', spice: 'spice dust', paint: 'red paint' })[v]}.`,
  `Den skyldige bär spår av ${({ oil: 'klockolja', fish: 'fiskfjäll', pomade: 'hårpomada', flour: 'mjöl', lampoil: 'lampolja', soil: 'jord', soot: 'sot', ink: 'bläck', perfume: 'rosenparfym', wax: 'mustaschvax', tar: 'tjära', juice: 'fruktsaft', rosin: 'harts', tallow: 'stearin', glue: 'benlim', spice: 'kryddamm', paint: 'röd färg' })[v]}.`];
// vad en misstänkt svarar när man visar ett spår: [stämmer in, stämmer inte]
const REACT = {
  boots: { big: [['Big boots, yes. So has half the harbor.', 'Stora stövlar, ja. Det har halva hamnen.'], ['Those? My feet are half that size. Look.', 'De där? Mina fötter är hälften så stora. Titta.']], small: [['Small boots are no crime, last I heard.', 'Små stövlar är väl inget brott, vad jag vet.'], ['Those little things? I would not get my toes in.', 'De där små? Jag skulle inte få i tårna.']] },
  hand: { left: [['Left-handed, yes. Since birth. What of it?', 'Vänsterhänt, ja. Sedan födseln. Än sen?'], ['I tie with my right hand, like any sensible person.', 'Jag knyter med höger hand, som vettigt folk.']], right: [['Most people are right-handed. Me too.', 'De flesta är högerhänta. Jag med.'], ['I do everything with my left. Ask anyone.', 'Jag gör allt med vänster hand. Fråga vem som helst.']] },
  height: { tall: [['I can reach high things. It is hardly my fault.', 'Jag når högt. Det är knappast mitt fel.'], ['Up there? I would need a ladder and a prayer.', 'Där uppe? Då behöver jag en stege och en bön.']], short: [['I use a stool for everything. So?', 'Jag använder pall till allt. Och?'], ['A stool? I duck under doorways.', 'En pall? Jag får ducka i dörrarna.']] },
  hair: [['That could be mine. I shed. It proves nothing.', 'Det kan vara mitt. Jag fäller. Det bevisar ingenting.'], ['Wrong colour entirely. See for yourself.', 'Helt fel färg. Se själv.']],
  habit: { tea: [['I do like my tea. Is that against the law now?', 'Jag tycker om mitt te. Är det olagligt nu?'], ['Tea? Dishwater. Not mine.', 'Te? Diskvatten. Inte mitt.']], pipe: [['I smoke a pipe. Half the quay does.', 'Jag röker pipa. Det gör halva kajen.'], ['Never touched a pipe in my life.', 'Jag har aldrig rört en pipa i hela mitt liv.']], mint: [['I may have dropped a wrapper. Somewhere. Sometime.', 'Jag kan ha tappat ett papper. Någonstans. Någon gång.'], ['Peppermints? They make me sneeze.', 'Pepparmint? Då nyser jag.']] },
  sub: [['I... well. That does look like mine, I suppose.', 'Jag... nåja. Det där ser ju ut som mitt, antar jag.'], ['Not from me. Smell my sleeve if you must.', 'Inte från mig. Lukta på min ärm om du måste.']],
};
// vad varje stadsbo säger först (alibi med personlighet)
const SAYS = {
  ada: ['I was regulating a mantel clock all evening. It takes both hands and total silence.', 'Jag justerade ett pendelur hela kvällen. Det kräver båda händerna och total tystnad.'],
  bertil: ['Mending nets. Same as every night. The nets do not gossip, so you will have to trust me.', 'Lagade nät. Som varje kväll. Näten skvallrar inte, så du får lita på mig.'],
  corvin: ['I was taking the evening air. A gentleman does not keep a timetable.', 'Jag tog kvällsluft. En gentleman för inte tidtabell.'],
  dolly: ['Kneading! Tomorrow\'s loaves do not make themselves, pet. Look at these arms.', 'Jag knådade! Morgondagens limpor bakar inte sig själva, vännen. Titta på de här armarna.'],
  edmund: ['Trimming the lamp. Then watching the water. Then trimming the lamp.', 'Putsade lampan. Sedan såg jag på vattnet. Sedan putsade jag lampan.'],
  fenna: ['Out picking night-blooming herbs. They only open in fog, you know.', 'Ute och plockade nattblommande örter. De öppnar sig bara i dimma, förstår du.'],
  gus: ['Lighting lamps from the square to the quay. Count them. Every one is lit.', 'Tände lyktor från torget till kajen. Räkna dem. Varenda en lyser.'],
  hattie: ['Running an inn, that is where I was. Somebody has to.', 'Jag skötte ett värdshus, där var jag. Någon måste.'],
  ivo: ['On my evening round. The post is never late and neither am I.', 'På kvällsrundan. Posten är aldrig sen och det är inte jag heller.'],
  juno: ['Selling the late edition. Sold eleven. Wanna buy the twelfth?', 'Sålde kvällsupplagan. Sålde elva. Vill du köpa den tolfte?'],
  mayor: ['I was composing a speech. An important one. They all are.', 'Jag skrev på ett tal. Ett viktigt. Det är de alla.'],
  rook: ['On patrol. Very alert. I may have rested my eyes near the fountain.', 'På patrull. Mycket vaksam. Jag kan ha vilat ögonen vid fontänen.'],
  sable: ['Shelving returns. Alphabetically. Unlike some people, books can be relied upon.', 'Jag ställde tillbaka böcker. I bokstavsordning. Till skillnad från vissa går böcker att lita på.'],
  marlow: ['Tied up the ferry at dusk and stayed aboard. A captain stays with his boat.', 'Förtöjde färjan i skymningen och stannade ombord. En kapten stannar vid sin båt.'],
  nell: ['Packing up my stall! Forty crates of plums do not carry themselves!', 'Jag packade ihop mitt stånd! Fyrtio lådor plommon bär inte sig själva!'],
  percy: ['Playing by the fountain. I was in the middle of a very long, very sad song.', 'Jag spelade vid fontänen. Jag var mitt i en väldigt lång och väldigt sorglig visa.'],
  tilda: ['Dipping candles. Forty dips a candle, and you cannot leave a vat of hot tallow alone.', 'Jag stöpte ljus. Fyrtio doppningar per ljus, och en gryta het stearin lämnar man inte ensam.'],
  oskar: ['Mending an umbrella for the mayor. Eight ribs, one of them stubborn. Like its owner.', 'Jag lagade ett paraply åt borgmästaren. Åtta spröt, varav ett envist. Som ägaren.'],
  mirabel: ['I was reading the cards. They told me you would ask. They did not say I had to answer.', 'Jag läste korten. De sa att du skulle fråga. De sa inte att jag måste svara.'],
  bram: ['Rehearsing! The dragon has a new voice. Want to hear it? No? Everyone says no.', 'Jag repeterade! Draken har fått ny röst. Vill du höra? Inte? Alla säger nej.'],
};
const SHRUG = [['I could not say.', 'Det kan jag inte svara på.'], ['Means nothing to me.', 'Det säger mig ingenting.'], ['Why show me that?', 'Varför visar du mig det där?'], ['Never seen it before.', 'Aldrig sett det förut.']];
const ALIBI = [
  ['ticket', ['Ferry ticket', 'Färjebiljett'], (n) => [`A punched ferry ticket in ${n}'s name, stamped this evening. ${n} was out on the water when it happened.`, `En klippt färjebiljett i ${n}s namn, stämplad i kväll. ${n} var ute på vattnet när det hände.`], (n) => [`${n} was on the evening ferry.`, `${n} var på kvällsfärjan.`], (n) => [`The ticket proves ${n} was on the ferry.`, `Biljetten visar att ${n} var på färjan.`]],
  ['torn_note', ['Choir list', 'Körlista'], (n) => [`A torn attendance list from choir practice. ${n} signed in at the start and out at the end.`, `En avriven närvarolista från körövningen. ${n} har skrivit in sig i början och ut i slutet.`], (n) => [`${n} was at choir practice all evening.`, `${n} var på körövning hela kvällen.`], (n) => [`The list proves ${n} was singing at the time.`, `Listan visar att ${n} stod och sjöng då.`]],
  ['newspaper', ['Evening paper', 'Kvällstidning'], (n) => [`Tonight's paper, with a photograph from the harvest raffle. There is ${n}, front row, at the very hour.`, `Kvällens tidning, med ett fotografi från skördelotteriet. Där står ${n}, längst fram, precis den timmen.`], (n) => [`${n} is in tonight's photograph from the raffle.`, `${n} syns på kvällens fotografi från lotteriet.`], (n) => [`The photograph shows ${n} at the raffle.`, `Fotografiet visar ${n} på lotteriet.`]],
];
const PROPS = [
  ['broom', ['Broom', 'Sopkvast'], ['A broom, leaning where it always leans. It has seen nothing.', 'En sopkvast som står där den alltid står. Den har inte sett någonting.']],
  ['bucket', ['Bucket', 'Hink'], ['A bucket of grey water. Blot the cat has been drinking from it again.', 'En hink med grått vatten. Katten Blot har druckit ur den igen.']],
  ['sack', ['Old sack', 'Gammal säck'], ['Just a sack. I checked inside anyway. More sack.', 'Bara en säck. Jag tittade i den ändå. Mer säck.']],
  ['crate_small', ['Small crate', 'Liten låda'], ['Nailed shut, and dusty. Nobody has opened this in years.', 'Igenspikad och dammig. Ingen har öppnat den här på åratal.']],
  ['barrel_small', ['Keg', 'Kagge'], ['Empty. It rings like a bell when I knock.', 'Tom. Den klingar som en klocka när jag knackar.']],
  ['basket', ['Basket', 'Korg'], ['A wicker basket with a few black cat hairs in it. Blot naps everywhere.', 'En flätad korg med några svarta katthår i. Blot sover överallt.']],
  ['mop', ['Mop', 'Mopp'], ['Still damp. Someone cleaned here today, but long before any of this.', 'Fortfarande fuktig. Någon städade här i dag, men långt före allt det här.']],
  ['flowerpot', ['Flowerpot', 'Blomkruka'], ['A geranium, doing its best in the fog.', 'En pelargon som gör sitt bästa i dimman.']],
  ['book_stack', ['Stack of books', 'Bokhög'], ['Overdue library books. Sable would have opinions.', 'Försenade biblioteksböcker. Sable skulle ha åsikter.']],
  ['prints_paw', ['Paw prints', 'Tassavtryck'], ['Small inky paw prints, one of them paler than the rest. Blot was here. Blot is always here.', 'Små bläckiga tassavtryck, ett av dem ljusare än de andra. Blot var här. Blot är alltid här.']],
];
const MOTIVE = [
  [(it) => `Fine! I borrowed ${it}. Only to show my aunt. She never believes a word I say.`, (it) => `Ja ja! Jag lånade ${it}. Bara för att visa moster. Hon tror aldrig på ett ord jag säger.`],
  [(it) => `All right. I took ${it} to win a bet. I was going to bring it back by breakfast.`, (it) => `Nåväl. Jag tog ${it} för att vinna ett vad. Jag skulle lämna tillbaka ${it} före frukost.`],
  [(it) => `It was me. I wanted to polish ${it} as a surprise, and then I could not find the polish.`, (it) => `Det var jag. Jag ville putsa ${it} som en överraskning, och sedan hittade jag inte putsmedlet.`],
  [(it) => `Yes, yes. I hid ${it}. It was meant to be a birthday joke. The birthday is not until Thursday.`, (it) => `Ja, ja. Jag gömde ${it}. Det skulle vara ett födelsedagsskämt. Födelsedagen är inte förrän på torsdag.`],
  [(it) => `I confess. I only wanted to hold ${it} for one evening. Is that so strange?`, (it) => `Jag erkänner. Jag ville bara ha ${it} en enda kväll. Är det så konstigt?`],
  [(it) => `You have me. I needed ${it} for my photograph in the paper. I look so much better with it.`, (it) => `Du har mig. Jag behövde ${it} till mitt fotografi i tidningen. Jag blir så mycket stiligare med ${it}.`],
];
const ITEM_THEIR = (lost) => [lost[2][0].replace(/^my /, 'the ').replace(/^an? /, 'the '), /^(mitt|ett) /.test(lost[2][1]) ? 'det' : 'den'];

const INTRO0 = (lost, pl) => [`Porter! ${lost[2][0][0].toUpperCase() + lost[2][0].slice(1)} is gone. It was right here ${pl[0]} an hour ago.`, `Portier! ${lost[2][1][0].toUpperCase() + lost[2][1].slice(1)} är borta. Den fanns här ${pl[1]} för en timme sedan.`.replace(/(Mitt|Ett) ([^.]*) är borta\. Den/, '$1 $2 är borta. Det')];
const INTRO1 = (a, b, c) => [`Only three people came by this evening: ${a}, ${b} and ${c}.`, `Bara tre personer kom förbi i kväll: ${a}, ${b} och ${c}.`];
const CONFESS0 = (mot, lost) => { const their = ITEM_THEIR(lost); return [mot[0](their[0]), mot[1](their[1])]; };
const CONFESS1 = (n) => [`Honestly, ${n}! You could simply have asked.`, `Ärligt talat, ${n}! Du kunde ju bara ha frågat.`];
const CONFESS2 = (n) => [`Case closed. ${n} has it back, and Quillmoor can sleep. Until tomorrow.`, `Fallet är löst. ${n} har fått tillbaka sin sak, och Quillmoor kan sova. Till i morgon.`];
// All text som byggs när ett dagsfall skapas, uppräknad för översättningen (tools/sprak.mjs): [en, sv, förklaring].
// Namn står som {0}, {1}, {2}; i «Porter! …» är {0} platsen (t.ex. «in the bakery»).
export function dynText() {
  const ut = [], ph = (fn, n) => fn(...Array.from({ length: n }, (_, i) => `{${i}}`));
  for (const v of Object.keys(HAIR)) { ut.push([...HAIRTEXT(v), 'clue found in the scene: a hair']); ut.push([...HAIRNOTE(v), 'notebook line about the culprit']); }
  for (const v of SUBS) ut.push([...SUBNOTE(v), 'notebook line about the culprit']);
  for (const al of ALIBI) for (const i of [2, 3, 4]) ut.push([...ph(al[i], 1), 'alibi clue; {0} is a first name']);
  for (const lost of [...LOST, ...LOST_NEW]) {
    ut.push([...INTRO0(lost, ['{0}', '{0}']), 'client opens the daily case; {0} is a place phrase such as "in the bakery" / "on the square"']);
    for (const mot of MOTIVE) ut.push([...CONFESS0(mot, lost), 'the culprit confesses, light-hearted']);
  }
  ut.push([...ph(INTRO1, 3), 'client; {0} {1} {2} are first names']);
  ut.push([...ph(CONFESS1, 1), 'client to the culprit; {0} is a first name']);
  ut.push([...ph(CONFESS2, 1), 'the porter (player) closes the case; {0} is the client\'s first name']);
  return ut;
}

function shuffle(r, a) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
const pick = (r, a) => a[Math.floor(r() * a.length)];

export const DAY0 = Date.UTC(2026, 11, 13);
export const dayNumber = (date) => Math.round((Date.parse(date + 'T00:00:00Z') - DAY0) / 864e5) + 1;

export function dailyCase(date) {
  for (let attempt = 0; attempt < 50; attempt++) {
    const r = rng(hash('quillmoor-' + date + '-' + attempt));
    const cs = build(r, date);
    if (cs && !validate(cs).length) return cs;
  }
  throw new Error('dagsfall gick inte att bygga: ' + date);
}
function build(r, date) {
  const ny = date >= NEW_FROM;
  const folk = shuffle(r, ny ? TOWNSFOLK : TOWNSFOLK.filter((w) => !CAST[w].since)), sus = folk.slice(0, 3), client = folk[3];
  const culprit = sus[Math.floor(r() * 3)], inn = sus.filter((w) => w !== culprit);
  const C = CAST[culprit];
  const lost = pick(r, ny ? [...LOST, ...LOST_NEW] : LOST), scene = pick(r, ny ? [...Object.keys(PLACE), ...Object.keys(PLACE_NEW)] : Object.keys(PLACE));
  // vilka kännetecken utesluter vem?
  const kinds = ['boots', 'hand', 'height', 'hair', 'habit', 'sub'];
  const out = Object.fromEntries(kinds.map((k) => [k, inn.filter((w) => CAST[w][k] !== C[k])]));
  const useful = shuffle(r, kinds.filter((k) => out[k].length));
  // helst fyra spår där inget ensamt utesluter båda oskyldiga
  const single = useful.filter((k) => out[k].length === 1);
  let chosen = null;
  for (const a of single) for (const b of single) if (out[a][0] !== out[b][0]) { chosen = [a, b]; break; }
  if (!chosen) {
    const both = useful.find((k) => out[k].length === 2);
    if (!both) return null;
    chosen = [both];
  }
  // fyll på till fyra med spår som stämmer på den skyldige (även sådana som inte utesluter någon ger färg)
  for (const k of shuffle(r, kinds)) { if (chosen.length >= 4) break; if (!chosen.includes(k) && out[k].length < 2) chosen.push(k); }
  for (const k of shuffle(r, kinds)) { if (chosen.length >= 4) break; if (!chosen.includes(k)) chosen.push(k); }
  chosen = shuffle(r, chosen);
  const clues = {}, objects = [];
  const spots = shuffle(r, ['s1', 's2', 's3', 's4', 's5', 's6', 's7']);
  for (const k of chosen) {
    const v = C[k];
    let spr, name, text, note;
    if (k === 'hair') { spr = 'hair_' + v; name = ['A single hair', 'Ett hårstrå']; text = HAIRTEXT(v); note = HAIRNOTE(v); } else if (k === 'sub') { [spr, name, text] = T.sub[v]; note = SUBNOTE(v); } else [spr, name, text, note] = T[k][v];
    clues[k] = { spr, trait: k, val: v, name, note };
    objects.push({ at: spots.pop(), spr, clue: k, name, text });
  }
  // alibi för en av de oskyldiga
  const who = pick(r, inn), al = pick(r, ALIBI), n = firstName(who);
  clues.alibi = { spr: al[0], name: al[1], note: nm(al[3], n), fits: { [who]: 0 }, no: { [who]: nm(al[4], n) } };
  objects.push({ at: spots.pop(), spr: al[0], clue: 'alibi', name: al[1], text: nm(al[2], n) });
  for (const p of shuffle(r, PROPS).slice(0, 2)) objects.push({ at: spots.pop(), spr: p[0], name: p[1], text: p[2] });
  objects.push({ at: 'window', name: ['The window', 'Fönstret'], text: ['Shut tight against the fog. Nobody came or went this way.', 'Ordentligt stängt mot dimman. Ingen har kommit eller gått den här vägen.'] });
  objects.push({ at: 'door', name: ['The door', 'Dörren'], text: ['The door was unlocked all evening. Anyone could have walked in. Three people did.', 'Dörren stod olåst hela kvällen. Vem som helst kunde gå in. Tre personer gjorde det.'] });
  const reactFor = (w) => {
    const out2 = {};
    for (const k of chosen) { const yes = CAST[w][k] === C[k]; const R = REACT[k]; const pair = Array.isArray(R) ? R : R[C[k]]; out2[k] = pair[yes ? 0 : 1]; }
    if (w === who) out2.alibi = [`There, you see? That is me. I told you.`, `Där ser du. Det är jag. Jag sa ju det.`];
    return out2;
  };
  const names = sus.map((w) => firstName(w));
  const mot = pick(r, MOTIVE), place = PLACE[scene] || PLACE_NEW[scene];
  const cn = firstName(client);
  return {
    id: 'd' + date, daily: date, district: 'daily', n: dayNumber(date), title: lost[1], client, scene, lost: lost[0],
    intro: [
      [client, nm((pl) => INTRO0(lost, pl), place), 'shock'],
      [client, nm(INTRO1, ...names)],
      ['you', ['Then one of them knows more than they are saying. Let me look around.', 'Då vet en av dem mer än den säger. Låt mig se mig omkring.'], 'happy'],
    ],
    objects, clues,
    suspects: sus.map((w, i) => ({ who: w, says: SAYS[w], shrug: SHRUG[(i + Math.floor(r() * 4)) % 4], react: reactFor(w) })),
    culprit,
    confess: [
      [culprit, CONFESS0(mot, lost), 'shock'],
      [client, nm(CONFESS1, firstName(culprit))],
      ['you', nm(CONFESS2, cn), 'happy'],
    ],
  };
}
