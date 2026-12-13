# Lyktkvarteren, fall 2–8: lösningar och logikgranskning

Källa: `js/cases/lantern.js`. Kontrollerat med `node tools/fallkoll.mjs` (8 handgjorda fall, 0 fel).
Tecken i tabellerna: 1 = guldtråd, 0 = röd tråd, – = säger inget. «Fall» = fallspecifik ledtråd (`fits` + `no`),
övriga räknas ut ur kännetecknen i `js/data.js`.

Regel som alla fall från l3 följer: ingen ledtråd utesluter mer än en misstänkt, så det krävs alltid minst två
ledtrådar för att få bort båda de oskyldiga. En ledtråd per fall (l3, l4, l7, l8) pekar bara på den skyldige utan att
utesluta någon. Den fungerar som spik i kistan.

| Fall | Scen | Klient | Misstänkta | Skyldig | Motiv |
|---|---|---|---|---|---|
| l2 Pumpan på vift | garden | Fenna | Ada, Bertil, Edmund | Edmund | blyghet |
| l3 En hatt full av trassel | square | Corvin | Percy, Nell, Dolly | Percy | katten sov i hans mössa |
| l4 En paj för lite | bakery | Dolly | Gus, Rook, Sable | Gus | vadslagning |
| l5 Porträttet försvinner | townhall | Rook | borgmästaren, Corvin, Hattie | borgmästaren | fåfänga |
| l6 Den lånade dagboken | library | Sable | Hattie, Juno, Fenna | Hattie | släktens heder |
| l7 Det lånade ljuset | street | Gus | Rook, Marlow, Ada | Rook | mörkrädsla |
| l8 Guldpennan | inn | Hattie | Ivo, Juno, borgmästaren | Ivo | pliktkänsla |

Alla 16 stadsbor är med i l2–l8. Ingen är skyldig två gånger (l1: Corvin). Juno är aldrig skyldig.

## l2 Pumpan på vift (lätt)

| Ledtråd | Ada | Bertil | Edmund |
|---|---|---|---|
| Stora stövelavtryck (stövlar) | 0 | 1 | 1 |
| Spegelvänd knut (vänsterhänt) | 1 | 0 | 1 |
| Pipaska (pipa) | 0 | 1 | 1 |
| Hjulspår mot nätbodarna och fyren (fall) | – | 1 | 1 |
| Kritan på lådan, ute med tidvattnet kl. 5 (fall) | – | 0 | – |

- **Vem:** Edmund. Han körde pumpan till fyren och ställde den framför lampan som en skördemåne åt Fenna.
- **De andra:** Ada har små stövlar och röker inte pipa. Bertil är högerhänt och var till sjöss när pumpan togs.
- **Bevis:** knuten + avtrycken (eller askan) räcker. Hjulspåret pekar dessutom uppåt klippan.
- **Kan spelaren resonera sig fram?** Ja. Pumpan låg kvar kl. 7 (intro), kritan säger kl. 5. Ada och Edmund säger
  själva att de är vänsterhänta, Bertil att han är högerhänt.

## l3 En hatt full av trassel

| Ledtråd | Percy | Nell | Dolly |
|---|---|---|---|
| Små avtryck i löddret (stövlar) | 1 | 0 | 1 |
| Den höga hattkroken (lång) | 1 | 1 | 0 |
| Päronauktionen kl. 1–2 (fall) | – | 0 | – |
| Slutsålt-kortet, hemma kvart i ett (fall) | – | – | 0 |
| Mynt utan mössa (fall) | 1 | – | – |

- **Vem:** Percy. Blot somnade i hans mössa, och han behövde något att samla mynt i.
- **De andra:** Nell har stora stövlar och ropade ut päron hela timmen. Dolly når inte kroken och gick hem innan
  hatten försvann (barberaren såg den kl. 1).
- **Bevis:** avtrycken + kroken ger Percy. Mynten och katten i mössan förklarar varför.
- **Kan spelaren resonera sig fram?** Ja. Tiderna står i intron (upphängd halv ett, sedd kl. 1, borta kl. 2).
  Nells svar på mynten ger ett extra vittnesmål: fiolen tystnade en minut strax efter ett.

## l4 En paj för lite

| Ledtråd | Gus | Rook | Sable |
|---|---|---|---|
| Översta hyllan utan trappstege (lång) | 1 | 0 | 1 |
| Avtryck i mjölet (stora stövlar) | 1 | 1 | 0 |
| Snarkningar på bänken 17.30–18 (fall) | – | 0 | – |
| Sables bullpåse, köpt 17.20, läsesalen öppnar 17.30 (fall) | – | – | 0 |
| Vadet med B.S. (fall) | 1 | – | – |

- **Vem:** Gus. Bertil slog vad om att han inte kunde äta en hel paj mellan första och sista lyktan.
- **De andra:** Rook är kort och sov på bänken. Sable har små stövlar och stod i biblioteket när pajen ställdes upp.
- **Bevis:** hyllan + avtrycken. Lappen («innan din sista lykta är tänd») pekar på lykttändaren.
- **Kan spelaren resonera sig fram?** Ja. Pajen ställdes upp 17.30 och var borta 18 (intro). Tändstickan är ett
  villospår som Dolly själv förklarar.

## l5 Porträttet försvinner

| Ledtråd | Borgmästaren | Corvin | Hattie |
|---|---|---|---|
| Ljummen tekopp (te) | 1 | 0 | 1 |
| Två nycklar (fall) | 1 | 1 | 0 |
| Fotpallen (kort) | 1 | 0 | 1 |
| Listan med klagomål (fall) | 1 | 0 | – |
| Den hoprullade duken, rullad efter midnatt (fall) | – | – | 0 |

- **Vem:** borgmästaren. Hon gömde sitt eget porträtt bakom gardinen eftersom hon tyckte att näsan blev för stor.
- **De andra:** Corvin dricker inte te, behöver ingen pall och skulle inte såga sitt eget mästerverk. Hattie har
  ingen nyckel och stod på Bläckhornet efter midnatt (portiern såg det själv).
- **Bevis:** nyckeln (utesluter Hattie) + tekoppen eller pallen (utesluter Corvin). Listan ger motivet.
- **Kan spelaren resonera sig fram?** Ja. Vändningen är att «offret» är den skyldige. Nyckeln pekar först lika mycket
  på Corvin, och det är tänkt som fallets villospår.

## l6 Den lånade dagboken

| Ledtråd | Hattie | Juno | Fenna |
|---|---|---|---|
| Ring efter tekopp (te) | 1 | 0 | 1 |
| Bläckigt tumavtryck (bläck) | 1 | 1 | 0 |
| Frågeliggaren, vem visste var boken stod (fall) | 1 | 1 | 0 |
| Fyrtio rop på trappan kl. 6–7 (fall) | – | 0 | – |
| Pressad pensé vid hylla Q (fall, villospår) | – | – | 1 |

- **Vem:** Hattie. Dagboken innehåller gamle Quills fyrtio sidor kärleksdikter till en mås, och Sable tänkte läsa högt.
- **De andra:** Juno dricker inte te och stod på trappan hela timmen. Fenna har jord och inte bläck på fingrarna och
  visste inte var dagboken stod.
- **Bevis:** te + bläck. Liggaren visar att bara Hattie och Juno kände till platsen bakom kartböckerna.
- **Kan spelaren resonera sig fram?** Ja. Pensén pekar på Fenna, men två andra ledtrådar utesluter henne.
  Juno har flest guldtrådar efter Hattie, vilket är avsikten.

## l7 Det lånade ljuset

| Ledtråd | Rook | Marlow | Ada |
|---|---|---|---|
| Avtryck i leran (stora stövlar) | 1 | 1 | 0 |
| Den flyttade tunnan (kort) | 1 | 0 | 1 |
| Stearinspår uppåt gränden, bort från kajen (fall) | 1 | 0 | 1 |
| Rooks anteckningsbok, «alla lyktor tända» kl. 22 (fall) | 1 | – | – |
| Pipaska på tunnan (pipa) | 1 | 1 | 0 |

- **Vem:** Rook. Lyktan längst bort blåste ut, och konstapeln är mörkrädd.
- **De andra:** Marlow är lång och gick åt andra hållet, ner till kajen. Ada har små stövlar och röker inte.
- **Bevis:** tunnan + avtrycken. Alibit spricker: Rook skrev att alla lyktor var tända längst bort kl. 22, men Gus
  säger i intron att just den lyktan var släckt från kl. 22 till tjugo över.
- **Kan spelaren resonera sig fram?** Ja, men anteckningsboken kräver att man minns Gus tredje replik. Rooks eget
  svar på anteckningsboken hjälper till.

## l8 Guldpennan (klurigast)

| Ledtråd | Ivo | Juno | Borgmästaren |
|---|---|---|---|
| Breven på fläcken där pennan låg (fall) | 1 | – | – |
| Färsk bläckfläck (bläck) | 1 | 1 | 0 |
| Nedtrampad pepparmint (pepparmint) | 1 | 1 | 0 |
| Blöta fotspår från disken till dörren (fall) | 1 | 0 | 1 |
| Små bläckiga fingrar på den sjunde stenen (fall, villospår) | – | 1 | – |
| Katten i knät sedan kl. 11 (fall) | – | 0 | – |

- **Vem:** Ivo. Paketet var frankerat och märkt «Var god posta», och en brevbärare låter inte post ligga i nittio år.
- **De andra:** borgmästaren har varken bläck på fingrarna eller pepparmint. Juno har båda och fingeravtrycken på
  stenen dessutom, men hon satt torr vid brasan med Blot i knät.
- **Bevis:** bläcket + de blöta spåren. Alibit spricker: Ivo säger att han lade posten kvart i tolv och sedan stod
  vid dörren, men breven ligger på fläcken där pennan låg till midnatt. Borgmästarens svar på breven bekräftar det.
- **Kan spelaren resonera sig fram?** Ja. Juno får tre guldtrådar och ser skyldig ut tills man ser sammanhanget:
  avtrycken på stenen är gamla. Hon hittade gömstället för länge sedan och lät pennan ligga, och det är hon som
  har skrivit lapparna.

## Följetongen «De bläckfläckade breven»

| Fall | Lappen (kort) | Spår av Juno i scenen |
|---|---|---|
| l1 | Bra hittat, portier. Det här var bara det första. | – |
| l2 | Fråga dig vem Bläckhornet har fått sitt namn efter. | Tidning i grinden med små bläckiga fingeravtryck |
| l3 | Den förste Quill hade en penna av rent guld. Hattie vet inte var den är. | Hennes tidningsbunt på torget |
| l4 | Pennan är halva saken. Quill skrev något som kan rädda Bläckhornet. | En remsa är riven ur tidningens marginal, och lappen är en sådan remsa |
| l5 | Rädda det från vad? Läs på skrivbordet, sedan Quills dagbok. | Bläckiga fingeravtryck på fönsterblecket, bläcket draget i sidled. På skrivbordet ligger Hamnbolagets bud |
| l6 | En gåva får aldrig säljas. Brev och penna gömda «där bläcket håller sig varmt». | Juno är misstänkt, håller upp vänsterhanden och tipsar om sidan 41. Flaggan på jordgloben |
| l7 | Sjunde stenen upp. Ta med ett ljus. | Korsord löst med bläck och utsmetat. Lappen «utsmetad som av en vänsterhand» |
| l8 | P.S. Fyrens loggbok saknar sidor. J. | Avslöjandet, och kroken mot Hamnen |

## Kända svagheter

- **l7, stearinspåret:** Marlow utesluts för att spåret går bort från kajen. Det bygger på att han «gick tillbaka
  dit», vilket bara han själv säger. Tunnan utesluter honom ändå.
- **l5, listan:** att listan pekar på borgmästaren bygger på innehållet (hatten får beröm), inte på handstil.
- **l8, katten:** alibit vilar på Hatties ord om att Blot inte rörde sig. De blöta spåren utesluter Juno oberoende av det.
- **Troféerna:** GRAFIK-SPEC räknar upp troféerna som pumpa, hatt, pajform, nyckel i ram, miniatyrfyr, skepp i flaska
  och bok med sigill. Fallen är lagda i den ordningen, men l6 (fyr som bokstöd), l7 (flaskskepp) och l8 (gåvobrevet
  som «bok med sigill») passar bara ungefär. Guldpennan är trofé 10 i specen.
- **Fasta saker i utomhusscener:** `door` kallas «Grinden» i garden och «Värdshusdörren» i street. Stämmer inte bilderna
  får namnen justeras.
