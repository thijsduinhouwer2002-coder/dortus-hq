# Mixamo Rig (gratis Blender-add-on: van een Mixamo-skelet een rig met IK in één klik)

Afkijker, zo 29 nov 2026 ±12:45 NL, issue #20. Waarom deze: "Figure from rig" van Click Joints Pro leest de botnamen van je rig, en het skelet dat hobbyisten het vaakst hebben is dat van Mixamo (ook Meshy levert `mixamorig:`-namen, zie `producten/blender-gewrichten/e2e/proef_meshy_rig.py` r. 6). Mixamo Rig is de add-on die al die Mixamo-skeletten in Blender leest. Hoe hij de namen vindt, is precies wat wij ook moeten kunnen. GitHub valt buiten de toegang van deze taak (git clone en curl naar github.com geven 403), dus de code komt uit de zip van Extensions.

## Feiten (curl, GEZIEN 29 nov ±12:30)
- Zip 1.2.3 van https://extensions.blender.org/add-ons/mixamo-rig/ (sha256 d90741d6...), Blender 4.2 tot 5.5. Maker BeyondDev (Tyler Walker), voortzetting van de officiële Adobe-add-on die na Blender 3.6 stopte. Niets uitgevoerd, alleen gelezen. 8.671 regels Python, waarvan 5.488 in `mixamo_rig.py`.
- Licentie **GPL-3.0-or-later** (manifest, copyright "2024 Adobe, Tyler Walker").
- **90.353 downloads, 7 reviews, gemiddeld 5,0**. Op Extensions sinds 14 nov 2025, laatste update 29 okt 2026 (pagina, GEZIEN).

## Wat ze slim doen (bestand en regels)
1. **Elke voorvoegsel-variant van Mixamo telt.** `mixamo_rig.py` r. 194 tot 202 (`_detect_mixamo_prefix`): het eerste bot dat met "mixamorig" begint en een ":" heeft, geeft het voorvoegsel tot en met de ":". Dus `mixamorig:`, `mixamorig1:`, `mixamorig7:` en `mixamorig12:` werken allemaal; zonder voorvoegsel werkt de kale naam ("LeftUpLeg"). `lib/mixamo.py` r. 4 tot 20 bewaart het gevonden voorvoegsel in de armature (`rig.data["mixamo_prefix"]`), zodat hij het één keer zoekt.
2. **Eén lijst met kale namen.** `definitions/naming.py` r. 48 tot 64: "UpLeg", "Leg", "Foot", "Arm", "ForeArm", "Hand", "Neck"; de kant komt er als "Left"/"Right" voor. Alle code vraagt een bot op als voorvoegsel + kant + kale naam.
3. **Eerst de schaal recht.** Een Mixamo-FBX komt binnen met schaal 0,01 en een draaiing van 90 graden. `mixamo_rig.py` r. 1757 en r. 5053 tot 5058 passen draaiing en schaal van de armature toe vóór er iets gebouwd wordt, met de kinderen eerst los en daarna terug (r. 1743 tot 1770).
4. **Waarschuwing met een herstelknop.** Versie 1.2.3 (`mixamo_rig_functions.py` r. 1337 tot 1441): staat de Blender-instelling Visual Keying aan, dan springt een IK-pool na het vastleggen. Een venster zegt dat één keer per rig ("Visual Keying can make IK poles jump after keying") met de knop "Fix Keying Settings", en de melding blijft in het paneel staan. Het venster komt nooit tijdens afspelen.
5. **De foutmelding letterlijk in de README.** `README.md`: kop "Installation troubleshooting" met de exacte tekst die Blender geeft (`acquire(): cookie doesn't exist! (when it should)`) en drie stappen. Wie die fout googelt, vindt hem.
6. **Op elke klacht een versie.** Review HissatsuClaw (v1.1.7): animatie gaat niet op de rig, met schermbeeld. Antwoord van de maker: "Just uploaded a fix in v1.1.8." Bij een andere review vraagt de maker door ("Can you give some more context on what's going wrong with the shapekeys"). Alle 7 reviews 5 sterren (GEZIEN, https://extensions.blender.org/add-ons/mixamo-rig/reviews/).
7. **Eigen naam voor het tabblad.** `mixamo_rig_prefs.py` r. 13 tot 20: in de voorkeuren kies je zelf het tabblad in de zijbalk (standaard "Mixamo").

## Wat er mis gaat (en wat gebruikers zeggen)
7 reviews, GEZIEN 29 nov:
- Na een FBX-import "the wrist bones have a driver. Scale. Press S. To shrink them down"; gezichts-shape keys moest hij weggooien (Kenzie-W-Townsend, v1.1.8).
- Animatie niet op de control rig, foutmelding (HissatsuClaw, v1.1.7), opgelost in 1.1.8.
- Lof: "Super easy and works very well", "Very handy add-on", "Thank you for updating the addon!".
- Het issue-loket staat op GitHub (niet bereikbaar vanuit deze taak); in de README staat issue #6 (IK-polen springen) als opgelost.

## Wat dit betekent voor ons
- **Click Joints Pro mist Mixamo-skeletten met een ander nummer.** `producten/blender-gewrichten/click_joints/betaald/rig.py` r. 31 kent alleen `mixamorig:`, `mixamorig1:` en `mixamorig2:` als vaste woorden. Nagerekend met `herken()` uit hetzelfde bestand (zonder Blender, GEZIEN): `mixamorig3:LeftLeg`, `mixamorig12:RightUpLeg`, `mixamorig_LeftLeg` en `Armature_mixamorig:LeftLeg` geven `None`. Dan vindt "Figure from rig" geen enkel gewricht, terwijl het een gewone Mixamo-figuur is. `mixamorig:`, `mixamorig1:` en kale namen ("LeftLeg") werken wel. Hoe vaak nummers boven 2 voorkomen weten we niet (GOK: dat wij 1 en 2 al hebben en Mixamo Rig elk nummer leest, wijst erop dat ze bestaan). Gezet als issue bij Bram: voorvoegsel tot en met de laatste ":" weghalen (zoals Mixamo Rig) en ook `mixamorig<cijfers>_`, met een toets op die vier namen.
- **Zelfde bot dubbel na Mixamo Rig:** heeft een koper Mixamo Rig al gebruikt, dan staan er naast de Mixamo-botten ook "Ctrl_UpLeg_FK_Left" en zo. Die herkent Click Joints niet (GEZIEN, `herken` geeft `None`), dus geen dubbele gewrichten. Goed zo; zo houden. Grenzen staan dan op de IK-botten, niet op het Mixamo-bot, dus het bereik wordt "preset". Geen gat, wel goed om te weten bij een melding.
- **Melding letterlijk in de FAQ:** de Blender-fout `acquire(): cookie doesn't exist!` bij Install from Disk staat in onze Docs en FAQ nergens (grep op "cookie" in `producten/blender-*/winkel` en `platformen/blender`, GEZIEN: niets). Kleine winst voor de installatievragen van Click Cuts en Click Joints; geen apart issue, genoemd in het issue bij Bram als kan-punt.
- **Antwoorden met een versie:** de maker heeft 5,0 met 7 reviews door elke klacht te beantwoorden met een fix en een versienummer. Dat doen wij al met de triage (skill `triage`); zo houden.
