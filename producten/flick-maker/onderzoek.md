# Flick Maker, onderzoek F2, wo 23 dec 2026
## Maten voor F1, nu gebruiken (bijgewerkt 10:55, vergeleken met `kern/ontwerp.js`)
| Maat | Waarde | Herkomst |
|---|---|---|
| Wand koker | standaard **1,26 mm** (3 banen van 0,42); keuze "licht" 0,86 (2 banen). Altijd een heel aantal banen | 0,85 is GEZIEN bij de grootste maker, maar breken is de meest genoemde klacht. 1,26 is GOK; de 1,2 van F1 zit dichtbij |
| Speling per kant | **0,40**, instelbaar 0,25 tot 0,70 per 0,05 | GEZIEN: hij ontwerpt met 0,5, wie 0,4 haalt heeft "a very high rate of success". Per kant is GOK |
| Schuinte | uitrekenen: tan(hoek) = speling / uitschuif. Bij 0,4 en 110 mm: 0,208 graden | berekend. Zijn katana komt op 0,18 tot 0,27 (afgeleid uit 182 naar 825 mm, GOK) |
| Overlap | streef naar 45, nooit onder **25** bij 0,1 mm extra speling (F1 heeft nu 20) | ongeveer 50 is GEZIEN (losse kokers), 25 is GOK |
| Hoogte ingeschoven | hooguit 170 mm | zijn katana is 182 en past niet op 180: mensen verkleinen hem, en dan smelt hij vast |
| Verkleinen | nooit schalen: lengte korter, wand en speling gelijk houden | GEZIEN: "you cant scale down" zonder kleiner mondstuk |
| Kokers | 5, instelbaar 3 tot 7 | GOK |
| Onderrand | 0,4 mm schuin weg over 0,6 mm, **binnen en buiten** | olifantsvoet is GEZIEN, de maat is GOK |
| Naad | in elke koker een klein verticaal groefje, per koker verdraaid, zodat naden elkaar niet raken | probleem GEZIEN, groefje is GOK: eerst in een slicer bekijken |
| Punt | binnenste koker onderaan breed genoeg of met klein voetje, punt dicht | GEZIEN: binnenste deel laat los, punt breekt |
| Passtuk | 5 ringen, 24 mm hoog: 0,25 / 0,4 / 0,5 / 0,75 / 1,0 | GEZIEN, trap van het bekende passtuk |
| Printadvies | laag 0,20, mondstuk 0,4, geen steun, heft 2 wanden en 15% | GEZIEN |

## 1. De tien populairste (Printables, GEZIEN 23 dec, openbare zoekfunctie, 18 zoekwoorden)
[Katana](https://www.printables.com/model/3719) 128.309 · [Katana V2](https://www.printables.com/model/543260) 91.026 · [Drill Sword](https://www.printables.com/model/535985) 71.142 · [Lightsaber](https://www.printables.com/model/3720) 57.185 · [Pirate Sword](https://www.printables.com/model/3710) 34.929 · [Master Sword](https://www.printables.com/model/536001) 34.056 · [Lightsaber, losse kling](https://www.printables.com/model/3721) 20.706 · [Muichiro](https://www.printables.com/model/1042136) 13.438 · [Sith Lightsaber](https://www.printables.com/model/3722) 13.423 · [Katana, Naruto](https://www.printables.com/model/696507) 12.704. Los passtuk: [34.418](https://www.printables.com/model/535989).
Bijna alles volgt [de printgids van een en dezelfde maker](https://www.dddprintingworld.com/pages/printing-collapsible-lightsabers-and-swords).

**Klachten**, geteld met zoekwoorden in 3.828 reacties bij 28 modellen (GEZIEN, grove telling; ook "brak niet" telt mee): breken 189 · vastgesmolten 134 · naad 128 · te los of valt uit elkaar 70 · laat los van het bed of brim 59 · komt niet helemaal uit 33 · klemt uitgeschoven 8.

| Wat misgaat | Citaat | Oplossing van makers |
|---|---|---|
| Vast op de naad | "aligned and fused the last part. random fixed it" ([543260](https://www.printables.com/model/543260), 3 mrt 2025) | naad op willekeurig; terugtrekken ook bij korte sprongen: "Minimum travel" van 1,5 naar 0,4 mm ([535989](https://www.printables.com/model/535989), 10 okt 2024) |
| Willekeurige naad remt | "added more friction and made it not able to get to full length" ([3719](https://www.printables.com/model/3719), 27 mrt 2026) | naden per koker verdraaien |
| Te los | "struggling with the parts not having enough friction to fit" ([442829](https://www.printables.com/model/442829), 7 nov 2026) | plakband onderaan elke koker, of bredere lijn. Wij: speling 0,05 kleiner kiezen en opnieuw maken |
| Verkeerde knop | "make sure to also set your outer wall line width" ([3721](https://www.printables.com/model/3721), 27 okt 2026) | buitenwand apart instellen |
| Kleine correctie telt zwaar | -0,15 viel uit elkaar, -0,03 "quedó genial" ([3719](https://www.printables.com/model/3719), 5 aug 2026) | stapjes van 0,05 of kleiner aanbieden |
| Breekt | "Silk PLA is way too brittle" ([790079](https://www.printables.com/model/790079), 9 mei 2026); "give the option to boost the strength by adding more walls" ([554746](https://www.printables.com/model/554746), 13 dec 2025) | dikkere wand, PETG, losse kokers om te vervangen |

**Printtijd** (reacties): 5,5 tot 8 uur gewoon, 36 uur voor een Drill Sword, 40 uur op 150%. Passtuk 7 minuten.
**Les voor ons:** lever ook elke koker los. "Replacable blade parts is invaluable due to how often kids break them" ([113405](https://www.printables.com/model/113405), 1 jan 2026).

## 2. Leeft de vraag nog? Ja, maar kleiner; een nieuwe vorm trekt nog wel
- Zelfde 28 modellen, reacties per jaar: 2023 1.275 · 2024 996 · 2025 658 · 2026 349. Gerekend tegen alle reacties op de site (via volgnummers, GOK): 150, 112, 82, 52 per 100.000. Dus ongeveer twee derde minder dan op de top.
- Nieuw in 2026 op Printables: beste zwaard [9.821](https://www.printables.com/model/1553342) (12 jan), [sleutelhanger-katana](https://www.printables.com/model/1846107) 1.719 (18 sep), [aanwijsstok](https://www.printables.com/model/1821510) 477. De rest onder 500. Gewone zwaarden zijn vol.
- Seizoen (2023 tot en met 2025): januari het drukst (305), juni het stilst (158). 2026: januari 77, augustus 14. Uitbrengen in januari is het beste moment, daarna Valentijn.
- Shorts van de laatste drie maanden (GEZIEN op YouTube, 23 dec): [draaiend zwaard](https://www.youtube.com/watch?v=NP-6pVaywco) **2.350.603** (1 okt) · [kling in het heft](https://www.youtube.com/watch?v=IbvChfX3b-I) 191.337 (24 nov) · [spiraalzwaard](https://www.youtube.com/watch?v=CdE8gl1Hxo8) 24.794 (4 dec) · [zwaardtruc](https://www.youtube.com/watch?v=Nm-ECs8L2hk) 9.155 (28 sep). Gewone klingen halen vaak onder 5.000. Eén uitschieter bewijst geen koop.
- **Gevolg: een draaiende kling hoort in de eerste versie.** Van het [origineel op MakerWorld](https://makerworld.com/models/1543681) raadt de maker nu zijn V2 aan, met losse delen (DERDEN, zoekfragment). Vorm zelf tekenen, niet namaken.

## 3. Rechten en veiligheid (geen juridisch advies)
- **Niet:** het woord of het heft van de lightsaber, darksaber, Master Sword, Demon Slayer (Tanjiro, Rengoku, Muichiro), One Piece (Enma, Wado), Zelda, Naruto, Minecraft, Lego, Hollow Knight, Deadpool. Ook niet in tags of voorbeeldnamen. Disney liet eerder Star Wars-modellen van Thingiverse halen ([All3DP](https://all3dp.com/disney-pulls-star-wars-models-from-thingiverse/), DERDEN, fragment). Dat zulke modellen online staan, is geen toestemming.
- **Niet:** bestanden van andere makers als basis. De katana-maker verbiedt delen, verkopen en ruilen van bestanden en prints.
- **Wel:** eigen tekening van historische soorten (katana, sabel, ridderzwaard, jian, speer) en gewone dingen (hart, wortel, vis, potlood). Een gloeiende kling heet "light staff" of "glow blade", met eigen heft.
- **MakerWorld:** de regels van 27 april 2026 noemen "weapons" als verboden of beperkt, afhankelijk van de context (DERDEN, fragment). Een oudere kopie zondert "props or toys" uit bij vuurwapens. Er staan veel uitschuifzwaarden online. Over speelgoedzwaarden of een leeftijd vond ik **geen regel**; de pagina zelf weigert curl (403), dus niet gelezen. De hoofdchat moet hem in Chrome lezen.
- **Crowdfunding** gaat op uitnodiging, na een mail met beelden (DERDEN, fragment).
- **Zo klein mogelijk risico:** noem het speelgoed of decoratie, bolle punt van minstens 3 mm, geen scherpe rand, niet "weapon" of "real". Zet erbij: niet mee slaan, kapotte delen weggooien, niet voor kleine kinderen (losse stukjes). Wie prints als speelgoed verkoopt, krijgt met speelgoedregels te maken; dat geldt voor kopers met het verkooprecht.
- **Niet onderzocht:** octrooien op uitschuivende speelgoedklingen, en of "Flick Maker" als merk vrij is.

## 4. Wat een generator beter maakt dan een gratis model
1. **Past op jouw printer:** passtuk van 7 minuten, getal invullen, klaar. Lost vastsmelten en uitvallen op, samen de grootste groep klachten na breken. Dit is de belofte.
2. **Past op jouw bed** zonder schalen: nu verkleinen mensen tot 70 of 87% en gaat het mis.
3. **Naam op het heft** en eigen kleur per koker of heft.
4. **Vormen die er nog niet zijn,** en draaiing als schuif.
5. **Sterker en te repareren:** dikkere wand, elke koker los na te printen.
Bewijs dat mensen willen kiezen: "it can be cool if you can pick different handles" (113405, 7 jun 2026). Concurrenten: [Modular Collapsing Sword](https://makerworld.com/en/models/693731) met wisselbare delen (DERDEN) en een [gratis OpenSCAD-staf](https://www.printables.com/model/919530) met 2.336 downloads, waarvan iemand schrijft "the parts jam really easy" (18 feb 2026). Een programma met passing en naam vond ik niet.

**Vijftien vormen, volgorde is GOK, getallen zijn downloads van het beste vergelijkbare model (GEZIEN):**
1 draaiend zwaard (2,35 miljoen weergaven) · 2 gebogen katana, eigen heft (128.309) · 3 boorpunt (71.142) · 4 hartstaf voor Valentijn (geen vergelijkbaar model boven 700 gevonden) · 5 piratensabel (34.929) · 6 kattenpoot (niet gevonden) · 7 ridderzwaard (8.154) · 8 wijzende vinger (4.416) · 9 vis (4.370) · 10 toverstaf met ster (1.901) · 11 speer (7.374) · 12 wortel (2.585) · 13 kerstboom of zuurstok (3.822) · 14 verrekijker (5.497) · 15 eenhoornhoorn, gedraaid (niet gezocht)
