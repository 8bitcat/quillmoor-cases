# Marknaden (m1–m8): lösningar, tabeller och logikgranskning

Källa: `js/cases/market.js`. Kontrollerat med `node tools/fallkoll.mjs` (26 handgjorda fall, 0 fel) den 15 december 2026.
Tecken i tabellerna: 1 = guldtråd (pekar på personen), 0 = röd tråd (utesluter), – = säger inget.
«Fall» = fallspecifik ledtråd (`fits` + `no`). Övriga räknas ut ur kännetecknen i `js/data.js`.

Alla åtta fall har `hard: true`: varje misstänkt svarar bara på EN ledtråd. Därför går alla fall att lösa
utan att visa någonting för någon. Allt som behövs står i introt, i sakernas texter och i ledtrådarnas anteckningar.

## Översikt

| Fall | Scen | Klient | Misstänkta (i ordning) | Skyldig (plats) | Motiv | Trofé |
|---|---|---|---|---|---|---|
| m1 Vågen som gick sin väg | market | Nell | Tilda, Edmund, Oskar | Oskar (3) | ville räta en vågbalk som han trodde var krokig | 19 Den raka vågbalken |
| m2 Ett kilo honung, nästan | bakery | Dolly | Juno, Mirabel, Rook | Juno (1) | vägde burken på posten, åt tidningen | 20 Guldkrukan |
| m3 Drottningen har gått | puppet | Bram | Sable, Tilda, Gus | Tilda (2) | dockans vaxnäsa smälte, och det var hon som gjorde den | 21 Drottningens nya näsa |
| m4 Mattan är inte hemma | townhall | borgmästaren | Hattie, Bram, Corvin | Hattie (1) | Blot rev sönder fransen, hon lagar den i smyg | 22 Den lagade tofsen |
| m5 Den bruna | market | Fenna | Mirabel, Marlow, Oskar | Marlow (2) | ska laga supé åt Nell och kan inte skilja kryddorna åt | 23 Den bruna |
| m6 Det kunde ingen förutse | teller | Mirabel | Ivo, Tilda, Ada | Ada (3) | spådomen slog fel, alltså skulle instrumentet justeras | 24 Den långe främlingen |
| m7 En spådom slår in | market | Oskar | Mirabel, Nell, Fenna | Mirabel (1) | ville ha rätt en enda gång | 25 Rätt, för en gångs skull |
| m8 Borgmästarens fulla vikt | square | Tilda | Rook, Bram, Dolly | Bram (2) | mer pepparkakor åt barnen | 26 Borgmästarens hekto |

- Nya scener i fem fall (market ×3, puppet, teller). Övriga: bakery, townhall, square.
- De nya stadsborna som misstänkta: Tilda m1, m3, m6 · Oskar m1, m5 · Mirabel m2, m5, m7 · Bram m4, m8.
  Som klienter: Bram m3, Mirabel m6, Oskar m7, Tilda m8.
- Åtta olika skyldiga. Fyra av dem är nya: Oskar, Tilda, Mirabel och Bram.
- Kuriosa: m1 glaskula (s5), m2 fingerborg (s3), m3 tennsoldat (s5), m4 snurra (s5), m5 tärningar (s6),
  m6 snöglob (s5), m7 visselpipa (s6), m8 lyckomynt (s5).

## Hur svårigheten stiger

- **m1–m2 (fem ledtrådar):** två kännetecken, två villospår eller ett, och en ledtråd som pekar på den skyldige.
  I m1 utesluts Tilda av två ledtrådar. I m2 utesluts var och en av de oskyldiga av bara en.
- **m3–m4:** en oskyldig utesluts två gånger, den andra en gång. Två villospår i varje fall.
- **m5–m8:** varje oskyldig utesluts av exakt EN ledtråd, och båda har ett eget villospår som pekar på dem.
  Missar spelaren den ledtråden finns det två som ser möjliga ut.
- Ingen ledtråd i något fall utesluter båda de oskyldiga. Det krävs alltid minst två ledtrådar.
- Jämfört med Hamnen: där uteslöts varje oskyldig av två ledtrådar. Här är det en från m5.

## m1 Vågen som gick sin väg

| Ledtråd | Tilda | Edmund | Oskar |
|---|---|---|---|
| Vänsterhänt knut (hand) | 0 | 1 | 1 |
| Stora stövelavtryck (stövlar) | 0 | 1 | 1 |
| Mjuk stearin (fall, villospår) | 1 | – | – |
| Den torra ringen (fall) | 1 | 0 | 1 |
| Benlim på kroken (fall) | – | – | 1 |

- **Vem:** Oskar. Han köpte ett kilo päron som vägde nio hekto hemma, trodde att vågbalken var krokig och tog vågen för att räta den.
- **De andra:** Tilda är högerhänt och har små stövlar. Edmund äger inget paraply.
- **Så resonerar spelaren:** stearinen under kroken ser ut som Tildas verk, men knuten och avtrycken slår hål på det.
  Kvar står två vänsterhänta med stora stövlar. Den torra ringen kräver att man lägger ihop två saker: regntunnan
  (och introt) säger att det har regnat sedan nio, alltså stod tjuven under ett paraply, och Edmund har inget.
- **Följetongen:** vågen är ärlig. Nells kilovikt väger mindre än ett kilo smör.

## m2 Ett kilo honung, nästan

| Ledtråd | Juno | Mirabel | Rook |
|---|---|---|---|
| Den trånga luckan (kort) | 1 | 0 | 1 |
| Små avtryck i mjölet (stövlar) | 1 | 1 | 0 |
| Kryddamm (fall, villospår) | – | 1 | – |
| Mustaschavtryck (fall, villospår) | – | – | 1 |
| Vägd åt pressen (fall) | 1 | – | – |

- **Vem:** Juno. Hon tog burken till posten för att väga den, eftersom Oskar hade sagt att ett kilo inte är ett kilo.
- **De andra:** Mirabel är lång och kommer inte igenom brödluckan. Rook har stora stövlar.
- **Så resonerar spelaren:** två villospår, ett per oskyldig. Kryddammet faller på luckan, mustaschen på avtrycken.
  Vägningslappen kräver en kombination: burken stod kvar halv nio, lappen är stämplad 8.50, och «åt pressen»
  betyder tidningen. Juno frågar dessutom själv i sin första replik vad ett kilo honung väger.
- **Följetongen:** alla stånd väger för lätt, och inget är det andra likt. I beställningsboken står vägningen
  för första gången: borgmästarens vikt i pepparkakor, «Hon har krympt igen».

## m3 Drottningen har gått

| Ledtråd | Sable | Tilda | Gus |
|---|---|---|---|
| Högerhänta klipp (hand) | 0 | 1 | 1 |
| Små avtryck (stövlar) | 1 | 1 | 0 |
| Te i en rekvisitakopp (te) | 1 | 1 | 0 |
| Sotigt handavtryck (fall, villospår) | – | – | 1 |
| Bläck intill kroken (fall, villospår) | 1 | – | – |
| Vaxhuvudet (fall) | – | 1 | – |

- **Vem:** Tilda. Hon gjorde dockans vaxhuvud för nio år sedan, näsan smälte i tisdags, och hon gjuter en ny i smyg.
- **De andra:** Sable är vänsterhänt. Gus har stora stövlar och dricker inte te.
- **Så resonerar spelaren:** Sable har tre guldtrådar (avtryck, te, bläck) och ser länge värst ut. Bara klippen
  fäller henne. Vaxhuvudet kräver kombination: tjuven gick förbi elva dyrare dockor och tog den enda av vax, och
  ramplyktans text berättar att näsan smälte. Vem bryr sig om en vaxnäsa? En ljusstöpare.
- **Följetongen:** Blot leker med en halvkilosvikt som dunsar och har tandmärken. Den ligger i Brams vagn, och han
  stoppar den i fickan («rekvisita»). Första spåret mot den skyldige i m8, för den som minns det.

## m4 Mattan är inte hemma

| Ledtråd | Hattie | Bram | Corvin |
|---|---|---|---|
| Små avtryck (stövlar) | 1 | 0 | 1 |
| Fotpallen (kort) | 1 | 1 | 0 |
| Blöt röd färg (fall, villospår) | – | 1 | – |
| Tumavtryck med lavendel (fall, villospår) | – | – | 1 |
| Sönderriven frans (fall) | 1 | – | – |
| Föreställning sju–åtta (fall) | – | 0 | – |

- **Vem:** Hattie. Blot vässade klorna på mattans frans i måndags, och hon tog hem den för att laga den innan borgmästaren såg det.
- **De andra:** Bram har stora stövlar och spelade alla röster i sin föreställning mellan sju och åtta. Corvin behöver ingen pall.
- **Så resonerar spelaren:** färgen pekar på Bram och pomadan på Corvin. Affischen kräver kombination med introt:
  mattan låg kvar klockan sju och var borta klockan åtta, och just den timmen stod Bram inför fyrtio barn.
  Fransen kräver också en slutledning: korta svarta hår och klor i fyrtal är en katt, och Blot är Hatties.
- **Följetongen:** introt förklarar vägningen (det går åt varenda vikt på marknaden). I mattan sitter en lista över
  alla stånd, nio av tolv avbockade. Snurran bakom gardinen är målad av «någon som målar ansikten till vardags».

## m5 Den bruna

| Ledtråd | Mirabel | Marlow | Oskar |
|---|---|---|---|
| Stora spår i paprika (stövlar) | 0 | 1 | 1 |
| Översta hyllan (lång) | 1 | 1 | 0 |
| Spåret mot tältet (fall, villospår) | 1 | – | – |
| Lim vid hyllan (fall, villospår) | – | – | 1 |
| Ett öre per låda (fall) | – | 1 | 1 |
| Inga turer i dag (fall) | – | 1 | – |

- **Vem:** Marlow. Han har bjudit Nell på supé och tog hela skrinet för att lukta sig fram till rätt krydda.
- **De andra:** Mirabel har små stövlar. Oskar är kort.
- **Så resonerar spelaren:** kryddspåret mot tältet är fallets tydligaste pil och den är falsk. De tolv örena
  pekar på två (ingen av dem kan kryddor). Färjetavlan kräver kombination med Marlows egen första replik: han säger
  att han hade åttaturen, men färjan har legat på slipen sedan middagstid. Boken på tunnan («Supé för två»,
  märkt med tjärat snöre) ger motivet åt den som läser noga.
- **Följetongen:** Fennas hektovikt har stått vid fyrfatet och sjunkit ihop. Vikterna är målat vax med bly i foten.

## m6 Det kunde ingen förutse

| Ledtråd | Ivo | Tilda | Ada |
|---|---|---|---|
| Vänsterhänta knutar (hand) | 1 | 0 | 1 |
| Små exakta steg (stövlar) | 0 | 1 | 1 |
| Skruvar på rad (fall) | 1 | – | 1 |
| Varm stearin (fall, villospår) | – | 1 | – |
| Post inne i tältet (fall, villospår) | 1 | – | – |
| Spådomen som slog fel (fall) | – | – | 1 |

- **Vem:** Ada. Kulan lovade en lång främling tisdag klockan tolv. Ingen kom, och ett instrument som visar fel ska öppnas och justeras.
- **De andra:** Ivo har stora stövlar. Tilda är högerhänt.
- **Så resonerar spelaren:** Ivo har tre guldtrådar (knutar, skruvar, posten som ligger INNE i ett igenknutet tält)
  och är fallets starkaste villospår. Bara avtrycken fäller honom. Spådomsboken kräver kombination: av veckans tre
  spådomar slog två in, och den tredje gällde A. Brasswick. Ada säger i sin första replik att hon inte har några
  klagomål, vilket boken motsäger («Vill ha öret åter»).
- **Följetongen:** Mirabel ser «en drottning som blir lättare», många hungriga ansikten, rött och trådar.
  Griffeltavlan bakom draperiet (2 av 412 spådomar slog in) förbereder m7.

## m7 En spådom slår in

| Ledtråd | Mirabel | Nell | Fenna |
|---|---|---|---|
| Den orörda pallen (lång) | 1 | 1 | 0 |
| Färskt äppelskrutt (fall, villospår) | – | 1 | – |
| Jordiga fingeravtryck (fall, villospår) | – | – | 1 |
| Mynt-ess (fall) | 1 | 1 | – |
| Uppträde på posten (fall) | – | 0 | – |
| «Före midnatt» (fall) | 1 | – | – |

- **Vem:** Mirabel. Hon spådde att Oskar skulle bli av med kassan före midnatt, han skrattade, och hon hjälpte framtiden på traven.
- **De andra:** Nell stod på posten mellan nio och halv tio (kvällstidningen). Fenna är kort.
- **Så resonerar spelaren:** fallet har bara ETT kännetecken. Nell har tre guldtrådar och en enda röd, och den röda
  kräver kombination med introt (skrinet försvann mellan nio och halv tio). Kassaboken ger motivet, men bara för
  den som lägger ihop «spådomen» med att skrinet faktiskt försvann. Paraplytunnan visar att Mirabel hämtade sitt
  paraply medan Oskar var borta (lappen hänger ensam, två ören ligger kvar).
- **Följetongen:** varje kassa går ett öre över varje kväll. Någon betalar tillbaka. Tildas orderbok: fyrtio ljus
  utan veke, kundens egna formar, «en herr Kasper», betalt i halvören.

## m8 Borgmästarens fulla vikt

| Ledtråd | Rook | Bram | Dolly |
|---|---|---|---|
| Stora spår i sockret (stövlar) | 1 | 1 | 0 |
| En mugg starkt te (te) | 0 | 1 | 1 |
| Pepparkakssmulor (fall, villospår) | – | – | 1 |
| Den enda nyckeln (fall, villospår) | 1 | – | – |
| Skött med trådar (fall) | – | 1 | – |
| Betalt ur en hatt (fall) | – | 1 | – |

- **Vem:** Bram. Borgmästaren har slutat med bullar, och barnen får hennes vikt i pepparkakor. Med lättare vikter
  går det åt mer mässing i skålen, alltså fler pepparkakor. Han lade ett öre i varje kassa varje kväll, så att
  ingen handlare eller kund förlorade på det.
- **De andra:** Rook röker pipa och dricker inte te. Dolly har små stövlar.
- **Så resonerar spelaren:** nyckeln pekar på Rook och smulorna på Dolly (som dessutom har motiv: hon tycker synd om
  barnen). Trådarna över lyktans arm och orderboken kräver båda en slutledning: vem lyfter saker i trådar, och vem
  får betalt i halvören, knappar och karameller ur en hatt? Rook har en karamell i nyckelsnöret.
- **Upplösningen:** borgmästaren vägs mot ärlig mässing, i mantel, kedja och hatt, med klubban, båda liggarna och
  Blot. Vaxvikterna får vekar och tänds längs gränden.

## Följetongen «Vågarna som ljuger»

Grundtanken: en gammal sed, Vägningen. En gång om året vägs borgmästaren på torget mot marknadens mässingsvikter,
och barnen får hennes vikt i pepparkakor. Hon är liten, hon har bantat sedan påsk, och hon håller på seden («inte en
smula mer»). Bram, som räknar barnen genom ridån, låter Tilda gjuta fyrtio «ljus utan veke» i hans egna formar,
målar dem i mässingsfärg, lägger bly i foten och byter ut vikterna stånd för stånd. Lättare vikter = fler vikter i
skålen = mer pepparkakor. Bieffekten är att marknadens kunder får för lite för pengarna, så han lägger ett öre i
varje kassa varje kväll ur dockteaterns hatt.

| Fall | Biten i sista repliken | Spår i scenen |
|---|---|---|
| m1 | Vågen är ärlig. Nells kilovikt väger mindre än ett kilo smör. | Vikterna i asken är «lite väl blanka» |
| m2 | Alla stånd väger för lätt, och inga två är lika. | Beställningsboken: borgmästarens vikt i pepparkakor, «Hon har krympt igen» |
| m3 | En vikt dunsar i stället för att klinga och har tandmärken. Bram: «Rekvisita.» | Den lilla vågen i rekvisitakofferten är den enda som väger rätt |
| m4 | En lista över marknadens stånd, nio av tolv avbockade. På lördag behövs varenda vikt. | Borgmästarens bantningskort. Snurran, målad av någon som målar ansikten |
| m5 | En vikt har smält vid fyrfatet: målat vax med bly i foten. | Hektovikten «ser trött ut» |
| m6 | Mirabel ser en drottning som blir lättare, hungriga ansikten, rött och trådar. | 2 av 412 spådomar har slagit in |
| m7 | Varje kassa går ett öre över. Orderboken: fyrtio ljus utan veke, «herr Kasper», betalt i halvören. | Oskars burk «ÖVER» med sju ören |
| m8 | Upplösningen. | Dollys lapp, borgmästarens anslag, lyckomyntet |

Den som minns m3 (vikten i Brams ficka), m4 (snurran) och m6 (rött och trådar) kan gissa Bram före m8. Den som bara
följer vaxet tror på Tilda, och därför är hon klient i m8 och säger det själv i första repliken.

## Kända svagheter

- **m5–m8 har samma logiska skelett:** två oskyldiga med var sin enda uteslutning och var sitt villospår, plus två
  ledtrådar som pekar på den skyldige. Det är rättvist och svårare än Hamnen, men en van spelare lär sig mönstret.
  m7 bryter det mest (ett enda kännetecken, alibi i stället för det andra).
- **Fallspecifika ledtrådar som bara pekar på den skyldige** (benlim m1, vaxhuvudet m3, fransen m4, spådomsboken m6,
  trådarna och hatten m8) är nästan avslöjande om man ser dem först. De utesluter ingen, så spelaren måste ändå
  hitta de röda trådarna, men «ingen enskild ledtråd pekar ut den skyldige» gäller strängt bara uteslutningen.
- **m1, den torra ringen:** att Edmund inte äger något paraply står bara i ledtrådens anteckning och i hans eget svar.
  Scenen säger det inte.
- **m2, «åt pressen»:** bygger på att spelaren vet att Juno är tidningsbud. Det står i hennes yrke och i hennes replik.
- **m4:** fransen revs i måndags, men borgmästaren övade på mattan klockan sju samma kväll utan att märka något.
  Hatties bekännelse förklarar det inte. Scenen bygger också på att Blot är svart (namnet antyder det, bilden avgör).
- **m6, skruvarna:** att Ivo är «ordentlig» är ett karaktärsdrag och inget kännetecken i data.js.
- **m8:** Rook utesluts av en vana (te). Det finns inget hårt alibi för honom, och hans egen förklaring till
  nyckeln (en karamell i snöret) är ett skämt som samtidigt är en ledtråd.
- **Svenska mått:** engelskans pound/ounce/stone är återgivna som kilo/hekto och jämna kilotal. Siffrorna är därför
  inte samma tal på båda språken (14 oz av ett pound mot nio hekto av ett kilo).
- **Tidigare fall:** m6 låter Ada «se till» rådhusuret tio över åtta. I Hamnen (h3) drar hon upp det klockan nio.
  Texterna säger inte emot varandra, men det är nära.
- **Trofénamnen** följer bildernas ordning i GRAFIK-SPEC-1.1 (19 våg … 26 guldvikt). m7:s trofé (25) heter «Rätt, för en gångs
  skull» och bilden är ett kassaskrin med mynt.
