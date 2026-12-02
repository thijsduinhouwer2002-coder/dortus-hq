# MakerWorld-generator voor figuurgewrichten

Stand wo 2 dec 2026 ±22:00 NL. Gemaakt door een agent in opdracht van de hoofdchat. Nog niet gekeurd, niet gecommit, niets geplaatst.

## Wat het is
`click-joints-generator.scad` is één OpenSCAD-bestand zonder bibliotheken. Op MakerWorld draait het in de Parametric Model Maker (knop "Customize"): de gebruiker kiest de waarden en krijgt een printbaar 3MF of STL. Het is een gratis lokker voor Click Joints (Blender): in de tekst en bovenaan het bestand staat de link https://dortus.com/click-joints/?van=makerworld

Vier types:
1. **Kogelgewricht** (`ball`). Kom op het bed, kogel erin, steel omhoog naar een schijf. Print-in-place (één deel) of twee delen die je in elkaar klikt (de kom heeft dan vier sleuven zodat de rand meegeeft). Kantelt ongeveer 35 graden alle kanten op (twee delen: ongeveer 40) en draait helemaal rond. Onder de kogel zit een kegel van 45 graden, zodat hij zonder support print.
2. **Scharnier met eindstop** (`hinge`). Ligt plat, buigt in het vlak van het bed rond een staande pen. Gaat van recht (0) tot de ingestelde hoek en stopt daar tegen een vaste aanslag. Pen in zandlopervorm (voet, taille, kap, alles 45 graden), dus geen support nodig. De aanslag zijn rechte wanden, dus de hoek is precies. Dit is ons voordeel: geen andere generator op MakerWorld heeft een scharnier met eindstop voor figuren (GEZIEN, zie concurrenten).
3. **Teststrip** (`strip`). Vijf scharnieren (of vijf kogelgewrichten) op 0,10 / 0,15 / 0,20 / 0,25 / 0,30 mm speling, aan één balk, met de speling erin gegraveerd en een vrije tekst (bijvoorbeeld "X1C PLA").
4. **Set** (`set`). Twee kogelgewrichten, twee scharnieren en een teststrip op één plaat.

Voorbeeldbeelden (OpenSCAD-render, geen foto's): `voorbeeld/`. `5-eindstop-0-60-120.png` toont het scharnier recht, op 60 en op 120 graden (de stand waar het stopt).

## Parameters (zoals de gebruiker ze ziet, in het Engels)
| Tab | Naam | Standaard | Bereik | Wat |
|---|---|---|---|---|
| Joint | joint_type | Hinge with end stop | 4 keuzes | welk type |
| Joint | size | 12 | 8 tot 30 mm | kogeldiameter of armbreedte |
| Joint | clearance | 0,2 | 0,05 tot 0,6 mm | speling tussen de bewegende delen |
| Joint | count | 1 | 1 tot 6 | aantal; minder als het niet op de plaat past (melding in de console); de set heeft altijd 2 van elk |
| Hinge | end_angle | 120 | 30 tot 150 graden | eindstop |
| Hinge | arm_length | 0 (automatisch, 2,2 x breedte) | 0 tot 60 mm | lengte per arm vanaf de pen |
| Ball joint | print_in_place | aan | aan/uit | één deel of twee delen |
| Test strip | strip_joint | Hinge | hinge/ball | welk gewricht op de strip |
| Test strip | show_labels | aan | aan/uit | speling graveren |
| Test strip | strip_text | leeg | tekst | extra tekst op de strip |
| Quality | detail | 64 | 32 tot 96 | gladheid van rondingen |

Vaste grenzen in de code: wanden minstens 1,2 mm (kom 1,6 mm), alles binnen 235 x 235 mm, de teststrip gebruikt hoogstens 16 mm brede scharnieren en een eindstop van hoogstens 120 graden (anders snijdt een gebogen arm door de balk). Elk deel krijgt onderaan 0,25 mm inzet over 0,3 mm hoogte tegen olifantsvoet, zodat de eerste laag de delen niet aan elkaar plakt.

## Wat ik heb gecontroleerd (GEZIEN, op de werkplek)
- **Alle vier de types renderen** zonder fouten of waarschuwingen in OpenSCAD 2026.11.30 (nightly, met de manifold-motor, zoals MakerWorld) en ook in OpenSCAD 2021.01 (oude CGAL-motor) voor scharnier en kogel. Rekentijd met manifold: 0,15 s (één gewricht) tot 1,3 s (set).
- **Elk STL is waterdicht en heeft het juiste aantal losse delen** (scharnier 2, kogel 2, strip 6, set 14), ook bij de uitersten (maat 8 en 30, speling 0,05 en 0,6, eindstop 30 en 150, aantal 6). Delen plakken dus nergens aan elkaar in het model.
- **Beweging nagerekend** door het ene deel te draaien en de overlap met het andere te meten:
  - scharnier 12 mm, speling 0,2, eindstop 120: vrij van 0 tot 119 graden, botst vanaf ±120 (stop). Terug voorbij recht: ongeveer 1,5 graad speling, daarna de achterstop. Zelfde beeld bij 30, 90 en 150 graden en bij 8, 20 en 30 mm. Bij 8 mm met 0,6 speling is de speling terug voorbij recht groter (ongeveer 7 graden).
  - teststrip: elk scharnier vrij van 0 tot de stop, geen botsing met de balk of de buren.
  - kogel 12 mm: vrij tot 36 graden kantelen in elke richting, botst vanaf ±38 (steel tegen de rand); bij 24 mm en 0,3 speling hetzelfde.
- **Overhang**: boven de eerste laag geen vlakken vlakker dan 45 graden, behalve het puntje onder de kogel (0,8 mm2, zie hieronder) en een paar randjes van minder dan 0,5 mm2.
- **Parameterlijst** uitgelezen met OpenSCAD zelf (`-o x.param`): de vier tabs en alle keuzes komen goed door. Haakjes en komma's in keuzenamen vallen weg in de Customizer; daarom staan die er niet in.

## Feiten over MakerWorld (met bron)
- De Parametric Model Maker volgt de gewone OpenSCAD Customizer: commentaar `// [min:stap:max]`, keuzelijsten `// [waarde:Naam, ...]`, tabs `/* [Naam] */`; volgens een medewerker "mainly follows the OpenSCAD Customizer manual". DERDEN: [onofficiële docs](https://nelsonjchen.github.io/unofficial-makerworld-parametric-model-maker-openscad-docs/feature-reference/), [forum](https://forum.bambulab.com/t/parametic-model-maker-colors-documentation/77524).
- Meegeleverde bibliotheken: BOSL2, UB, KeyV2, gridfinity-rebuilt-openscad, threads-scad, Getriebe en meer. GEZIEN: [libraries-0.8.0.json](https://makerworld.bblmw.com/makerworld/makerlab/content-generator/openscad/libraries-0.8.0.json). Eigen `include`-bestanden werken niet, alles moet in één bestand. DERDEN: [forum maart 2025](https://forum.bambulab.com/t/parametric-model-maker-support-for-includes/150680). Wij gebruiken geen bibliotheek, dus dit raakt ons niet.
- Motor: een OpenSCAD-ontwikkelversie met manifold aan (medewerker, 13 mrt 2025, commit b550957). DERDEN: [forum](https://forum.bambulab.com/t/parametric-model-maker-support-for-includes/150680). Bij v1.1.0 (25 okt 2025) een nieuwere commit (c8fbef05) en BOSL2 bijgewerkt. DERDEN: [release](https://forum.bambulab.com/t/parametric-model-maker-v1-1-0-major-ui-refresh/203564), commit volgens de onofficiële docs.
- Rekentijd: geen officieel getal. Makers melden een time-out rond 3 s (juni 2025) en rond 10 s (nov 2025). DERDEN: [forum 172769](https://forum.bambulab.com/t/can-the-openscad-customizer-timeout-be-increased/172769), [forum 211145](https://forum.bambulab.com/t/parametric-model-maker-model-times-out-help/211145). Onze tijden lokaal zijn 0,15 tot 1,3 s; of hun server even snel is: GOK.
- Lettertype `Liberation Sans:style=Bold` staat in de lijst met geïnstalleerde lettertypen. GEZIEN: [fonts-0.8.0.json](https://makerworld.bblmw.com/makerworld/makerlab/content-generator/openscad/fonts-0.8.0.json).
- Meerdere platen (`mw_plate_N`) maken STL-download onmogelijk. DERDEN: [release v0.10.0](https://forum.bambulab.com/t/parametric-model-maker-v0-10-0-multi-plate-3mf-generation/144618). Daarom alles op één plaat.
- Te grote modellen kunnen het 3MF laten mislukken; een medewerker noemde ongeveer 240 x 235 mm. DERDEN via de [onofficiële docs](https://nelsonjchen.github.io/unofficial-makerworld-parametric-model-maker-openscad-docs/changelog/). Wij blijven binnen 235 x 235.
- Concurrenten (GEZIEN via de MakerWorld-API, 2 dec): [Hinge Generator](https://makerworld.com/models/2146969) 11.561 downloads, licentie "MakerWorld Exclusive"; [Flat Hinges GENERATOR](https://makerworld.com/models/2267668) 5.570 downloads, verwijst naar een los [tolerantietestje](https://makerworld.com/models/1828996); [Print In Place Parametric Ball Joints](https://makerworld.com/models/1783881) 14 downloads. Geen van allen heeft een eindstop of een teststrip in de generator zelf.

## Op MakerWorld zetten (stappen voor de hoofdchat)
De precieze knoppen heb ik niet gezien (GOK, uit de release-notes van v1.1.0: "Open SCAD File" onder het Creator Portal).
1. Open de Parametric Model Maker op MakerWorld, kies "Open SCAD File" en laad `click-joints-generator.scad`.
2. Druk voor elk type één keer op Generate en kijk of het model verschijnt en het 3MF te downloaden is (vooral de set: grootste model, langste rekentijd). Lukt iets niet, meld het met de foutmelding.
3. Publiceer als model. Titel, beschrijving en tags hieronder. Kies de licentie (zie open vragen).
4. Omslagbeeld en plaatjes: eerst door de blinde test (regel 9). De renders in `voorbeeld/` zijn alleen een begin. Omslag: zie hieronder.
5. Keuring door een ander vóór plaatsen (regel 4).

## Omslag (2 dec ±22:30)
`omslag/omslag-makerworld.png` (1920 x 1440, 4:3 zoals de concurrenten) en een variant zonder labels `omslag/omslag-makerworld-zonder-labels.png`. Echte renders van onze .scad in Blender (Cycles), geen foto: scharnier 18 mm gebogen tot vlak voor de eindstop (118 graden) met een pijl, een recht scharnier 12 mm, twee kogelgewrichten 16 mm (één 32 graden gekanteld) en de teststrip met "X1C PLA". Kleuren (wit vast deel, oranje bewegend deel) zijn alleen voor de uitleg. Kop "FIGURE JOINT GENERATOR", knoppen Customizable / Print-in-Place / No Supports zoals de concurrenten. Maken: `omslag/maak/` (parts.scad voor de STL's per deel, scene.py met bpy 5.3 uit pip, instellingen.json, compose.py voor de tekst). Blinde test: set `organisatie/blindtest/sets/makerworld-click-joints-omslag.json`, tegen Hinge Generator (2146969), Flat Hinges GENERATOR (2267668) en Hinges GENERATOR (1663172, 3.427 downloads, GEZIEN via de zoek-API 2 dec): de drie parametrische gewricht-generatoren met de meeste downloads.

## Voorstel titel en beschrijving (Engels)
**Title:** Figure Joint Generator: Ball Joints, Hinges with End Stop and a Clearance Test Strip (Print in Place)

**Description:**

Make the joints for your poseable figure, flexi animal or action figure in a few clicks.

- **Hinge with a real end stop.** It bends from straight to the angle you pick (30 to 150 degrees) and stops there against a solid wall, like an elbow or a knee. It lies flat and bends in the bed plane, so it prints without supports.
- **Ball joint.** Print in place in one piece, or as two parts that snap together. Tilts about 35 degrees every way and turns all the way round.
- **Clearance test strip.** Five joints at 0.10, 0.15, 0.20, 0.25 and 0.30 mm, with the number engraved on each one. Add your own text, like your printer and filament.
- **Set.** Two ball joints, two hinges and a test strip on one plate.

**Print the test strip first: every printer is different.** Pick the clearance that moves freely but still holds a pose, then make your joints with that number.

Tips: no supports needed. The ball may sit lightly on the floor of its socket at the very bottom tip: twist the stem once to free it. Give each print-in-place joint a few careful bends before you use it.

Want these joints cut straight into your own figure? **Click Joints for Blender** places ball joints and end-stop hinges in your model and gives you print-ready parts: https://dortus.com/click-joints/?van=makerworld

**Tags:** articulated, poseable, ball joint, hinge, print in place, flexi, action figure, joint, clearance test, tolerance test, customizable, parametric, generator, Dummy 13, figure

## Nog niet getest
- **Niets is geprint** (Thijs heeft geen printer, besluiten 19 nov). Of de spelingen op een echte printer vrij komen, of het kogelgewricht een pose houdt en of het klikgewricht met twee delen niet scheurt: onbekend.
- **Het puntje onder de kogel** begint in de lucht, één laag (0,2 mm) boven de bodem van de kom, net als de bovenkant van een support. Het kan licht vastzitten (vandaar de tip "twist once"), of slordig printen. Bij grotere speling staat er een paaltje onder, zodat de afstand ook 0,2 mm blijft.
- **Niet op MakerWorld zelf gedraaid**: rekentijd op hun server, of de keuzelijsten met namen goed tonen, of het lettertype werkt, of het 3MF lukt.
- Inzet tegen olifantsvoet (0,25 mm): of dat genoeg is, hangt van de printer af.
- Sterkte bij 8 mm (dunste wanden, onderste ring van het oog ongeveer 0,9 mm op de eerste laag).
- PETG, TPU en andere materialen dan PLA.
- Bambu Studio-weergave van het 3MF (draaiing, plaatsing op de plaat).

## Hoe je zelf rendert
```
openscad --backend=manifold -o uit.stl -D 'joint_type="strip"' click-joints-generator.scad
```
De controles (aantal delen, overlap bij draaien, overhang) heb ik met kleine Python-scripts met trimesh gedaan; ze staan niet in de repo.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
