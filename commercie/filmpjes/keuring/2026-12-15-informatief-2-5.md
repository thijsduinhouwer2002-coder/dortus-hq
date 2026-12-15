# Keuring scripts informatief 2 tot 5, 15 dec 2026, keurder (aparte Claude, keurder-informatief-2-5)
Wat ik keurde: `commercie/filmpjes/informatief-2/script.json`, `informatief-3/script.json`, `informatief-4/script.json`, `informatief-5/script.json` (nog niet gerenderd). Lat: `commercie/filmpjes/formule-informatief.md`. Vergeleken met `informatief-1/script.json` en `informatief-1/contactblad.jpg`.

| Script | Onderwerp | Cijfer tegen de formule | Akkoord |
|---|---|---|---|
| informatief-2 | avatar waterdicht maken | 6 | nee |
| informatief-3 | kogel of scharnier per gewricht | 8 | ja |
| informatief-4 | wanddikte rond de kom | 8 | nee (één kleine Moet, daarna ja zonder nakeuring van het geheel) |
| informatief-5 | dunne pennen liggend printen | 7 | nee |

Akkoord: nee (alleen informatief-3 is akkoord)

Hoe gecontroleerd (16:15 UTC): alle DERDEN-bronnen met curl gelezen (Wikipedia Knee, Elbow, Hinge_joint, Ball-and-socket_joint; hubs.com key-design-considerations en how-design-parts-fdm; docs.blender.org glossary, all_by_trait en mesh cleanup). GEZIEN-bronnen gelezen in `click_joints/gesloten.py` (regels 125 tot 136), `passing.py` (regels 6 en 7), `maat.py` (regels 39 tot 46), `betaald/figuur.py` (regels 22 tot 25 en 71), `KAART.md` (#900, #953, #1137) en `architectuur.md` (gesloten.py, naden.py). De vier bestaande beelden met Read bekeken. YouTube-bronnen (Slant 3D, CNC Kitchen, Maker's Muse) niet opnieuw bekeken: die staan al gemeten in de formule.

## Deel A: doet het wat beloofd is? (de 8 regels van de formule)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Regel 1: alle vier openen op 0,0 s met "Don't ever ... like this" en geel DON'T EVER. Bij 3 (kogel zwaait opzij, rode boog), 4 (wand 0,6 mm rood) en 5 (staande pen met laagjes) zie je de fout meteen. Bij 2 zie je op 0,0 s een nette grijze avatar in T-pose; de open randen komen pas als de camera na 2 s bij het haar is. De fout is dan niet te zien terwijl de stem hem noemt. | feit (shotlijst) | hoog | contactblad van de render: staat er op 0,0 s iets oranjes in beeld? |
| A2 | Regel 2: woordaantallen 150 (2), 131 (3), 125 (4), 114 (5) op 45 tot 48, 39 tot 42, 38 tot 41 en 34 tot 37 s; dat is 3,1 tot 3,3 w/s, net als de pilot (3,33). Binnen 2,5 tot 4,5. | feit (rekensom) | hoog | tijdlijn.json na de stem |
| A3 | Regel 3: elke zin heeft een eigen shot met beweging, dus ±3,5 s per shot. Een paar zinnen staan 5 tot 6 s op één beeld zonder tweede tel, het duidelijkst in 2 ("Scale to print size first. At half a millimeter per voxel, ..." op shot voxels) en 3 ("So: balls where a limb swings ..." op kaart, die wel 4 labels van 0,5 s heeft, goed). | feit | midden | 1 beeld per seconde uit de render |
| A4 | Regel 4: 3, 4 en 5 leren één ding met getallen (145, 120 tot 150, 135; 0,8, 1,5; 5 mm, 3 mm). Script 2 leert vijf stappen (zoeken, naaien, remesh, schalen, maat vergelijken) plus twee waarschuwingen (geheugen, rok). Dat is de dichtste van de vier en de stap "stitch the seams" zegt niet hoe. | feit | hoog | |
| A5 | Regel 5: geen merk, product of prijs in stem of in_beeld bij alle vier. Wel: 2, 3 en 5 noemen bestaande beelden van onze eigen uitvoer als bron (zie B5). | feit | hoog | |
| A6 | Regel 6: alle vier eindigen op een uitkomstzin zonder outro, met 1 s stilstaand eindbeeld. Goed. | feit | hoog | |
| A7 | Regel 8: alles Blender-scherm en Render-label, staand 1080x1920 via het recept van informatief-1. Elk script vraagt 9 tot 11 nieuwe animaties; te maken, maar zwaar. Script 2 heeft ook een schermopname van Blender nodig, script 4 ook. | feit | hoog | |
| A8 | Lengte: alle vier tussen 34 en 48 s, binnen 30 tot 65. | feit | hoog | |

## Deel B: houdt het zich aan onze regels? (eerlijkheid, harde regel 5)
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Wikipedia klopt (curl): Knee "Flexion 120–150°" en "modified hinge joint ... slight internal and external rotation"; Elbow "Active flexion is limited to 145°"; Hinge_joint "permit motion only in one plane", knie "less typical, ... slight degree of rotation"; Ball-and-socket "the socket covers the sphere beyond its equator", heup en schouder. | feit | hoog | 5 |
| B2 | Script 3 zegt "Your own knee doesn't. It's a hinge: it moves in one plane." De bron zegt: een aangepast scharnier met een beetje draaien. Klein verschil, de bron staat er zelf bij in het script ("plus een beetje draaien"). | feit | hoog | 5 (Kan) |
| B3 | Hubs, key-design (curl): "All 3D printers can successfully print components with wall thicknesses greater than 0.8 mm" en "printers used within the Protolabs Network ... 0.8 mm and over". Script 4 zegt "Printing services only promise walls above 0.8 mm." Eén netwerk wordt "printing services" (meervoud), en "only promise" is meer dan de bron. `maat.py` regel 39 zegt het zelf beter: "ontwerpgidsen noemen 0,8 mm als printgrens, niet als sterkte". | feit | hoog | 5 (Moet, klein) |
| B4 | Hubs, how-design-parts-fdm, deel "Vertical pins" (curl): "Smaller diameter pins (less than 5mm diameter) **can be** made up of only perimeter prints with no infill. This creates a discontinuity **between the rest of the print and the pin**, resulting in a weak connection susceptible to breaking." Script 5 maakt van "can be" een vaststaand "get only", en hangt "weak connection that can break" aan de naad tussen twee laagjes ("pile of tiny rings ... Guides for printing call that a weak connection"). De bron bedoelt de overgang van de pen naar de rest van het stuk. Ook het shot zwak (naad tussen twee laagjes rood) laat dus iets zien wat de bron niet zegt. | feit | hoog | 5 (Moet) |
| B5 | Bestaande beelden (met Read bekeken): `900-haar/voor_na.png` rechts en `979-rok/avatarsample_d_voor_na.jpg` beide helften en `932-kit/avatarsample_d_30cm_exploded.jpg` zijn uitvoer van ons product: gekleurde delen, scharnierpennen onder de rok, kogels in de schouders. De rok in 979 is niet uit te snijden zonder de heupscharnieren eronder. Daarbij is de 932-uitsnede van een knie of nek op 1600 px maar ±60 px breed: onbruikbaar op 1080x1920. `knie-render-blad.png` toont "Bends 0° to 115°", wat botst met de 135 uit script 3; het script zegt al "niet gebruiken als er een paneel of merk in staat", maar het moet om die 115 ook weg. | feit | hoog | opdracht (zonder product in beeld), 5 |
| B6 | Script 2 leert de kale Blender-weg (Non Manifold, naden, voxel remesh), maar de na-beelden en het getal komen uit onze Pro-weg: 717 flarden zijn gemeten in Figure from rig op 300 mm, na `betaald/naden.py` (naden dicht, snippers weg; KAART #900), en shot klaar is "Make-watertight-resultaat". Sinds Pro 1.2.25 geeft dezelfde weg de rok juist dikte (architectuur, `dun.py`). Een kijker die de stappen uit de stem volgt krijgt dus niet aantoonbaar 717 flarden of dat eindbeeld. Het getal is GEZIEN, maar voor een andere werkwijze en een andere maat (300 mm, terwijl de zin ervoor 150 mm noemt). | feit | hoog | 5 (Moet) |
| B7 | Script 2: "Remesh a life size model at that setting, and Blender runs out of memory." Bron `gesloten.py` regel 133 tot 135: één proef, een MPFB-mens van 1,7 m met pak, meer dan 4,5 GB, gedood na 22 s, op één machine. Of Blender vol loopt hangt af van het geheugen van de kijker. Meer dan de bron. | feit | hoog | 5 (Moet) |
| B8 | Script 2: "150 mm, 300 voxels" klopt (`gesloten.py` regel 135); menu Select ‣ Select All by Trait ‣ Non Manifold in Edit Mode klopt (docs); glossary noemt manifold "water-tight" en noemt 3D printing bij non-manifold. Haar als voor- en achterschil per lok: `architectuur.md` (naden_dicht). Wel gemeten op VRoid; de hook zegt "an avatar" en "every lock of hair". | feit | hoog | 5 (Kan) |
| B9 | Script 2: "A printer needs one closed shell" is strenger dan de bron (glossary: gesloten volume); een slicer print ook meerdere dichte schillen. | vermoeden | midden | 5 (Kan) |
| B10 | Script 4 eigen getallen: 1,5 en 0,8 in `passing.py` regels 6 en 7; "de klikrand rekt op" in `maat.py` regel 45; kleinere kogel bij geen ruimte in KAART #953 en #1137. Eerlijk gebracht als "aim for". Script 5: `NEK_MIN_MM = 3.0` in `maat.py` regel 43, eigen regel, gebracht als "Keep them", goed. Script 3: Elbow en Knee HINGE 135 in `figuur.py` regels 22 en 24, bereik "0–N°" in regel 71. Klopt. | feit | hoog | 5 |
| B11 | Geen "we printed", geen "clicks", geen AI-beeld of AI-persoon; AvatarSample_D is CC0 (bron staat er). Geen v1.3-functies genoemd (3 sluit de dubbele knie uit). | feit | hoog | 5 |

## Deel C: zou een kijker het afkijken tot het eind?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | 3 is de sterkste: een fout die iedereen meteen snapt (onderbeen zwaait opzij), het eigen lichaam als bewijs ("Your own knee doesn't"), en getallen die bij het gevoel passen. Vergelijkbaar met WiseFrog #2 (fout, regel, getal, uitkomst). | eindbeeld in beweging laten lopen in plaats van stil, dan loopt de Short beter rond | klein |
| C2 | 5 heeft een herkenbare fout en een simpele regel, maar halverwege wordt het een leesles ("Guides for printing call that ..."). Slant 3D #17 bracht precies dit onderwerp en haalde 22.958; wij moeten het beter in beeld hebben dan een gezicht en CAD. | zin "Guides for printing call that ..." vervangen door iets wat je ziet (zie Moet 5.2) | klein |
| C3 | 4 is een goede regel, maar "The thin spot is rarely where you look." zonder getal of beeld is een tel waar niets gebeurt. | samenvoegen met de zin erna | klein |
| C4 | 2 heeft het grootste publiek (VRoid, VRChat, weinig aanbod in Shorts), maar er staan vijf stappen in 46 s, en de hook laat niets fouts zien. Een kijker die het wil nadoen weet na "stitch the seams" niet wat hij moet klikken. | hook met oranje randen vanaf 0,0 s; Merge by Distance noemen (docs: Mesh ‣ Clean up ‣ Merge by Distance) | klein |

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 2: 6, 3: 8, 4: 8, 5: 7 | Op papier; naast WiseFrog [#1](https://www.youtube.com/shorts/x-RfewFysxM) en [#2](https://www.youtube.com/shorts/uwhuWh-Sjhw) uit de formule. Het echte cijfer hangt aan de render (contactblad zoals bij informatief-1). |
| Zou ik het zelf bekijken op basis van dit? | 2: 7, 3: 8, 4: 7, 5: 7 | 3 en 2 hebben de beste vraag; 4 en 5 zijn droger. |
| Zou Thijs er trots op zijn? | 2: 6, 3: 8, 4: 8, 5: 7 | 2 en 5 hebben een zin die meer zegt dan de bron; dat zou hij niet willen. |

## Moet (blokkeert akkoord)
**informatief-2**
- M2.1 (B6) Elk na-beeld en elk getal moet uit de kale Blender-stappen komen die de stem noemt, op dezelfde maat. Draai de weg op AvatarSample_D op 150 mm in Blender zonder add-on (Merge by Distance, Remesh 0,5 mm), tel de losse delen van de rok (Separate by loose parts) en zet dat getal en die render in de video. Shots remesh, rok en klaar dus niet uit `900-haar/voor_na.png`, `979-rok/avatarsample_d_voor_na.jpg` of Make watertight. Lukt het tellen niet, dan de zin: "Thin parts can vanish. On this avatar, the skirt broke into loose bits." (met het eigen beeld als bewijs).
- M2.2 (B7) Vervang "Remesh a life size model at that setting, and Blender runs out of memory." door "Remesh a life size model at that setting, and Blender can run out of memory."
- M2.3 (A1) Shot fout: de open randen oranje al vanaf 0,0 s in beeld (bijvoorbeeld beginnen op het haar met oranje randen en dan uitzoomen), niet eerst 2 s een nette avatar.

**informatief-4**
- M4.1 (B3) Vervang "Printing services only promise walls above 0.8 mm." door "Design guides put the thinnest printable wall at 0.8 mm." (uitspraak: "Design guides put the thinnest printable wall at point eight millimeters."). Bronregel aanpassen naar de letterlijke hubs-zin.

**informatief-5**
- M5.1 (B4) Vervang "Pegs thinner than 5 mm get only outer walls, no infill inside." door "Pegs thinner than 5 mm can end up as only outer walls, no infill inside."
- M5.2 (B4) Vervang "Guides for printing call that a weak connection that can break." door "Guides warn that a thin standing pin has a weak joint to the rest of the part, and can snap off." en laat in shot zwak de voet van de pen (waar hij aan het stuk vastzit) rood oplichten, niet de naad tussen twee laagjes. Geen breuk tonen (staat al in niet_zeggen).

**Alle scripts**
- MA.1 (B5) Geen uitsnede uit `932-kit/avatarsample_d_30cm_exploded.jpg`, `979-rok/...` of `900-haar/voor_na.png` rechts in de video: dat is onze productuitvoer en te klein. Alleen als referentie voor de nieuwe grijze render. `knie-render-blad.png` niet gebruiken (toont 115°).

## Kan (mag later)
- K2.1 "First, stitch the seams that sit right on top of each other." wordt "First, merge the seams that sit on top of each other: Mesh, Clean Up, Merge by Distance." (docs.blender.org, mesh cleanup, curl 15 dec). Dan kan de kijker het nadoen.
- K2.2 "Every lock of hair is a thin front and back shell, open at the edges." wordt "On a VRoid avatar, every lock of hair is a thin front and back shell, open at the edges." (gemeten op VRoid, niet op elke avatar).
- K2.3 "A printer needs one closed shell: a watertight mesh." wordt "A printer needs closed shells: a watertight mesh."
- K2.4 Shot voxels een tweede tel geven: eerst de schaal (150 mm), dan het raster (300 voxels).
- K3.1 "It's a hinge: it moves in one plane." wordt "It's a hinge: it folds in one plane." (Wikipedia: aangepast scharnier met een beetje draaien).
- K3.2 De BJD-kijker kent kogelknieën met elastiek. Zekerheid midden dat iemand in de reacties zegt "BJDs use ball knees"; een antwoord klaarleggen bij het plaatsen is genoeg.
- K4.1 "The thin spot is rarely where you look. It hides where the limb gets narrow: wrists, ankles, the neck." wordt "The thin spot hides where the limb gets narrow: wrists, ankles, the neck." (één tel sneller, geen bewering zonder bron).
- K4.2 Eindzin "and the socket keeps its grip" belooft een werking die niet geprint is; "and the socket has room to hold the ball." is veiliger.
- K5.1 De CNC Kitchen-video pleit volgens de titel voor 45 graden, niet voor plat. Als bron voor "sterkte hangt af van de laagrichting" mag hij blijven, maar niet citeren als bewijs voor liggend printen.
