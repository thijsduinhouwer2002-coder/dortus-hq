# Hoofdbeeld avatar naar beweegbare figuur (#867, Beeldmaker, 4 dec 2026)

Voor dortus.com/avatar/ (plakkaart `producten/blender-gewrichten/winkel/plak-avatar-pagina.md`) en als eerste beeld van posts over de avatar-lijn.

## Beelden
| Bestand | Wat |
|---|---|
| `beelden/avatar-1920x1080.jpg` | pagina en Gumroad |
| `beelden/avatar-2400x1200.jpg` | Superhive, zelfde inhoud breder |
| `beelden/avatar.json` | wat de add-on meldde: 8 delen, 7 gewrichten (ellebogen, knieën, schouders, nek), heupen overgeslagen met de reden van Pro (GEZIEN) |

Titel "Your avatar, as a poseable figure." met: Figure from rig reads your VRoid avatar's rig and cuts it into 8 printable parts with 7 joints.

## Hoe gemaakt (alles echt)
- Avatar: AvatarSample_D van VRoid, [opengameart.org/sites/default/files/avatarsample_d_0.zip](https://opengameart.org/sites/default/files/avatarsample_d_0.zip), CC0 op OpenGameArt; de VRM-gegevens zelf zeggen ook: iedereen, commercieel gebruik en bewerken toegestaan, naam noemen niet nodig. Geen AI-beeld.
- Figuur: de echte knop Figure from rig van Click Joints Pro (zip 1.2.12 uit main), glTF-import met Bone Dir Temperance, 300 mm, script `producten/blender-gewrichten/proeven/vroid/proef_vroid.py`, in GitHub Actions (`.github/workflows/pro-avatar-figuur.yml`, release pro-avatar-figuur-1 met .blend en log). Zelfde uitkomst als de proef: 7 gewrichten, 8 delen, alle waterdicht.
- Alleen voor het beeld: de figuur staat in de Exploded view van de add-on zelf (keer 1), nek 8 graden met de kogel van de add-on. Kleur: elk punt van de figuur krijgt de kleur van de avatar op het dichtstbijzijnde punt (textuur uitgelezen); waar Make watertight de rok weghaalde, krijgt de figuur de kleur van de rok (alleen verf, de vorm is die van Pro: de rok zelf is weg). Vlakken die de add-on bij een gewricht maakte zijn goud.
- Render: Blender 5.3.0 lokaal (pip bpy), Cycles 96 samples: `python3 bron/avatar_render.py -- <pro-zip> avatar_d_300.blend <uit> 96 100` met `AV_HOEK=205 AV_KEER=1.0 AV_SCHARNIER='{}' AV_KOGEL='{"Neck": [8, [1, 0, 0]]}'`. Opmaak: `python3 bron/avatar_opmaak.py <uit>/avatar.png <uit>/avatar.json <fontmap> ontwerp/click-joints/bron/icoon.svg beelden` (Bricolage Grotesque en Inter, OFL). Render, geen foto van een print.

## Waarom niet geposeerd (gezien, voor Bram)
Met de Bend-schuif van de add-on buigt de linkerknie op deze avatar naar voren in plaats van naar achteren (render met knie 75 graden, camera aan de voorkant). Vermoedelijk (GOK) ook de ellebogen naar achteren: VRoid kijkt naar +Y, Pro gaat uit van -Y als voorkant (buigkant 0, -1, 0 in de .blend). Daarom toont dit beeld de figuur uit elkaar, niet gebogen. Gemeld aan Bram (#859).

Blinde test: `organisatie/blindtest/sets/click-joints-pro-avatar-hoofdbeeld.json` tegen JointLab, NB Figure Joints en Cut Flex.

## Uitslag ronde 1 (4 dec ±19:05 NL)
`organisatie/blindtest/uitslag/click-joints-pro-avatar-hoofdbeeld-2026-12-04-1904.md`, rechter gemini-3.5-flash: **GESLAAGD**, plek 1,0 in beide rondes ("explicitly targets VRoid avatars"). Wens van Gemini: close-ups van de gewrichten; foto's van echte prints doen we niet (regel 5).
