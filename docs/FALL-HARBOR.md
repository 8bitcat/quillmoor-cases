# Fallmappen Hamnen (h1–h10) – lösningar och logikgranskning

Fil: `js/cases/harbor.js`. Kontrollerad med `node tools/fallkoll.mjs` (0 fel) den 13 december 2026.

Gemensamt för alla tio fall (maskinkontrollerat utöver `validate()`):

- Ingen enskild ledtråd utesluter båda de oskyldiga. Varje oskyldig utesluts av exakt två ledtrådar: ett kännetecken och en fallspecifik.
- Varje fall har två kännetecken-ledtrådar som delar de misstänkta på olika sätt, och minst tre fallspecifika.
- Varje fall har en ledtråd som pekar på en oskyldig (guldtråd) och som faller först när man lägger den bredvid en annan ledtråd.
- 8 saker per scen, varav 2–3 inte är ledtrådar. Bara scenens egna fasta saker används.
- Sista repliken i `confess` sägs av `you` och för följetongen framåt.

Skyldiga: Juno, Nell, Dolly, Bertil, Percy, Ivo, Gus, Corvin, Sable, Hattie (ingen två gånger). Alla 16 stadsbor är med.

## h1 Vindflöjeln som rymde (fyren, klient Edmund)

- **Vem:** Juno. Hennes väderspalt har haft fel 19 dagar i rad, så hon lånade flöjeln till sitt eget tak.
- **De andra:** Ivo har stora stövlar och tömde kajlådan klockan åtta, mitt under floden då tjuven satt instängd i fyren. Sable är lång (behöver ingen stege) och satt vid skrivbordet med tidsatta anteckningar medan Edmund hörde pennan.
- **Bevis:** stegen (kort) + avtrycken (små stövlar) lämnar bara Juno, och tidningsbunten visar att hon aldrig gick sin kvällsrunda, trots att hon säger att hon stack före floden.
- **Kan spelaren resonera sig fram?** Ja. Introt ger tidsramen (flod 7–9), stämpeln och anteckningarna står i scenens texter.

## h2 Brevet som fick kalla fötter (kajen, klient Ivo)

- **Vem:** Nell. Hon skrev kärleksbrevet till Marlow själv och tog tillbaka det när hon kom på att han läser sin post högt.
- **De andra:** Edmund är vänsterhänt och tände fyren 6.10, tjugo minuter bort, alltså före klockan sex då säcken ställdes ner. Dolly har små stövlar och var i kabyssen 5.55–6.30 (kockens kvitto).
- **Bevis:** högerhänt knut + stora stövlar, och Nell nämner «grönt lack» fast listan bara säger «lila».
- **Kan spelaren resonera sig fram?** Ja. Mjölet ser ut att peka på Dolly, men ringen fortsätter in under säckens plats: korgen stod där före säcken. Det gröna lacket står i Nells första replik och i ledtrådens text, så man behöver inte ha visat något.

## h3 Kompassen som gick vilse (kajen, klient Bertil)

- **Vem:** Dolly. Hon lånade kompassen som förlaga till en födelsedagstårta i marsipan och kan inte längre skilja dem åt.
- **De andra:** Corvin dricker inte te och har fläckfria damasker trots det nytjärade däcket. Ada är vänsterhänt och stod i klocktornet klockan nio, en kvart bort (borta 8.45–9.15, och kompassen försvann 8.45–9.10).
- **Bevis:** temuggen + de högerhänta klippen, och tjäran som Dolly gömmer under kjolen.
- **Kan spelaren resonera sig fram?** Ja. Klockoljan pekar på Ada men förklaras av att hon lagade locket. Florsockret på rorkulten är en extra vink som inte är en ledtråd på tavlan.

## h4 Klockan som höll tyst (magasinet, klient Nell)

- **Vem:** Bertil. Han fiskar om natten och sover om dagen, och Nell ringer klockan sex.
- **De andra:** Percy röker inte pipa och behöver klockan (han stämmer fiolen efter den). Rook är kort och behöver klockan (den är det enda som väcker honom).
- **Bevis:** den höga kroken + pipaskan, och hamnstyrelsens vante som bara fiskare och konstaplar har (Rook har båda sina kvar).
- **Kan spelaren resonera sig fram?** Ja. Hartset ser ut att peka på Percy tills man läser kritstrecket på stolpen. Svagheten: Percy och Rook utesluts delvis med motiv («han behöver den») och inte med ett hårt alibi. Kännetecknen räcker ensamma för lösningen.

## h5 Vaggvisan som försvann (Bläckhornet, klient Hattie)

- **Vem:** Percy. Han slog vad med Marlow om att han kunde Hamnvaggvisan utantill, kan elva toner och tog dosan till stallet för att öva.
- **De andra:** Fenna är kort och har aldrig fått se dosans dolda spärr (dosan hördes spela på gården efteråt). Marlow är vithårig och rörde sig inte ur stolen: en timmes pipaska står orörd på armstödet.
- **Bevis:** den höga hyllan + det röda hårstrået, och spärren som bara Marlow och Percy känner till.
- **Kan spelaren resonera sig fram?** Ja. Lavendeln pekar på Fenna, men hon lade den där när dosan redan var borta (hennes reaktion ger klockslaget).

## h6 Otillräckligt frankerat (Kajgatan, klient borgmästaren)

- **Vem:** Ivo. Paketet var ställt till «Borjmästaren» och saknade ett frimärke, så det hamnade reglementsenligt i skåpet för obeställbart.
- **De andra:** Sable har små stövlar och ledde sin läsecirkel från klockan sju, och paketet kom i land först 7.15. Rook är högerhänt och skulle aldrig upptäcka ett stavfel.
- **Bevis:** stora stövlar + vänsterhänt knut, och den röda understrykningen av felstavningen.
- **Kan spelaren resonera sig fram?** Ja. Mustaschavtrycket pekar på Rook, som låg på paketet men inte tog det. Understrykningen passar både Ivo och Sable, så den avgör först tillsammans med stövlarna eller anslaget.

## h7 Maud har gått i land (kajen, klient Marlow)

- **Vem:** Gus. Han tog galjonsfiguren för att måla om den till färjans fyrtioårsdag, och färgen torkar inte i dimman.
- **De andra:** Juno har små stövlar och svärtade tryckpressen mellan elva och ett, just under floden då fören gick att nå. Bertil äter inte pepparmint, och ingen sjöman förtöjer med en skorosett.
- **Bevis:** stora stövlar + pepparmint + rosetten.
- **Kan spelaren resonera sig fram?** Ja. Fiskfjällen pekar på Bertil, som lossar fångst över Marlows för. Färgdroppen och den halvputsade lyktan är vinkar som inte är ledtrådar på tavlan.

## h8 En regatta att glömma (torget, klient Rook)

- **Vem:** Corvin. Tavlan visar honom mitt i en kapsejsning, och han ville låta «rätta» den.
- **De andra:** Borgmästaren är kort och ser strålande ut på tavlan (hon betalade extra). Gus har stora stövlar och tände fjorton lyktor i Kajgränd mellan åtta och halv nio.
- **Bevis:** översta spiken (lång) + små eleganta steg, och programmet som visar vem tavlan skämmer ut.
- **Kan spelaren resonera sig fram?** Ja. Sotavtrycket pekar på Gus, som hängde upp lyktorna på skärmen klockan fyra. Svagheten: borgmästaren utesluts med motiv i den fallspecifika ledtråden, inte med alibi.

## h9 Trettionio år försenad (färjeboden, klient Marlow)

- **Vem:** Sable. Boken lånades på biblioteket för 39 år sedan av M. Brine, och hon återtog den med en hårnål.
- **De andra:** Edmund dricker inte te och ställer aldrig något i ordning. Hattie är kort och räknade kassan på Bläckhornet mellan nio och tio, då boken försvann (portiern höll själv i ljuset).
- **Bevis:** översta skåpet (lång) + tekoppen på fat, och skåpet som ställts i bokstavsordning.
- **Kan spelaren resonera sig fram?** Ja. Nyckelbrickan pekar på Edmund, som har extranyckeln men aldrig använt den. Bibliotekets låda («En saknas») ger motivet åt den som läser noga. Hatties hemliga ärende i boden är en förvarning om h10.

## h10 Sista draget (fyren, klient Edmund)

- **Vem:** Hattie. Hon tog lyktan med pjäserna för att låta Ada gjuta en ny vit springare i mässing, formad som Blot, och hann inte tillbaka före floden.
- **De andra:** Juno är vänsterhänt och har aldrig kommit förbi Edmunds dörrmatta, så hon kunde inte veta vilken av åtta lyktor som var den rätta. Nell har inte bläck på fingrarna och hördes sälja plommon på kajen mellan tre och fem.
- **Bevis:** tumavtrycket i bläck + det högerhänta greppet, och att tjuven visste vilken lykta det var. Hattie försäger sig dessutom («den tredje från vänster»), vilket Nells reaktion bekräftar.
- **Kan spelaren resonera sig fram?** Ja. Vadslagningskvittot pekar på Nell, men det är daterat kvällen före.
- **Följetongen:** introt avslöjar schackpartierna över vattnet, bekännelsen avslöjar varför sidorna skars ut (212–211 till Marlow) och att hela stan redan visste. Edmund vinner jubileumspartiet: 212 lika.

## Följetongen «Fyrens loggbok», spår per fall

| Fall | Spår i sista repliken |
|---|---|
| h1 | 31 sidor utskurna ur loggboken. Fyren blinkar ett okänt mönster. Edmund: «Fukt.» |
| h2 | En lykta i färjans mast blinkar tillbaka. Marlow: «En lös lucka.» |
| h3 | Sida: «Han tog min löpare vid midnatt.» (eng. bishop) |
| h4 | Sida: «Damen föll tio över två. M. visade ingen nåd.» (eng. queen) |
| h5 | Sida med två spalter streck, E och M, hundratals. |
| h6 | Sida: «Förlorade ett torn före gryningen.» (eng. rook, med blinkning åt konstapel Rook) |
| h7 | Sida: «Han tog min sista springare.» Portiern räknar upp pjäserna utan att förstå. |
| h8 | På tavlan: två ynglingar i en roddbåt över ett rutigt bräde, i fyrvaktar- och färjkarlsmössa. |
| h9 | Sida: «211 mot 212. I morgon kväll avgörs det.» Edmund ber om ett ord. |
| h10 | Upplösningen. |

## Kända svagheter

- Fallen har samma logiska skelett (två kännetecken som korsar varandra, två alibin, ett villospår). Det gör dem rättvisa, men en van spelare kan lära sig mönstret.
- I h4 och h8 är en av de fallspecifika uteslutningarna ett motiv («behöver klockan», «ser strålande ut») och inte ett alibi.
- Ordlekarna i loggbokssidorna skiljer sig mellan språken, eftersom schackpjäserna heter olika: engelskans bishop/queen/rook blir löpare/dam/torn med egna skämt på svenska.
- h10:s försvunna sak är en stormlykta med pjäserna i (`lost: 'lantern'`), eftersom det inte finns någon bild av ett schackbräde. Korken visas med bilden `bottle`.
- Fyren nås i h1 och h10 över en stenvall som svämmas över vid flod. Lyktkvarterens l2 nämner bara en klippstig dit, så scenbilden bör tåla båda.
- Trofénamnen följer bildernas ordning i GRAFIK-SPEC (9 vindflöjel … 18 kattstatyett). Finns bilderna i en annan ordning behöver namnen ses över.
