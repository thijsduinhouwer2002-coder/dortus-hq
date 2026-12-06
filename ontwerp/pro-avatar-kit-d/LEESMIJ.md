# Beeld gratis printkit AvatarSample_D (#983, Beeldmaker, zo 6 dec 2026)

Voor de lokker van de avatar-lijn (gratis kit) en de mails. Vervangt de grijze viewport-render (keuring Daan #982).

## Beelden
| Bestand | Wat |
|---|---|
| `beelden/kit-d-1920x1080.jpg` | galerij en mails: rechts groot de geposeerde figuur, ernaast kleiner de 10 delen uit elkaar |
| `beelden/kit-d-1200x1200.jpg` | vierkant (Printables, Gumroad, BOOTH-achtig), zelfde render |
| `beelden/kit-d.json` | wat de add-on meldde en wat er gezet is (GEZIEN) |

Titel: "Free print kit: a poseable figure." Regel: "A VRoid sample avatar, cut into STL parts with joints by Click Joints Pro."
Op het beeld verder alleen: "10 parts, 9 joints, 30 cm", "Hinges: elbows, knees and hips", "Ball joints: neck and shoulders" en de bronregel "Free VRoid sample avatar from opengameart (CC0, early VRoid Studio alpha). Rendered in Blender." Niet: geprint, klikt, "the sample avatar from VRoid Studio" (#891).

## Hoe gemaakt (alles echt, GEZIEN)
- Avatar: AvatarSample_D, CC0 volgens [opengameart](https://opengameart.org/content/vroid-studio-cc0-models) (zip `avatarsample_d_0.zip`). Geen AI-beeld.
- Kit: Pro uit main na dc51d0e (`bash producten/blender-gewrichten/e2e/maak_zip.sh betaald`), Blender 5.3.0 (pip bpy), `bron/kit_blend.py` doet precies `levering/maak_kit.py` (Temperance, Make watertight, Figure from rig, 30 cm) en bewaart het .blend. Uitslag: 9 gewrichten (ellebogen en knieën scharnier 0 tot 135 graden, heupen scharnier 0 tot 60, nek en schouders kogel ±20), 10 delen, open: geen.
- Render: `bron/render_kit.py`, Cycles 96 samples, 1600x1100, kleur per punt van de avatar en goud waar de add-on een gewricht maakte (code van #876). Links: Exploded view van de add-on keer 1,25. Rechts: pose met de Bend-schuif en de kogels van de add-on, binnen het bereik: rechterheup 55 (stop 60), rechterknie 110 (stop 135), linkerelleboog 120, rechterelleboog 80 (stop 135), schouders 20 omlaag, nek 15; figuur 40 graden gedraaid.
  `AV_UIT=1.25 AV_AFSTAND=290 AV_HOEK=195 AV_DRAAI=40 AV_SCHARNIER='{"Right hip": 55, "Right knee": 110, "Left elbow": 120, "Right elbow": 80}' python3 bron/render_kit.py -- <pro-zip> kit_d.blend <uit> 96 100`
- Opmaak: `python3 bron/opmaak_kit.py <uit>/kit.png <uit>/kit.json BricolageGrotesque-Bold.ttf /usr/share/fonts/opentype/inter ../click-joints/bron/icoon.svg beelden` (Bricolage Grotesque en Inter, OFL). Render, geen foto van een print.

Blinde test: `organisatie/blindtest/sets/click-joints-kit-d-printables.json`, tegen drie gratis poseerbare figuren op Printables (Dummy 13 Joints+, multi joints for Dummy 13 and Lucky 13, Wider Hinged Hip Joints for Dummy 13). Printables zelf gaf hier 403 (zoeken niet gelukt), daarom de drie figuurbeelden die al in onze sets stonden.

## Ronde 2 (zo 6 dec, na keuring Lotte #985 "Kan")
Geposeerde figuur nu groot vooraan (ongeveer 80% van de beeldhoogte), de delen uit elkaar kleiner ernaast en iets verder uit elkaar (1,5 in plaats van 1,25, zodat de nekkogel los van het hoofd staat). Twee aparte renders met `AV_ALLEEN=figuur` (1100x1400) en `AV_ALLEEN=uit` (1400x1200), zelfde kit (opnieuw gemaakt, 9 gewrichten, 10 delen, open geen, GEZIEN), zelfde pose en bereik. Opmaak: `python3 bron/opmaak_kit.py <rendermap> <rendermap>/kit_figuur.json ...` (verder als boven). Pose binnen het bereik gelaten: de schouders zijn kogels van ±20 graden, dus armen langs het lijf kan niet zonder te beloven wat de kit niet doet.

## Japans vierkant voor BOOTH (#995, zo 6 dec)
`beelden/kit-d-ja-1200x1200.jpg`: het gekeurde Engelse vierkant als basis (zelfde render, pixel voor pixel), Engelse tekstvlakken overgeschilderd met dezelfde achtergrond, Japanse tekst in Noto Sans CJK JP (OFL). Maken: `python3 bron/opmaak_kit_ja.py beelden/kit-d-1200x1200.jpg ../click-joints/bron/icoon.svg beelden/kit-d-ja-1200x1200.jpg`.
Tekst alleen uit de goedgekeurde BOOTH-titel en -tekst (`producten/blender-gewrichten/winkel/plak-gratis-avatarkit.md` deel 3): 無料・CC0 / 可動フィギュア STL / 10パーツ・9関節・30cm / ひじ・ひざ・股関節：ヒンジ / 首・肩：ボールジョイント / onderschriften 10パーツ en 可動フィギュア / bronregel 元データ：opengameart の無料VRoidサンプルアバター（CC0、初期のVRoid Studioアルファ版）. Eén nieuwe zin: 「Blenderでレンダリングした画像です。」 (= "Rendered in Blender."). Blinde test: `organisatie/blindtest/sets/click-joints-kit-d-booth-ja.json`.

Ronde 2 (#995, na blinde test plek 3,0): kop 「VRoidサンプルアバター / 可動フィギュア STL」 en de pillen 無料・CC0 en 10パーツ・9関節・30cm, alles uit de BOOTH-titel. Maken: zelfde opdracht met `kort` (hoofdbeeld) of `vol` (met de twee gewrichtpillen, `beelden/proef/kit-d-ja-vol-1200x1200.jpg`, alleen voor de blinde test).
