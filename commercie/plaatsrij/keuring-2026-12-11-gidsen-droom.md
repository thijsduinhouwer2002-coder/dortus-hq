# Keuring gidsen: droomregel, gratis en Pro onderaan, Mixamo-schaal, 11 dec 2026, aparte keurder
Wat ik keurde: scratchpad/gidsen-diff.patch (zes gidsen, nog niet gepusht), bestanden in scratchpad/site, lokale server :8765, vier schermbeelden
Akkoord: nee

Eén moet-punt (droomregel print-in-place). De rest klopt; na die ene regel mag het live zonder nieuwe volledige keuring (alleen die regel nakeuren).

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Mixamo-gids zegt nu overal "about 0.3 m / 300 mm" (HowTo-schema regel 39 en stap 2 regel 103), gelijk aan de docs live ("scale it to about 30 cm tall", curl GEZIEN). 0.25 m is weg. | feit | hoog | grep op 0.25: niets meer |
| A2 | "Convert to mm ... makes a 1.65 m character 165 mm" klopt met schaal.py (grootste maat binnen 5 tot 500 mm, unit scale 0,1; docstring #1182, GEZIEN in toets). De knop verschijnt alleen buiten 5 tot 500 mm; 1,65 m = 1650 mm, dus ja. | feit | hoog | schaal.py regels 9 tot 12, 37 tot 47 |
| A3 | Nieuwe zin onder "What we tested" klopt met bevindingen-mixamo-2026-12-10.md: echt Mixamo-model van een koper, 2 m met antennes, hoofd naar voren, korte nek, 300 mm, Figure from rig gaf "2 joints" (beide ellebogen) in Blender 5.2.5. "Not yet a one-click job" is eerlijk. Geen persoonsgegevens van de koper. | feit | hoog | bevindingen punt 1 |
| A4 | Kanttekening bij A3: in Blender 4.2.23 gaf dezelfde proef rechterelleboog en rechterknie, en in 5.2.5 zat er een los onderbeen in het rompdeel. De zin noemt geen Blender-versie. Niet onwaar, wel onvolledig. | feit | midden | bevindingen punt 1 en 10 |
| A5 | "Legs that touch": "and the knees still work" is geschrapt. Goed: de proef liet juist de knie wegvallen. | feit | hoog | diff regel 133 |
| A6 | Alle zes gidsen: droomregel bovenaan en onderaan een Pro-knop ($19) plus gratis (extensions.blender.org voor de vier Click Joints-gidsen, /avatar/free-kit/ voor de twee avatar-gidsen). | feit | hoog | diff, schermbeelden |
| A7 | Links: Gumroad met option en utm 200, extensions.blender.org met utm 200, /avatar/ en /avatar/free-kit/ 200 (curl GEZIEN). Gumroad toont $19. | feit | hoog | curl -w %{http_code} |
| A8 | Pro-utm_source per gids uniek (dortus-gids-mixamo, -vroid, -vrchat, -poseable, -ball-joint, -print-in-place). Op één pagina delen Pro en gratis dezelfde utm_source; ze verschillen alleen in utm_campaign (pro/gratis). | feit | hoog | grep utm_source |
| A9 | Schermbeeld onder-mixamo toont nog de oude "knees still work"; het bestand en de lokale server hebben de nieuwe tekst (curl :8765 GEZIEN). Schermbeeld is ouder dan de laatste wijziging, geen fout in de pagina. | feit | hoog | curl localhost:8765 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Print-in-place droomregel: "A figure that holds the pose you give it". Dat is een belofte over de geprinte figuur (houdt de pose); wij hebben niets geprint en dat is precies wat de opdracht noemt als niet beloven. Bovendien zegt de lede eronder dat print-in-place voor een figuur die een pose moet houden "often is not" goed: de regel spreekt de pagina half tegen. | feit | hoog | regel 5: beloof niet meer dan getest is, nooit beweren dat het klikt |
| B2 | Mixamo-droom "arms and legs that move": getest op een MakeHuman met Mixamo-namen (armen en benen), dus te verdedigen. Maar op dezelfde pagina staat dat het echte Mixamo-model alleen ellebogen kreeg. | feit | midden | regel 5 |
| B3 | VRoid-droom "arms, legs and head that move": nek lukte op AvatarSample_D, niet op AvatarSample_F (KAART #1123, #1137). "Every avatar is different" staat verderop. Grensgeval. | feit | midden | regel 5 |
| B4 | Geen gedachtestreepjes in de nieuwe tekst, geen AI in titels, geen v1.3-functies (stand, dubbele knie of elleboog, elastiek, wisselgezichten), geen "one click"-belofte (wel "not yet a one-click job", eerlijk). VRChat-droom belooft geen botnamen of rig buiten CATS/Unity humanoid. | feit | hoog | regels 5 en 8, masterplan |
| B5 | Cijfers: 300 mm, 165 mm, $19, 10 Dec 2026, 2 m: allemaal te herleiden (GEZIEN). check.py: OK. | feit | hoog | regel 2 en 5 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Droomregel staat vet tussen titel en lede: valt op, oogt netjes (schermbeelden vroid en pip). | | |
| C2 | De stap naar Pro is nu duidelijk: donkere knop met prijs, gratis ernaast, één regel die zegt wat het verschil is. Beter dan voorheen (VRoid/VRChat hadden eerst /avatar/ als hoofdknop). | | |
| C3 | Mixamo: wie de schaalstap overslaat krijgt 165 mm, terwijl de pagina twee regels later 200 tot 300 mm aanraadt. Een lezer kan denken dat 165 mm goed is. | Na "165 mm" toevoegen: "then scale it up to about 300 mm". | klein |
| C4 | "Item tab shows a height": bij een armature toont Dimensions de botten, niet de mesh. Werkt meestal, maar de mesh selecteren om te meten is zekerder. | "select the mesh and read Dimensions Z". | klein |
| C5 | Droomregels zijn feitelijk maar braaf ("Your own model, printed as a figure whose arms, legs and head you can pose"). Ball-joint en print-in-place openen met techniek ("fit checked in Blender", "know which joints"). | Meer gevoel: wat de koper ermee doet (op het bureau, de pose van je held). | klein |

## Deel C: is het goed genoeg?
Geen hoofdbeeld, dus geen blinde test nodig.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Rustig, duidelijke knoppen, prijs zichtbaar; zelfde stijl als de rest van dortus.com |
| Zou ik kopen op basis van dit? | 8 | Pro-knop en verschil gratis/Pro staan helder onderaan; eerlijke testsectie wekt vertrouwen |
| Zou Thijs er trots op zijn? | 7 | Droomregels nog wat braaf, en de pip-regel belooft iets wat niet getest is |

## Moet (blokkeert akkoord)
1. Print-in-place droomregel herschrijven zonder belofte over het geprinte resultaat ("holds the pose") en zonder tegenspraak met de lede. Voorbeeld richting: "Your figure off the printer, ready to pose: see which joints to print in place and which to print as parts." (nakeuren alleen deze regel).

## Kan (mag later)
1. Mixamo stap 2: na "makes a 1.65 m character 165 mm" toevoegen dat je daarna naar ongeveer 300 mm schaalt (C3).
2. Mixamo "What we tested": Blender-versie noemen ("in Blender 5.2") (A4).
3. Meten via de mesh in plaats van de armature (C4).
4. Gratis-link een eigen utm_source geven (bijv. dortus-gids-mixamo-gratis), strikt volgens "elke link een eigen utm_source" (A8). Voor Gumroad-verkoop telt alleen de Pro-link, en die is uniek.
5. Droomregels ball-joint en poseable minder braaf, meer bureau en pose (C5); VRoid "head" eventueel "arms and legs that move" (B3).
6. Schermbeeld onder-mixamo opnieuw maken (A9).

## Nakeuring
Akkoord: ja
Nieuwe regel "Your figure off the printer and on your desk, ready to pose: see which joints to print in place, and which as parts." belooft niet dat de print de pose houdt of klikt, beweert niet dat wij printten, en wijst juist naar de keuze die de lede uitlegt (print-in-place vaak niet geschikt voor een figuur die een pose houdt): geen tegenspraak. Geen gedachtestreepjes (telling 0 in alle zes gidsen); kan-punten in de diff kort bekeken, niets nieuws dat blokkeert.
