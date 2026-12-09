# Keuring Thread in STL, 2026-12-09, aparte keurder (agent)
Wat ik keurde: repo dortus, tak webtool-thread-in-stl, commit 17bf0e8 (tools/thread-in-stl/index.html, app.js, draadstl.js, kaart in tools/index.html, link in tools/thread/index.html, sitemap.xml). Opdracht: issue #1260.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Node-test zelf gedraaid: ALLES GOED (gat M3, M6 voorkant, M8, M10 door, M5 onderkant, pen M8 boven, pen M6 rechts, randwaarschuwing). trimesh: alle 7 STL dicht=True, 1 deel, buitenmaat klopt. | Feit (GEZIEN) | hoog | |
| 2 | Browsertest zelf gedraaid (pagina.mjs): 0 consolefouten, geen zijscroll op 1366 en 390, 4 downloads uit de echte knop. | Feit (GEZIEN) | hoog | |
| 3 | Draadmaat zelf nagemeten in de gedownloade STL met stralen langs de as: M8 gat straal 3.49 tot 4.20 mm, periode 1.25 mm; M10 door straal 4.36 tot 5.20 mm, periode 1.50 mm. Klopt met ISO grof plus 0.2 mm speling. | Feit (GEZIEN) | hoog | |
| 4 | Gat open aan de buitenkant: test meldt 2 omtrekken aan de bovenkant; schermafdruk laat het gat met afschuining zien. | Feit (GEZIEN) | hoog | |
| 5 | Speling wordt begrensd per maat (M3 springt naar 0.13), te grote speling geeft rood veld en knop uit. Pen verbergt speling en "through". | Feit (GEZIEN) | hoog | |
| 6 | Waarschuwingen werken: gat komt eruit, gat over de rand, dunne wand, pen op zijkant, te ongelijk oppervlak (schild: 32 mm, geweigerd). | Feit (GEZIEN) | hoog | |
| 7 | Bij een doorgaand gat staat de tweede afschuining op de onderkant van de omhullende doos (draadstl.js r. 39, fr.min[2]), niet op het echte uittredevlak. Bij een model met schuine of getrapte achterkant zit die afschuining dus in de lucht en heeft de uitgang geen afschuining. | Vermoeden uit code | midden | Doorgaand gat testen in een model met schuine onderkant |
| 8 | Alleen op blok en half schild getest, niet op een groot model (100k+ driehoeken): snelheid en geheugen bij elke schuifbeweging onbekend. | Feit (niet getest) | midden | Test met een groot STL |
| 9 | Click Cuts link met utm_source=threadstl, knipper en draadmaker ook met threadstl; draadmaker linkt terug met utm_source=tool-thread. | Feit (GEZIEN) | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Bestanden 251, 94 en 201 regels, onder 400. | Feit | hoog | bestandsgrootte |
| 2 | Cijfers eerlijk: 0.2 mm speling en 1.5 mm wand staan als "rule of thumb, not something we measured". Nergens dat wij printten of dat het past. | Feit | hoog | eerlijk |
| 3 | Geen AI, geen persoonsgegevens; check.py: OK. Pagina Engels. | Feit | hoog | regels 2 en 5 |
| 4 | Tests van de bouwer staan los in dortus-hq; niets aangepast om te slagen gezien. | Feit | midden | tests |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Stappen 1 tot 5 met "Try it on a block" zijn binnen 30 seconden te snappen; 3D toont het draadgat goed, pen oranje met legenda. | | |
| 2 | Pen is op echte boutmaat zonder speling. Een metalen moer gaat op een FDM-pen vaak stroef; de FAQ zegt dat eerlijk, maar de gebruiker kan er niets aan doen. | Optie "pen dunner maken" (speling ook voor pen) | klein |
| 3 | Op 1366 begint het gereedschap pas rond 630 px: de held is groot. | Held korter, of de knop "Add a thread" valt al op | klein |
| 4 | Geen tegenhanger in één klik: wie een pen maakt wil vaak een moer erbij. | Knop "Make the matching nut" naar /tools/thread/ met maat en speling in de link | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Zelfde nette stijl als tools/split/; 3D-weergave helder. STLBuddy (stlbuddy.com, met curl gezien) heeft alleen losse bout en moer, geen draad in je eigen model. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Lost een echt probleem op zonder CAD, met nette waarschuwingen. |
| Zou Thijs er trots op zijn? | 8 | Werkt, gemeten goed, eerlijk. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. Afschuining aan de uitgang van een doorgaand gat op het echte uittredevlak zetten (draadstl.js r. 39).
2. Speling ook voor de pen (pen iets dunner voor een metalen moer).
3. Knop "Make the matching nut" naar de draadmaker met maat en speling.
4. Testen met een groot model (100k+ driehoeken), schuiven en downloaden.
5. Held op 1366 korter zodat het gereedschap boven de vouw begint.
