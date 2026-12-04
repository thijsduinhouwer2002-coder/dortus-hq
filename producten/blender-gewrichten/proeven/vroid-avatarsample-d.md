# Proef: Click Joints Pro 1.2.12 op VRoid AvatarSample_D (hoofdchat, vr 4 dec 2026 ±16:00 NL)

Avatar: AvatarSample_D (CC0, https://opengameart.org/sites/default/files/avatarsample_d_0.zip), eigen VRoid-rig (139 botten, J_Bip_*). Blender 5.3.0 als Python-module (pip `bpy`), Pro-zip 1.2.12 (sha e6b59cf9, dezelfde als in de winkels). Script: `proeven/vroid/proef_vroid.py`. Alle uitslagen GEZIEN in het log, regels `[cj-vroid]`.

| Variant | Gewrichten | Overgeslagen (reden van Pro) |
|---|---|---|
| 200 mm, T-pose, met haar | knie L+R (scharnier 0 tot 135°), nek (kogel ±20°) | ellebogen ("Another part of the mesh is too close"), schouders (arm raakt lijf of kort), heupen (benen raken of dij kort) |
| 200 mm, zonder haar | zelfde 3 | zelfde |
| 300 mm | zelfde 3 | ellebogen nu "Tight: too little limb past this joint", schouders, heupen |
| 200 mm, armen 70° omlaag als rustpose | alleen knieën | ellebogen ("too little limb"), nek ("only a tiny ball fits"), schouders, heupen |

Gezien in de render (`proeven/vroid/vroid-d-200mm-voor.png`): de onderbenen zijn losse delen (knieën werken), **Make watertight liet de rok weg** (dunne stof zonder dikte), bij de ellebogen staan "joint_too_thin"-bolletjes.

## Oordeel
Nog **niet** goed genoeg voor een demofilm met een VRoid-avatar: 3 van de 9 gewrichten. Wat we eerlijk kunnen zeggen: knieën en nek lukken met één klik op een echte VRoid-rig.

## Voor Bram (#859), bugfix, geen nieuwe functie
1. **Ellebogen:** "too little limb past this joint" terwijl de onderarm lang is. Vermoeden (GOK): de maat "voorbij het gewricht" kijkt naar de verkeerde richting of naar de handbotten van VRoid (J_Bip_L_Hand plus vingers). Mogelijk een fout.
2. **Make watertight laat dunne kleding weg** (rok). Vermoeden: de voxelmaat is groter dan de stofdikte.
3. Schouders en heupen bij VRoid: arm en mouw raken het lijf; rok over de heupen. Waarschijnlijk werkelijke grens; dan eerlijk in de tekst.

## Update ±16:45: de oorzaak gevonden (GEZIEN)
Ook de kale VRoid-basisfiguur (Base_Female, CC0) en AvatarSample_E gaven geen ellebogen en schouders, ook op 400 mm en met de armen omlaag. Het lag dus niet aan kleding of dikte, maar aan **het inladen**: de standaard glTF-import van Blender (`bone_heuristic="BLENDER"`) laat de botten langs hun eigen as wijzen in plaats van naar het volgende bot. Met `bone_heuristic="TEMPERANCE"` (botten wijzen naar hun kind, zoals de VRM Add-on for Blender ook doet, GOK) :

| Variant (TEMPERANCE) | Gewrichten | Overgeslagen |
|---|---|---|
| 200 mm | knie L+R, nek, schouder L+R (5) | ellebogen ("Too thin here for a hinge"), heupen |
| **300 mm** | **elleboog L+R, knie L+R, nek, schouder L+R (7 van 9), 8 delen, alles waterdicht** | heupen ("only a tiny ball fits here") |

Beeld: `proeven/vroid/vroid-d-300mm-uit-elkaar.png` (delen uit elkaar geschoven, kogels op het lijf zichtbaar).

## Wat nog openstaat (Bram, #859)
1. Heupen bij VRoid (rok en dij dicht bij het bot).
2. Make watertight laat de rok weg (dunne stof zonder dikte).
3. Tekst en gids: "laad een VRM met de VRM Add-on for Blender of met glTF-import Bone Dir: Temperance". Pro zelf kan eventueel waarschuwen als de botten van een rig niet naar hun kind wijzen (bugfix-achtig; Bram beslist, bouwstop geldt).
## Bram, vr 4 dec ±17:10 NL (#859): gerepareerd in Pro zelf (zonder omweg bij het importeren)

Lokaal herhaald met Blender 5.3.0 (pip `bpy`), zelfde avatar en script, Pro uit de bron van main (`e2e/maak_zip.sh betaald`). Alle uitslagen GEZIEN in de logs van `proeven/vroid/proef_vroid.py` (regels `[cj-vroid]`) en een tijdelijk logboek in de lus van Figure from rig.

**Oorzaak ellebogen (bug):** het gewone glTF-importeren van Blender (Bone Dir "Blender") laat elk bot van een .vrm recht omhoog wijzen, ook de armen in T-houding. Pro nam de lidas uit de Y-as van het bot. Bij de elleboog stond de lidas dus haaks op de onderarm (as_z = 0, 0, 1): op 400 mm mat het scharnier 79 mm "breed" langs de arm en 2 tot 3 mm "lang", en gaf Tight, terwijl de onderarm 54 mm lang en ±13 mm dik is (GEZIEN, gemeten met stralen). Bij de benen viel het toevallig goed, want die staan zelf rechtop. Toets: met botten die naar hun kind wijzen (`bone_heuristic=TEMPERANCE`) kreeg dezelfde avatar op 400 mm meteen 6 gewrichten (GEZIEN).

**Reparatie 1 (lidas):** staat een bot 20 tot 170 graden scheef op de lijn naar zijn kind, dan wordt die lijn de lidas (`naar_kind` en `cursor_matrix` in `betaald/rig.py`). Precies tegengesteld (been met bot omhoog) blijft zoals het was. Rigs met echte botstanden (alle toetsfiguren) merken er niets van.

**Reparatie 2 (buigkant elleboog):** een rechtop gezet bot zegt niets over voor en achter, en deze avatar kijkt naar +Y (niet -Y zoals Blender). Na reparatie 1 boog de elleboog naar de rug (GEZIEN, render). Nu, alleen bij zo'n scheef bot zonder grenzen uit de rig: buigkant naar de voorkant van de figuur, afgelezen aan de voeten (enkel naar teen; zonder voeten -Y zoals voorheen), en dan met omhulsel H, net als het bestaande vangnet; zonder H verloor de snede 14 tot 18% van het model (GEZIEN).

| Gewoon glTF-importeren, T-houding | Voor (1.2.12) | Na reparatie |
|---|---|---|
| 200 mm | knieën (2 van 9; in de eerste proef ook nek) | knieën, schouders (4); ellebogen eerlijk "Too thin here for a hinge" (arm ±3 mm) |
| 300 mm | knieën, nek (3, proef hoofdchat) | **ellebogen (naar voren), knieën, schouders: 6 van 9** |
| 400 mm | knieën (2), ellebogen "too little limb" | 5 van 9: rechterelleboog "joined to another part on both sides of the cut" (waarschijnlijk een losse haar- of stofkruimel bij de arm, GOK; niet verder uitgezocht) |

Variant armen 70 graden omlaag niet opnieuw gedraaid. Nog overgeslagen op 300 mm: nek (kort, zit in het haar) en heupen ("legs touch or the thigh is short"). Alle 7 delen waterdicht (open: geen, GEZIEN). Make watertight laat de rok weg (dunne stof zonder dikte, GEZIEN in render 2 en 3): dat is een grens, geen fout die ik nu repareer.

**Beelden:** `proeven/vroid/vroid-d-300mm-3beelden.jpg` (avatar ervoor; figuur uit elkaar; houding met ellebogen 90 graden en linkerknie 70 graden, oranje bogen = bereik 0 tot 135 graden), gemaakt met `proeven/vroid/render3.py`, met eigen ogen bekeken: onderarmen naar voren, knie naar achter, rok weg.

## Oordeel (Bram)
**Ja, met de reparatie goed genoeg voor een demofilm op 300 mm**, mits de film eerlijk is: ellebogen, knieën en schouders met één klik op een echte VRoid-avatar; nek en heupen zet je zelf; rokken en dunne stof vallen weg bij Make watertight. Op 200 mm zijn de armen van deze avatar te dun voor een scharnier. Zonder de reparatie (de versie die nu in de winkels staat) nee. De film kan pas als deze reparatie in een uitgebrachte Pro zit (volgende versie, regel staat in `winkel/pro-volgende.md`).

## Update ±17:10: meer avatars (TEMPERANCE, 300 mm, GEZIEN)
| Avatar (CC0) | Gewrichten | Overgeslagen |
|---|---|---|
| AvatarSample_D (rok, korte mouwen) | 7: elleboog L+R, knie L+R, nek, schouder L+R | heupen ("only a tiny ball fits here (the bone sits near the skin)") |
| **AvatarSample_E** | **7**: elleboog L+R, knie L+R, nek, schouder L+R | heupen ("no clean spot for a hip ball on this thigh (legs touch or the thigh is short)") |
| Base_Female (geen kleding) | 5: elleboog L+R, knie L+R, nek | schouders ("arm touches the body or is short"), heupen ("only a tiny ball fits here (the bone sits near the skin)") |

Conclusie: op 2 van 3 VRoid-avatars 7 van 9 gewrichten. **De heupen lukken op alle drie niet, ook zonder rok**: het ligt dus niet (alleen) aan de rok, maar aan waar het heupbot van VRoid zit (dicht bij de huid) en benen die dicht bij elkaar staan. Voor Bram (#859).

## Update vr 4 dec ±19:00 NL, Bram: vaste toets voor de reparatie (keuring b40a0d9, moet 1 tot 3)
- **Oude rigs ongewijzigd (moet 1):** alle `OK`/`FOUT`-regels van de rig-toetsen (Rigify, MPFB, robot, MakeHuman, Meshy, armen) in run 47371289994 (b40a0d9) naast run 47369746756 (184f355, ervoor), per versie 4.2.23, 5.2.3 en 5.3.0: zelfde regels en aantallen gewrichten, 0 FOUT. Verschil alleen in de enkelpercentages van de robot (13 tot 19%) en de kniepunten van Meshy in 4.2.23; die wisselen ook tussen twee runs zonder codewijziging (run 47365218862 naast 47369746756) (GEZIEN, logs via de Actions-API).
- **Nieuwe toets (moet 2):** `e2e/toetsen_rig_omhoog.py`, in de e2e na de armen-toets. Figuur met elk bot 8 mm omhoog, tenen naar +Y. Lokaal in Blender 5.3.0 op de huidige code: 0 FOUT, 6 van 8 gewrichten (ellebogen naar +Y met lidas langs X, knieën, schouders; heupen met reden), 7 delen gesloten. Op de code van vóór b40a0d9: 5 FOUT, ellebogen "Tight", dezelfde fout als op AvatarSample_D (GEZIEN, lokaal). 4.2.23 en 5.2.3: zie de e2e op deze commit.
- **Fout gevonden door de nieuwe toets (CI 4.2.23, run 47384769803):** een elleboog die al naar voren stond, viel na een mislukte snede terug op het vangnet "gedraaid" en boog dan omhoog (buigkant +Z, GEZIEN in het log). Reparatie: zo'n elleboog krijgt dat vangnet niet meer en wordt eerlijk overgeslagen als de snede niet lukt. In 5.2.3 en 5.3.0 trad het niet op (run 47384769803: 5.2.3 groen; 5.3.0 lokaal 0 FOUT). Ook in b40a0d9 zat dit al; de uitleg in #868 dat "gedraaid" dezelfde voorkant kreeg, klopte niet.
- **architectuur.md (moet 3):** nieuw punt "scheve botten" bij `betaald/rig.py`.
- Winkelregel in `winkel/pro-volgende.md` smaller (kan 1): getest op één VRoid-avatar op 300 mm, nek en heupen zelf.

## Knie en elleboog met 1.2.14 (hoofdchat, vr 4 dec 20:10, Blender 5.3 bpy, 300 mm, zonder haar)
Avatar kijkt naar +Y (voeten: enkel naar teen). Buigkant = kant waar het lid heen klapt.

| Inladen | Pro | Gewrichten | Ellebogen | Knieën |
|---|---|---|---|---|
| Temperance | 1.2.12 | 7 | -Y (naar de rug, fout) | +Y (naar voren, fout) |
| Temperance, avatar 180° gedraaid | 1.2.12 | 7 | goed | nog steeds naar voren (draaien helpt niet) |
| Temperance | 1.2.14 | 7 | +Y (voorkant, goed) | -Y (achterkant, goed) |
| Blender (standaard) | 1.2.14 | 6 | +Y (goed) | -Y (goed) |

Heupen vallen nog steeds af op deze avatar (eerlijk overgeslagen met reden). Alles GEZIEN in de logs, geen print.

## Heupen met 1.2.15 (tak heup-scharnier, hoofdchat, vr 4 dec 21:45, zonder haar, Temperance)
| Hoogte | Gewrichten | Heupen | Delen |
|---|---|---|---|
| 300 mm | 7 | beide overgeslagen met "only a tiny ball fits here" (de eindversie 928170c; een tussenversie zonder de kruisregel gaf 8, Daan #885 moet 1) | 8 |
| 330 mm | 7 | links ja, rechts overgeslagen; nek ook overgeslagen | 8, alle gesloten |
| 360 mm | **9 van 9** | beide scharnier 0 tot 60 graden, dij naar voren | 10, alle gesloten |
| 400 mm | 8 | beide heupen ja; nek overgeslagen ("neck is short or sits inside the head") | 9, alle gesloten |
Beeld uit elkaar: `proeven/vroid/vroid-d-360mm-heupen-uit-elkaar.png`. Conclusie: heupen vragen ±36 cm of meer; de nek wisselt per maat (vermoeden: kogel in het haar of het hoofd, zonder haar getest). Nog niet in een uitgebrachte versie. Geen print.

## Bram, vr 4 dec ±23:40 NL (#881): tak heup-scharnier op main, en waarom 300 mm de heupen mist
- Tak `heup-scharnier` (t/m 4c2143e, akkoord Daan #885) als één wijziging op main gezet, op 1.2.14.
- 300 mm, Temperance, zonder haar, met tijdelijke logregels (GEZIEN): spleet lukt (kruis 155 mm, knie 97 mm). Elke heupplek (140 tot 153 mm) strandt op "too close to another joint, keep 60 mm apart": knie `snede_reik` 40 mm, heup 18 mm, nodig 59 mm, onder het kruis is 58 mm dij.
- Proef heupen vóór de knieën (alleen VRoid): 7 gewrichten, beide heupen (links 0 tot 60, rechts 0 tot 28 graden), maar beide knieën weg ("the cut lost part of the model here"). Teruggedraaid, niet op main.
- AvatarSample_E (CC0, opengameart avatarsample_e.zip) op 360 mm: gestart, na ±30 minuten nog bezig met Figure from rig, geen uitslag in deze run.
