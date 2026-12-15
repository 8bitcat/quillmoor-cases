# Överlämning – Quillmoor Cases (15 dec 2026)

## Läget nu
- **App Store:** 1.0 (bygge 2) är godkänd och ute, `READY_FOR_SALE` sedan 14 dec. Apple ID 6846835917, bundle-id `io.eightbitcat.quillmoor`.
- **Spelversion:** 1.0.1, släppt 15 dec som självuppdatering (inget nytt bygge, inget inskick). Appen hämtar den vid nästa start och byter efter en omstart till.
- Inget arbete pågår. Inget väntar på Apple, byggkön eller grafikkortet.

## Klart i den här sessionen
- **Dela:** «Bjud in en vän» och resultatdelningen delar `https://apps.apple.com/app/id6846835917`. Kompiskoden står i texten. Den gamla länken `quillmoor.8bitcat.io/v/<kod>` delas inte längre; servern och djuplänken `quillmoor://v/<kod>` finns kvar.
- **Fler spel:** rutan läser `https://appar.8bitcat.io/flerspel` via `js/flerspel8.js` (oförändrad kopia av `D:\GamesProjects\appar-8bitcat\klient\flerspel8.js`). Den inbyggda listan (`MORE` i `js/data.js`, 9 spel) är reserv utan nät.
- **CSP** i `index.html`: `https://appar.8bitcat.io` i connect-src, `https://*.mzstatic.com` i img-src.
- **AI-ljudet** (3 låtar, 30 ljud) följde med i 1.0.1. Ingen har lyssnat på det.
- `tools/slapp.mjs` pushar med 8bitcat-kontots gh-token utan att byta aktivt gh-konto.

## Väntar
- Ingenting.

## Nästa steg (när någon ber om det)
- Prova delningsrutan och Fler spel på en riktig iPhone efter att 1.0.1 har hämtats. Det är bara provat i webbläsare med Playwright.
- Lyssna igenom AI-ljudet.
- Nytt innehåll (Slottsbacken, Marknaden) står som «kommer» på kartan.

## Öppna frågor
- Inga.

## Bevis
- Commits: `91d38ca` (rättningen), `2263862` (släpp 1.0.1), tagg `v1.0.1`, pushade till `8bitcat/quillmoor-cases`.
- `https://8bitcat.github.io/quillmoor-cases/version.json` visar 1.0.1; paketet `app-paket/quillmoor-1.0.1.zip` har sha256 `4702ad70…3b5107`, samma som i `version.json`.
- Prov: `node tools/dela-prov.mjs sv` och `en` (15 av 15), `node tools/play-test.mjs` (23 fall utan fel). Bilder i `shots/dela-*.png` (ignoreras av git).
- Besluten: `BESLUT.md`, avsnittet «15 dec».
- Den här filen är committad lokalt men inte pushad (repot är publikt).
