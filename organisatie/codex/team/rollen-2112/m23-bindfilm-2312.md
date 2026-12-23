# M23, 23 dec 2026: bindfilm voor Click Bind (scripts klaar, nog niet in Blender gedraaid)

**Uitslag:** een script neemt het hele verhaal op, in twee formaten: liggend 1920x1080 (15 s, winkelpagina) en staand 1080x1920 (28 s, Short met de vraag van script A). Getest: syntax, en een droogloop met een nagemaakte Blender (elke knip past, duur klopt, loep en vraag staan goed). **Niet getest:** Blender zelf en ffmpeg.

## Bestanden (ontwerp/winkelset/)
`bind_opname.py` (opname en knippen) · `bind_opname.sh` (starten) · `bind_knippen_liggend.json` (12 knippen) · `bind_knippen_staand.json` (20 knippen op 30 tellen, dan 10 s rustig zwaaien in Blender in plaats van een render)

## Draaien, in deze volgorde
```
BEELDEN=6 bash ontwerp/winkelset/bind_opname.sh liggend   # proef, 2 tot 3 min (GOK)
BEELDEN=6 bash ontwerp/winkelset/bind_opname.sh staand    # proef, 2 tot 3 min (GOK)
bash ontwerp/winkelset/bind_opname.sh liggend             # vol, ongeveer 10 min (GOK), 1.900 schermafdrukken
bash ontwerp/winkelset/bind_opname.sh staand              # vol, ongeveer 12 min (GOK), 2.300 schermafdrukken
RUW=<map>/ruw bash ontwerp/winkelset/bind_opname.sh liggend   # alleen anders knippen, zonder Blender
```
Uitvoer in `winkelset-2212/bindfilm/<formaat>-<datum>/`: mp4, `-poster.jpg`, `-blad.jpg` (een beeld per knip). De GOK rust op short_a: 752 beelden in 159 s (GEZIEN in de bestandstijden). Schijf: 2 tot 3 GB per volle opname (GOK), `ruw` mag daarna weg. Er mag geen andere Blender draaien en het scherm mag niet op slot.

## Wat echt is en wat niet
- **Echt:** Ctrl+P, With Automatic Weights, Blenders eigen melding, de klik op Bind to rig in 0.2.3 en de uitkomst.
- **Script:** camera, houdingen, wisselen tussen Object en Pose Mode. Haar- en rokbotten zijn verborgen. De toetshulp in de statusbalk is uit; de melding staat stil en komt vergroot in beeld (loep).
- **Moet in het onderschrift:** de avatar heeft van zichzelf al gewichten, die halen we eerst weg. Concept, nog keuren (staat ook in de json):
> Processing time cut. Recorded in Blender 5.3 with Click Bind 0.2.3. Model: VRoid AvatarSample_D, with its own weights removed first. Camera and posing are scripted.

## Het script stopt zelf als
Automatic Weights toch lukt; de arm ervoor al beweegt (meer dan 2% van de lengte) of erna niet (minder dan 10%); Click Bind punten zonder gewicht laat; de statusbalk of een knop ontbreekt. Op 22 dec gaf D drie keer de melding en bleven 23.024 van 25.152 punten leeg (GEZIEN, `bouw-bind.log`).

## Kijken in de proef
1. **Schoen.** In 0.2.3 trekt hij uit als de voet omhoog gaat (GEZIEN, `proef/breedte/D.jpg`). Daarom buigt de knie klein (22 graden heup, 44 knie) en blijft de voet onder de heup, met de schoen in beeld. Zie je het toch: `KNIE=14`, of opnemen met 0.2.4 (`ZIP=... CB_VERSIE=0.2.4`, dan ook het onderschrift aanpassen). Niet wegsnijden.
2. **Menu.** Het script zoekt de regel buiten beeld en rekent erop dat Blender die onthoudt (GEZIEN in de broncode van main, niet in 5.3 geprobeerd). Lukt dat niet, dan kiest het met de pijltjestoetsen.
3. **Melding.** Staat hij in beeld en is de loep leesbaar? Zo niet: de film stopt met "geen melding gevonden".
4. **Draairichting** van vingers en knie: berekend, niet gezien.
5. **Uitsneden** rond het menu en de knop (`vak` in de json): plek geschat, bijstellen met `RUW=`.
6. **Botten te druk over de arm:** `BOT=STICK`.

**Licentie:** onze stukken noemen D "CC0". In het bestand zelf staat een VRoid Hub-licentie: commercieel gebruik en aanpassen mogen, naam noemen hoeft niet (GEZIEN). Daarom geen "CC0" in het onderschrift.
**Hoofdchat:** proef liggend draaien, blad bekijken, dan vol. Film en onderschrift apart laten keuren.
