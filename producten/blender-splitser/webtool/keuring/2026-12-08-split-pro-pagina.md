# Keuring Split Pro-pagina /split-pro/, 8 dec 2026 23:14, keurder (aparte Claude)

Wat ik keurde: de nieuwe verkooppagina /split-pro/ op tak webtool-split-pro-pagina (commit 3e8803e) van repo dortus, plus de nieuwe links vanaf tools/index.html, tools/split/index.html en de drie printerpagina's, en sitemap.xml. Code nagelezen: tools/split/index.html, knip.js, pro.js, app.js op die tak. Schermafdrukken 1366 en 390 bekeken. Links met curl op localhost:8765 en Gumroad. Het hoofdbeeld zelf niet opnieuw gekeurd (blinde test GESLAAGD), wel het bijschrift.

Akkoord: nee

## Deel A
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen |
|---|---|---|---|---|
| A1 | Magneetgaten: "two per cut where they fit, one where only one fits, that joint can turn" klopt met knip.js (regel 222 probeert altijd 2, regel 297 notitie bij 1) en app.js regel 314 (melding op de pagina). Diameter en hoogte zelf invullen klopt (magd, magh). | Feit | Hoog | Code gelezen |
| A2 | Er is een derde geval dat de pagina niet noemt: een snijvlak te dun voor de magneet krijgt geen gat en moet gelijmd worden (knip.js regel 298). Geen valse belofte, wel onvolledig. | Feit | Hoog | knip.js regel 298 |
| A3 | Nummers op beide snijvlakken "where the cut face has room" en "the page tells you which joints had no room" klopt: app.js regel 246 toont "no room for a number on joint ..." en README.txt noemt het ook (regel 358). | Feit | Hoog | Code gelezen |
| A4 | Plat leggen op het grootste platte vlak klopt (knip.js flatTurn, regel 306 tot 326). "Nearly always a cut face" staat zo ook in de code en in README. | Feit | Hoog | Code gelezen |
| A5 | Sleutelstappen kloppen: tools/split/index.html regel 163 heeft "I have a license key", pro.js checkt bij api.gumroad.com/v2/licenses/verify en bewaart in localStorage ("remembers it in this browser"). Product-ID bestaat: verify met een nepsleutel geeft "That license does not exist for the provided product" (GEZIEN curl). | Feit | Hoog | curl op Gumroad API |
| A6 | Het oude vak "Only in Click Cuts for Blender" met magneten, nummers en plat leggen wordt door app.js regel 190 weggehaald zodra Split Pro zichtbaar is (productIds niet leeg), dus geen tegenspraak met deze pagina. | Feit | Hoog | app.js regel 183 tot 190 |
| A7 | "What it does not do" (eigen snijlijnen, gaten dichten, testblok in Click Cuts) klopt met tools/split/index.html regel 204. | Feit | Hoog | Gelezen |
| A8 | Links werken: /split-pro/, /tools/split/, /click-cuts/, beide beelden, /tools/ geven 200 (localhost). Gumroad met utm_source=split-pro-page geeft 200 en de pagina toont $19 (GEZIEN curl). /split-pro/ staat in sitemap.xml. Nieuwe links vanaf tools/index.html en de vier splitpagina's wijzen naar /split-pro/ met eigen umami-event. | Feit | Hoog | curl |
| A9 | Bijschrift hoofdbeeld zegt "lit flat so you can see the holes". Volgens LEESMIJ zijn de gaten ook donker ingekleurd (HOLEDARK=4) in deel 5 en in de uitsnede; dat staat niet in het bijschrift. De getekende zilveren schijfjes en het uit elkaar trekken staan er wel eerlijk in. | Feit | Hoog | producten/blender-splitser/winkel/split-pro-beeld/LEESMIJ.md |
| A10 | De tekst in het beeld zegt "holes for disc magnets on both sides of every cut"; bij dit model hadden 3 van 7 snedes maar één magneet, en een dun vlak krijgt er geen. Het beeld is al gekeurd, maar de pagina eronder zegt het correct ("two where they fit"). | Feit | Middel | LEESMIJ uitslag van de tool |

## Deel B
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen AI, geen "we printed", geen "it clicks", geen "not print tested" op de pagina. | Feit | Hoog | Harde regel 5 |
| B2 | Geen gedachtestreepjes (en dash, em dash of " - ") in split-pro/index.html. | Feit | Hoog | Regel 8 |
| B3 | Geen persoonsgegevens. check.py: "Controle openbare repo: OK". | Feit | Hoog | Regel 2 |
| B4 | Cijfers (300 mm, 150 %, 180 mm bed, 10 x 3 mm, $19) komen overeen met LEESMIJ en Gumroad. Prijsregel over btw staat erbij. | Feit | Hoog | Regel 5 |
| B5 | Bijschrift noemt niet dat de gaten donker zijn ingekleurd (zie A9). Klein, maar het bijschrift belooft juist uit te leggen wat aan het beeld veranderd is. | Feit | Hoog | Regel 5, eerlijk |

## Deel C gebruiker
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Er is maar één koopknop, bovenaan. Wie de voordelen en "How it works" leest, staat onderaan zonder knop. | Tweede knop "Get Split Pro, $19 once" na "How it works" (eigen data-umami-event-plek). | Klein |
| C2 | Het grootste voordeel tegen BedSplit ($22, Blender nodig, GEZIEN curl mendbox.itch.io/bedsplit) staat niet op de pagina: geen Blender, niets installeren, werkt ook op een telefoon of Chromebook. tools/index.html zegt "No Blender needed" wel. | Eén zin in de lede of onder de koopknop: "No Blender, nothing to install." | Klein |
| C3 | Op 390 breed is de tekst in het hoofdbeeld onleesbaar klein en herhaalt het de kop. | Kan blijven; eventueel op mobiel een uitsnede zonder tekst. | Middel |
| C4 | Op 390 breed valt de knop "Open the splitter" uit de kopbalk, alleen "Free tools" blijft. | Prima zo, de lede linkt al naar de knipper. | Geen |
| C5 | Koper weet niet of de sleutel op meer computers werkt. pro.js telt geen gebruik (increment_uses_count false), dus het werkt overal. | "Paste the same key on any computer." | Klein |
| C6 | Geen derde geval bij magneten (A2). | "A cut face too thin for a magnet gets none: the page tells you, glue that one." | Klein |

## Deel C goed genoeg
1. Snapt een koper die van /tools/split/ komt in 10 seconden wat hij krijgt en wat het kost? 8. Kop, drie punten, prijs en sleutelstappen zijn helder.
2. Overtuigt de pagina meer dan BedSplit ($22, itch.io, GEZIEN curl), PrintForge Split & Pin ($15) of LayerMechanic ($12)? 7. Het beeld en de nummers zijn sterk, maar het verschil "geen Blender, in je browser, niets geüpload" wordt niet als voordeel verkocht en er is geen koopknop na de uitleg.
3. Is alles eerlijk en kan de koper erop vertrouwen? 7. Alle beloftes kloppen met de code, alleen het bijschrift verzwijgt de donkere inkleuring van de gaten.

## Moet / Kan
Moet:
1. Bijschrift aanvullen: zeg dat de gaten donker zijn ingekleurd, bijvoorbeeld "Parts pulled apart, lit flat and the holes colored darker so you can see them."
2. Tweede koopknop na "How it works" (zelfde Gumroad-link met utm_source=split-pro-page, eigen umami-plek).
3. Het voordeel tegen de concurrent noemen: één zin "No Blender, nothing to install" in de lede of bij de koopknop.

Kan:
- Derde geval bij magneten noemen (te dun vlak krijgt geen gat, lijmen).
- "Paste the same key on any computer" bij de sleutelstappen.
- Op mobiel een hoofdbeeld zonder ingebakken tekst.

## Nakeuring (8 dec 2026, na 23:14, zelfde keurder)
Wat ik keurde: werkmap /home/claude/dortus, split-pro/index.html (git diff HEAD) en het nieuwe split-pro/split-pro-magnet-holes-mobile.png (580 x 720), nieuwe schermafdrukken 1366 en 390 bekeken.

Akkoord: ja

| # | Moet of Kan | Uitkomst |
|---|---|---|
| 1 | Moet: bijschrift | Gedaan. Zegt nu "Parts pulled apart, lit flat and the holes colored darker so you can see them." Klopt met LEESMIJ (HOLEDARK). |
| 2 | Moet: tweede koopknop | Gedaan. Knop na "How it works", zelfde link met utm_source=split-pro-page, umami-plek "stappen". Goed zichtbaar op de donkere band, op 1366 en 390. |
| 3 | Moet: voordeel noemen | Gedaan. Lede: "No Blender, nothing to install: it all runs in this browser." Klopt: de knipper draait in de browser. |
| 4 | Kan: mobiel beeld | Gedaan. Onder 600px een uitsnede van hetzelfde gekeurde beeld zonder ingebakken tekst, via picture. Geen nieuwe bewerking, het bijschrift geldt nog steeds. Op 390 zijn delen, nummers en de magneetgaten nu goed te zien. Geeft 200 op localhost. |

Verder: geen gedachtestreepjes in de pagina, check.py "Controle openbare repo: OK". Let op bij de commit: split-pro-magnet-holes-mobile.png is nog niet bij git gevoegd (untracked), neem hem mee.

Cijfers na nakeuring: duidelijk 8, overtuigend 8, eerlijk 8.
Open Kan-punten (niet nodig voor akkoord): derde geval bij magneten (te dun vlak, lijmen) en "same key on any computer".
