# Keuring webtool kogelgewricht (proef), 2026-12-07, Lotte
Wat ik keurde: repo dortus, tak `webtool-gewricht`, commit 89fea59 (`tools/joint/`), issue #1050 (opdracht #1042)
Akkoord: **nee**

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | **Het gewricht kan niet buigen.** Deel A en deel B raken elkaar met twee platte vlakken precies op de snede. Draai je het kogeldeel om het kogelmidden, dan duwt de rand van het platte vlak meteen in het komdeel. Zwaaiproef (manifold-3d in Node, `webtool/zwaaiproef.mjs`), overlap van A met B: voorbeeldarm op 46 mm: 0° 0, 2° 4,6, 5° 11,3, 10° 22,1, 30° 61,5 mm³; eigen balk 20 x 14 x 60 mm: 2° 15,4, 10° 73,3 mm³. Bij stand 20 hetzelfde. De pagina zegt na Make joint "Swing about 30 degrees" en het menu "Loose (about 30°)": dat klopt niet, de bocht is in de praktijk ±0° (GEZIEN). Bram noemt het zelf ("platte naad remt het buigen"), maar de tekst belooft het toch. | feit | hoog | zwaaiproef opnieuw na een bolnaad of uitgesneden zwaairuimte: overlap 0 tot de beloofde stand |
| 2 | Werkt met een eigen STL: balk 20 x 14 x 60 mm (trimesh) ingeladen via de knop, snede op klik, Make joint, twee downloads. Breedte 14,0, kogel 8,0 mm Auto, opening 6,8 mm. | feit | hoog | |
| 3 | Beide STL's van de eigen balk waterdicht, 1 lichaam elk; speling 0,20 ingesteld, gemeten op 1545 kogelpunten min 0,1997 max 0,1998 (controle_speling.py, GEZIEN). | feit | hoog | |
| 4 | Op 390 breed deed een klik op het model in mijn test niets (snede bleef op 30,0); waarschijnlijk viel de klik buiten het scherm omdat het beeld onder het formulier staat. Schuif werkt wel. | vermoeden | midden | handmatig klikken op een telefoon |
| 5 | Het kogeldeel heeft de kogel onder het platte vlak: plat op het bed printen kan niet. De pagina zegt niet hoe je het print. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | "Swing about 30 degrees" belooft meer dan getest is (zie A1). | feit | hoog | harde regel 5: beloof nooit meer dan getest is |
| 2 | Geen "clicks", geen "we printed", geen "not print tested", geen AI. Eerlijke zin "Every printer is different, so print one joint first". Pro-link met utm_source=webtool. noindex staat aan. | feit | hoog | |
| 3 | Bestanden onder 400 regels, architectuur.md bijgewerkt, voorbeeldarm CC0 met bron. Geen console-fouten op 1366 en 390, geen horizontale scroll. | feit | hoog | |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Wie dit print, krijgt twee delen die vastzitten: de eerste indruk van onze webtool is dan "werkt niet". Dat kost meer dan geen tool. | bolnaad uit Pro (of een kegelvormige zwaairuimte in deel B) zodat de stand echt gehaald wordt | midden |
| 2 | Op de telefoon staat het beeld onder het formulier: je ziet je model pas na scrollen en klikken op het model is lastig. | op smal scherm het beeld boven stap 2 | klein |
| 3 | Geen printtip. | één regel: "Print the ball part standing up, ball on top" (of iets dat echt klopt na de bolnaad) | klein |
| 4 | Flow is helder en snel: STL erin, cijfers (breedte, kogel) live bij de snede, twee nette downloads. Goede basis. | | |

## Deel C: is het goed genoeg?
Vergeleken met de MakerWorld-generator van onszelf en Click Joints Pro (lat `organisatie/lat/`): die laten het gewricht echt 20 tot 30 graden bewegen.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 7 | Nette pagina in de huisstijl, maar de delen tonen een platte naad, geen gewricht dat beweegt |
| Zou ik het gebruiken op basis van dit? | 4 | het geprinte gewricht buigt niet |
| Zou Thijs er trots op zijn? | 4 | zelfde reden |

## Moet (blokkeert akkoord)
1. Het gewricht moet echt de stand halen die op de pagina staat: bolnaad of zwaairuimte, met een zwaaiproef (overlap 0 tot de stand) op de voorbeeldarm en een eigen STL in je reactie (GEZIEN).
2. Tot dan geen "Swing about 30 degrees" en geen "Loose (about 30°)" op de pagina.

## Kan (mag later)
1. Beeld boven het formulier op smal scherm, klik op model op de telefoon.
2. Printtip voor het kogeldeel.
3. Zwaaiproef in `proef_node.mjs` opnemen zodat dit niet terugkomt.
