# Winkelset: van welke figuren maakt Pro iets moois? (N5, 22 dec 2026, 12:46 tot 12:58 NL)

**Haal deze vier door Blender, in deze volgorde: bosmonster, mech-cc0, trol, tps-soldaat.** Reserve: scifi-soldaat, dan imp. Schoonheid staat in `winkelset-modellen.md` (V3); hier gaat het om de kans dat Figure from rig (1.2.30) lukt.

Blender niet gebruikt. Bestanden gelezen met een los script (.blend, FBX, glTF), botnamen door onze eigen `kern/botten.py`, alles omgerekend naar 300 mm hoog. Maten zijn GEZIEN in de ruststand van het bestand. **Hoeveel gewrichten echt lukken is een GOK.**

## De top vier
| # | Figuur | Pro herkent | Verwacht (GOK) | Dunste arm / been | Waarom | Grootste risico |
|---|---|---|---|---|---|---|
| 1 | **bosmonster**, CC0 | 9 | **8** | 30 / 25 mm | mesh helemaal dicht, armen los van de romp, dikke ledematen | nek: het hoofd zit laag en schuin in de schouders |
| 2 | **mech-cc0**, CC0 | **0**, na hernoemen 8 of 9 | **8** | 16 / 22 mm | T-houding, benen ver uit elkaar, bijna één stuk | schouder: losse pantserblokken met een dunne verbinding |
| 3 | **trol**, CC BY 3.0 | 8, geen nek | **6 of 7** | 37 / 40 mm | lijf helemaal dicht, heel dikke armen en benen | heupen: dij is 48 mm lang en 52 mm dik, weinig ruimte voor een gewricht |
| 4 | **tps-soldaat**, CC BY 3.0 | 9 | **5 tot 7** | 14 / 20 mm | mooiste vorm, benen vrij bij de heup | ellebogen: onderarmbot maar 18 mm lang; 208 losse stukjes met zuigers |

Ter vergelijking: VRoid D haalt 9 van 9. Alle vier zijn dik genoeg voor een kogel; onder ongeveer 10 mm wordt de nek van de kogel te dun (GOK).

## Vooraf doen, per figuur
1. **bosmonster:** object `Tree` verbergen (640 open randen, dunne bladeren) en ook de hulpvormen (FK, Foot, Hand, Handler, Head, Mouth, Root, Target). Daarna pas op 300 mm schalen: zonder boom wordt het lijf ruim 30% groter. De boom kan na het snijden als los decor terug.
2. **mech-cc0:** in alle botnamen `Bip001` vervangen door `Bip01`, anders meldt Pro dat er geen gewrichten zijn. Gebruik `bron\Mech\Mech.FBX`. Het nekbot staat in het bestand maar hangt aan geen enkel punt.
3. **trol:** gebruik het lijf `med` met `eye med` (staat op de tweede laag). Verberg `low` en `eye low` (reservelijf zonder skelet) en de vlakken `Plane`. Ook `cloth` en `cloth.001` (platte lendendoek) weg, die verbindt anders de dijen. Kijk of het lijf eronder toonbaar is. Bot `Bone.003` hernoemen naar `neck` geeft misschien een negende gewricht.
4. **tps-soldaat:** in ruststand (T-houding) zetten, want de opgeslagen houding is scheef. Make watertight smelt de 208 stukjes samen; bij 1 mm bleef alles één geheel. Kijk daarna of zuigers de elleboog niet vastzetten.

**Schalen:** alle maten hierboven gelden bij 300 mm. Eerst Convert to mm of zelf schalen, dan pas de knop.

## De rest
| Figuur | Herkend | Oordeel |
|---|---|---|
| scifi-soldaat, CC0 | 9 | **eerste reserve**, verwacht 7 of 8. Eén hoofd kiezen (er zitten er drie in), kanon weg. Maar 1.782 vlakken: hoekig van dichtbij |
| imp, CC BY 3.0 | 8 | **tweede reserve**, verwacht 6 of 7. Eén stuk, armen vrij. Dijen hooguit 2 mm uit elkaar, staart ertussen |
| dwerg, CC BY 3.0 | 9 | verwacht 4 tot 6. Harnas ligt over schouders en heupen, 110 losse stukken |
| barbaar, beul, CC BY 3.0 | 9 | armen hangen bijna recht langs het lijf (16 graden), dijen 3 mm uit elkaar. Eerst armen omhoog zetten |
| phileas, CC BY 4.0 | 9 | nek is geen nek (67 mm breed), beentjes 26 mm lang. Verwacht 4 tot 6 |
| seed-san, VRM 1.0 | 9 | anime-elleboog 11 mm dik, grote robotarm erbij, broekspijpen 2 mm uit elkaar. Verwacht 5 tot 7 |
| einar, CC BY 4.0 | 9 | robotarm hangt niet als gewone mesh aan het skelet; veel handwerk |
| golem, draak, cybermanthyte | 2, 3, 2 | niet doen: namen of bouw passen niet |
| security-bot, tps-rode-robot | 0 | alleen met de hand gewrichten plaatsen |
| ridder, unit-666, alien | geen bruikbaar skelet | niet doen |
| huginn, CC BY 4.0 | niet gemeten | mijn script kon dit bestand niet lezen. Aan de botnamen te zien één arm en geen benen |

## Licentie
- **CC0 (bosmonster, mech-cc0):** geen naam verplicht. Daarom staan ze bovenaan.
- **CC BY (trol, tps-soldaat):** naam, licentie en "bewerkt" vermelden op de winkelpagina, letterlijk uit `licentie.txt`. Trol: "Troll Mauler by piacenti, OpenGameArt.org, CC BY 3.0". Soldaat: "Robot by Juan Linietsky and Fernando Miguel Calabró, Godot TPS demo, CC BY 3.0".

## Eerlijk blijven
- Zet het aantal in beeld dat Blender echt oplevert, niet mijn verwachting.
- **mech-cc0 is geen bewijs voor "één knop".** Wij hernoemen eerst de botten. Klanten met zo'n 3ds Max-skelet krijgen nu 0 gewrichten; in de zip van 1.2.30 nagekeken. Gebruik hem dus niet bij die belofte zolang dat niet gerepareerd is.

**Stop per figuur:** onder de 6 gewrichten of rafels bij een schouder, dan de volgende van de lijst.
