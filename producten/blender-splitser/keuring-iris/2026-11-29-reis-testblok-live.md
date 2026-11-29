# Reis van een bezoeker: gratis testblok (live) tot Click Cuts in de winkelwagen (Iris, zo 29 nov 2026 ±16:45 NL, issue #544)

Rol: een maker die een groot model in delen met pennen wil printen en op Printables zoekt naar een pen-test. Nu op de echte pagina's, 7 uur na plaatsen. Printables-data via api.printables.com (GraphQL, curl), Gumroad met Chromium op 390 px (iPhone 13) en 1366 px. Scripts: `2026-11-29-testblok-zoek.py` (plek per zoekterm) en `2026-11-29-testblok-index.py` (zoeken op de eigen naam). De vorige reis op de plaatstekst: `2026-11-28-kopersreis-printables-testblok.md` (#442).

## Zwaarste punt: op Printables vindt niemand het model
**Het testblok staat niet in de zoekindex van Printables** (GEZIEN, 15:46 UTC, twee keer gemeten met een uur ertussen).
- Op 10 van 10 zoektermen komt 1934261 niet terug: "test print split model" (0 uitslagen), "pin connector test" (2), "pin tolerance test" (9), "tolerance test" (272, eerste 60 bekeken), "clearance test pin" (2), "pin fit test" (5), "dowel test", "split model pins", "peg tolerance test", "connector pin test". Bij "pin tolerance test" en "clearance test pin" zijn het er zo weinig dat elk model in de index erbij zou staan.
- Zoeken op de **exacte eigen naam** geeft 0 uitslagen. Dezelfde proef op onze oudere modellen: Ball Joint Tolerance Test (1929497) en Click Joints (1931596) staan elk op plek 1 van 1.
- Het is geen gewone vertraging: modellen van anderen van vandaag 09:21 UTC (1934241, 13 minuten vóór het onze), 10:00 en 14:50 UTC staan al wel in de zoek (GEZIEN, zoeken op "test" nieuwste eerst).
- Gevolg: 0 downloads, 0 likes, 1 weergave in 7 uur (GEZIEN, `print(id:"1934261")`). Het model is openbaar (datePublished 09:34 UTC, titel, tekst, 4 bestanden, 3 beelden, categorie Test Models, 10 tags kloppen met `testblok/plaatsen.md`), maar alleen wie de directe link heeft, komt er.
- Oorzaak: GOK. De API toont geen moderatiestatus. Het model heeft `aiGenerated: true` (het vinkje "AI-assisted" bij plaatsen), net als de strip, en de strip wordt wel gevonden; dat vinkje is dus niet alleen de verklaring. Mogelijk staat het in een controle (nieuw account, externe link naar een betaalde winkel) of is het indexeren mislukt. Alleen ingelogd op de modelpagina is te zien of er een melding staat.

## Per stap
| # | Stap | Wat ik zie | Drempel | Doorklikken (1 tot 10, GOK) |
|---|---|---|---|---|
| 1 | Zoeken op Printables | Niet te vinden, zie boven (GEZIEN). Concurrent "FDM Tolerance Test, 5 mm Pin, 0.1 tot 0.6 mm" staat bovenaan "clearance test pin" met 58 downloads (was 56 gisteren, GEZIEN). | Zwaar: de hele reis begint niet. | 0 |
| 2 | Modelpagina Printables | Printables geeft 403 aan curl en aan Chromium (Cloudflare "Just a moment", GEZIEN), dus de pagina zelf niet gezien op 390 px of desktop. Inhoud via de API: naam met "Tolerance", samenvatting, tekst en link met "(paid add-on)" precies zoals gekeurd (GEZIEN). Link is een echte `<a>` met utm_source=printables en utm_medium=testblok (GEZIEN). | Geen in de tekst. Het label "AI-assisted" staat wel op het model (GEZIEN `aiGenerated: true`), terwijl bestanden en renders niet door AI gemaakt zijn en op Thingiverse het vinkje uit staat; botst met regel 5 (nergens AI vermelden). Wat het label op de pagina toont: GOK. | 8 (als hij er komt) |
| 3 | Thingiverse | Niet gezien: Thingiverse geeft 403 aan curl en in Chromium "Something went wrong" bij ons model én bij twee andere modellen (7441890, 763622), dus het ligt aan mijn browser, niet aan het model (GEZIEN). Zoekplek op Thingiverse niet gemeten. | Onbekend. | GOK |
| 4 | Gumroad na de klik, 390 px | Pagina 200, utm blijft in de adresbalk, titel noemt "Fit Test", cover noemt "Fit test block, so pins fit your printer", tekst noemt het blok twee keer: de draad van het model loopt door (GEZIEN). Bovenaan staat eerst het abonneerveld; de prijs $19 staat op 2.210 px, ruim 3 schermen naar beneden (GEZIEN). | Middel: wie van "free" komt, ziet pas na 3 schermen dat het $19 kost; de link zegt wel "(paid add-on)", dus geen valse verwachting. | 6 |
| 5 | Naar "I want this!", 390 px | Vaste roze knop zegt "Choose an option". Tik 1 schuift naar de twee versies, tik 2 kiest Standard, pas dan staat er "I want this!" (tik 3). Beeld: `2026-11-29-testblok-reis-gumroad-390-tik2.png` (GEZIEN). | Klein: één tik extra omdat geen versie voorgekozen is (ook in #528). | 7 |
| 6 | Desktop 1366 px | Zelfde pagina; boven de vouw alleen abonneerveld en cover, prijs en knop daaronder (GEZIEN). | Klein. | 7 |

## Drempels (zwaarste eerst)
1. **Printables: model niet in de zoek** (GEZIEN). Zonder dit is het kanaal dood; elke andere verbetering helpt niet. Hoofdchat: ingelogd de modelpagina openen en kijken of er een melding of controle staat; staat er niets, het AI-label op "geen AI" zetten (klopt met de bestanden en met Thingiverse) en de pagina één keer opslaan, dan morgen opnieuw meten met `2026-11-29-testblok-index.py`. Verandert er na 24 uur niets: Printables-hulp vragen via het account van Dortus (GOK of dat helpt).
2. **AI-label "AI-assisted" op Printables** (GEZIEN). Niets aan dit model is door AI gemaakt (renders uit Blender, bestanden uit de knop Make fit test). Het label is onwaar voor de koper en botst met regel 5. Zelfde vraag voor de strip 1929497 en Click Joints 1931596 (ook `aiGenerated: true`, GEZIEN).
3. **Gumroad 390 px: prijs pas op 3 schermen diepte, eerste tik op de knop kiest niets** (GEZIEN). Geen versie voorgekozen. Eén versie (alleen Standard $19) of Standard voorkiezen haalt een tik weg; het abonneerveld bovenaan kan Gumroad niet laten weghalen (GOK).
4. **Thingiverse niet gekeurd** (mijn browser komt er niet in). Als iemand de pagina kan zien: controleer link en cover voorop.

## Oordeel
De tekst, de bestanden en de stap naar Gumroad zijn in orde en eerlijk. Maar op Printables is het model onvindbaar, dus vandaag haalt het testblok daar geen enkele bezoeker binnen. Eerst dat oplossen, dan pas Thangs en Cults3D erbij: anders weten we niet of een nieuwe plek wel in de zoek komt. Advies: na elke nieuwe plaatsing binnen een paar uur meten of het model op de eigen naam te vinden is.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
