# Beslut (Carl frågas inte – rekommenderat val, en rad per beslut)

- 2026-12-13 Namnet «Quillmoor Cases» var ledigt och är reserverat i App Store Connect: bundle-id io.eightbitcat.quillmoor, Apple ID 6846835917. Codemagic-delen av ny-app.mjs kördes inte (vi bygger hemma).
- 2026-12-13 Grafiken: Fable pixlar allt för hand (Carls kommentar), uppdelat på fem samtidiga agenter efter docs/GRAFIK-SPEC.md med gemensam palett: A1 inomhusmiljöer, A2 utomhus/startskärm/karta, B figurer, C1 föremål och ledtrådar, C2 ikoner/logga/appikon. Bildkön på grafikkortet används inte för grafiken (kön var ~5 h och pixlad grafik blir jämnare för hand). Musik och ljud görs av lokal AI (ACE-Step + Stable Audio) via kön.
- 2026-12-13 Stående läge (en hand, dagligt fall), canvas i heltalsskala, logisk bredd 216–264 px. iPhone och iPad.
- 2026-12-13 Motorn: Jupiter Incident är en DOM-baserad textmotor. Upplägget (scener, repliker, val, sparläge, i18n-tabeller, appskal) återanvänds, men ritningen skrivs ny för canvas och pixelgrafik. Appskalet (köp, notiser, statistik, betygsfråga, självuppdatering, hemmabygge, ASC-verktyg) kopieras från School Tycoon.
- 2026-12-13 Stadsbor: 16 återkommande figurer med fasta kännetecken (stövlar, hand, längd, ämne, hårfärg, vana) som både handgjorda och genererade fall bygger på. Spelaren lär känna stan – det blir en del av progressionen.
- 2026-12-13 Innehåll i 1.0: Lyktkvarteren (8 handgjorda fall, gratis, följetong), Hamnen (10 handgjorda fall, köp), dagens fall (genererat ur logikmall, samma för alla, maskinkontrollerat att exakt en misstänkt passar). Slottsbacken och Marknaden syns på kartan i dimma («kommer»), utan köpknapp.
- 2026-12-13 Förhör: två ledtrådar får visas per misstänkt och fall (ett riktigt val, annars räcker det att visa allt för alla). Varje fall går att lösa utan att visa något.
- 2026-12-13 Språk i 1.0: engelska och svenska (konceptets råd, mycket text).
- 2026-12-13 Kompisar: sexsiffrig kod, smeknamn ur fast lista (ingen textinmatning, inga konton). Egen server quillmoor.8bitcat.io.

## 13 dec, kväll
- **Priser:** $6.99 (licensen), $2.99 (Hamnen), $1.99 (luppask) – närmaste nivåer till konceptets 79/39/22 kr. Alla länder utom Kina.
- **Längd:** förenklad till lång/kort, så att den syns i figurerna och går att läsa av i förhöret.
- **Delning utan nya tillägg:** resultatbilden delas med webbvyns egen delningsruta (navigator.share). Inga extra Capacitor-tillägg, så bygget blir samma som School Tycoons.
- **Fasta saker som saknas i en scenbild** (t.ex. «hyllan» i bageriet) ställs som föremål på en ledig plats. Speltestet med riktiga tryck (tools/play-test.mjs) hittade felet; alla 18 fall + dagsfall går nu att spela klart.
- **Troféer:** l8 behåller trofé 8 (gåvobrevet), Hamnen har 9–18.
- **Engelska:** «lupp» heter «magnifier» i spelet och «Magnifying Glasses» i butiken.
- **App Privacy:** Gameplay Content + User ID (appens funktion, ej kopplat) för kompiskoden, Product Interaction + Device ID (analys) för statistiken. Ingen spårning.
- **«Nollställ min kod»** i inställningarna raderar allt om installationen på servern (integritetssidan lovar det).
- **Kategori:** Spel → Pussel, Casual. Ålder 4+.
- **Ljudet:** AI-ljudet står på plats 19 i grafikkortskön (flera timmar). Bygge 1 går till TestFlight med spelets inbyggda toner. Inskicket till App Review väntar tills AI-ljudet är inne (grundregel 3), och då görs ett nytt bygge.
- **GitHub:** repot 8bitcat/quillmoor-cases är publikt (krävs för GitHub Pages: integritetssidan och självuppdateringen), som School Tycoon.

## 13 dec, sent
- Kartan: ytan under kartan visar nästa olösta fall per stadsdel (ett tryck öppnar fallet; låst stadsdel öppnar köprutan).
- Avbockat mot APPLE-FEL.md inför inskicket: A (inskickskoll 0 fel på bygge 1, körs igen på bygge 2), B (inga andra plattformars enheter eller varumärken, start utan nät provad med `tools/utan-nat.mjs`: 0,5 s och fall 1 går att öppna, ingen ATT, ingen inloggning, skärmbilder från riktigt spel, köpen i samma inskick), C (Kina av, 174 länder, testare ACCOUNT_HOLDER). Kvar: AI-ljudet (grundregel 3) och bygge 2.

## 14 dec
- **Inskickat utan AI-ljudet:** 1.0 bygge 2 skickades till App Review 14 dec (inskick a28e486b, med köpen harbor, license och lupps8, släpps efter godkännande). Carl 14 dec via Kontrolltornets appvakt: «jag vill inte att vi stannar på saker». Spelet fungerar med de inbyggda tonerna. AI-ljudet (job-000009 i grafikkortskön) släpps som självuppdatering efter godkännandet. Det ersätter raden om att inskicket väntar på ljudet.
- Bygge 2 (13 dec 21:40) har dialogfixen: svaret skrivs under «Svar» först när samtalet är borttryckt.
- **AI-ljudet är inne i repot (14 dec 13:10):** 3 låtar och 30 ljud, valda på mått med `qm_valj.py auto` (ingen har lyssnat), kontroll utan varningar, speltest 23 fall utan fel. Rekommenderat val: det släpps som självuppdatering 1.0.1 (`node tools/slapp.mjs 1.0.1 "…"`) först när Apple har godkänt 1.0. Inget pushas innan dess, eftersom en push publicerar spelet på webben och granskarens app ska vara den inskickade.

## 15 dec
- **Dela + Fler spel (Carl via Kontrolltornet):** allt som delas («Bjud in en vän», resultatet) bär nu App Store-länken https://apps.apple.com/app/id6846835917, och kompiskoden står i texten. Länken quillmoor.8bitcat.io/v/<kod> delas inte längre (servern och djuplänken finns kvar för gamla länkar). Delningen går via `js/flerspel8.js` (oförändrad kopia).
- **Fler spel** läser listan från appar.8bitcat.io/flerspel. Den inbyggda listan är bara reserv utan nät, och de fyra appar som inte är spel är borttagna ur den. Prov: `node tools/dela-prov.mjs`.
- **Släpps som självuppdatering 1.0.1**, inget nytt bygge: appen har inget delningstillägg (webbvyns delningsruta används), så inget i app/ ändras. 1.0 är godkänd och ute sedan 14 dec, så AI-ljudet följer med i samma släpp, som planerat.

## 15 dec, expansionen 1.1 «Marknaden» (startsignal från Kontrolltornet, Carls klick)
Rekommenderade val, tagna utan att fråga (uppdraget: «Fråga inte Carl, ta de rekommenderade valen»):
- **1.1 är ett nytt bygge**, inte en självuppdatering: Game Center och delningstillägget kräver ny app, och de nya köpen ska granskas ihop med en version. Inget pushas till GitHub (och alltså ingen självuppdatering) förrän Apple har godkänt, så att granskarens app är den inskickade.
- **E1 Marknaden:** 8 fall (m1–m8), +44 % handgjorda fall (18 → 26). Svårare: varje misstänkt svarar bara på EN visad ledtråd (`hard: true`), och fallen har fler spår som nästan passar. m1 är gratis. Tre nya miljöer: marknaden, dockvagnen och spåkvinnans tält. Castle Hill står kvar som «kommer senare».
- **E2 fyra nya stadsbor:** Tilda Wick (ljusstöpare), Oskar Ferrule (paraplymakare), Mirabel Fig (spåkvinna), Bram Kettle (dockspelare). De låses upp i anteckningsboken när man möter dem. Dagens fall använder dem först från 2027-01-18, så att dagsfallet är samma för alla även om någon har kvar 1.0 (kontrollerat: 15 dec och 17 jan är identiska med 1.0).
- **E3 samlingar och utseende:** 8 kuriosa gömda i Marknadens scener, fyra samlingar (Lyktkvarteren, Hamnen, Marknaden, kuriosa) som ger rockar och luppar, garderob med 9 rockar på kontoret, 8 nya troféer (19–26).
- **E4 nya köp, priserna som butiken visar:** Fallmapp: Marknaden 2,99 USD (samma som Hamnen), Startpaket 0,99 USD (6 luppar + turkos rock, engångsköp, visas i 72 timmar från tredje besöket, aldrig för den som redan köpt något), Skräddarens koffert 1,99 USD (tre rockar), Kista med luppar 19,99 USD (100 luppar; pristrappa enligt G3). Detektivlicensen (6,99) låser upp Marknaden också och är märkt «Bäst värde». **Inget pris på ett köp som redan är ute har ändrats.**
- **A/B (G7):** startpaketet visas från besök 3 (a) eller 2 (b), slumpat per installation och mätt i stats8 (`ab_a`/`ab_b`). Kan styras om utan nytt bygge med `live.json` på webben.
- **E5:** 7 uppdrag, 14 utmärkelser (Game Center-prestationer, 1 000 poäng) och 3 topplistor (rangpoäng, längsta svit, felfria fall). Händelsen «Marknadsfesten»: i spelet 10 dagar från första starten av 1.1 med en gåva per löst fall; i App Store en In-App Event på engelska och svenska som skickas in när 1.1 är godkänd (den får ligga högst 14 dagar före start).
- **E6:** «Nytt»-märke på kartan, stadsborna och i butiken, en ruta «Nytt i Quillmoor» för den som uppdaterar, lokal påminnelse dag 2 («Nytt kvarter öppet!») och en serverpush till dem som slutat spela (`node tools/nyhet-push.mjs start` – slås på först när 1.1 är ute). «Nyheter i versionen» på engelska och svenska.
- **Guiden (grundregel 1c):** första fallet har nu en guide i sju steg där spelaren trycker på det som pekas ut (resten är nedtonat), med «Hoppa över» och «Visa guiden igen» i inställningarna. Prov: `node tools/guide-prov.mjs`.
- **Inte gjort i 1.1:** 15 språk (spelet är fortfarande engelska + svenska: fallen är omkring 40 000 ord text, det blir en egen omgång), ny rang och nytt AI-ljud till Marknaden (miljöljuden från 1.0 återanvänds; ljud kan komma som självuppdatering via grafikkön).
- **Inskickat 15 dec kl. 18:05:** 1.1 bygge 3, inskick c70e9faf (version + köpen market, starter, coats, lupps100 + 3 topplistor + 14 prestationer), AFTER_APPROVAL. TestFlight: IN_BETA_TESTING, Carl INSTALLED. Inskicket dröjde en timme eftersom ASC-nyckelns timkvot var slut (429); asc-app.mjs väntar nu per anrop och följer tornets paus.

## 1.2 – 15 språk (15–16 dec 2026, Kontrolltornets «Bygg om och skicka in», grundregel 0)

Rekommenderade val, tagna utan att fråga:
- **Egen version 1.2**, eftersom 1.1 ligger hos Apple och inte ska dras tillbaka. 1.2 byggs och laddas upp till TestFlight nu; versionen skapas och skickas in i ASC så fort 1.1 är godkänd (Apple tillåter bara en version i taget).
- **Språken:** en sv de fr es it pt (brasiliansk) nl nb da fi pl tr id cs. Spelet följer telefonens språk; kan bytas under Inställningar → Språk.
- **Så är det byggt:** engelska och svenska står kvar som par i koden. De 13 nya språken är tabeller (engelsk text → översättning) i `js/lang/<kod>.js`, byggda av `node tools/sprak.mjs bygg` ur `lang/<kod>/*.json`. Saknas en rad visas den på engelska. Text som byggs ihop när spelet körs (alibin, bekännelser, dagens fall) går via mallar med {0} {1}, så att ordföljden kan ändras per språk.
- **Typsnittet:** spelets eget pixeltypsnitt har fått alla accentbokstäver som de 15 språken behöver (sammansatta i kod, `node tools/font-prov.mjs` visar dem).
- **Översättningen** gjordes av 13 egna agenter, en per språk, efter `docs/OVERSATTNING.md` (ton, ordlista först, längdgränser, namn och fakta i fallen ändras inte). Ingen ny kostnad.
- **Butiken:** namn, undertitel, beskrivning, nyckelord, köpens namn, Game Center-texterna, händelsen och serverns pushtexter finns på alla 15 språk (`app/appstore-<kod>.md` och `lang/<kod>/butik.json`). Skärmbilderna tas om på varje språk (`node tools/storebilder.mjs nya`).
- **Priser:** inga ändrade priser och inga nya köp i 1.2.

## 16 dec, ljudet på iPhone (superprio, Carl: «ljudet fungerar inte»)
- **Självuppdatering 1.0.2 «Ljudet spelas nu på iPhone» är ute** (e21718b, v1.0.2). Rekommenderat val: släppt från den publicerade 1.0.1-linjen i stället för main, så att 1.1/1.2 inte publiceras före Apples godkännande. 1.1 bygge 3 ligger kvar i granskning och har felet inbyggt; den rättas med självuppdatering 1.1.1 direkt efter godkännandet. Inget nytt bygge, ingen ny kostnad. Nytt prov: `tools/ljud-prov.mjs` (status 0). Ingen har lyssnat på telefon än.

## 19 dec, apprapporten (Carl 17 dec: «gör den för de appar som inte fått den.. och genomför allt den kommer fram till»)
- **Apprapporten är klar:** https://kingensdator.taildec823.ts.net/rapport/quillmoor-cases/ (fem flikar, 36 förslag, 34 som självuppdatering). Ingen kod i appen ändrades för rapporten. Underlag och skript: `D:\GamesProjects\kontrolltorn\app\rapporter\_verktyg\quillmoor\`.
- **Rekommenderade val:** rapporten granskar koden som blir 1.2. Slottsbacken (ny stadsdel) står som text utan ruta, eftersom den kräver nya scener. Inget pris ändras och inga betalda annonser föreslås. Namnbytet till «Whodunit: Detective Puzzle» (NAMNVAL: ja) ligger först i försäljningslistan och görs med 1.2.
- **1.1 är ute sedan 18 dec** (READY_FOR_DISTRIBUTION, alla köp godkända). Självuppdatering 1.1.1 med ljudrättningen ska därför släppas nu.
- **Självuppdatering 1.1.1 «Marknaden är öppen» är ute** (ebef1d3, v1.1.1, paketets sha256 e7ab0fd2…e7b8 stämmer på webben). Rekommenderat val: släppt från 1.1-linjen (9c583a3 + ljudrättningen), inte från 6368d8d som överlämningen sa, eftersom den commiten redan har de halvfärdiga språken. Prov före släpp: 31 fall utan fel, ljudprovet godkänt, 1.1-skärmarna utan fel.
- **Nyhetspushen «marknaden» är på** till 2 jan (1 installation med pushkod). **Händelsen Marknadsfesten är inskickad** (846cc424, start 20 dec 10:00, två veckor). Den krävde en djuplänk: `quillmoor://marknaden` (schemat finns i bygget).
- **Tornet skickade hela förslagslistan (36 delar).** Alla byggs i 1.2 tillsammans med de 15 språken och namnbytet.

## 19 dec, rapportens förslag byggda i 1.2 (34 av 36 klara, c39c234)
- **UX (u1–u8):** ord under startskärmens sex ikoner, «Nästa fall» och stjärnreglerna på resultatet, alla knappar minst 44 punkter (tryckytan växer även när knappen ritas lägre), fel anklagelse förklaras och står kvar, rubriker på stadsbornas kännetecken, garderoben visar färg, namn och väg dit, fliken «Festen», tre stadsdelar får plats under kartan.
- **Spelmoment (m1–m6):** guiden är sex steg, pekar på en misstänkt som svarar, räknar inte sin tråd som felsteg och slutar i scenen. «Sedda 3/8» under scenen, nedtonade trådar på tavlan, alla belöningar i en ruta (festens gåva hämtas direkt).
- **Animationer (a1–a8):** röda trådar blinkar 1,5 s, katten går in från kanten, rutor glider upp, poängen räknas upp, skakning vid fel anklagelse, ledtråden flyger till raden, toning vid flik- och skärmbyte, stjärnorna studsar.
- **Utbyggnad (s1–s7):** övningsfall («Ett fall till», ett om dagen gratis och fritt med licensen), gårdagens fall gratis, svårt läge för dagsfallen (reglaget ligger i inställningarna, +5 rangpoäng), kalender på kontoret, kompisarnas tid (servern utlagd, version 2fa2a619, servertest godkänt), samlingen Stadsborna (10 kompletta = 1 lupp, alla = 3), Mästerdetektiv II–V vid 1 000, 1 500, 2 200 och 3 000 poäng.
- **Försäljning (p3–p7):** Hamnens första fall gratis med erbjudande efteråt, startpaketets nedräkning vid butiksikonen, licensen visar vad den ersätter, Dela på alla fall, nya mäthändelser (start/löst per fall, lupp, köp startat/avbrutet, varifrån butiken öppnades). Inga priser ändrade.
- **Rekommenderade val:** svårt läge är ett reglage i inställningarna och inte på dagsrutan (rutan är redan full). Spelets logga och beskrivningens text säger fortfarande «Quillmoor Cases», eftersom grafiken inte ritas om och staden heter så. Bara appnamnet och undertiteln byts. Undertitel sv «Mysiga mysterier med ledtrådar», cs «Útulné záhady plné stop».
- **Prov:** alla 31 fall spelade utan fel, guideprovet godkänt (en och sv), 1.1-skärmarna, delning, utan nät och köp utan sidfel. Bilder av de nya menyerna i `shots/12/`.
- **Kvar:** p1 och p2 (namn, undertitel, nyckelord, skärmbildsrubrik) sätts i App Store Connect med 1.2, de 47 nya texterna på 13 språk, bygge och inskick.
