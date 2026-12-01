# Plakkaart na de sale: CYBER25 overal weg (Bram, di 1 dec 2026 ±04:15 NL, issue #723)

**Wanneer:** wo 2 dec vanaf 00:00 NL. CYBER25 loopt di 1 dec 23:59 CET af (GEZIEN Gumroad, via de hoofdmanager in #723). Wie daarna op "25% off" of een link met `/CYBER25` landt, krijgt de korting niet en haakt af. Regel 5 (eerlijk): de saletekst moet weg.

**Hoe nakijken:** `bash producten/blender-gewrichten/winkel/controle-na-sale.sh`. Om 04:12 NL op di 1 dec gaf hij FOUT op 15 plekken (uitvoer in #723, GEZIEN). Na alle stappen hieronder moet hij eindigen op `ALLES GOED`, of tot en met wo 2 dec op `GOED, alleen Superhive wacht nog`.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## Volgorde (±20 minuten, GOK)

### 1. dortus.com: één samenvoeging (repo dortus)
- **Erin:** tak `claude/na-sale-2dec` (nu 26b3b42, was 4c8e015) in main van de repo dortus. Bijgekomen 1 dec 09:00 (#648, Daan ja 8, #734): op /click-joints/ titel, meta, og:description en eerste zin met "articulated action figure", alleen `click-joints/index.html`. Hij staat op de huidige main (42a11af, voorpagina 641) en botst nergens.
- Hij bevat twee commits:
  - `9f53f3c` = de gekeurde 50def9e uit `claude/cj-pro-prijs-679` (Daan ja #720): /click-joints/ zonder CYBER25 in beide knoppen, zonder "25% off", met prijs en Gumroad-knop direct onder de kop van Pro.
  - `4c8e015` = alleen het /yt-deel van `claude/umami-terug` (geen geel label, $19, gewone Gumroad-link met Personal voorgekozen en utm, meetpunten blijven).
- **Niet samenvoegen:** `claude/umami-terug`, `claude/cyber25-terug-alles`, `claude/cyber25-terug-optie`, `claude/cyber25-yt-terug`. Die vier raken ook `index.html` van vóór de nieuwe voorpagina; samenvoegen geeft een botsing of zet de oude voorpagina terug. De voorpagina heeft al geen sale meer (curl 04:12, GEZIEN). `claude/cj-pro-prijs-679` hoeft niet los meer: hij zit in deze tak.
- **Nakijken:** in de controle GOED bij dortus.com/, /yt, /click-joints, /click-cuts, /tt. Op de tak zelf telt `grep` 0 salewoorden in alle html (GEZIEN).

### 2. Gumroad Pro (ingelogd als Thijs; inloggen doet Thijs)
https://gumroad.com/products/click-joints-pro/edit
- **Eruit:** de eerste alinea van de beschrijving, letterlijk:
  ```
  Cyber Week sale: 25% off with code CYBER25, Friday November 27 to Tuesday December 1 (until 23:59 CET). Personal is $14.25 instead of $19.
  ```
  Alleen die alinea. De kop "Rig in. Joints out." en alles erna blijft zoals het is. De meta-beschrijving van Gumroad (8 van de 8 treffers) volgt daar vanzelf uit.
- **Cover:** de eerste cover is nu `held-knie-r4-gumroad-sale-1920x1080.jpg` (sticker "-25% CYBER25 until Dec 1"; de controle vergelijkt de pixels, GEZIEN). Vervang hem door `ontwerp/pro-hoofdbeeld-held/beelden/held-knie-r4-gumroad-1920x1080.jpg`, zelfde plaats (eerste cover). Die is GESLAAGD in de blinde test (`organisatie/blindtest/uitslag/click-joints-pro-gumroad-held-r4-2026-11-28-0849.md`, Gemini plek 1.0).
- **Kortingscode:** CYBER25 niet weghalen (dan zie je de verkopen erop niet meer). Alleen kijken onder Checkout, Discounts dat hij op verlopen staat. Staat "Automatically apply" aan: uitzetten.
- **Nakijken:** controle GOED bij "Gumroad Pro" en "Gumroad Pro cover".

### 3. Gumroad gratis
https://gumroad.com/products/click-joints-free/edit
- **Eruit:** deze ene alinea, letterlijk:
  ```
  Click Joints Pro is 25% off until December 1: https://duinhouwer8.gumroad.com/l/click-joints-pro/CYBER25
  ```
- **In de alinea erboven alleen de link vervangen** (#752, zelfde plakmoment). Nu eindigt hij op:
  ```
  ... a ball joint at shoulders, hips and neck: https://duinhouwer8.gumroad.com/l/click-joints-pro
  ```
  Vervang alleen die link (de rest van de zin blijft) door:
  ```
  https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=gumroad-free
  ```
  Waarom: zonder `option=` staat er op Pro "Choose an option" en moet de koper eerst Personal tikken (3 tikken tot de kassa). Met deze link staat Personal ($19) voorgekozen en ziet hij meteen "I want this!" (GEZIEN 1 dec 22:15 NL, Playwright 390 px). Maakt Gumroad er geen klikbare link van, zet hem dan als link onder de woorden "Click Joints Pro" (knop Link in de editor).
- **Nakijken:** controle GOED bij "Gumroad gratis" en bij "Gumroad gratis Pro-link".

### 4. YouTube: 11 beschrijvingen, in elk één regel eruit
https://studio.youtube.com/video/<id>/edit . Haal in elk filmpje alleen de saleregel weg, plus de lege regel eronder. De rest niet aanraken: titels en teksten zijn na 27 nov nog veranderd, dus het blok "Na de sale" uit `platformen/blender/youtube-beschrijvingen-2026-11-27.md` niet over de hele tekst plakken (dat zet oude teksten terug).

In deze 8 filmpjes is de regel letterlijk:
```
Click Joints Pro is 25% off until Tuesday 1 December, 23:59 CET: from $14.25 instead of $19 with code CYBER25.
```
awtDyH5hOPI, lcUBuWMaJ_A, pCyyQ4Qa9Gw, eQsepIbHdgU, I78weVdhwdw, Ij-jc6t4WNo en WqgDSDL5twg. In 65JiRlDupNc staat er geen punt na CYBER25 maar " at dortus.com/yt." (zoek dus op "with code CYBER25" en haal de hele regel weg). Ze houden allemaal hun gewone link (dortus.com/yt) verderop in de tekst (GEZIEN, RSS 04:12).

In 4-3l3MZZWPc en m3sNvDOJYQ0 is de regel:
```
Cyber Week: Click Joints Pro is 25% off until Tuesday 1 December, 23:59 CET: from $14.25 instead of $19 with code CYBER25. This link applies the code: https://duinhouwer8.gumroad.com/l/click-joints-pro/CYBER25?utm_source=yt
```
Regel 1 `https://dortus.com/yt/` blijft staan.

In zvXOQ5GpgF4 (Short van 28 nov) **vervang** je:
```
Click Joints Pro is 25% off this week, until Tuesday December 1. Get it at dortus.com/yt
```
door:
```
Get Click Joints Pro at dortus.com/yt
```
(dit is daar de enige link naar Pro, dus niet alleen weghalen).

sgcC965GVps (Ebb) en lpwzHKMwZ-s hebben geen saletekst: niet aanraken.
- **Nakijken:** controle GOED bij alle YouTube-regels. De RSS ververst soms pas na enkele minuten; geeft hij nog FOUT, kijk dan in Studio zelf.

### 5. Superhive: alleen nakijken op do 3 dec
Superhive heeft een eigen sale (35%, tot en met wo 2 dec, geen code) die vanzelf afloopt. De controle zegt tot dan `WACHT`.
- Op **do 3 dec** nakijken: `"on_sale":true` is weg en de prijs is weer $12 (GEZIEN nu: `"price":1200`, on_sale true).
- **Eruit op do 3 dec:** onze eigen eerste regel in de beschrijving (vetgedrukt), letterlijk:
  ```
  Cyber Sale: 35% off, Friday November 27 to Wednesday December 2. No code needed. Personal is $7.80 instead of $12.
  ```
  De kop "Rig in. Joints out." en alles erna blijft. De banner "Cyber Sale now LIVE through 02 Dec!" is van Superhive zelf, die gaat vanzelf weg.
- **Nakijken:** controle GOED bij "Superhive Pro".

### 6. Wachtrij en gepland (Maker van Roep en hoofdchat)
- In `marketing/wachtrij/2026-12-09-*`, `2026-12-10-*` en `2026-12-11-*` staat bij elk Short een "saleversie" (slotzin "25% off this week"). Die is alleen voor 26 nov tot en met 1 dec bedoeld: na de sale altijd de gewone versie.
- De oude wachtrijbestanden van 27 en 28 nov met "25% off" of CYBER25 (`*-sale-*`, `tiktok-pro-cyber25`) zijn al geplaatst: die gaan nooit opnieuw de deur uit.
- Hoofdchat: kijk in Metricool of er nog geplande posts zijn met CYBER25 of "25% off" (lezen en een foute post weghalen mag de hoofdchat, regel 7).

## Wat al goed is (curl di 1 dec 04:12 NL, GEZIEN)
dortus.com/ (voorpagina), /click-cuts, /tt, Gumroad Click Cuts, Blender Extensions (gratis Click Joints), README van click-joints op GitHub: 0 salewoorden.
