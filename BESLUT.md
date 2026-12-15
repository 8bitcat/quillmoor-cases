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
