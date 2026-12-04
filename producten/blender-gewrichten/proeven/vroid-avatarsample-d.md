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
