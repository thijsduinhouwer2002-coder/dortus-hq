# Regisseur 67: Pro-Short "Your VRoid avatar as a poseable figure?" (#864, vr 4 dec 2026), CONCEPT, NIET VOOR KEURING

Issue #864 (hoofdlijn Thijs 4 dec): van VRoid-avatar naar beweegbare printfiguur. Avatar AvatarSample_D (CC0, https://opengameart.org/sites/default/files/avatarsample_d_0.zip, `.vrm` hernoemd naar `.glb`, niet in de repo).

## Waarom nog niet naar Daan
**De knieën van een VRoid-avatar buigen in Pro naar voren** (GEZIEN in twee echte opnames, 4 dec ±18:30 en ±18:45). Ook nadat de avatar 180 graden gedraaid is (kijkt dan naar -Y, zoals Blenders vooraanzicht). Oorzaak (GOK): knie zonder grens uit de rig neemt de buigkant uit de rol van het bot, en die is bij Bone Dir Temperance willekeurig. Gemeld aan Bram in issue #872 (4 dec ±18:50). Een Short die laat zien dat het werkt terwijl een koper met dezelfde avatar knieën naar voren krijgt, is niet eerlijk. Dus: dit concept wacht op die reparatie in een uitgebrachte Pro.

Om de rest van de film nu al goed te krijgen zet de lader tijdelijk een kniegrens 0 tot 135 graden in de rig (`CJ_VROID_KNIEGRENS=1`, Limit Rotation, lokaal X). Pro leest die (grens_x) en buigt dan naar achter; in de lijst staat dan "Left knee · Hinge · 0–135° · from rig". Na de reparatie: opnieuw opnemen met `CJ_VROID_KNIEGRENS=0`, verder alles gelijk.

## Opname (GEZIEN)
Echte Blender 5.3.0 met interface onder Xvfb 1080x1920, echte muis (xdotool), beeld voor beeld op 1/30 s (`regisseur-30b/proces8.py`), Click Joints Pro van main.
- `neem_op.sh`: CJ_FIGUUR=vroid (nieuw: `studio/figuur_vroid.py`, haakje in `studio/figuur_laden.py`): glTF-import Bone Dir Temperance, 180 graden om Z, alles 300 mm hoog, één mesh, Make watertight van Pro (open randen 15091 naar 0), rig als Armature-modifier. Kleuren na Figure from rig per dichtstbijzijnd vlak van de mesh van vóór Make watertight (huid, haar, wit shirt, donkere schoenen).
- Nieuw in `regisseur-30b/verloop8.py` (standaard ongewijzigd): CJ_MIDDEN_Z, CJ_ZICHT, CJ8_KLIK_MEDIAAN (klikpunt op het onderbeen = mediaan van de punten boven de voet), tak "vroid" voor de kleuren. Nieuwe pose "avatar" in `regisseur-29/poses7.py`.
- Uitslag Figure from rig: 6 gewrichten (ellebogen, knieën, schouders), 7 delen; nek en heupen overgeslagen. De rok valt weg bij Make watertight (dunne stof).
- Eerdere opnames: 1 (kijkt naar +Y, knie naar voren), 2 (gedraaid, knie nog naar voren), 3 en 4 (kniegrens, maar de echte klik op het rechteronderbeen raakte het linkerbeen dat ervoor staat; vangnet 'onderbeen'), 5 met de linkerknie.

## Montage
`python3 montage67.py <opnamemap> 623.mp3 uit.mp4 ../regisseur-62/eindbeeld62.jpg` met `plan67.json` (muziek https://assets.mixkit.co/music/623/623.mp3 met curl). Vorm van de best lopende Pro-Shorts (±20 s, muziek, geen stem). Stukken: hook met de gekleurde avatar in pose, echte klik Figure from rig, Exploded view, lijst met de 6 gewrichten, knie tot de stop en rood voorbij, kleur en pose, Fit test-zin, eindbeeld $19 met dortus.com/yt.

## Nog te doen voor keuring
1. Pro buigt de knie zonder grens naar achter, uitgebracht (Bram).
2. Opnieuw opnemen zonder kniegrens; lijst en kniestuk zelf bekijken.
3. Exploded view gaat bij deze avatar maar een paar mm uit elkaar: een langere of andere hoek kiezen, of het stuk korter.
4. Eindbeeld: het gekeurde beeld noemt Neck ball en Hip ball; bij deze avatar zijn die er niet. Eigen eindbeeld met de avatar (labels Shoulder ball, Elbow hinge, Knee hinge).
5. Eerste beeld door de blinde test.
6. Issue vroeg 30 tot 45 s met de stem van Max: voorleestekst pas leveren als de beelden vastliggen, anders neemt de hoofdchat twee keer op.

## Eigen controle concept (opname 5, GEZIEN)
Film `/tmp/concept67.mp4` (niet in de repo): 21,20 s, 636 beelden 30/1, 0 stappen buiten 1/30 s, geluid_check GOED (-13,4 dB, piek -1,5 dB), vangnet leeg (alle kliks echt: Figure from rig, Exploded view aan en uit, linkeronderbeen, Bend-schuif tot 134,9 graden en rood tot 150 met 7 vlakken). 16 beelden zelf bekeken, eerste groot (`eerste-beeld-concept.jpg`).
Oordeel: nog niet aanbieden. Zou iemand die scrolt stoppen? Nee:
7. Eerste beeld staat van achteren (avatar met de rug naar de kijker): hook-moment kiezen waar haar gezicht te zien is, of de laatste draai korter.
8. Lichte strepen over benen en shirt (randen van de lage-polymesh in solid met cavity): cavity uit voor de vroid-tak of smooth shading op de delen.
9. Kniestuk: het label "Left knee 0–135°" valt over de rode pil "+15° past limit": weergave iets anders schuiven (CJ_PAN) of inzoomen zodat beide heel zijn.
10. Pose: armen staan nog bijna in T-houding (schouders mogen maar ±20 graden); elleboog duidelijker buigen.
