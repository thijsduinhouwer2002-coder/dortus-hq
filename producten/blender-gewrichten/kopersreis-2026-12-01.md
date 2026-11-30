# Kopersreis gratis Click Joints naar de kassa van Pro, telefoon en laptop (Iris, #677), ma 30 nov 2026 ±18:40 tot 19:20 NL

Rol: nieuwe gebruiker, na #638 (Pro in het menu van dortus.com) en de plak van gratis 0.1.3. Extensions-pagina en sites met curl en Playwright (1366x768 en iPhone 13), nooit WebFetch. In Blender: schone Blender 5.3.0 (`--factory-startup`, eigen lege gebruikersmap), de zip die Extensions nu geeft, pop van 40 mm, één kogel, export; echt scherm onder Xvfb met echte muisklikken (XTest). Schermfoto's en scripts in `keuring-iris/kopersreis-1dec/`.

## Wat de nieuwe gebruiker nu krijgt

- **Versie 0.1.3** op Extensions (API en pagina, GEZIEN); zip sha256 `aabffabf...` gelijk aan `uitgave/` (GEZIEN). 498 downloads (GEZIEN, pagina 18:45; ma 08:50 nog 473, KAART).
- **Tagline nu met "Articulated, poseable"** (GEZIEN, ook op de kaart in Blender). Dat was #585; dat issue staat nog open, kan dicht na een zoekmeting.
- In Blender: installeren lukt, tab Click Joints, Place joint gaf Good fit, Bends ±20°, Wall 1,54 mm, export 2 STL (GEZIEN, `0b-blender-paneel-na-export-0.1.3.jpg`).
- **Review-vraag (#660):** na Good fit plus export staat onderaan "Happy with it? Leave a rating:" met knop "Blender Extensions" en een kruisje, plus "Report a problem" (GEZIEN). De link geeft 200 (GEZIEN). Geen popup.
- **Pro in Blender: 0 keer** (GEZIEN, schermfoto's en grep op de zip: geen "Pro", "Gumroad", "Superhive", "Upgrade"). Zo moet het (regels 6.1 en 6.3, DERDEN: https://extensions.blender.org/terms-of-service/).
- Kaart in Preferences: "Website: dortus.com", link naar `https://dortus.com/click-joints/` zonder utm (GEZIEN, manifest). Dat is #639 (open).

## Drie wegen naar de kassa, geteld

| Weg | Handelingen tot "Pay" | Prijs in de kassa | Bron |
|---|---|---|---|
| A. Extensions-pagina, Pro-blok, Gumroad | 3 tikken: Gumroad, versie kiezen, I want this. Blok op 2,8 schermen (1366) en 3,8 (telefoon) | **US$19**, sale niet toegepast, code alleen in de tekst | GEZIEN, `5-...` en `6-kassa-vanaf-extensions-iphone13.jpg` |
| B. Extensions-pagina, Website dortus.com/click-joints | 4 tikken: dortus.com, Pro, (3 schermen scrollen), Gumroad-knop, I want this. Link op 1,4 schermen (1366) en 6,0 (telefoon) | US$14.25, Personal voorgekozen | GEZIEN |
| C. Vanuit Blender na installeren | **8 handelingen plus "click" typen plus 2,6 tot 3 schermen scrollen**: Edit, Preferences, Get Extensions, typen, kaart open, dortus.com, Pro, Gumroad-knop, I want this | US$14.25 | GEZIEN stap 1 tot 5 in Blender, 6 tot 9 op de site |

Vergeleken met #626 (vanochtend): weg C van 9 handelingen plus 7,4 schermen scrollen naar 8 plus ±3 schermen, dankzij Pro in het menu en de knop met voorkeuze (#638, GEZIEN). Weg A wordt korter dan nodig zou zijn, maar mag niet blijven (#584).

## Prijs en sale per plek (sale tot di 1 dec 23:59 CET)

| Plek | Wat er staat | Klopt? |
|---|---|---|
| dortus.com/click-joints | "$19 once on Gumroad (25% off from November 27 to December 1)", "applied at checkout" | ja (GEZIEN) |
| Gumroad via dortus.com (CYBER25-link) | $19 doorgestreept, $14.25; "until 23:59 CET"; kassa Pay US$14.25 op 1366 en telefoon | ja (GEZIEN) |
| Gumroad via Extensions (kale link) | $19, geen versie gekozen, kassa US$19 | **nee**, koper moet zelf de code typen (GEZIEN) |
| Superhive | Pro $12 doorgestreept $7,80; Lite $3, sale $1,95 | prijs ja; Lite had $0 moeten zijn (#417 dicht, niet live, GEZIEN) |
| Gumroad tekst | "Version 1.2.8", "turn the free one off first" | **nee**, 1.2.9 niet geplakt (#299 dicht, niet live, GEZIEN) |

## Drempels

| # | Wat | Issue |
|---|---|---|
| 1 | Na een tik op Pro in het menu: geen prijs en geen koopknop in beeld; knop 2,6 schermen (1366) en 3,0 (telefoon) lager. Superhive-link zonder utm | **#679** (nieuw, Bram) |
| 2 | Gumroad nog 1.2.8 met de oude stap "turn the free one off first"; Superhive nog Lite $3 | **#680** (nieuw, Bram) |
| 3 | Pro-blok op Extensions (regel 6.2), en de link daarin geeft de koper $19 in plaats van $14.25 | #584 (open, aangevuld) |
| 4 | Website-link in Blender zonder utm | #639 (open) |
| 5 | Gumroad op 1366: de vaste "I want this!" bovenaan zit onder de Subscribe-balk (Playwright kon er niet op klikken, de tweede knop werkt); op de telefoon Subscribe-blok en oude oranje omslag in de kassa | #616 (open) |

## Naast de beste concurrent

ND (114.986 gratis downloads, ±1% betaalt, GOK in de lat) en Blendkit hebben geen koopknop in de add-on; de gratis versie wijst naar hun site, en daar staat het betaalde meteen in beeld, met een utm per plek (`organisatie/lat/click-joints-pro.md`). Wij hebben nu: Pro in het menu en een gemeten knop (ja), maar de Website-link uit Blender zonder utm (#639) en na de tik op Pro nog 3 schermen tot prijs en knop (#679). Met beide dicht is weg C 7 handelingen zonder scrollen en meetbaar van Blender tot kassa (GOK).

## Cijfers (GOK)

Gratis add-on in gebruik 8 (zoals #626; nu met review-vraag zonder popup). Weg naar Pro vanuit Blender 5 (was 3): menu en knop werken, kassa en sale kloppen, maar nog geen aanwijzing in Blender (mag ook niet) en een lange weg op de site.
