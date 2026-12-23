# D15 · Keuring van twee films en muziekkeuze · wo 23 dec 2026 · niets geplaatst
**Uitslag.** Film A: AANGEPAST, teksten hieronder definitief. Bone Heat: AANGEPAST, het slot is nieuw. Muziek: YouTube Audio Library, filter "Attribution not required".
**Getoetst aan:** code in de zips van gratis 0.1.14 en Pro 1.2.30, de opnamelogs, de json's van M27, dortus.com en Gumroad (curl). **Niet gezien:** beide films (film A bestaat nog niet, de proef van Bone Heat is nog niet compleet). Geen moedertaalspreker las mee.

## 1. Film A: wat er mis was
| D14 | Oordeel | Bewijs |
|---|---|---|
| Installeren en de toets N ontbraken | **Fout voor een beginner:** hij kan bij 0:30 niet beginnen | nu op 0:23 en 1:58 |
| "Print a fit test before you cut" | **Liep dood:** nergens stond hoe je hem opslaat of wat je met de uitkomst doet | Export STL slaat alleen zichtbare gewrichtsdelen op, dus voor de klik alleen de test (`exporteer.py`); site noemt opening en ball |
| "Repeat this for each ball joint" (alles gratis) | Half: na de klik is niets geselecteerd, je moet eerst het volgende deel aanklikken. Pin is geen vervanger van een scharnier | `gewricht.py` |
| Grootte alleen "22 cm" | Een model van 1,7 m loopt vast zonder Convert to mm | `paneel.py`: 5 tot 500 mm |
| Los gewricht met de cursor | De knoppen ontbraken: Shoulder, Elbow, Hip, Knee, Ankle, Neck | `figuur.py` |
| Na Ctrl+Z (4:40) toch weer alle gewrichten (5:00) | Sprong die niemand snapt | nu "Back to the finished robot" |
| 9 gewrichten, 10 delen, 10 minuten, kogels en scharnieren, gratis 1 minuut | **Klopt** (GEZIEN: 600,0 s; 5 kogels, 4 scharnieren, niets overgeslagen; gratis 54 s) | `renders/6-vol.log`, `figuren/robot-f3.log` |
| Good fit, Bend, rood, Exploded view, STL in mm | **Klopt** | `passing.py`, `eigenschappen.py` |

## 2. Film A: definitief (4:55 in plaats van 6:20)
**Titel:** `How to Make an Articulated Action Figure in Blender for 3D Printing` (67 tekens; die van D14 had er 86, "3D Printing" viel achteraan)
Een / is een nieuwe regel. Beeld zoals D14, behalve waar het erbij staat. "3D render" bij elke render.

| Tijd | Tekst in beeld |
|---|---|
| 0:00 | Your own character, as a figure you can pose. |
| 0:05 | 10 parts, 9 joints, ready to export for a 3D printer. |
| 0:10 | First, one free ball joint. / Then the whole figure with our paid add-on. |
| 0:15 | Shoulders, hips and neck turn: ball joints. / Elbows and knees bend: hinges. |
| 0:23 | Free add-on: Edit > Preferences > Get Extensions. / Search for Click Joints and install it. |
| 0:31 | Press N and open the Click Joints tab. |
| 0:36 | Select your model and click Check mesh. / Not watertight? Click Make watertight. |
| 0:44 | Size warning in the panel? Click Convert to mm. (model met de melding tonen) |
| 0:50 | Start at about 30 cm tall. Our robot has thick arms, / so 22 cm was enough. (N, Item, Dimensions) |
| 1:00 | File > Save Copy first. / Then Shift + right click on the upper arm. |
| 1:08 | Keep Ball and Auto on. Click Place joint. |
| 1:13 | It cuts a ball and a socket. / Waiting time cut: about a minute here. |
| 1:20 | Green is a good fit, yellow is tight. / Red is too thin: nothing gets cut. |
| 1:28 | Exploded view only moves the parts on screen. / The export keeps them in place. |
| 1:36 | Drag Bend to test it. Red means the parts collide. |
| 1:42 | You can do a whole figure for free, ball by ball: / click the next part and repeat. |
| 1:50 | Click Joints Pro is our paid add-on. / It reads the bones (the rig) inside your character. |
| 1:58 | Install the zip: Get Extensions, arrow at the top right, / Install from Disk. Don't unzip it. |
| 2:07 | Pro turns the free version off and includes all of it. |
| 2:13 | Every printer is different, so make a fit test first: / Fit test: ball opening and Fit test: ball. |
| 2:22 | Click Export STL and print them. Set Opening and / Clearance to the numbers that fit best. |
| 2:31 | Then hide both Fit test collections with the eye icon. |
| 2:37 | Click your character, then Figure from rig. |
| 2:42 | One click, 10 minutes here. Blender can look frozen: / let it work. Waiting time cut. |
| 2:50 | 9 joints on this robot. Yours may get fewer, / so check every one. |
| 2:58 | Ball joints at the neck, shoulders and hips. / Hinges at the elbows and knees, with a built-in stop. |
| 3:15 | Click a part and drag Bend. / The panel shows how far each joint goes. |
| 3:27 | Red means parts touch. Look at the shape yourself, too. |
| 3:38 | A joint missing, or no rig? Put the 3D cursor there / and click Shoulder, Elbow, Hip, Knee, Ankle or Neck. |
| 3:55 | Back to the finished robot. Check every joint, / even if you see no warning. |
| 4:05 | Pick an empty folder and click Export STL. / 10 parts, 10 files, in millimeters. |
| 4:15 | Print one joint first. Then the rest. |
| 4:21 | Which character would you turn into a figure? (tot 4:55, laatste 20 s ruimte voor eindscherm) |

**Hoofdstukken:** 0:00 Your own action figure · 0:23 Install and check your model · 1:00 Free: your first ball joint · 1:50 Pro: joints from your rig · 3:15 Test how far it bends · 3:55 Check and export STL
**Beschrijving:** die van D14, met deze vervangingen:
- Regel 1: `Make an articulated action figure from your own character in Blender, with ball joints and hinges for 3D printing. Click Joints Pro: [zelfde link]`
- Slot: `Recorded in Blender 5.3 with Click Joints 0.1.14 (free) and Pro 1.2.30, waiting time cut. The robot is our own model. The opening and ending are 3D renders with colors painted on, not photos of a print. Results vary by model: some joints may be skipped, and hips can get a hinge where no ball fits. Check every joint before you print, even if you see no warning. Blender 4.2 or newer; for Pro we recommend 4.5 or newer. Personal is for your own figures. Want to sell prints or STLs? That needs Studio.`
**Vastgezette reactie:** goed zoals D14. **Miniatuur:** "MAKE IT MOVE" leest op een Blenderkanaal als animatie; neem **"MAKE IT POSEABLE"**. De lege helft links is groot genoeg (GEZIEN, `1.png`). **Spaanse titel, concept:** `Cómo hacer una figura de acción articulada en Blender para impresión 3D`, pas na controle door iemand die Spaans spreekt.
**Kan een beginner het volgen?** Ja, met een model dat al een rig en de goede maat heeft. Schalen en een rig maken zitten er niet in. Eerst proberen: 0:23 (zoeken in een schoon profiel; Blender kan eerst om internettoegang vragen) en 2:13 tot 2:31.

## 3. Bone Heat: wat de meting wel en niet zegt
GEZIEN, een houding (arm 65, dij 40, knie 80 graden). Getal = punten die meer dan 2% van de hoogte verkeerd staan, per 100 die horen te bewegen:
| Model | Fix 1 | Click Bind 0.2.4 | Let op |
|---|---|---|---|
| VRoid D | 19 (melding weg, 417 delen) | 13 | klein verschil; allebei nog schilderwerk |
| VRoid F | 18, **melding blijft**, 39 punten leeg | 14, 0 leeg | fix 1 helpt dus niet altijd |
| **KayKit Knight** | **73**, melding weg | **0** | hier zie je waarvoor je betaalt |

Wel zeggen: een knop, niets splitsen of weer samenvoegen, op deze modellen minder foute punten. **Niet zeggen:** "beter dan gratis" zonder meer. Fix 3 is niet gemeten, en op beul, Seed-san en Xbot was gratis beter (tussenstand 19 modellen: 13 winst, 3 gelijk, 3 verlies). **Voor film B van D14:** Automatic Weights op Knight geeft de fout, 1.147 punten leeg en 38 per 100 fout; slot 1 wordt dus "Look at the hand and the tunic.", mits te zien.

## 4. Bone Heat: definitieve teksten
Alles voor "One button" is goed. Twee kleine verbeteringen: `Copy: With Automatic Weights.` wordt `Bind the copy: With Automatic Weights.` en `Original: With Empty Groups.` wordt `Bind the original: With Empty Groups.` Titel goed.
**Vervang in `lang_bind_knippen.json` de blokken vanaf hoofdstuk "One button"** (knippen blijven, tenzij genoemd; `duur` wordt 365.5):
```
1 (14.0) ["A VRoid avatar, its own weights removed first.\nAutomatic Weights failed here too.", 6.4],
         True:  "Fix 1 clears the warning here too. But it splits\nthe avatar into 417 parts to bind and rejoin."   sec 7.6
         False: ongewijzigd
2 (11.2) ["We make Click Bind, a paid add-on.\nOne button for the idea behind fix 3.", 6.5], ["No splitting, no rejoining.\nProcessing time cut.", 4.7]
3 (10.6) ongewijzigd: The arm follows the rig.\nThe fingers follow their own bones.
NIEUW (7.0) ["We measured one pose. Per 100 points that should move:\n19 out of place after fix 1, 13 with Click Bind.", 7.0]
         knip: {"run": "bind", "deel": "schouder", "tot": "rond", "sec": 7.0}
4 (12.3) ongewijzigd (knie en schoen)
5 (10.5) ["Try the free fixes first.\nWhich one worked for you?", 5.3], ["Want it with one button?\ndortus.com/click-bind", 5.2]
```
**Sterk aangeraden, vraagt een extra opname (run met KayKit Knight, eigen gewichten eraf, dezelfde houding als de meting), tussen NIEUW en 4, ongeveer 18 s:**
1. `A knight in loose armor, its own weights removed first.\nAutomatic Weights gave the same warning.`
2. `After fix 1 the warning is gone, but 73 of every\n100 points that should move are out of place.`
3. `Same pose with Click Bind: 0 of 100.` Alleen als het verschil in beeld echt te zien is.

**Beschrijving:** de alinea "Click Bind limits" blijft. Voeg daarboven toe (laatste zin alleen met de ridder in beeld):
> How we compared: we removed the avatar's own weights, bound it again and put it in one pose (arm up, thigh forward, knee bent). A point counts as out of place when it ends up more than 2% of the avatar's height from where the original weights put it. Fix 1 gave 19 per 100 points that should move, Click Bind 0.2.4 gave 13. We did not measure fix 3. On some other models a free fix did as well or better, so try those first. On another VRoid sample, fix 1 did not clear the warning. Knight from KayKit Adventurers by Kay Lousberg (CC0).

**"Camera and posing are scripted" is niet genoeg.** Het zegt niet dat ook de muis en de drie overzetvelden door een script gingen, en "posing" kan klinken alsof de beweging nep is. Wat Blender uitrekent is wel echt. Vervang de zin door:
> How this was recorded: a script moved the mouse and camera, posed the characters and filled in a few settings, such as the three transfer fields. Blender really ran every bind, merge and weight transfer you see. Some clips are sped up and processing time is cut.
**Voor het plaatsen:** 417, 19 en 13 opnieuw nakijken als Click Bind of het model verandert. De site noemt nog 0.2.3 (curl, 13:25 NL), de film 0.2.4. `yt-lang-figuur` en `youtube-bone-heat` staan niet in `meters/bronnen.py`.

## 5. Muziek (niets gedownload)
| Bron | Mag met verkooplink? | Naam noemen | Keus |
|---|---|---|---|
| [YouTube Audio Library](https://support.google.com/youtube/answer/3376882?hl=en), in Studio | Ja: YouTube noemt het "copyright-safe", zonder claim via Content ID (GEZIEN) | Nee, met filter "Attribution not required" | **1** |
| [Audionautix](https://audionautix.com/), Jason Shaw, CC BY 4.0 | Ja, "even for commercial purposes" (GEZIEN) | Ja | 2 |
| [Incompetech](https://incompetech.com/music/royalty-free/faq.html), Kevin MacLeod, CC BY 4.0 | Ja, ook met inkomsten (GEZIEN) | Ja, in de beschrijving; anders kan er een claim komen | 3 |
| [Free Music Archive](https://freemusicarchive.org/License_Guide) | Alleen nummers met CC BY. **Nooit NC** (wij verkopen) **of ND** (muziek onder beeld telt als bewerking) | Ja | liever niet |
| Pixabay, Uppbeat, Mixkit, Bensound, FreePD | **Niet beoordeeld:** de eerste twee weigeren curl, van de volgende twee kreeg ik de licentietekst niet te zien. FreePD is gesloten (GEZIEN) | | niet gebruiken |

**Zo doen:** de hoofdchat kiest in Studio > Audio library > "Attribution not required", genre Ambient of Electronic, zonder zang, minstens 5 minuten of goed te herhalen, en zacht. Schrijf titel, maker, datum en licentiesoort op bij de film. De voorwaarden die Studio bij het downloaden toont heb ik niet gezien: lees ze daar, en gebruik het nummer tot dan alleen op YouTube. Op dortus.com de YouTube-film insluiten, geen los bestand met deze muziek op Gumroad.
**Regel voor keus 2 en 3 in de beschrijving:** `Music: "[title]" by [Jason Shaw (audionautix.com) of Kevin MacLeod (incompetech.com)], CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ (trimmed and volume lowered)`
