# Överlämning – Quillmoor Cases

## LJUDET PÅ IPHONE (16 dec 2026, superprio) – 1.0.2 är ute som självuppdatering

- **Ute nu:** spelversion **1.0.2 «Ljudet spelas nu på iPhone»** (tagg `v1.0.2`, commit `e21718b`), släppt från den publicerade 1.0.1-linjen, inte från main. Pages visar 1.0.2 och paketets sha256 stämmer (`9a8bbc62…6075f`). Appen 1.0 (bygge 2) hämtar den vid nästa start och byter efter en omstart.
- **Varför inte `slapp.mjs`:** det skriptet pushar main, och main innehåller 1.1/1.2 som inte får publiceras förrän Apple har godkänt 1.1. Släppet gjordes för hand i en worktree från `origin/main` och pushades som `main`. Det är sedan inlagt i lokala main (`9d00dcf`), så nästa push går rakt fram.
- **origin/main = 1.0.2. Lokala main ligger före (1.1 + 1.2) och är fortfarande inte pushad.**
- **VIKTIGT för 1.1:** bygge 3 (hos Apple, dras inte tillbaka) byggdes före rättningen och har ljudfelet inbyggt. Släpp därför **`node tools/slapp.mjs 1.1.1 "…"`** (inte 1.1.0) när 1.1 är godkänd: appen hämtar bara en version som är nyare än den inbyggda 1.1.0. Men main är nu 1.2.0 med halvfärdiga språk. Är 1.2 inte klar då, släpp 1.1.1 från commit `6368d8d` (1.1 + ljudrättningen) på samma sätt som 1.0.2. Bygget av 1.2 får rättningen av sig självt.
- **Prov:** `node tools/ljud-prov.mjs` låtsas att filservern svarar ljudfiler med status 0 och kräver att alla avkodas (34 av 34; utan rättningen 0 och underkänt). `play-test` 31 fall utan fel på main (ett varv gav «1 fel», nästa varv 0 – ostadigt, se punkt 4 nedan).
- **Inte gjort:** ingen har lyssnat på en riktig iPhone. Öppna appen, stäng den, öppna igen (versionsraden ska visa 1.0.2) och lyssna på musik och tryckljud.

## PAUSAD 15 dec 2026 kl. 22:30 – mitt i 1.2 «15 språk» (tornet: mappen flyttas till C:)

**1.1 bygge 3 ligger hos Apple** (inskick c70e9faf, WAITING_FOR_REVIEW, AFTER_APPROVAL). Dra inte tillbaka den.
**Inget är pushat.** Repot är publikt och en push lägger ut spelet (självuppdatering), så pusha inte förrän 1.1 är godkänd.
Uppdraget: `D:\GamesProjects\kontrolltorn\app\data\start-1797363889974.txt` (grundregel 0: 15 språk, hela vägen till TestFlight och inskick).

### Klart och committat
- Språkstödet i spelet: `js/i18n.js` (15 språk, tabell per språk i `js/lang/<kod>.js`), accentbokstäver i `js/font.js`, språkväljare under Inställningar, mallar för text som byggs i farten (`nm()` i gen.js och cases.js).
- Verktygen: `tools/sprak.mjs` (utdrag | koll | bygg), `tools/sprak-prov.mjs` (skärmbilder per språk), `tools/font-prov.mjs`, briefen `docs/OVERSATTNING.md`.
- Butiken läser 15 språk: `app/tools/butik-sprak.mjs`, `asc-app.mjs` (`app/appstore-<kod>.md`), `asc-iap.mjs`, `asc-event.mjs`, `tools/gc-bygg.mjs`, `tools/storebilder.mjs nya|alla`.
- Servern: `server/src/texter.js` byggs av `sprak.mjs bygg`; `/reg` tar emot alla 15 språkkoder. **Inte utlagd.**
- `ios-linux/mall/Info.plist` anmäler 15 språk. Versionen är 1.2 (`js/config.js` 1.2.0, `app/package.json` 1.2).

### Översättningen: 1 av 13 språk klart
13 agenter startades, en per språk. Tolv stoppades av användningsgränsen (nollställs 01:10) och är borta efter omstarten.
Filerna de hann skriva ligger kvar i `lang/<kod>/` och är committade. Varje språk ska ha 19 json-filer + `_ordlista.md` + `app/appstore-<kod>.md`.

| Språk | Saknas |
|---|---|
| cs | inget – `koll cs` ger 0 fel |
| id | butik, appstore-id.md |
| tr | market-4, butik, appstore |
| da, fi | market-3, market-4, butik, appstore |
| es | market-2..4, butik, appstore |
| it, nb | market-1..4, butik, appstore |
| de, pt | harbor-4, market-1..4, butik, appstore |
| fr | harbor-2..4, market-1..4, appstore (butik finns) |
| nl, pl | harbor-3..4, market-1..4, butik, appstore |

### Nästa steg, i ordning
1. Starta en agent per ofärdigt språk: «läs docs/OVERSATTNING.md och lang/<kod>/_ordlista.md, skriv bara de filer som saknas (tabellen ovan), kör `node tools/sprak.mjs koll <kod> --langa` till 0 fel». Kör hellre 4–5 åt gången än 12, så att gränsen inte slår till igen.
2. `node tools/sprak.mjs bygg` → `js/lang/*.js` och `server/src/texter.js`. `node tools/gc-bygg.mjs` → `app/gamecenter.json` på 15 språk.
3. `node tools/sprak-prov.mjs <kod>` per språk och titta på bilderna i full storlek (text som sticker ut ur knappar och rutor). Fallet m1 och dagens fall är ännu inte sedda med en tabell laddad.
4. **`node tools/play-test.mjs` slutade med «2 fel»** efter språkändringarna. Raderna hann jag inte läsa. Kör om och rätta innan bygge. Godkända efter ändringarna: fallkoll (26 fall, 60 dagar, 0 fel), guide-prov, prov-11. Inte körda: dela-prov, utan-nat.
5. Lägg ut servern (`bash tools/server-deploy.sh`, tar ~10 min) och kör `node server/test.mjs`.
6. `node tools/storebilder.mjs nya` (skärmbilder på 13 språk), `python D:/GamesProjects/inskickskoll.py`, bygg 1.2 via byggkön, `asc-testflight.mjs`.
7. ASC (texter på 13 språk, köpens och Game Centers lokaliseringar, version 1.2, inskick) går först när 1.1 är godkänd. Varje lokalisering av en prestation behöver sin egen bild.
8. Svara tornet per punkt och kör `klart.mjs --app 'Quillmoor Cases' --typ regler --text '…'`.

### Öppet från översättaren (cs)
- Lösa ord som «lupy» böjs efter antal i tjeckiska och polska; spelet sätter ihop dem utan böjning. Se över raderna med antal.
- Källfel: i fall m7 väger Nells pund 13 uns, i m1/m2 14. Kontrollera `js/cases/market.js`.

### Kvar från 1.1 när Apple godkänt
`git push` + `node tools/slapp.mjs 1.1.1 "Marknaden är öppen"` (1.1.1, se ljudavsnittet överst), `node tools/nyhet-push.mjs start`, händelsen `asc-event.mjs skapa marknaden --start <datum>` + `skicka marknaden`. Tomt inskicksutkast 8c0f7442 ligger kvar i ASC.
OBS: `app/appstore.md` och `appstore-en.md` beskriver nu 1.2. Blir 1.1 avslagen, kör inte `asc-app.mjs version` mot 1.1 utan att läsa dem först.

---


## Läget nu
- **App Store:** 1.0 (bygge 2) är ute. **1.1 (bygge 3) är inskickad till App Review 15 dec kl. 18:05**, inskick `c70e9faf-dc5c-43fc-b506-412c4b14107b`, `WAITING_FOR_REVIEW`, släpps automatiskt efter godkännande. I samma inskick: de fyra nya köpen, 3 topplistor och 14 prestationer.
- **TestFlight:** bygge 3 är `IN_BETA_TESTING`, Carl står som `INSTALLED`.
- **Spelversion i repot:** 1.1.0. **Inget är pushat** till GitHub: webben och självuppdateringen ligger kvar på 1.0.1 tills Apple har godkänt 1.1 (repot är publikt, en push publicerar spelet).
- Apple ID 6846835917, bundle-id `io.eightbitcat.quillmoor`.

## Klart i den här sessionen (E1–E6)
- **E1:** Marknaden, 8 svårare fall (m1–m8 i `js/cases/market.js`, granskning i `docs/FALL-MARKET.md`), 18 → 26 handgjorda fall. Varje misstänkt svarar bara på en ledtråd (`hard: true`). m1 är gratis. Tre nya miljöer (market, puppet, teller).
- **E2:** fyra nya stadsbor (Tilda, Oskar, Mirabel, Bram) i `js/data.js`. Dagens fall använder dem från 2027-01-18 (`NEW_FROM` i `js/gen.js`).
- **E3:** 8 kuriosa, fyra samlingar, garderob med 9 rockar, troféerna 19–26 (`js/meta.js`, skärmarna i `js/screens.js`).
- **E4:** fyra nya köp i ASC (`READY_TO_SUBMIT`, 174 länder utan Kina): `market` 2,99, `starter` 0,99, `coats` 1,99, `lupps100` 19,99 USD. Inget gammalt pris är ändrat. A/B på startpaketet (`live.json`, `js/meta.js`).
- **E5:** 7 uppdrag, 14 Game Center-prestationer (1 000 p) och 3 topplistor (`app/gamecenter.json`, byggs av `tools/gc-bygg.mjs`), händelsen «Marknadsfesten» i spelet och som utkast i ASC (id 6847632337, `app/tools/asc-event.mjs`).
- **E6:** «Nytt»-märken, rutan «Nytt i Quillmoor», lokal påminnelse, serverpush till dem som slutat spela (servern driftsatt, kampanjen avstängd).
- **Guiden:** sju steg i första fallet där spelaren trycker på det utpekade (`js/play.js`, prov `tools/guide-prov.mjs`).
- **Appen:** Game Center-plugin (`app/plugins/quillmoor-gamecenter`), delningstillägget, rättigheten `com.apple.developer.game-center`.

## Väntar
- **Apples granskning av 1.1.** Dra inte tillbaka inskicket. Läget: `node app/tools/asc-app.mjs inskick`.
- **När Apple har godkänt 1.1 och den är ute:**
  1. `git push` och `node tools/slapp.mjs 1.1.1 "Marknaden är öppen"` (1.1.1, inte 1.1.0: bygge 3 har ljudfelet inbyggt) (webben, `live.json`, självuppdateringen).
  2. `node tools/nyhet-push.mjs start` (pushen «Nytt kvarter öppet!» till dem som slutat spela).
  3. Händelsen: `node app/tools/asc-event.mjs skapa marknaden --start <dagen 1.1 är ute>` och `skicka marknaden`.

## Nästa steg (när någon ber om det)
- 15 språk (grundregel 0). Spelet är engelska + svenska; fallen är mycket text.
- AI-ljud till Marknadens miljöer via grafikkön (släpps som självuppdatering).
- Prova Game Center och köpen på en riktig iPhone från TestFlight.
- Slottsbacken står kvar som «kommer senare» på kartan.

## Öppna frågor
- Inga som stoppar. Besluten och de rekommenderade valen står i `BESLUT.md`, avsnittet «15 dec, expansionen 1.1».

## Kända svagheter
- Ett tomt inskicksutkast `8c0f7442` ligger kvar i App Store Connect (skapat 15 dec 18:07 när två sessioner körde `asc-app.mjs skicka` samtidigt). Det går inte att avbryta («not in cancellable state») och gör ingen skada; `skicka` återanvänder det nästa gång.
- m5–m8 har samma logiska skelett (en uteslutning per oskyldig). Detaljer i slutet av `docs/FALL-MARKET.md`.
- Tilda är den minst särpräglade av de nya figurerna, och turkos/midnattsblå rock ligger nära grön/marinblå i liten storlek.
- ASC-nyckeln delas av alla sessioner och timkvoten tar slut (429). `asc-app.mjs` väntar nu 60 s per anrop och följer tornets paus `_lock/asc-paus.json`.
- `wrangler` är mycket långsamt på den här datorn (10 min för en driftsättning). `bash tools/server-deploy.sh` går igenom, men vänta.

## Bevis
- Commits (lokalt, inte pushade): `0c72888` grafik, `5f16812` server, `b3f7df3` app och butik, `315cdbb` spelet 1.1, `9a50407` integritetssidan, `8e728bc` Game Center-rättigheten.
- Bygget: `shots/bygg-1.1.log` (inskickskoll 0 fel, 1 varning om iPad-bilder, som finns sedan 1.0).
- Prov: `node tools/fallkoll.mjs --dagar 365` (26 fall + 365 dagsfall, 0 fel), `node tools/play-test.mjs` (31 fall utan fel), `node tools/prov-11.mjs en|sv`, `node tools/guide-prov.mjs` (godkänt), `node tools/dela-prov.mjs` (allt OK), `node tools/utan-nat.mjs` (1,5 s, fall öppet), `node server/test.mjs` (godkänt).
- Bilder (ignoreras av git): `shots/11-*.png`, `shots/mk-*.png`, `shots/guide-*.png`, `shots/a3-ark.png`, `shots/gc-ark.png`, `shots/event-ark.png`.
