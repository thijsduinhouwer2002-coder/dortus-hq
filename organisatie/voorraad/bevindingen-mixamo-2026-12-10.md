# Bevindingen Click Joints op een Mixamo-model van een koper (10 dec 2026)

Proef op een Mixamo-model van een koper (FBX, rig schaal 0,01, 2,0 m hoog met antennes, hoofd hangt naar voren, korte nek). Gratis 0.1.8 (tag click-joints-v0.1.8) en Pro 1.2.21, Blender 4.2.23 en 5.2.5, eigen gebruikersmap, achtergrondmodus. Alles GEZIEN in logs, tenzij "vermoeden" erbij staat. Niets gerepareerd.

## 1. Los onderbeen na Figure from rig (echte fout)
- Stappen: Pro 1.2.21, Blender 5.2.5. FBX importeren, armature schalen naar 0,3 m hoog, Check mesh, Make watertight, Figure from rig (standaard, zonder enkels).
- Paneel: "2 joints" (beide ellebogen). Overgeslagen: "Left hip (glued seam: no room for a moving joint here, glue this joint)" en "Left knee (the cut lost part of the model here, place it by hand)".
- Verwacht: elk deel is één stuk, en het linkerbeen hangt aan het dijdeel of aan de romp.
- Gezien: het romp-deel heeft 2 losse stukken. Het linkeronderbeen (z 0 tot 67 mm) zit los in de romp. Het deel "left thigh" loopt maar van z 67 tot 121 mm (een band om de dij). Het paneel meldt geen los stuk.
- Gevolg: de linkerknie daarna met de Knee-knop op "left thigh" gaf een deel B van 1,9 cm³. Na een nekkogel met de hand kwam het losse onderbeen in het hoofddeel terecht (hoofddeel 2 stukken).

## 2. Kogel ligt 1,4 r voorbij de cursor (zo ontworpen, maar verwarrend)
- Stappen: gratis 0.1.8, Convert to mm (200 mm), Make watertight, cursor op het begin van de nekbot, Auto aan, Place joint.
- Paneel: "Too thin here for a ball joint. Try a thicker spot." Er komt een rode bol in beeld.
- Verwacht (koper): de kogel op de cursor.
- Gezien: het kogelmidden ligt 1,4 keer de straal voorbij de cursor langs de as (`maat.py`, midden_z = 1,4 r). Cursor (0, 0,0328, 1,5331), kogelmidden (0, 0,0328, 1,7151): 18,2 mm verder bij een Auto-kogel van 26 mm. Met Axis op View direction (vooraanzicht) 24 mm naar achteren. De koper meldde: "de bal kwam net naast de 3D-cursor".
- Idee: bij rood de cursor en het snijvlak tonen, of in de tekst zeggen dat de kogel voorbij de cursor zit.

## 3. Nek in de gratis versie: "Too thin" bij elke maat op de nekbot
- Stappen: als punt 2, kogel 6, 10, 14 mm en Auto (26 mm), as langs de bot en as naar het hoofd.
- Paneel: telkens "Too thin here for a ball joint. Try a thicker spot.", ook al is de nek 43 mm breed op de snede.
- Verwacht: met een kleine kogel minstens Tight.
- Gezien: de trechter komt buiten de huid. De snede aan de voet van de nek gaat door de schouders, dus de bolnaad wordt zo groot als de hele doorsnede. Op het begin van de Head-bot, as omhoog: "Joint placed. Good fit." met 13,5 mm. De paneeltekst zegt niet waar je het beter kunt proberen.

## 4. Wand -100 mm in de gegevens
- Stappen: als punt 3.
- Gezien: `cj_wand_mm` = -100. `passing.trechter_wand` geeft -1,0 terug in Blender-eenheden als een straal mist. `beoordeel` deelt dat door eenheid_per_mm (0,01), dus -100 mm in plaats van -1. Een koper ziet het niet, maar het maakt logs en toetsen misleidend.

## 5. Traag op een gedetailleerd model
- Gratis, 200 mm, 233.892 vlakken: Place joint 60 tot 260 s per kogel (paneel bijvoorbeeld "Joint placed. Tight: wall 0.84 mm (aim for 1.5 mm or more). 260.634 s.").
- Pro, 300 mm, 525.852 vlakken: Figure from rig 745 s (5.2.5) en 967 s (4.2.23), zonder voortgang in beeld.
- Verwacht: hooguit een paar minuten, of een voortgangsbalk.

## 6. Na een snede is de rig weg
- Stappen: Pro, waterdichte kopie, Knee- en Neck-knop met de hand, daarna Figure from rig op het grootste deel.
- Paneel: "No rig found: this mesh has no Armature modifier or armature parent."
- Verwacht: Figure from rig vult de rest aan.
- Gezien: de delen houden geen Armature-modifier. Handwerk en Figure from rig kun je dus niet combineren in die volgorde.

## 7. Afstandseis lijkt te groot (vermoeden)
- Stappen: Pro, na knieën en nek met de hand, Shoulder-knop op de linkerschouder.
- Paneel: "too close to another joint, keep 154 mm apart" (figuur 300 mm). Rechterschouder: "too thin here for a ball joint".
- Vermoeden: de bolnaad van de nekkogel beslaat de hele schouderpartij, en daardoor wordt de afstandseis de helft van de figuurhoogte. Nakijken. Kanttekening: mijn script zette de schoudercursor op de kop van de Mixamo-armbot. Een paritytoets zag dat punt buiten elk deel; het script nam daarna zelf het grootste deel.

## 8. Ellebogen met de hand weigeren, Figure from rig lukt wel
- Stappen: Pro 1.2.21, Blender 5.2.5, waterdichte kopie op 300 mm, cursor op de kop van de ForeArm-bot, as naar de staart of naar de Hand-bot, Elbow-knop.
- Paneel: "Tight: too little limb past this joint to click. Try a spot further from the end"
- Verwacht: hetzelfde scharnier als Figure from rig (dat gaf op dezelfde mesh beide ellebogen "Hinge · 0–135°").
- Gezien: op de plek waar een koper de cursor zet, weigert de knop. Figure from rig schuift de plek blijkbaar zelf op.

## 9. Knieën bogen in de buigweergave de verkeerde kant op (vermoeden: mijn cursor)
- Stappen: Pro, knieën met de Knee-knop. Cursor op de kop van de Leg-bot, Z langs de bot, draaiing van de cursor uit `to_track_quat("Z", "Y")`. Daarna `cj_scharnier_pose` = 60 op de B-delen (scheen).
- Paneel: "Knee · Hinge · 0–135° · preset" (2x).
- Verwacht: de scheen buigt naar achteren.
- Gezien: beide schenen bogen naar voren (render van voren-links). Vermoeden: de buigkant komt uit de draaiing van de cursor om zijn Z-as, en die heb ik in het script niet gekozen zoals een koper dat doet. Nakijken of een koper met Shift + rechtsklik en View direction de goede kant krijgt, en of de Knee-knop de buigkant beter uit de rig kan halen als die er is.

## 10. Blender 4.2 en 5.2 geven een ander resultaat
- Figure from rig, zelfde stappen. 4.2.23: rechterelleboog 0–135° en rechterknie 0–150°; links overgeslagen met "the cut parts overlap before they move here; place it by hand a few mm along the bone, or use a newer Blender such as 5.2, which cuts more reliably". 5.2.5: beide ellebogen, knieën "the cut lost part of the model here".
- In 4.2.23 had het rechterscheendeel bijna geen inhoud meer (klein stukje in de render, deel "right shin"). Niet gemeten, vermoeden: hetzelfde soort verlies als punt 1.

Werkbestanden (scripts, logs, .blend): staan lokaal bij de maker in de scratchpad, map `mixamo/`. Het model zelf blijft buiten de repo.
