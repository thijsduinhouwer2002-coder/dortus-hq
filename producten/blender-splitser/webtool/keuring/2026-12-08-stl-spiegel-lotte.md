# Keuring STL-spiegel tools/mirror/, 8 dec 2026, Lotte
Wat ik keurde: repo dortus, tak `webtool-spiegel`, 3dd63a7 (tools/mirror/, kaart in tools/index.html, sitemap). Issue #1221, opdracht #1220.
Akkoord: nee (twee kleine moet-punten, daarna alleen die punten nakeuren)

Hoe ik keek: tak lokaal geladen in Chromium (Playwright, 1366), voorbeeld plus drie eigen testmodellen (halve bol met arm, plat cut op X; blok; schuine arm zonder vlakke kant), elke stand op X en Z, downloads bewaard, 3D-beeld bekeken met Read. Schermafdrukken van de bouwer (1366, 390, kaart) bekeken. Geen fouten in de console, ook geen CSP-fout.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Spiegelen draait de driehoeken goed om: alle uitkomsten waterdicht, volume gelijk aan het origineel (halve bol 17,9 cm3 voor en na, X en Z). | Feit (GEZIEN) | hoog | |
| 2 | Half naar heel op een echte halve vorm (bol plat op X) geeft één dicht, symmetrisch model, 48 x 40 x 45 mm, 35,9 cm3 = 2 x 17,9. | Feit (GEZIEN) | hoog | |
| 3 | **Left and right langs Z zet de spiegelkopie ondersteboven en zwevend boven het origineel**: voorbeeld 40 x 72 x 30 mm (twee platen van 10 mm met 10 mm lucht ertussen), halve bol 24 x 40 x 100 mm. In één STL print de slicer het bovenste deel in de lucht. "Left and right" belooft twee delen naast elkaar. | Feit (GEZIEN, beeld en download) | hoog | |
| 4 | **Half naar heel met een klein vlak zegt toch "Watertight, ready for your slicer"**: halve bol langs Z: 50 mm2 vlak (onderkant van de arm) tegen 1.255 mm2 op X; uitkomst is een rare dubbele halve bol van 90 mm hoog met groene melding. Dit is twijfel 2 van de bouwer: ja, daar moet een waarschuwing bij. | Feit (GEZIEN) | hoog | |
| 5 | Model zonder vlakke kant (schuine arm): nette melding "No flat side", download uit. Open model: melding plus repair-link (test van de bouwer, niet zelf herhaald). | Feit | hoog / midden | |
| 6 | Gap 0 bij left and right: twee delen raken, Manifold zegt dicht, 31 cm3. Werkt. | Feit (GEZIEN) | hoog | |
| 7 | Laadt de motor niet (geen internet), dan zegt mirror/pair "Mirrored, but not watertight, your model has holes": verkeerde reden. | Vermoeden (code gelezen, niet getest) | midden | pagina laden met jsdelivr geblokkeerd |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen AI, geen "we printed", geen "it clicks"; belooft niets over printen. Voorbeeldmodel eigen werk, CC BY 4.0 vermeld. | Feit | hoog | eerlijk |
| 2 | Links naar buiten hebben eigen utm_source (mirrortool). | Feit | hoog | meten |
| 3 | Cijfers in issue en LEESMIJ met GEZIEN; ik kwam op dezelfde uitkomsten. | Feit | hoog | GEZIEN |
| 4 | Bestanden klein (app.js 199, index 179 regels). Geen persoonsgegevens. Twee commits op de tak: geen probleem, bij samenvoegen squashen, niet forceren. | Feit | hoog | |

## Deel C: zou een gebruiker het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Gewoon spiegelen kan elke slicer al (Bambu Studio, PrusaSlicer, Cura). De echte waarde is half naar heel en links plus rechts. De pagina zegt dat al goed; houd die twee voorop in de titel van posts. | | klein |
| 2 | "Find it for me" kiest alleen de kant, niet de as. Een klant met een half model moet zelf de juiste as raden. | Kies bij "Find it for me" ook de as met het grootste vlak en zet die knop aan. | klein |
| 3 | Voorbeeld is een platte plaat, schuin van boven bekeken; het heel-gemaakte schild oogt daardoor niet duidelijk symmetrisch (twijfel 3). | Camera recht van voren bij het voorbeeld, of een half figuur of halve helm als voorbeeld: past ook beter bij de Click Joints-link. | klein / midden |

## Deel C: is het goed genoeg?
Geen klant-hoofdbeeld van een winkel, dus geen blinde test nodig. Lat: geen spiegeltool in organisatie/lat/; vergeleken met de mirror-knop in Bambu Studio en PrusaSlicer (GOK op basis van wat ik van die slicers weet, niet nu bekeken).
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Schone pagina, gelijk aan de knipper; kaart op /tools/ duidelijk (twee helften met stippellijn). |
| Zou ik het gebruiken op basis hiervan? | 7 | Twee van de drie standen kunnen een fout model met groene "ready"-melding geven (A3, A4). |
| Zou Thijs er trots op zijn? | 7 | Zelfde reden. Na de twee fixes 8. |

## Moet (blokkeert akkoord)
1. Left and right langs Z (en liefst altijd): spiegelkopie naast het origineel op het bed leggen, zelfde onderkant, met de gekozen gap, niet erboven. Controle: halve bol pair Z mag niet hoger zijn dan het origineel.
2. Half naar heel: waarschuwing (geen groene "ready") als het gekozen vlak klein is, bijvoorbeeld onder een kwart van het grootste vlak op een andere as of van het vlak van de doos. Controle: halve bol langs Z geeft waarschuwing, langs X niet.

## Kan (mag later)
- Deel C 2 (as automatisch kiezen), C 3 (voorbeeld en camera), A7 (juiste melding als de motor niet laadt).

## Nakeuring 8 dec 15:30 (Lotte), tak webtool-spiegel 5a74bf4
Akkoord: **ja**. Alleen de twee moet-punten bekeken, met eigen modellen (wig, halve kop met oor en neus gesneden op X, halve cilinder op Y), Chromium 1366 en 390, downloads nagemeten met trimesh.
| Moet | Uitslag | Bewijs (GEZIEN) |
|---|---|---|
| 1 Left and right langs Z | Opgelost. Kopie naast het origineel langs X, zelfde onderkant, gap 10. | wig: 70 x 20 x 25 mm, min z 0, hoogte gelijk aan origineel, 2 delen, waterdicht, 15.000 mm3 = 2 x 7.500. Halve kop op 390: 58 x 46 x 40 mm. X en Y werken nog als voorheen. |
| 2 Waarschuwing bij klein vlak | Opgelost, en de regel van de bouwer (breedste doorsnede langs dezelfde as) is beter dan mijn voorstel. | halve kop langs Y (neus, 50 mm2 tegen 672 mm2): roze "Joined, but check the shape" plus regel bij de zijkeuze. Langs X (1.255 mm2): groen, 34.829 mm3 = 2 x 17.415, 1 deel, euler 2. Halve cilinder Y en Z: groen, beide 2 x volume, waterdicht. |
Extra: de nieuwe samenvoeging zonder Manifold-unie gaf in al mijn proeven één dicht deel (trimesh waterdicht, euler 2). Niet getest: melding als Manifold niet laadt (mijn blokkade brak ook het laden van het bestand, dus geen uitslag). Kan voor later: half naar heel langs Z laat het model tot onder 0 lopen (cilinder z -40 tot 40); slicers leggen het zelf op het bed, dus geen blokkade.
Cijfers: beeld 8, gebruiken 8, trots 8.
