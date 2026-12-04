# Avatar als geposeerde figuur (#876, Beeldmaker, vr 4 dec 2026)

Vervolg op het hoofdbeeld (#867, figuur uit elkaar in T-houding). Hier staat de figuur echt in een pose: dat bewijst "poseable" in één oogopslag.

## Beelden
| Bestand | Wat |
|---|---|
| `beelden/geposeerd-1920x1080.jpg` | galerij (Gumroad, Superhive, dortus.com/avatar/) |
| `beelden/booth-1200x1200.jpg` | BOOTH, Japanse kop 「あなたのアバターを可動フィギュアに」 (betekenis: "maak van je avatar een beweegbare figuur") |
| `beelden/geposeerd.json` | wat de add-on meldde en wat er gezet is (GEZIEN) |

Galerij: titel "Your avatar, in a real pose." met: Figure from rig cuts your VRoid avatar into parts with working joints. Bend the knee, bend the elbow, turn the head.
Onderschrift op beide: "Free VRoid sample avatar (CC0). Rendered in Blender with the add-on's own joints."

## Hoe gemaakt (alles echt, GEZIEN)
- Avatar: AvatarSample_D van VRoid, CC0, [opengameart.org/sites/default/files/avatarsample_d_0.zip](https://opengameart.org/sites/default/files/avatarsample_d_0.zip). Geen AI-beeld.
- Figuur: de echte knop Figure from rig van Click Joints Pro **1.2.14** uit main (`PRO_VERSIE=1.2.14 bash e2e/maak_zip.sh betaald`), glTF-import Bone Dir Temperance, 300 mm, in GitHub Actions (`.github/workflows/pro-avatar-geposeerd.yml`, run 47421354015, release pro-avatar-geposeerd-1 met .blend en log). Uitslag: 7 gewrichten (ellebogen en knieën scharnier 0 tot 135 graden, schouders en nek kogel ±20 graden), 8 delen, alle waterdicht; heupen overgeslagen met de reden van Pro.
- Pose met de Bend-schuif en de kogels van de add-on, binnen het bereik dat Pro meldt: linkerknie 120 graden naar achteren, linkerelleboog 130, rechterelleboog 90, rechterknie 15 (eindstop 135); schouders 20 en nek 20 graden (kogel ±20). Geen heupbeweging.
- Kleur: elk punt van de figuur krijgt de kleur van de avatar op die plek (textuur uitgelezen); ogen per laag (iris, oogwit, glans, lijn), zelfde aanpak als de Regisseur (#864). Waar Make watertight de rok weghaalde, krijgt de figuur de kleur van de rok; de vorm is die van Pro. Vlakken die de add-on bij een gewricht maakte zijn goud.
- Render lokaal, Blender 5.3.0 (pip bpy), Cycles 64 samples, 1800x1320: `python3 bron/geposeerd_render.py -- <pro-zip> avatar_d_300.blend <uit> 64 100` met `AV_HOEK=238 AV_AFSTAND=230 AV_KEER=0` en de pose hierboven als `AV_SCHARNIER` en `AV_KOGEL`. Opmaak: `python3 bron/geposeerd_opmaak.py <uit>/avatar.png <uit>/avatar.json <fontmap> /usr/share/fonts/opentype/noto ontwerp/click-joints/bron/icoon.svg beelden` (Bricolage Grotesque, Inter, Noto Sans CJK JP; alle OFL). Render, geen foto van een print.

Blinde test: `organisatie/blindtest/sets/click-joints-pro-avatar-geposeerd.json` en `click-joints-pro-avatar-booth.json`, tegen JointLab, NB Figure Joints en Cut Flex.
