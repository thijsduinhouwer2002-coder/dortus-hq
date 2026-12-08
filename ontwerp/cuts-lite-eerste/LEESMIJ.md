# Eerste beeld Click Cuts Lite op Blender Extensions (issue #570, Beeldmaker, 29 nov 2026)

Waarom: het eerste galerijbeeld is de kaart die een zoeker op Extensions ziet bij "split" en "3d print". Daan (#566, B3 en C1 tot C3): het oude beeld liet geen gat en geen pen zien. Lat: de eerste beelden van Easy-Print, SnapSplit en EasySlice Print (curl, GEZIEN 29 nov; EasySlice Print laat een paard in twee delen met pen en gat zien).

**Model:** Horse Statue 01 van Poly Haven, [polyhaven.com/a/horse_statue_01](https://polyhaven.com/a/horse_statue_01), licentie CC0 ([polyhaven.com/license](https://polyhaven.com/license)). Geen AI-beeld. Het beeld is een render, geen foto van een print.

**Snijden:** met de echte knoppen van Lite uit `click_cuts_lite-1.0.0.zip` (tak `claude/click-cuts-lite`, sha256 7edc108e..., GEZIEN): Make watertight copy, Add cut, as Y, plek -4 mm, Cut with pins. Paard 150 mm hoog. Uitkomst (GEZIEN, `beelden/snij-r1.json`): 2 delen, 4 pennen van 5 mm, speling 0,20 mm per kant (PLA), geen waarschuwing. Op 300 mm hoog en op andere plekken gaf Lite soms "Glue this joint" voor een klein eilandje; daarom deze maat en plek, zodat het paneel schoon is.

**Beeld r1** (`beelden/lite-eerste-r1-1920x1080.jpg`): de twee delen open als een boek, beide snijvlakken naar de camera; links de 4 lege gaten, rechts de 4 pennen half in hun gat (zoals je ze erin steekt). Alleen voor het beeld staan de delen uit elkaar en zijn ze gedraaid. Ronde uitvergroting van één pen (zelfde scène, tweede camera). Rechts een uitsnede van het echte paneel van Lite na de snede (schermafbeelding van Blender 5.3.0 met UI-schaal 2 onder xvfb, `beelden/scherm-paneel-r1.jpg`; niets nagetekend). Kleuren per deel zijn van ons, Lite kleurt niet.

Maken (Blender 5.3.0 lokaal, Cycles 48 samples):
```
LT_HOOGTE=150 LT_AS=1 LT_PLEK=-4 blender -b --factory-startup --python bron/snij.py -- <lite.zip> <map horse_statue_01> snij.blend snij.json
LT_UIT=250 LT_HOEK=14 LT_DRAAI=0.3 LT_INZET=3 LT_INZET_ZIJ=0.5 LT_INZET_OP=0.3 LT_INZET_AFST=45 LT_XB=0.03,0.66 LT_YB=0.06,0.76 \
  blender -b snij.blend --python bron/render.py -- render.png render.json 48 100
xvfb-run -s "-screen 0 1920x1080x24" blender --gpu-backend opengl snij.blend --python bron/paneel.py -- <lite.zip> scherm.png
LT_INZET_R=175 LT_INZET_X=655 LT_INZET_Y=470 python3 bron/tekst.py render.png render.json snij.json scherm.png uit.jpg producten/blender-splitser/merk/icoon.svg a
```
Blinde test: set `organisatie/blindtest/sets/click-cuts-lite-eerste.json`.

## Pin Cut r1 (herindiening 1.1.0, issue #1026, beeldmaker, di 8 dec 2026)

Waarom: Extensions wees Click Cuts Lite af om onder meer reclame (regels 6.1 tot 6.3). Het oude beeld noemde "Click Cuts Lite" met een FREE-label en het oude paneel; dat mag niet meer. **Beeld** `beelden/pincut-eerste-r1-1920x1080.jpg`: titel "Pin Cut" met de tagline uit het manifest van zip 1.1.0 ("Cut a model for 3D print with pins, a fit test and STL export"), geen woord over Click Cuts, Lite, FREE of een betaalde versie, geen icoon van Click Cuts.

Hoe gemaakt: **alleen tekst en paneel nieuw, geen nieuwe render** (Blender stond niet klaar op deze machine binnen de tijd). Achtergrond is de bestaande render `beelden/render-r1.jpg` (zelfde paard, gesneden met de knoppen van zip 1.0.0; niet opnieuw gesneden met 1.1.0. De paneelregel "2 parts, 4 pins of 5 mm" van 1.1.0 is wel gelijk aan die van de 1.0.0-snede). De ronde uitvergroting is uitgesneden uit het oude r1-beeld (zelfde tweede camera). Het paneel rechts is een uitsnede uit `producten/blender-splitser/lite/winkel/lite-na.png` (echte schermafbeelding van zip 1.1.0 in Blender 4.2.23, met Make fit test en Export STL files), 1,72 keer vergroot; alleen de regel met de objectnaam (Suzanne, het testmodel) is weggelaten, verder niets nagetekend. Lettertype Poppins (OFL 1.1). Opmaak met een Pillow-script naar het voorbeeld van `bron/tekst.py` (zelfde kleuren en maten, zonder icoon en FREE). Blinde test: set `organisatie/blindtest/sets/pin-cut-eerste.json`.
