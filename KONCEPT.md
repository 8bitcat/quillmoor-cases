# Quillmoor Cases

*Mysterium/detektiv* · koncept k-202612131955-2 från Studions konceptfabrik, släppt i produktion av Carl 2026-12-13 20:24:38

**Carls kommentar vid släppet:** Carl 13 dec: Ta den vidare och pixla upp den i fin stil. Lägg mycket omsorg på pixelgrafiken (figurer, miljöer, ledtrådar, animationer). Sessionen körs med Fable.

> Ett nytt litet detektivfall varje dag i en dimmig pixelstad: undersök scenen, förhör de misstänkta, koppla ledtrådarna och peka ut den skyldige.

I hamnstaden Quillmoor försvinner saker hela tiden: en fickklocka, en prisad pumpa, borgmästarens hatt. Du är den nya nattportiern på Värdshuset Bläckhornet, som råkade lösa ett fall och nu blir uppsökt av hela stan. Inga mord, bara kluriga och lite lustiga gåtor.

## Så spelas det
- Du öppnar dagens fall, där en kund knackar på och berättar vad som hänt.
- Du undersöker scenen och trycker på föremål för att hitta ledtrådar.
- Du förhör tre misstänkta och väljer vilken ledtråd du visar för var och en.
- Du kopplar ledtrådar till misstänkta på tavlan, och motsägelser lyser rött.
- Du pekar ut den skyldige och motiverar med två ledtrådar.
- Fallet är löst, du får en rangpoäng och en delningsbild utan avslöjanden («Löst med 4 ledtrådar, 0 tips»).
- En ny stadsdel eller ett nytt föremål till kontoret låses upp.

## Kärnloop
- Undersök scenen och hitta ledtrådar
- Förhör de misstänkta
- Koppla ledtrådar på tavlan
- Anklaga och få rang och belöning

## Huvudskärmen (skiss)
```
Fall 27: Den tysta klockan
Ledtradar 3/5   Rang: Spanare
+--------------------------+
| [klocka]  [fotspar]  ?   |
|  SCEN: urmakarens butik  |
| [stol]     [fonster]  ?  |
+--------------------------+
 MISSTANKTA:
 [Ada]  [Bertil]  [Corvin]
 TAVLAN: klocka -- Bertil?

[FORHOR] [TAVLAN] [ANKLAGA]
[KARTA] [ARKIV] [VANNER]
```

## Progression
Rangstegen från Lärling till Spanare, Kommissarie och Mästerdetektiv syns överst med poäng till nästa rang. Stadskartan visar låsta stadsdelar (hamnen, slottet, marknaden) med egna fallserier, och kontoret i värdshuset möbleras med ett nytt troféföremål per löst fall.

## Skäl att komma tillbaka
- Dagens fall är samma för alla och kan delas med en bild utan avslöjanden.
- En följetong per stadsdel där varje fall avslöjar en bit av ett större mysterium.
- En förlåtande detektivstreak med firande vid 3, 7 och 30 dagar och ett frysskydd i veckan.

## Notiser
- Lokal: «Det knackar på dörren – dagens fall väntar i Bläckhornet.»
- Lokal: «Din streak på 6 dagar går ut ikväll. Ett snabbt fall räcker.»
- Server: «Din kompis Leo löste dagens fall med 0 tips. Klarar du det?»

## Så får vi folk att betala
Dagens fall och huvudserien är gratis. Man betalar för fler fall (handgjorda fallmappar per stadsdel) och för luppar, alltså tips när man kört fast, så köpen leder direkt till mer att lösa och högre rang.

- Fallmapp: Hamnen (39 kr): 10 handgjorda fall i hamnen med en egen följetong – erbjuds: Efter att man klarat den första stadsdelens sista fall
- Luppask (22 kr): 8 luppar som visar en ledtråd eller stryker en misstänkt – erbjuds: När man kört fast på tavlan i mer än två minuter
- Detektivlicensen (79 kr): Alla fallmappar som finns och kommer, hela arkivet med gamla dagsfall och 3 luppar i veckan – erbjuds: I butiken från sjunde dagen, och som ett erbjudande vid rangen Kommissarie

Första erbjudandet: Tidigast efter första stadsdelens sista fall, ungefär i sessionerna 3–5.. Inga annonser: dagens fall och huvudserien är alltid gratis, och varje fall går att lösa utan luppar.

## Stil
Dimmig pixelgrafik i 16-bitarsstil med varma lyktor mot blåsvart natt. Kullerstensgator, en hamn med master, värdshuset Bläckhornet med skylten i form av en fjäderpenna. Spelaren har en grön rock och en lupp. De misstänkta har tydliga figurer: urmakaren Ada med sina glasögon, fiskaren Bertil med sitt skägg och dandyn Corvin med sin cylinderhatt. Ledtrådar glimmar i guld.

Palett: #1b1a2e, #4b5d67, #e9dcc0, #f2b134, #3fa796

## Ljud
Lätt jazzig musik med pizzicato-stråkar från ACE-Step, ljud av dimtuta, kullersten och tickande klockor från Stable Audio, mumlande röster med korta repliker från Orpheus och en klingande ackord när man hittar en ledtråd.

## Motor
Dialog- och scenmotorn från 2011 Jupiter Incident (äventyr/story), plus en ny fallgenerator där misstänkta, plats, föremål och motiv byggs ur en logikmall med exakt en lösning

## Konkurrensen i App Store (App Store-data)
- An Elmwood Trail (Sparsh Tyagi): 272569 betyg, 4.9★, Free
- Unsolved: Hidden Mystery Games (Artifex Mundi S.A.): 56511 betyg, 4.7★, Free
- Pocket Mystery-Detective Game (BABANGIDA LLC.): 41869 betyg, 4.5★, Free
- Criminal Case: Hidden Objects (Pretty Simple): 36012 betyg, 4.7★, Free
- Adventure Escape Mysteries (Haiku Games Co): 22297 betyg, 4.8★, Free

## Risker
- Fallen måste vara rättvisa och ha exakt en lösning. Genererade fall kan bli platta eller tvetydiga utan testning.
- Varje fall behöver scenbilder, och det tar mycket tid i bildkön.
- Mycket text gör översättningen dyr, så vi bör starta på engelska och svenska.

## Varför
Ett mysigt detektivspel utan mord med ett dagsfall att dela är ovanligt i App Store, och genren bygger på det Claude gör bäst: logik och text.

Konceptsidan med bilder: https://claude.ai/artifact/UKanvnepM6G4GJjzRJQTpN
