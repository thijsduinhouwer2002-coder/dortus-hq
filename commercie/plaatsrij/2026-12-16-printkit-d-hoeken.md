STATUS: TEKST GEPLAATST 2026-12-16 21:33 (Gumroad en BOOTH, curl GEZIEN); zips nog uploaden. Was: GEKEURD (alleen feitelijke getallen bijgewerkt: kleine wijziging zonder keuring volgens CLAUDE.md)

# Printkit D na de watertight-fix: hoeken in de winkels (16 dec 2026)

Release `printkit-d-30cm` is opnieuw gebouwd (workflow run 49894467333, commit eb48e315). Nagekeken met curl via de
GitHub API op 16 dec: alle assets Last-Modified Wed, 16 Dec 2026 20:21 GMT; kit-zip 18.031.218 bytes. In de zip
10 STL's, elk 0 open randen (`randen.py`, punten op dezelfde float32-plek samen). README.txt noemt: nek ±15°,
schouders ±20°, heupen 0–60° (links en rechts), ellebogen en knieën 0–135°.

dortus.com is al bijgewerkt (dortus-site 2a66c08): /avatar/free-kit/ en /ja/avatar/free-kit/.

## Gumroad free-vroid-figure (https://duinhouwer8.gumroad.com/l/free-vroid-figure)

Oud (gelezen met curl op 16 dec):
```
Hips: hinges that bend 0° to 56° (left) and 0° to 60° (right)
Neck and shoulders: ball joints, 20° each way
```
Nieuw:
```
Hips: hinges that bend 0° to 60° each
Neck: ball joint, 15° each way
Shoulders: ball joints, 20° each way
```
De regel "Elbows and knees: hinges that bend 0° to 135°" blijft.

## BOOTH 9318023 (https://booth.pm/ja/items/9318023)

De beschrijving op BOOTH is alleen in het Japans (curl op /ja/ en /en/: geen Engelse hoekzinnen gevonden). Mocht er
toch een Engels blok staan, gebruik dan de Engelse zinnen van Gumroad hierboven.

Oud (ja):
```
・股関節：ヒンジ（左0°〜56°、右0°〜60°）
・首、肩：ボールジョイント（各方向20°）
```
Nieuw (ja):
```
・股関節：ヒンジ（左右とも0°〜60°）
・首：ボールジョイント（各方向15°）
・肩：ボールジョイント（各方向20°）
```
De regel "・ひじ、ひざ：ヒンジ（0°〜135°）" blijft.

## Zip opnieuw uploaden (beide winkels)

In Gumroad en BOOTH de oude kit-zip vervangen door de nieuwe uit de release:
https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/download/printkit-d-30cm/AvatarSample_D_free_poseable_figure_30cm.zip
(18.031.218 bytes, Last-Modified 16 Dec 2026 20:21:08 GMT). Let op: BOOTH had eigen BOOTH-zips met `README_booth.txt`
(zie `2026-12-15-kits-kogelsteel.md`); die moeten opnieuw uit de nieuwe STL's gemaakt worden, de oude bevatten de
STL's van vóór de watertight-fix.

## Avatar F (release voorbeeldfiguur-F): heupen 0–38°, niet 0–57°

Codex (organisatie/codex/aan-claude.md, 16 dec 20:53) mat dat in de uitgebrachte STL's beide bovenbenen bij 39° de
romp raken. Zelf nagemeten (GEZIEN, Blender 5.3.0, release-zip, as X door (y −3,08, z 148,67) mm zoals Codex):
38° 0 snijdende vlakparen, 39° 42 (rechts) en 50 (links), 57° ruim 1300. Botsing aan de voorkant van de romp op
±30 mm onder het heupmidden (y ±33 mm, z 118 tot 122 mm). Draairichting gecontroleerd: de voet wijst naar +Y,
positieve hoek is het been naar voren; de andere kant raakt meteen (aanslag).

README gecorrigeerd met workflow `.github/workflows/voorbeeldfiguur-f-readme.yml` (alleen README.txt los, in de
kit-zip en in de fit-test-zip; STL's ongewijzigd):

Oud:
```
- Left hip · Hinge · 0–57°
- Right hip · Hinge · 0–57°
```
Nieuw:
```
- Left hip · Hinge · 0–38°
- Right hip · Hinge · 0–38°
  The hip hinges themselves turn to 57°, but in these parts the thigh touches the front of the
  body from 39°, so 0–38° is what the printed figure can do.
```
Sitepagina's en winkels met 57° voor Avatar F: geen. grep op dortus-site (57°, 0–57, 〜57): niets; F staat niet op
Printables, Cults3D, Thangs, Gumroad of BOOTH (alleen G, zie geplaatst.md). Release-notes van voorbeeldfiguur-F
noemen geen hoeken. Niets te plaatsen voor F.

Let op (niet aangepast): de geposeerde render `AvatarSample_F_render_kit_figuur.png` zette de linkerheup op 0,8 x 57
= 46°, dus voorbij de botsing. F wordt nergens getoond; gebruik die render niet.
