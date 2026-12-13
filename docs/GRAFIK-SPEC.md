# Quillmoor Cases – grafikspec (för Fable-agenterna, 2026-12-13)

Carl: «pixla upp den i fin stil. Lägg mycket omsorg på pixelgrafiken (figurer, miljöer, ledtrådar, animationer)».
Det här är spelets viktigaste kvalitet. Hellre färre saker som är riktigt fina än många slarviga.

## Spelet

Ett mysigt detektivspel utan mord. Hamnstaden **Quillmoor**: dimma, kullersten, varma lyktor mot blåsvart natt,
master i hamnen. Spelaren är nattportier på värdshuset **The Inkhorn** (skylt: en fjäderpenna) och löser små,
lite lustiga fall: en försvunnen fickklocka, en prisad pumpa, borgmästarens hatt. Man undersöker en scen, hittar
ledtrådar som glimmar i guld, förhör tre misstänkta, kopplar ledtrådar på en korktavla och pekar ut den skyldige.

Känsla: 16-bitars äventyrsspel, varmt och ombonat mot kall dimmig natt. Lite humor i detaljerna. **Helt egen
grafik** – inga figurer, logotyper eller kompositioner från något befintligt spel, ingen text i bilderna
(skyltar har symboler, inte bokstäver; språket byts i spelet).

## Teknik (gäller allt)

- Spelet ritar på en canvas i **heltalsskala ×5–×6**, stående telefon, logisk bredd 216–264 px. Ingen utjämning.
- **PNG**, rena pixlar. Alfa är 0 eller 255 (inga halvgenomskinliga kanter). Bakgrunder är helt täckande.
- **Kontur:** mörk färgad kontur (#1b1a2e eller en mörk ton av fyllnaden), aldrig ren svart. Inga gradienter –
  använd 3–4 toner per material och gärna rastrering (dither) i dimma och ljussken.
- **Ljus:** kvällsljus. Varma ljuskällor (lyktor, eld, fönster) i #f2b134/#ffd98a mot kalla skuggor i blått.
  Ljuset på föremål och figurer kommer uppifrån vänster.
- **Palett** (håll dig till den, lägg till enstaka toner vid behov):

```
natt/kontur  #12111f #1b1a2e #262544 #343a5e
dimma/sten   #4b5d67 #64798a #8a9ba6 #b4c0c4 #d8dedb
pergament    #e9dcc0 #d4c19a #b59f78 #8c7654 #5e4c38
trä          #c9925a #a36b3f #7a4a2c #55301f #3a2018
guld/ljus    #fff3c4 #ffd98a #f2b134 #c9861f #8f5a16
teal/grön    #8fe0c8 #3fa796 #2a7a72 #1d524f #2f6b3e #5c9c4a
rött/vin     #e06a4f #b8433a #7d2a35 #f29b8a
blått        #9cc7e8 #5a8fc7 #3a5f9e #27407a
lila         #a384c4 #6b4f8f #452f5e
hud          #f4cfa8 #dba77c #b07a55 #7d5238 #54362a
vitt         #fbf7ee #e6e0d4
```

- Skriv **generatorskript i Python (Pillow finns)** under `D:\GamesProjects\quillmoor-cases\tools\pix\<din bokstav>\`
  så att allt går att göra om. Förlaga för arbetssättet (inte för utseendet):
  `D:\GamesProjects\school-tycoon\tools\pix\` (pal.py, build.py, preview.py).
- **Granska ditt eget arbete:** spara översiktsbilder förstorade ×4 i `assets/_preview/` och **titta på dem med
  Read-verktyget**. Kritisera som en art director (läsbarhet i liten storlek, silhuett, ljus, djup, detaljer, liv)
  och gör om. Minst två varv per bild, fler för det som syns mest. Brus och slumpade prickar räknas inte som detalj:
  varje pixel ska vara placerad med avsikt (formade stenar, brädor med ådring, tygveck, glansdagrar).
- Skriv dina filer i **ditt eget manifest** (formaten nedan). Rör inte andras mappar eller manifest.
- Slutrapport: vad som är klart, vad som saknas, filerna, och det du själv tycker är svagast.

## A1 – Inomhusmiljöer → `assets/scenes/`, manifest `assets/manifest-a1.json`

Bakgrund **264 × 136 px**, helt täckande, sedd rakt framifrån som en teaterscen: bakvägg överst, golv nederst
(golvlinjen runt y=92–100). De mittersta 216 px (x 24–240) måste innehålla allt viktigt; kanterna kan beskäras.
Rummet ska vara möblerat och levande men lämna **sju tomma ställen** («spots») där spelet ställer ett föremål
på 24 × 24 px: minst fyra på golvet, minst två på en bänk/bord/hylla och ett på väggen.

| id | Plats | Måste finnas |
|---|---|---|
| `inn` | The Inkhorn, skänkrummet | öppen spis med eld, disk med nyckeltavla, fönster mot natten, trappa/dörr, tunna, bord |
| `clockshop` | Adas urmakeri | vägg full av klockor (olika former, pendlar), arbetsbänk med lupp och kugghjul, skyltfönster, golvur |
| `bakery` | Dollys bageri | stor ugn med glöd, disk med bröd och pajer, mjölsäckar, hyllor, fönster |
| `library` | Stadsbiblioteket | höga bokhyllor, stege, läspulpet med grön lampa, jordglob, fönster med blyspröjs |
| `townhall` | Borgmästarens kontor | stort skrivbord, porträttram, hatthylla, stadsvapen (penna + våg), tunga gardiner, fönster |
| `lighthouse` | Fyrens lamprum | stor lins/lampa i mitten, spiraltrappans räcke, runda fönster mot havet, kikare, oljekannor |
| `warehouse` | Hamnmagasinet | staplade lådor och tunnor, rep, nät, blockhissar, port mot kajen, lykta |
| `office` | Portierns kontor (trofésamlingen), **264 × 160** | skrivbord med lampa, korktavla, **tre vägghyllor med plats för 18 troféer à 16 × 16 px**, fåtölj, katten Blots korg |

Manifest:
```json
{ "scenes": { "inn": {
    "file": "scenes/inn.png", "w": 264, "h": 136, "outdoor": false,
    "spots": [ { "id": "s1", "x": 60, "y": 118, "on": "floor" }, … sju stycken, "on": floor|table|wall,
               x,y = mitten av föremålets underkant ],
    "fixtures": [ { "id": "window", "x": 30, "y": 20, "w": 40, "h": 36 }, … ],
    "lights": [ { "x": 200, "y": 70, "r": 34, "c": "#f2b134" } ],
    "anims": [ { "file": "scenes/inn_fire.png", "x": 188, "y": 60, "fw": 24, "fh": 24, "n": 4, "fps": 6 } ]
} }, "office": { "file": "scenes/office.png", "w": 264, "h": 160, "slots": [ { "x": 40, "y": 38 }, … 18 st (övre vänstra hörnet) ], "lights": […], "anims": […] } }
```
- `fixtures`: 3–5 fasta saker per scen som går att trycka på. Använd id ur listan: `window door fireplace counter
  shelf clock desk crate barrel lamp oven stairs ladder curtain portrait globe lens telescope rope sack table`.
  `window` och `door` ska finnas i varje scen (porten räknas som door).
- `lights`: ljuskällor som spelet låter flimra (mjuk rastrerad glöd ritas av spelet ovanpå).
- `anims`: små animerade delar som spelet ritar ovanpå bakgrunden: liggande remsa med `n` rutor. Minst en per scen
  (eld, pendel, lampans sken, dammkorn i ljuset, en mal vid lyktan …). Det är animationerna som ger liv – lägg omsorg här.

## A2 – Utomhusmiljöer, startskärm och karta → `assets/scenes/`, manifest `assets/manifest-a2.json`

Samma regler och manifestformat som A1 (`"outdoor": true`). Spelet lägger själv drivande dimma ovanpå utomhusscener.

| id | Plats | Måste finnas |
|---|---|---|
| `street` | Lyktgränd | kullersten i perspektiv, korsvirkeshus med lysande fönster, två gatlyktor, port, brunnslock, tunna |
| `square` | Torget | fontän, marknadsstånd med randiga tak, rådhusklocka i bakgrunden, lyktor, lådor med frukt |
| `garden` | Fennas växthus och trädgård | glasväxthus med ljus inifrån, pumpaland, redskapsbod, staket, vattentunna |
| `quay` | Kajen | träbrygga, förtöjda båtar, master och rep mot dimman, pollare, fiskelådor, kran, fyren långt bort |
| `title` | Startskärmen, **264 × 300** | The Inkhorn utifrån på natten: korsvirkeshus med varma fönster, **skylt med fjäderpenna** som hänger från en arm, dörr med lykta bredvid, kullerstensgata i förgrunden, hamnens master och fyren i bakgrunden, måne bakom moln. Översta 90 px ska vara lugn himmel (där ligger spelets logga) och nedersta 110 px lugn gata (där ligger knapparna). Ange `"door": {"x","y"}` (där en besökare står och knackar, fötternas mitt). Animationer: skylten som gungar, lyktans låga, rök ur skorstenen, fyrens svepande sken, ett fönster som tänds/släcks |
| `map` | Stadskartan, **264 × 300** | ritad karta på pergament, snett uppifrån: fyra stadsdelar med egna små hus – **lantern** (Lyktkvarteren med värdshuset, mitt), **harbor** (Hamnen, kajer och båtar, nedtill), **castle** (Slottsbacken, slott på kulle, upptill), **market** (Marknaden, stånd och torg, sidan). Kompassros, hav med små vågor, vägar emellan. Ange `"districts": {"lantern": {"x","y","w","h"}, …}` |

Animationer som krävs: `street` (lyktlåga, katt som viftar på svansen i ett fönster eller liknande), `square` (fontänens
vatten), `garden` (eldflugor eller växthusets ljus), `quay` (vatten som kluckar, båt som guppar).

## B – Figurer → `assets/chars/`, manifest `assets/manifest-b.json`

**Porträtt 48 × 48** (byst: huvud och axlar, lite snett framifrån), genomskinlig bakgrund, **sex rutor i en liggande
remsa (288 × 48)**: `neutral`, `blink` (slutna ögon), `talk` (öppen mun), `nervous` (svettdroppe, blicken åt sidan),
`shock` (avslöjad: stora ögon, öppen mun), `happy`. Figurerna ska ha tydliga silhuetter och gå att känna igen på en
sekund. Mellan rutorna får bara ansiktet (och små detaljer) ändras, så att animationen inte hoppar.

**Minifigur 20 × 28** (hel figur, står vänd mot betraktaren), två rutor (40 × 28) för en lugn gungning. Samma kläder
och färger som porträttet.

| id | Namn | Yrke | Utseende (måste synas) |
|---|---|---|---|
| `you` | Portiern (spelaren) | nattportier | ung, **grön rock**, mössa/keps, förstoringsglas i handen, nyfiken blick |
| `blot` | Blot | värdshusets katt | bläcksvart katt med en vit tass och gula ögon (porträtt + mini 20 × 16, två rutor: svansvift) |
| `ada` | Ada Brasswick | urmakare | runda mässingsglasögon, kastanjebrunt hår i knut, läderförkläde, liten, lupp i pannan |
| `bertil` | Bertil Saltgrim | fiskare | väldigt stort grått skägg, gul sydväst, stickad tröja, lång och bred, pipa |
| `corvin` | Corvin Plume | dandy | svart cylinderhatt, monokel, tunn mustasch, plommonfärgad rock, käpp, lång och smal, svart hår |
| `dolly` | Dolly Crumb | bagare | rund och rosig, vit bagarmössa, mjöligt förkläde, blonda lockar, kort |
| `edmund` | Edmund Vane | fyrvaktare | lång och mager, lång randig halsduk, mörkblå skepparkavaj, vitt hår, väderbiten, pipa |
| `fenna` | Fenna Moss | örtkunnig trädgårdsmästare | stråhatt med blomma, grön sjal, fräknar, röd fläta, trädgårdshandskar |
| `gus` | Gus Tallow | lykttändare | sotig, platt keps, gänglig och lång, brunt hår, tändstång över axeln |
| `hattie` | Hattie Quill | värdshusvärdinna | stadig, grå knut med en fjäderpenna instucken, teal klänning och förkläde |
| `ivo` | Ivo Marsh | brevbärare | blå uniformsmössa, stor axelväska, runt ansikte, brun mustasch |
| `juno` | Juno Pike | tidningsbud (barn) | för stor keps, glugg mellan tänderna, lappad jacka, svart rufsigt hår, kort |
| `mayor` | Ottoline Pompf | borgmästare | enorm hatt med fjädrar, ämbetskedja/band, pärlhalsband, silvervitt hår, lila dräkt, handskar, kort |
| `rook` | Rook Hobble | konstapel | kupig hjälm, hängande svart mustasch, sömniga ögon, mörkblå uniform |
| `sable` | Sable Finch | bibliotekarie | mörk hy, svart hår med silverslinga, sjal, läsglasögon i kedja, lång |
| `marlow` | Marlow Brine | färjekapten | kaptensmössa, kort vitt skägg, mörkblå rock med mässingsknappar, kisande öga, pipa |
| `nell` | Nell Thistle | frukthandlare | huvudduk, starka armar, förkläde, brunt lockigt hår |
| `percy` | Percy Lark | gatumusikant | ung, randig väst, halmhatt (boater), rött hår, dragspelsrem över axeln, lång |

Dessutom `assets/chars/emotes.png`-rutor (12 × 12 var, lista i manifestet): utropstecken, frågetecken, svettdroppe,
glödlampa, hjärta, not, tre punkter, ilska.

Manifest: `{ "portraits": { "ada": { "file": "chars/ada.png", "fw": 48, "fh": 48, "frames": ["neutral","blink","talk","nervous","shock","happy"] } }, "minis": { "ada": { "file": "chars/mini_ada.png", "fw": 20, "fh": 28, "n": 2 } }, "emotes": { "file": "chars/emotes.png", "fw": 12, "fh": 12, "names": ["exclaim","question","sweat","idea","heart","note","dots","anger"] } }`

## C – Föremål, ledtrådar, troféer, ikoner, appikon → `assets/items/`, `assets/ui/`, `assets/icon/`, manifest `assets/manifest-c.json`

**Föremål 24 × 24**, genomskinlig bakgrund, ritade lite snett uppifrån så att de kan stå på ett golv eller en bänk.
Tydliga silhuetter. Spelet lägger själv guldglimtar på ledtrådar. id = filnamn:

- Försvunna saker och fynd: `pocketwatch pumpkin mayorhat pie key lantern book accordion medal weathervane bell
  letter map teapot cup figurehead violin telescope_small painting ring spyglass cheese compass fishing_rod
  music_box candlestick umbrella birdcage quill_gold anchor_small bottle_ship parrot_statue stamp_album`
- Spår: `prints_big prints_small prints_paw glove feather button thread hair_grey hair_red hair_black hair_blonde
  hair_white hair_brown hair_auburn flour fish_scales oil_stain soot soil ink_blot wax_drip tar_smear juice_stain
  rosin_dust pomade_tin perfume_bottle lampoil_can pipe_ash peppermint tea_cup ticket torn_note handkerchief
  broken_glass candle_stub rope_knot cane_marks petal crumbs monocle coin ribbon scissors bottle ladder_marks
  glasses_case scarf_thread match crowbar wet_footprints`
- Rekvisita (villospår): `stool broom bucket sack newspaper crate_small barrel_small basket mop boots_pair coat_hook
  flowerpot fish_crate bread_basket book_stack`

**Troféer 16 × 16** → `assets/items/trophy_<n>.png`, n = 1–18: små prydnadsföremål till kontorets hyllor, ett per
löst fall (liten fickklocka på fot, minipumpa, hatt på hattstock, pajform i mässing, nyckel i ram, miniatyrfyr,
skepp i flaska, bok med sigill, vindflöjel, guldpenna, kompass, klocka, ankare, snäcka, fiskpokal, lykta, karta i
rulle, kattstatyett). Ett trofé-id per rad i manifestet med en kort engelsk beskrivning.

**Ikoner 16 × 16** → `assets/ui/<id>.png` (ljus pergamentfärg/guld som fungerar på mörk botten, med mörk kontur):
`scene suspects board accuse map office shop gift friends settings back close lupp lock star star_empty flame
freeze check cross share sound sound_off music music_off bell bell_off pin thread_knot door calendar archive
folder trophy rate more restore language info play quill`

**Rangmärken 32 × 32** → `assets/ui/rank_1.png` … `rank_4.png`: Lärling (enkel tennbricka med penna), Spanare (brons med
öga/lupp), Kommissarie (silver med lykta), Mästerdetektiv (guld med fjäderpenna och lagerkrans).

**Effekter** → `assets/ui/`: `glint.png` (guldglimt, 4 rutor à 9 × 9), `seal.png` (rött lacksigill med fjäderpenna,
32 × 32, «fallet löst»-stämpel utan text), `seal_gold.png` (samma i guld, för felfritt fall), `logo.png` (spelets
logga **«QUILLMOOR CASES»** i handritade pixelbokstäver, ca 200 × 56, guld med mörk kontur och en fjäderpenna som
stryker under – enda bilden med text), `cork.png` (sömlös korktavla 32 × 32), `parchment.png` (sömlöst pergament
32 × 32), `wood.png` (sömlös mörk träpanel 32 × 32), `night.png` (sömlös nattblå tapet/sten 32 × 32).

**Appikon** → `assets/icon/appicon-64.png` (ritad i 64 × 64) och `appicon-1024.png` (samma, uppskalad ×16 med närmaste
granne, RGB utan alfa, helt täckande ända ut i hörnen): ett förstoringsglas över en gyllene glimmande ledtråd
(fickklocka) på kullersten, varm lykta och dimblå natt bakom. Stark, enkel, läsbar i 60 px. Ingen text.

Manifest: `{ "items": { "pocketwatch": "items/pocketwatch.png", … }, "trophies": { "trophy_1": { "file": "items/trophy_1.png", "desc": "…" } }, "icons": { "scene": "ui/scene.png", … }, "ranks": ["ui/rank_1.png", …], "fx": { "glint": { "file": "ui/glint.png", "fw": 9, "fh": 9, "n": 4 } }, "ui": { "seal": "ui/seal.png", "seal_gold": "ui/seal_gold.png", "logo": "ui/logo.png", "cork": "ui/cork.png", "parchment": "ui/parchment.png", "wood": "ui/wood.png", "night": "ui/night.png" }, "appicon": "icon/appicon-1024.png" }`
