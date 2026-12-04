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
