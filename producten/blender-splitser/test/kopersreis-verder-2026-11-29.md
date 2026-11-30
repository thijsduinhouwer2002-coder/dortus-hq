# Kopersreis deel 2: na de snelstart, met een echt model (#529)

Productbouwer, zo 29 nov 2026 ±14:30 tot 15:45 NL. Blender 4.2.23 LTS (laagste versie die we steunen), achtergrond, schone gebruikersmap, zip van main (1.1.7, ab52d7e) en van de tak `claude/click-cuts-1.1.8`.

## Deel 1 opnieuw op 1.1.7 (`kopersreis_iris.py`)
De drie drempels van 28 nov (#385, #386, #387) zijn weg (GEZIEN): de standaardkubus zegt "Cube is 2,000 x 2,000 x 2,000 mm, about 8 times as long as your bed ... Scale it down (S)", de STL in mm zegt "398,456 mm (about 400 m) ... press Convert to mm", en daarna komen er 4 stukken met 16 pennen uit. Installeren, export, fit test en Free cut: GOED.

## Deel 2: wat een koper daarna doet (`kopersreis_verder.py`)
| Stap | 1.1.7 | 1.1.8 (tak) |
|---|---|---|
| Open model (Suzanne met gaten) | GOED, 4 stukken | GOED, 4 stukken |
| **Model geschaald met S 0.5, schaal niet toegepast** | **DREMPEL: 2 bijna lege stukken, geen pennen, geen melding** | GOED, 4 stukken, 16 pennen |
| **Gespiegeld met S X -1** | **DREMPEL: stukken zonder pennen, "no safe spot for a pin" op elke snede** | GOED, pennen zoals zonder spiegel |
| Gedraaid object (OBJ uit een Y-up programma) | GOED | GOED |
| Model 1 m van de oorsprong | GOED | GOED |
| Model met los voetstuk in één object | GOED, 8 stukken, 2 naden lijmen (geen plek voor een pen) | gelijk |
| Zwaar model, 1.007.616 driehoeken | GOED, 24 s | GOED, 26 s |
| Andere printer, nog eens Split to fit | GOED, oude stukken weg, nieuwe erin | gelijk |
| Meter-scene, model 0,4 m | GOED | GOED |

Gemeten op Suzanne 398 x 240 x 287 mm, printer A1 (GEZIEN, log van beide runs):
- S 0.5 niet toegepast: volume van de stukken 317 mm³ tegen 2.860.513 mm³ zonder schaal (0,01%). De knop zegt FINISHED en er staat geen melding. Een koper exporteert dan twee bijna lege STL's.
- S X -1: zelfde volume, maar 0 pennen.

**Waarom dit de volgende drempel is:** S in Object Mode zonder Ctrl+A is wat bijna elke beginner doet om een model op maat te zetten (GOK hoe vaak; de snelstart zegt zelf "scale it down (S)" bij een te groot model). Spiegelen met S X -1 is de gewone manier om een linker- en rechterdeel te maken. Het faalt stil, dus de koper denkt dat Click Cuts kapot is.

**Oorzaak:** Make watertight deed de voxel-remesh in de eigen eenheden van het object, dus bij schaal 0.5 dubbel zo fijn en dan viel de remesh om; en een gespiegeld object kwam binnenstebuiten in de snijkopie, zodat elke penplek "buiten het model" leek.

**Fix 1.1.8:** de waterdichte kopie wordt in wereldruimte gemaakt (`gesloten.py`), een gespiegeld object wordt weer naar buiten gedraaid (`splitsen.py` bak, `snedes.py` mesh_mm). Nieuwe e2e-toets `toetsen_extra.schaal_niet_toegepast`: zonder schaal, S 0.5, S Y 0.5 en S X -1 moeten dezelfde stukken, pennen en hetzelfde volume geven. Op 1.1.7: 2 FOUT; op 1.1.8: 0 FOUT (GEZIEN, lokaal 4.2.23).

## Niet getest
Draw cut met de muis (zit in de e2e), Blender 5.x lokaal (de CI doet 5.3.0), en de koop zelf op Gumroad (achter inloggen).

## Deel 3: wat een koper nog meer aanklikt (`kopersreis_deel3.py`, zo 29 nov ±19:30 NL, 1.1.8 van main)
Blender 4.2.23 LTS, achtergrond, schone gebruikersmap, printer A1 (GEZIEN, log van de run).

| Stap | 1.1.8 |
|---|---|
| Halve figuur met Mirror-modifier niet toegepast | GOED, zelfde stukken en volume als de hele figuur (6.771.282 tegen 6.771.285 mm³) |
| Halve bol 300 mm met Solidify 3 mm niet toegepast | GOED, 4 stukken; melding "too small for a pin ... Glue this joint" (wand 2,5 mm) |
| Model nog in Edit Mode | GOED, 4 stukken |
| Scene in inches, model ±12 inch | GOED, 2 stukken van 152 x 183 x 218 mm, 4 pennen |
| Model onder een empty met schaal 100 en rotatie X 90 (GLB/FBX-import) | GOED, maat 398 x 240 x 287 mm, 4 stukken |
| Twee losse figuren geselecteerd | GOED, alleen de actieve wordt gesneden en het paneel noemt die vooraf |
| Gekoppelde kopie (Alt+D) | GOED, de andere kopie blijft heel |
| **3D-tekst (naambord, logo)** | **DREMPEL: Split to fit grijs en het paneel zegt "Click your model in the viewport", terwijl de koper de tekst net aanklikte** |

**Fix 1.1.9 (tak `claude/click-cuts-1.1.9`):** bij een tekst, curve, surface of metaball zegt het paneel "This is text, not a mesh" (of "a curve", ...) met een knop Convert to mesh (de gewone Blender-knop Object > Convert > Mesh). Het rechtsklikmenu zegt bij een grijze regel hetzelfde. Na de knop geeft Split to fit stukken (tekst 423 mm breed: 2 stukken, GEZIEN). Nieuwe e2e-toetsen: `toetsen_extra.tekst_geen_mesh` en een paneelfoto `paneel-tekst.png` (`scherm_paneel.py ... tekst`). Lokaal in 4.2.23: 0 FOUT, paneelfoto gezien.

Niet getest in deel 3: Ctrl+Z na Split to fit (undo staat uit in de achtergrond van Blender).
