# Keuring #870 knie en elleboog op VRoid (Pro 1.2.14), vr 4 dec 2026, Daan
Wat ik keurde: commit e9a2223 (`betaald/rig.py`), zip gebouwd met `PRO_VERSIE=1.2.14 bash e2e/maak_zip.sh betaald`
Akkoord: ja

Proef (zelf gedaan, GEZIEN): Blender 5.3.0 (pip bpy), AvatarSample_D (CC0, opengameart), .vrm als .glb, glTF-import Bone Dir Temperance, 300 mm, zonder haar, Make watertight, Figure from rig. Daarna de Bend-schuif van de add-on (`cj_scharnier_pose`) op 75 graden voor beide knieën en ellebogen. Script: `pose.py`, beelden: `pose-75-zij.jpg`, `pose-75-schuin.jpg`.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | 7 gewrichten (ellebogen, knieën, nek, schouders), heupen eerlijk overgeslagen met reden; 8 delen, alle gesloten | feit (log) | hoog | |
| A2 | Knieën buigen naar achteren: midden onderbeen schuift y -54,5 / -55,4 mm en z +47 mm (avatar kijkt naar +Y); op het zijbeeld gaat de laars naar de rug | feit (meting en beeld) | hoog | |
| A3 | Ellebogen buigen naar voren: midden onderarm y +29,4 / +28,1 mm en naar binnen (x ±28,8 mm); op het zijbeeld komt de hand naar de kant van het gezicht | feit (meting en beeld) | hoog | |
| A4 | Deelnamen kloppen meteen bij de pose: "Body left shin", "Body right forearm" (#858) | feit (log) | hoog | |
| A5 | E2e 47406163387 op e9a2223: 4.2.23, 5.2.3 en 5.3.0 groen; alleen de stap "beeldbericht" faalde, geen toets | feit (GitHub) | hoog | |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | De knie-eis in `toetsen_rig_omhoog.py` controleert de buigkant -Y, maar de nepfiguur gaf vóór de reparatie al -Y; een terugval van de VRoid-rol (scheenbot met rol naar voren) vangt hij dus niet | feit (bericht hoofdchat 20:15, code) | midden | klaar-als: "een toets in de e2e houdt dat vast" |

## Deel C: gebruiker
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Een VRoid-koper ziet nu een figuur die als een mens buigt; dat was de reden om niet live te gaan, die is weg | | |
| C2 | De rok wordt na Make watertight een soort korte broek met losse sliertjes (zie `pose-75-schuin.jpg`). Niet van deze reparatie, wel iets wat een avatar-koper ziet | apart bekijken voor de avatar-pagina, beelden tonen eerlijk wat eruit komt | midden |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Op het niveau van de beste? | 8 | Buigen zoals een mens, net als de printbare actiefiguren in de lat (Dummy 13); heupen ontbreken nog op deze avatar |
| Zou ik het kopen? | 8 | Met knieën en ellebogen goed is een VRoid-figuur nu echt beweegbaar |
| Trots? | 8 | Oorzaak gevonden en gemeten, geen gok |

## Moet
Geen. 1.2.14 mag uit (#874).

## Kan
- B1: nepfiguur in de e2e met een scheenbot waarvan de rol naar voren wijst (zoals VRoid), zodat de toets op de oude code faalt. Bram, na de uitgave.
- C2: rok na Make watertight.
