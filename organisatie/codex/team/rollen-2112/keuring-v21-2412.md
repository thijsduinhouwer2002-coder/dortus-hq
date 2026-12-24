# Keuring V21 · gids na een ja (V20) en Japanse hulppagina (V19) · do 24 dec 2026
**V20: gids NEE zoals hij er staat (7), JA (8) met de zinnen hieronder en na een geslaagde proef in Blender. V19: JA (8), een zin eerst wisselen.** GEZIEN = zelf gelezen in code, patch of live pagina. Geen Blender of Chrome gebruikt.

## 1. De gids van acht stappen (V20)
Klopt met de Pro-code: "Rig found", Figure from rig, "9 joints" (in het paneel Figure joints), Exploded view staat vanzelf aan, Bend buigt alleen de gekozen knie, STL is de standaard. De getallen 8, 6, 3, 3, 2 en 0 staan zo op de site. De proef was om 12:27 nog niet gedraaid. Moet:
- **Stap 3**, wie de opties niet ziet loopt vast. Na "set Bone Dir to Temperance": `No options on the right? Click the gear at the top right of that window.`
- **Stap 5**, VRoid heeft een los gezicht en haar. `Click the body, press N` wordt `Click the body (a leg, for example, not the face or hair), keep the mouse over the 3D view and press N`. En `Let it work.` wordt `Let it work. If Windows asks, choose to wait. A slower PC can take ten minutes or more.` (de site zegt ook tien minuten of meer)
- **Stap 6**, twee plekken: `and "9 joints" in the panel` wordt `and, further down in the panel under Figure joints, "9 joints"`.
- **Stap 7**, `under "Fit and export"` wordt `further down under "3 Fit and export"`.
- **Stap 8**, wie net boog, verwacht een gebogen print. Achteraan: `The bend is only on your screen: the files are saved in the original pose.`
- **Eigen personage**, 0.1857 geldt alleen voor dit figuur. Voor "Your own VRoid character next?": `For your own character, step 4 needs another number: 0.3 divided by its height in meters. To see the height, click the body, press N and look at Dimensions Z in the Item tab.`

Kan: bij stap 2 `Then close that window.` Bij soort 4 en 5 hoort de zin over Studio uit v8 in het antwoord.

## 2. De twee antwoorden (V20)
- **"What do you charge": NEE, 7. JA, 8**, als het enige wat we wel bieden erin staat. Na "I can't offer you a fee.": `What you can get is a share: 40% of each Gumroad sale through your own link, after fees.`
- **"Does it work on my character": JA, 8.** 79 van 90 staat live. Kan: `I'll tell you honestly what I expect` wordt `I'll tell you what I expect`.
- Stappen voor de hoofdchat (V20, punt 5): goed.

## 3. Japanse hulppagina en broekuitleg (V19): JA, 8
De patch past op de live bestanden (met curl opgehaald, `git apply --check` goed); op de map `dortus-site` op de HP past hij niet, die loopt achter. Stappen, waarschuwingen en cijfers zijn gelijk aan de Engelse pagina, zelfde opbouw en scripts. Het Japans leest natuurlijk; niet door een moedertaalspreker gelezen. Moet:
- `/ja/click-joints/vroid/`, stap 1: de zin geldt alleen voor Pro en belooft nu te veel. `ズボンの場合は、関節を入れる前に<a href="#legs">Blenderで脚を少し開いて</a>ください。` wordt `ズボンの場合は、Pro を使う前に<a href="#legs">Blenderで脚を少し開く</a>と、ひざと股関節にも関節が入ることがあります。`

Na plaatsen een keer bekijken op telefoonbreedte: niemand zag hem nog in een browser. De regel voor 29 dec klopt met wat 0.1.15 verandert.
**Real Sound: JA, 8**, met V19's vier wijzigingen, zodra de pagina live is. Uiterlijk ma 28 dec, anders vanaf 5 jan: rond de jaarwisseling leest daar niemand (GOK).
