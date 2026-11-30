# Galerij Click Cuts Lite op Blender Extensions (issue #612, Beeldmaker, 30 nov 2026)

Waarom: wie op de pagina van Lite komt, beslist op de beelden onder het eerste beeld; Easy-Print en SnapSplit tonen er meerdere. Drie beelden 1920x1080, elk één titel en één regel.

| Plek | Bestand | Titel | Regel |
|---|---|---|---|
| 2 | `beelden/lite-galerij-1-te-groot-r2-1920x1080.jpg` | Too big for your printer? Cut it. | One straight cut with pins. Both parts fit a 256 mm build volume. |
| 3 | `beelden/lite-galerij-2-pennen-r2-1920x1080.jpg` | Pins with clearance | Round 5 mm pins, placed where the wall is thick. |
| 4 | `beelden/lite-galerij-3-nog-eens-r1-1920x1080.jpg` | Need more pieces? Cut again. | Click a part and cut it again, with new pins. |

Plek 1 blijft het eerste beeld van #570. De drie schermafbeeldingen van de Productbouwer (`producten/blender-splitser/lite/winkel/lite-*.png`) kunnen daarna als 5 tot 7.

**Afwijking van het issue (beeld 3):** het issue vroeg "wat Click Cuts (betaald) erbij doet". Dat mag niet op Extensions. Regel 6.2 van de Terms of Service (curl op https://extensions.blender.org/terms-of-service/, GEZIEN 30 nov, "Last updated: 10 August 2026"): "The description and images on the platform should only showcase features that are available in the version that is available on the platform. Showcasing features from commercial versions will be considered an advertisement and is not allowed." Zo'n beeld kan Lite een afwijzing opleveren. Daarom toont beeld 3 iets wat Lite zelf kan en wat de beschrijving al zegt ("Need more pieces? Click a part and cut again."). De weg naar Click Cuts blijft de ene regel onderaan de beschrijving.

**Model:** Horse Statue 01 van Poly Haven, [polyhaven.com/a/horse_statue_01](https://polyhaven.com/a/horse_statue_01), licentie CC0 ([polyhaven.com/license](https://polyhaven.com/license)). Geen AI-beeld. Elk beeld is een render, geen foto van een print.

**Snijden, met de echte knoppen van Lite** uit `producten/blender-splitser/lite/uitgave/click_cuts_lite-1.0.0.zip` (sha256 1f420c0a..., de zip van de plakkaart), Blender 5.3.0, paard 280 mm hoog (watertight kopie 279,5 mm, GEZIEN):
- `beelden/snij-een.json`: Make watertight copy, Add cut, as Z, plek 120 mm, Cut with pins. Paneel: "2 parts, 3 pins of 5 mm / Clearance 0.20 mm per side", geen waarschuwing. Delen 174,7 x 137,2 x 120,0 en 188,7 x 76,1 x 159,5 mm (GEZIEN).
- `beelden/snij-twee.json`: daarna het bovenste deel aanklikken, Add cut, as X, plek -35 mm, Cut with pins. Paneel: "2 parts, 2 pins of 5 mm / Clearance 0.20 mm per side". Samen 3 delen, 5 pennen, geen open randen (GEZIEN). Een derde snede door de poten gaf altijd "Glue this joint"; die staat dus niet in het beeld.

**Wat alleen voor het beeld is:** kleuren per deel (Lite kleurt niet), delen uit elkaar gezet, pennen in hun gat gestoken. Beeld 1: het bouwvolume van 256 x 256 x 256 mm is een kader van ons; alles van het hele paard boven 256 mm kleurt rood. Beide delen staan rechtop op één bed, binnen ±128 mm (gemeten, `render-bed-r1.json`, "op_bed"). Beeld 2: de uitvergroting is een echte doorsnede (Boolean, Manifold) door één gat en zijn pen, orthografisch; gat 2,70 mm straal, pen 2,50 mm, gat 6,3 mm diep en de pen steekt er 6 mm in (uit `ccl_gaten`, GEZIEN). De startwaardes per materiaal komen uit `click_cuts_lite/__init__.py` (STARTSPELING). Pennen hebben de vorm van Lite (`vormen.pen_bmesh`).

Maken (Blender 5.3.0, Cycles 40 samples, CPU):
```
LT_HOOGTE=280 LT_SNEDES='[[-1,"2",120]]' blender -b --factory-startup --python bron/snij.py -- <lite.zip> <map horse_statue_01> een.blend snij-een.json
LT_HOOGTE=280 LT_SNEDES='[[-1,"2",120],[1,"0",-35]]' blender -b --factory-startup --python bron/snij.py -- <lite.zip> <map horse_statue_01> twee.blend snij-twee.json
LT_KANTEL=0.45 LT_XB=0.04,0.96 LT_YB=0.07,0.70 blender -b een.blend --python bron/render.py -- bed bed.png bed.json 40 100
LT_ZVAK=95,175 LT_OP=35 LT_KANTEL=0.75 LT_XB=0.03,0.58 LT_YB=0.05,0.80 LT_INZET_OP=3 LT_INZET_PX=900 blender -b een.blend --python bron/render.py -- pen pen.png pen.json 40 100
LT_UITEEN=0.35 LT_DRAAI=0.45 LT_XB=0.38,0.97 LT_YB=0.04,0.96 blender -b twee.blend --python bron/render.py -- meer meer.png meer.json 40 100
python3 bron/tekst.py <bed|pen|meer> <render.png> <render.json> <snij.json> <uit.jpg> producten/blender-splitser/merk/icoon.svg
```
Blinde test: niet nodig voor beelden onder het eerste beeld (issue #612). Keuring: Daan.

## Ronde 2 (30 nov, Daan #619: 2 moet-punten)
- Beeld 1 (M1): camera op 262 mm hoogte (`LT_CAMZ`), net boven de bovenrand van het bouwvolume, zodat het bovenvlak een lijn is en het rode stuk boven 256 mm er zichtbaar uitsteekt. Plus een rode lijn met "256 mm" over die rand (`LT_GRENS=1`). Kan-punten: onderste deel nu oranje F59A3A (was F0735E, bijna het rood links), regel zegt "a 256 mm build volume".
- Beeld 2 (M2): doorsnede door de middelste pen (`LT_GAT=2`, schoon vlak zonder rand van het model), delen tegen elkaar (`LT_INZET_OP=0`, geen donkere band meer), snijvlakken in de kleur van hun deel (boven blauw, onder oranje), gatwanden donker (0E0814) zodat de spleet van 0,20 mm per kant en de 0,3 mm boven en onder de pen een zwarte lijn langs de pen is. Beide gaten zijn nu heel te zien (14,6 mm uitsnede). Labels TOP PART, BOTTOM PART, PIN in het vak.
- Snede opnieuw gemaakt met dezelfde zip en hetzelfde model; `snij-een.json` is precies gelijk aan ronde 1 (GEZIEN, diff leeg).
- Beeld 3 onveranderd (Daan: niet aanraken).

```
LT_K1=F59A3A LT_CAMZ=262 LT_KANTEL=0.15 LT_XB=0.04,0.96 LT_YB=0.07,0.70 blender -b een.blend --python bron/render.py -- bed bed.png bed.json 40 100
LT_GAT=2 LT_K1=F59A3A LT_ZVAK=95,175 LT_OP=35 LT_KANTEL=0.75 LT_XB=0.03,0.58 LT_YB=0.05,0.80 LT_INZET_OP=0 LT_INZET_ZM=0 LT_INZET_PX=900 blender -b een.blend --python bron/render.py -- pen pen.png pen.json 40 100
LT_GRENS=1 LT_REGEL1="One straight cut with pins. Both parts fit a 256 mm build volume." python3 bron/tekst.py bed bed.png bed.json snij-een.json <uit.jpg> producten/blender-splitser/merk/icoon.svg
LT_CROP=820 LT_CROP_DX=0 LT_CROP_DZ=0 LT_DELEN=1 python3 bron/tekst.py pen pen.png pen.json snij-een.json <uit.jpg> producten/blender-splitser/merk/icoon.svg
```
Rendertijd lokaal (2 kernen, Cycles 40 samples): bed 4 min, pen 4,5 min (GEZIEN).
