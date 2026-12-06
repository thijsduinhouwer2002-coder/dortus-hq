# Avatar als geposeerde figuur (#876, Beeldmaker, vr 4 dec 2026)

Vervolg op het hoofdbeeld (#867, figuur uit elkaar in T-houding). Hier staat de figuur echt in een pose: dat bewijst "poseable" in één oogopslag.

## Beelden
| Bestand | Wat |
|---|---|
| `beelden/geposeerd-1920x1080.jpg` | galerij (Gumroad, Superhive, dortus.com/avatar/) |
| `beelden/booth-1200x1200.jpg` | BOOTH, Japanse kop 「あなたのアバターを可動フィギュアに」 (betekenis: "maak van je avatar een beweegbare figuur") |
| `beelden/vierkant-en-1200x1200.jpg` | Jinxxy (en elke Engelse winkel met vierkant hoofdbeeld), #978: als BOOTH maar kop "Your avatar, in a real pose.", onderschriften "VRoid avatar" / "The figure Pro makes (posed)", alleen de Engelse regel onderaan |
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

## Ronde 2 na keuring #888 (vr 4 dec 23:50, Beeldmaker)
- **Kleur:** de figuur was bleek omdat de textuur als sRGB werd uitgelezen en als lineaire kleur werd gezet. Nu omgezet (`AV_LIN=1`, standaard): vest donkerblauw, huid en ogen zoals de avatar. Vorm en facetten precies zoals Pro ze maakt.
- **Pose:** beide ellebogen 130 graden (eindstop 135,23 en 135,35), linkerknie 120 naar achteren, rechterknie 0 (staand been recht: geen kier meer, de gouden ring leest als gewricht), schouders 20 omlaag, nek 15 de andere kant op (het goud bij de nek leest nu als kraag in plaats van een klodder). GEZIEN in `beelden/geposeerd.json`.
- Render lokaal, Blender 5.3.0 (pip bpy), Cycles 96 samples, 1800x1320, .blend uit release pro-avatar-geposeerd-1: `AV_AFSTAND=230 AV_HOEK=228 AV_HV=16 AV_SCHARNIER='{"Left knee": 120, "Left elbow": 130, "Right elbow": 130, "Right knee": 0}' AV_KOGEL='{"Left shoulder": [20, [0, 0, -1]], "Right shoulder": [20, [0, 0, -1]], "Neck": [15, [1, 0, 0]]}' python3 bron/geposeerd_render.py -- <pro-zip 1.2.14> avatar_d_300.blend <uit> 96 100`.
- BOOTH: onderschrift nu ook in het Japans (voorstel Daan): 「無料のVRoidサンプルアバター（CC0）。アドオンの関節を使いBlenderでレンダリング」.

## Engels vierkant voor Jinxxy (#978, zo 6 dec, Beeldmaker)
- Nieuwe functie `vierkant_en()` in `bron/geposeerd_opmaak.py`; zelfde opmaak als `booth()`, Engelse tekst.
- Zelfde render: lokaal opnieuw gedraaid met de instellingen van ronde 2 (Blender 5.3.0 pip bpy, .blend uit release pro-avatar-geposeerd-1, zip `PRO_VERSIE=1.2.14 bash e2e/maak_zip.sh betaald`). De json is gelijk aan `beelden/geposeerd.json` en de opmaak geeft `booth-1200x1200.jpg` en `geposeerd-1920x1080.jpg` pixel voor pixel terug (verschil 0, GEZIEN).
- Blinde test: `organisatie/blindtest/sets/click-joints-pro-avatar-jinxxy.json` (rol: Engelstalige VRChat-speler op Jinxxy), zelfde drie concurrenten.
