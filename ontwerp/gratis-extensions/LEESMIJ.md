# Previews gratis Click Joints op Blender Extensions (issue #636, Beeldmaker, 30 nov 2026)

Waarom: op https://extensions.blender.org/add-ons/click-joints/ (494 downloads, GEZIEN 30 nov ±12:45 NL) staan onder het nieuwe hoofdbeeld nog grijs-groene buizen en een filmpje met een houten stok. Deze 3 previews vervangen die, in de stijl van de GESLAAGDE robotstudio van Pro. Het hoofdbeeld (figuurbeeld van Printables) blijft.

## Beelden (ronde 1, 1920x1080)
| Bestand | Titel | Eén regel | Getallen (uit `beelden/previews-r1.json`, GEZIEN) |
|---|---|---|---|
| `beelden/gratis-preview-1-place-r1-1920x1080.jpg` | Ball joints in one click | 3D cursor in the knee, click Place joint. | Good fit (groen), wand 1,645 mm (in beeld 1.65), speling 0,20 mm, kogel 13 mm |
| `beelden/gratis-preview-2-bends-r1-1920x1080.jpg` | See how far it bends | Measured on your mesh, before you print. | Bends ±20° (paneel.buig_graden), pose 20° op de grens |
| `beelden/gratis-preview-3-te-ver-r1-1920x1080.jpg` | Too far? It turns red. | Bend past the limit and you see by how much. | pose 25°, "+5° past limit" (tekst van gradenboog.vorm), 17 vlakken rood gezet door de add-on |

Onderschriften voor Extensions (Engels, kort): 1 "Put the 3D cursor in the knee and click Place joint: a ball and socket with a Good fit." 2 "The bend range in degrees, measured on your own mesh." 3 "Bend past the limit and it turns red, with how far you went."

## Hoe gemaakt (alles echt, niets nagetekend)
- **Figuur:** de robot van Dortus (`commercie/filmpjes/studio/figuur_robot.py`, eigen werk), als één gesloten mesh met `commercie/filmpjes/regisseur-40/robot_prep40.py` (Make watertight van de gratis add-on).
- **Gewricht:** de echte knop Place joint van de gratis `producten/blender-gewrichten/uitgave/click_joints-0.1.3.zip`, 3D-cursor in de rechterknie (18.5, -1, 57), as langs de cursor, Auto aan, speling 0,20 mm. Kogel en kom zijn de vormen van de add-on; alleen het materiaal "Click Joints Good fit" kreeg de goudkleur van de robotstudio.
- **Buigen en rood:** de echte pose van de add-on (Bend 20 en 25, richting 1). Rood: het rode vlak, de rode lijn en "+5° past limit" van de gradenboog; de punten komen uit `gradenboog.vorm` van de add-on en zijn met `tekst.py` getekend zoals `waaier.py` dat in de viewport doet (dikker voor 1920 px, met een donkere rand zodat het op het witte been leesbaar is).
- **Camera bij buigen:** de add-on kantelt het lijf om de kogel en laat het onderbeen staan. De camera draait mee met het lijf, zodat het lijf rechtop blijft en je het onderbeen ziet buigen. De delen staan ten opzichte van elkaar precies zoals in Blender.
- **Render:** Blender 5.3.0, Cycles 40 samples, lokaal in de sessie van de Beeldmaker. Het is een render, geen foto. Geen AI-beeld.

Maken:
```
blender -b --factory-startup --python commercie/filmpjes/regisseur-40/robot_prep40.py -- <gratis-zip> robot220.blend
PV_ZIJ=-1 PV_SHIFT=-0.21 PV_VOL_SHIFT=-0.26 PV_LICHT=5 PV_DOEL_Z=6 PV_AFST=430 PV_SHOTS=vol,knie \
  blender -b --factory-startup robot220.blend --python bron/previews.py -- <gratis-zip> <map> 40 100
PV_ZIJ=-1 PV_SHIFT=-0.21 PV_LICHT=5 PV_DOEL_Z=14 PV_AFST=340 PV_SHOTS=boog,rood \
  blender -b --factory-startup robot220.blend --python bron/previews.py -- <gratis-zip> <map> 40 100
python3 bron/tekst.py <map> beelden <fontmap met Bricolage.ttf en Inter.ttf> ontwerp/click-joints/bron/icoon.svg r1
```
(de twee json's samengevoegd tot `beelden/previews-r1.json`).

Blinde test: set `organisatie/blindtest/sets/click-joints-gratis-previews.json`, tegen preview 2 van Easy-Print, MoldForge en 3D Print Toolbox.
