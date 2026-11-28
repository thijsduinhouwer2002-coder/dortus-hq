# Kopersreis gratis testblok: van Printables tot Click Cuts in de winkelwagen (Iris, za 28 nov 2026 ±22:40 NL, issue #442)

Rol: een maker die een groot model in delen met pennen wil printen en op Printables "clearance test pin" zoekt. Alles met curl en trimesh, op main van 28 nov ±22:40. Het model staat nog niet op Printables (niet in `commercie/geplaatst.md`, GEZIEN), dus stap 2 is de plaatstekst `producten/blender-splitser/testblok/plaatsen.md` zoals hij erop komt.

## Per stap
| # | Stap | Wat ik zie (GEZIEN tenzij anders) | Twijfel | Zou ik doorklikken (1 tot 10, GOK) |
|---|---|---|---|---|
| 1 | Zoeken op Printables | "clearance test pin" geeft 2 modellen, bovenaan **FDM Tolerance Test, 5 mm Pin, 0.1 tot 0.6 mm Clearance** (1887707, 56 downloads, 3 likes). "pin tolerance test" geeft 8, waarvan 3 echte pen-tests met 1 tot 140 downloads (api.printables.com, searchPrints2). De niche is klein; de grote "Clearance Tolerance Test" heet niet "pin". | Onze naam "Pin Fit Test Block, 5 mm Pin, 0.15 to 0.30 mm Clearance" mist het woord **tolerance**, dat in alle concurrerende titels staat. En naast "0.1 tot 0.6" (6 stappen) oogt "0.15 to 0.30" (4) smaller. | 6 |
| 2 | Modelpagina: cover en tekst | Cover r1 (GESLAAGD, Daan 8): titel, "5 mm pin, 4 holes: 0.15 0.20 0.25 0.30 mm" en "FREE STL + 3MF" in één blik leesbaar. Tekst: wat het is, hoe je het gebruikt ("tightest hole where the pin goes in by hand and does not wobble"), welke bestanden. Geen AI, geen "we printed". | Geen. De "How to use" is beter dan bij 1887707 (GOK, alleen titel gezien). | 8 |
| 3 | Bestanden tegen de tekst | Alles klopt (trimesh, eigen meting): blok 68,0 x 17,1 x 8,3 mm, 1 deel; gaten 5,31 / 5,41 / 5,51 / 5,61 mm (veelhoek, dus ±0,01 boven 5,30 tot 5,60), diep 6,3 mm (bodem op z 2,0); gravure 0,6 mm diep, op volgorde 0.15 tot 0.30 links naar rechts; pennen 4 los, 5,0 x 12,0 mm, rechtop, met afgeschuinde rand. `controleer_testblok.py`: ALLES GOED (waterdicht, op het bed, 0 mm² overhang, STL en 3MF gelijk). Render "boven" toont exact deze bestanden. | De pennen liggen in de render "boven" plat, in het bestand staan ze rechtop. Klopt met de tekst ("standing up"), dus geen drempel. | 9 |
| 4 | De link naar Click Cuts | Onderaan: "Click Cuts for Blender: LINK", met utm_source=printables&utm_medium=testblok. De alinea erboven legt goed uit dat het blok uit de knop Make fit test komt. | Nergens staat dat Click Cuts **betaald** is. Wie van een gratis model klikt en $19 ziet, voelt zich gelokt; wie geen Blender gebruikt, klikt (terecht) niet. | 5 |
| 5 | Gumroad-pagina | 200, utm blijft in de adresbalk staan (46.889 bytes). Titel "Click Cuts: Split Models for 3D Printing to Fit Your Printer Bed (... Fit Test ...)", samenvatting noemt "A small fit test block tells you which clearance fits your printer". Dus de draad van het model loopt door. 6 covers, "Blender 4.2 and newer" staat er duidelijk, 0 beoordelingen. | Prijs $19 (Standard) of $29 (Supporter, +$10). Geen gratis proef of Lite, dus de stap van gratis blok naar $19 is groot. Nergens dat de clearance van dit blok direct in Click Cuts past (wel "pick the one that fits"). | 6 |
| 6 | Prijs en knop | price_cents 1900, eigen knoptekst leeg, dus de standaardknop "I want this!" van Gumroad (GOK, niet geklikt: geen account en geen betaalgegevens). Bestand: 1 zip, 72.966 bytes. | Geen. | 7 |

## Drempels
1. **Link zegt niet dat Click Cuts betaald is** (stap 4). Voorstel: "Click Cuts for Blender (paid add-on): LINK". Eerlijk, en het spaart klikken die op $19 afhaken.
2. **Woord "tolerance" ontbreekt in de naam** (stap 1). Alle pen-tests op Printables heten "... Tolerance Test". Voorstel: "Pin Tolerance Test Block, 5 mm Pin, 0.15 to 0.30 mm Clearance". De cover hoeft niet mee te veranderen (titel en beeld zeggen hetzelfde ding).
3. **Smaller bereik dan de directe concurrent** (0.15 tot 0.30 tegen 0.1 tot 0.6). Bekend en bewust (`plaatsen.md`, "Bewust zo"); geen eis voor dit model, wel een punt voor de add-on als het blok daar ooit breder wordt.

Drempel 1 en 2 staan als issue bij de Productbouwer (#449). Beide zijn kleine tekstwijzigingen; ze moeten vóór Thingiverse erin, en op Printables kan de tekst na plaatsen nog worden aangepast.

## Oordeel
Model, cover en bestanden zijn klaar en eerlijk: wat de tekst belooft, zit precies in de download. De zwakke schakel is de stap van het gratis blok naar de betaalde add-on: alleen Blender-gebruikers die al groot printen klikken door. Verwachting downloads (GOK, op basis van 1887707 met 56 en de pen-tests met 1 tot 140): tientallen in de eerste weken, verkoop via deze weg klein. Het blok is vooral een extra plek voor het quotum en een bewijs voor kopers die Click Cuts al overwegen.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
