# Quillmoor Cases 1.1 – Marknaden (tillägg till GRAFIK-SPEC.md, 2026-12-15)

Version 1.1 öppnar stadsdelen **Marknaden** (The Market): en nattmarknad med randiga stånd, papperslyktor på snören,
en dockteatervagn och ett spåtält. Åtta nya, svårare fall (m1–m8) med följetongen «vågarna som ljuger».
Allt i GRAFIK-SPEC.md gäller (palett, kontur, ljus uppifrån vänster, inga gradienter, ingen text i bilderna,
generatorskript i Python under `tools/pix/<mapp>/`, förhandsbilder ×4 i `assets/_preview/`, minst två granskningsvarv).
Ny grafik ska se ut som den som redan finns: titta på befintliga bilder i `assets/` och `assets/_preview/` först.

## Nya stadsbor (data.js CAST)

| id | Namn | Yrke | Kännetecken (spelet) | Utseende (måste synas) |
|---|---|---|---|---|
| `tilda` | Tilda Wick | ljusstöpare (chandler) | små stövlar, högerhänt, lång, blont hår, te, spår: stearin | lång och rak, blond fläta lagd som krans, förkläde med stearinfläckar, ett knippe ljus i bältet, varm blick |
| `oskar` | Oskar Ferrule | paraplymakare | stora stövlar, vänsterhänt, kort, grått hår, pepparmint, spår: benlim | kort och satt, grått rufsigt hår och polisonger, glasögon på nästippen, väst, ett hopfällt paraply under armen |
| `mirabel` | Mirabel Fig | spåkvinna | små stövlar, vänsterhänt, lång, kastanjebrunt hår, pipa, spår: kryddamm | lång, kastanjebrunt lockigt hår under en sjal med mynt, stora örhängen, lila sjal, långt pipskaft, hemlighetsfull min |
| `bram` | Bram Kettle | dockspelare | stora stövlar, högerhänt, kort, rött hår, te, spår: röd färg | kort och rund, rött krulligt hår och skägg, lappad rutig väst, en liten marionett på axeln, glad |

## A3 – tre nya miljöer → `assets/scenes/`, manifest `assets/manifest-a3.json`, skript `tools/pix/a3/`

Samma format som A1/A2 (264 × 136, sju spots s1–s7, fixtures, lights, minst en anim per scen).
`window` och `door` ska finnas som fixtures i varje scen.

| id | Plats | outdoor | Måste finnas | Fixtures (id ur listan i GRAFIK-SPEC.md) |
|---|---|---|---|---|
| `market` | Nattmarknaden | true | gränd med tre stånd med randiga tak, papperslyktor på snören mellan husen, lådor med frukt och tyg, en våg på en disk, kullersten, hus med lysande fönster bakom | window, door, counter, crate, barrel, lamp |
| `puppet` | Brams dockteatervagn (inne) | false | liten scen med röd ridå, marionetter som hänger på rad, verktygsbänk med färgburkar, koffert, bänk för publiken, lykta | window, door, curtain, shelf, crate, lamp |
| `teller` | Mirabels spåtält (inne) | false | runt bord med duk och en tom ställning för kristallkulan, hängande amuletter och torkade örter, hyllor med burkar, mönstrad matta, tältöppning mot natten, rökelsekar | window, door, table, shelf, curtain, lamp |

Animationer: `market` (papperslyktor som gungar eller låga i ett stånd), `puppet` (en marionett som dinglar, lyktans sken),
`teller` (rök från rökelsekaret, ljuslåga).

## B2 – figurer → `assets/chars/`, manifest `assets/manifest-b2.json`, skript `tools/pix/b2/`

- De fyra nya stadsborna: porträtt 48 × 48 med sex rutor (neutral, blink, talk, nervous, shock, happy) och minifigur
  20 × 28 med två rutor, precis som i GRAFIK-SPEC.md avsnitt B.
- **Portierns rockar** (kosmetika): samma porträtt och minifigur som `you`, med rocken (och kepsens band) i en annan
  färg. Filerna `chars/you_<rock>.png` och `chars/mini_you_<rock>.png`, manifestnycklar `you_<rock>`:
  `wine` (vinröd), `navy` (marinblå), `plum` (plommon), `amber` (bärnsten/senap), `teal` (blågrön med mässingsknappar),
  `ivory` (elfenben med mörk krage), `scarlet` (scharlakan med guldkant), `midnight` (nattsvart med silverknappar).
  Var och en ska ha 3–4 toner (ljus, mellan, skugga, kontur) och gå att skilja från de andra i liten storlek.

## C3 – föremål, troféer, ikoner → `assets/items/`, `assets/ui/`, manifest `assets/manifest-c3.json`, skript `tools/pix/c3/`

Föremål 24 × 24 (som i GRAFIK-SPEC.md avsnitt C). id = filnamn:

- Försvunna saker och fynd 1.1: `scales puppet honey_jar crystal_ball carpet spice_box cashbox weights`
- Spår 1.1: `tallow_drip glue_pot spice_dust paint_smear playing_card token string_cut ledger apple_core paper_lantern tent_peg umbrella_rib`
- Kuriosa 1.1: `curio_marble curio_soldier curio_thimble curio_dice curio_top curio_whistle curio_snowglobe curio_coin`

Förklaringar: `scales` mässingsvåg med två skålar · `puppet` marionett med kors och trådar · `honey_jar` honungsburk
med tygknuten lock · `crystal_ball` kristallkula på fot · `carpet` hoprullad mönstrad matta · `spice_box` kryddskrin
med små fack · `cashbox` kassaskrin i plåt med lås · `weights` sats mässingsvikter i trälåda · `tallow_drip` stelnad
stearindroppe · `glue_pot` limpotta med pensel · `spice_dust` gulröd kryddhög · `paint_smear` röd färgfläck ·
`playing_card` spelkort (symboler, ingen text) · `token` marknadspollett i mässing med hål · `string_cut` avklippta
marionettrådar · `ledger` kassabok med band · `apple_core` äppelskrutt · `paper_lantern` papperslykta · `tent_peg`
tältpinne med repstump · `umbrella_rib` paraplyspröt · kuriosa: glaskula, tennsoldat, fingerborg, tärningspar,
snurra, visselpipa i tenn, snöglob, lyckomynt med hål.

**Troféer 16 × 16** → `assets/items/trophy_19.png` … `trophy_26.png` (manifest `trophies`): 19 liten mässingsvåg,
20 gyllene honungskruka, 21 liten marionett, 22 hoprullad matta med tofs, 23 kryddburk, 24 kristallkula på fot,
25 litet kassaskrin med mynt, 26 guldvikt med band.

**Ikoner 16 × 16** → `assets/ui/<id>.png` (manifest `icons`, samma stil som befintliga ikoner):
`collection` (vitrinskåp/samlaralbum), `mission` (pergamentrulle med bock), `new` (liten röd-guld stjärnsmäll, ingen
text), `coat` (rock på galge), `podium` (prispall), `medal` (medalj med band), `event` (vimpelrad), `tent` (randigt
marknadstält).

**Marknadsfesten** → `assets/ui/bunting.png` (96 × 12, sömlös vimpelrad i guld/rött/teal att lägga överst på
startskärmen under händelsen) och `assets/ui/event_stamp.png` (32 × 32, festmärke: tält med stjärna, ingen text).
