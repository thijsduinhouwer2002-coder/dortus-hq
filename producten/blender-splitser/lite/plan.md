# Plan: Click Cuts Lite (gratis, Blender Extensions)

Productbouwer, zo 29 nov 2026 ±20:45 NL, issue #556. Keuring door Daan vóór het bouwen.

## Waarom
Wie op extensions.blender.org "split", "3d print" of "connector" zoekt, vindt SnapSplit, Easy-Print en EasySlice Print; Click Cuts staat er niet (GEZIEN, `organisatie/lat/vindbaar-zoektermen.md` en `organisatie/lat/click-cuts.md`, 28 en 29 nov). Easy-Print haalt ±67 downloads per dag met één snede en drie verbinders (GOK uit GEZIEN: 8.111 in 4 maanden). Onze gratis Click Joints haalt 451 downloads via Extensions (GEZIEN, stand.md). De lat zegt ook: een Lite die minder kan dan Easy-Print haalt weinig downloads. Dus de ene snede moet minstens zo goed zijn als die van Easy-Print, en op hun twee klachten beter.

## Wat erin zit (alles werkt volledig, niets op slot)
1. **Eén rechte snede:** model aanklikken, knop "Add cut" zet een snijvlak door het midden langs de langste as. Kiezen X, Y of Z en de plek in mm (veld, of het vlak met G schuiven). Het deel aan één kant licht op; je ziet wat er gesneden wordt vóór je snijdt (klacht 2 van Easy-Print: vlak snijdt waar je niet wilde).
2. **Gewone ronde pennen met speling:** knop "Cut with pins". 1 tot 4 pennen per snijvlak, vanzelf geplaatst waar de wand dik genoeg is (de bewezen planner van Click Cuts). Instelbaar: pendiameter (5 mm), penlengte (12 mm), speling (0,20 mm, met een startwaarde per materiaal PLA, PETG, ABS, TPU, Resin), minimale wand (1,2 mm). Losse pennen als eigen object, gaten in beide delen.
3. **Dicht of niet:** een open model krijgt een regel in gewone woorden met één knop "Make watertight copy" (klacht 1 van Easy-Print: melding waar je mee vastloopt).
4. **Duidelijke uitslag:** "2 pieces, 3 pins (5 mm, 0.20 mm clearance)" of in het rood wat er mis is en welke knop helpt. Geschaald model zonder Apply: een regel met de knop Apply scale.
5. Exporteren gaat met Blender zelf (File, Export, STL); de regel onder de uitslag zegt dat.

## Wat er niet in zit (blijft in Click Cuts, $19)
Split to fit (printer kiezen, één klik, alles past op je bed, tot 200 stukken), meerdere snedes tegelijk, Draw cut over het model, magneetgaten, Fit test strip die je speling per printer onthoudt, gegraveerde nummers en lijmvolgorde, controle per stuk tegen je bed (groen, oranje, rood), Export parts (STL of 3MF, plat gelegd, pennen apart), kleur per stuk en Exploded view, schalen en spiegelen zonder Apply.

## Waarom iemand dan toch Click Cuts koopt
Een model dat niet op het bed past, heeft meestal 4 tot 20 stukken nodig. Met Lite snij je stuk voor stuk, reken je zelf uit waar de snedes moeten, en heb je bij 12 stukken een puzzel zonder nummers. Click Cuts doet dat in één klik met nummers, een fit test en export. Lite laat zien dat onze pennen passen; wie meer dan één snede nodig heeft, weet dan waar hij moet zijn.

## Naam, tekst en tags
- **Naam:** "Click Cuts Lite: Split for 3D Print" (id `click_cuts_lite`, eigen operators, kan naast Click Cuts staan).
- **Tagline (max 64 tekens):** "Split a model for 3D print with pin connectors and clearance" (zonder "that fit": geen belofte over passen, Daan #564).
- **Tags:** Extensions kent alleen vaste tags; wij kiezen Mesh, Modeling, Object. De woorden "split", "3d print" en "connectors" staan daarom letterlijk in naam, tagline en eerste zin van de beschrijving (zoeken op Extensions gaat op tekst, GEZIEN in de lat).
- **Beschrijving:** alleen wat Lite kan (regel 6.2 van Extensions), met onderaan één rustige regel zoals bij onze gratis Click Joints: "Need many cuts that all fit your printer bed, with numbers and a fit test? Click Cuts: https://dortus.com/click-cuts/".
- **In Blender zelf geen link, knop of tekst over Click Cuts** (regels 6.1 en 6.3 van Extensions; de gratis Click Joints heeft er ook geen, GEZIEN in `producten/blender-gewrichten/click_joints/`). Het issue vroeg "één regel in het Extensions-paneel": dat is de beschrijving op de Extensions-pagina, niet de zijbalk.
- GPL-3.0-or-later, geen netwerk, geen zeurschermen, `blender --command extension validate` groen.

## Bouwen en toetsen
Map `producten/blender-splitser/lite/click_cuts_lite/`, met de pen- en snijcode van Click Cuts (doorsnede, verbinders, verbind_3d, vormen, gesloten, de Boolean-stap) en een eigen kort paneel. e2e in 4.2.23 en 5.3.0: kale doos, Suzanne en schedel met één snede langs elke as: 2 stukken, beide waterdicht, elk gat gemeten op speling 0,195 tot 0,22 mm, pennen gelijk aan gatenparen; open Suzanne weigert met de knop; naast Click Cuts geïnstalleerd geen botsing; paneelfoto in beide versies.
