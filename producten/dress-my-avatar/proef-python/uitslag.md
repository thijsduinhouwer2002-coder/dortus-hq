# Dress My Avatar, proef in Python · wo 23 dec 2026 · rekenaar A1
**NEE: 11 van 15 gehaald, 12 was nodig.** Op gewone menslijven (D, E, F en het lange lijf P) lukt het wel: 11 van 11. Op het dikke lijf N en het poppetje K van KayKit lukt het niet: 0 van 4.
Alles hieronder GEZIEN: zelf gedraaid en zelf bekeken. Draaien: `python3 proef.py` (Python 3.14 met numpy, scipy en Pillow). Grenzen en acht houdingen lagen vast voor de eerste paspoging.
**Meting:** het deel van de bedekte huidpunten waar de huid zichtbaar door de stof komt, in de slechtste van acht houdingen. "Alle" = hetzelfde, gedeeld door alle lijfpunten. "Rek" = de 5% meest gerekte randen bij het passen.

| # | Kleding → lijf | Slechtste % | Alle % | Rek | Tijd | Uitslag | Wat ik zie |
|---|---|---|---|---|---|---|---|
| 1 | pak D → E | 0,90 | 0,42 | 1,25 | 27 s | ja | goed; zoom van het truitje wipt vooraan op |
| 2 | pak D → F | 0,07 | 0,03 | 1,22 | 24 s | ja | goed, zelfde zoom |
| 3 | jurk E → D | 0,09 | 0,05 | 1,10 | 21 s | ja | staand mooi, lichte bolling op de buik; zittend waait de rok omhoog |
| 4 | jurk F → E | 0,20 | 0,12 | 1,11 | 19 s | ja | als 3 |
| 5 | pak D → N (dik, klein) | 8,65 | 4,22 | 1,59 | 32 s | **nee** | rok steekt door het truitje, strik staat los |
| 6 | jurk E → P (lang) | 0,48 | 0,29 | 1,12 | 23 s | ja | als 3; kerfje in een schoen |
| 7 | jurk F → N | 1,61 | 0,84 | 1,47 | 39 s | **nee** | staand mooi; mouwen zakken in de heup |
| 8 | jas N → D | 0,39 | 0,14 | 1,42 | 14 s | ja | goed, knopen heel |
| 9 | jas N → F | 0,44 | 0,16 | 1,42 | 13 s | ja | goed |
| 10 | jas N → K (KayKit) | 9,09 | 3,35 | 2,03 | 25 s | **nee** | mouwen rafelig, benen door de stof |
| 11 | wijde rok N → E | 0,25 | 0,06 | 1,26 | 25 s | ja | staand mooi; zittend waait hij omhoog |
| 12 | wijde rok N → K | 24,01 | 3,89 | 1,97 | 20 s | **nee** | armen door de rok, zoom sleept |
| 13, 14, 15 | broek N → D, F, P | 0,13 · 0,09 · 0,26 | 0,06 · 0,04 · 0,12 | 1,25 | 15 tot 19 s | ja | staand goed; zittend een spleetje huid in de heupvouw |

**Lees dit eerlijk:**
- De letterlijke lezing (alle lijfpunten) geeft 12 van 15, want 7 komt op 0,84. Ik houd de strenge aan, die stond vooraf in de code.
- Het oog is strenger dan het cijfer. Voor en zij zijn alle 11 netjes, maar in beweging zijn alleen 1, 2, 8 en 9 zo te verkopen. De spleetjes bij 13 tot 15 telt de meting nauwelijks mee.
- Ik heb het passen op deze 15 afgesteld en na het zien van de zithouding een extra oefenhouding toegevoegd (zitten op 100 graden, de toets is 85). Daarom zes nieuwe paren zonder bijstellen: **6 van 6 onder de grens** (F→D 0,20; D→P 0,07; jas op E 0,28 en P 0,42; wijde rok op D 0,74; broek op E 0,17), wel weer alleen gewone menslijven.
- N en P zijn zelf vervormd uit E en D, en jas, rok en broek zijn eigen netten. Er is nog geen gekocht kledingstuk van een andere maker getest, en geen FBX. Opslaan als VRM zit er niet in.
- N kan deze toets nauwelijks halen: eigen kleding op het eigen lijf zakt daar ook al (2 tot 9%), omdat de armen in de buik verdwijnen.

**Lastigst, in volgorde:** (1) wijde rokken bij zitten: daar zijn rokbotten of zwaartekracht nodig; (2) lijven die geen mens zijn of zichzelf raken; (3) lagen over elkaar in beweging; (4) rommel in het net, zoals de dichte onderkant dwars door het lijf bij D (die driehoeken gooit het programma nu weg).
**Zo werkt het:** botten koppelen, per bot op lengte en dikte brengen, lijf op lijf leggen, de vorm van de stof bewaren en alles buiten de huid zetten, gewichten van de huid overnemen, bijwerken in elf oefenhoudingen (andere dan de toets).
**Bronnen:** [Robust Skin Weights Transfer](https://github.com/rin-23/RobustSkinWeightsTransferCode) (2023, MIT) voor de gewichten · [cloth-fit](https://github.com/Huangzizhou/cloth-fit) (SIGGRAPH 2025, MIT, C++): past met alleen het skelet, het bronlijf is niet nodig · uit het hoofd, niet nagezocht: Amberg 2007, Sorkine 2004, Bouaziz 2014. Alles zelf geschreven, geen code overgenomen.
**Plaatjes:** `beeld/c01.png` tot `c21.png` (voor, zij, achter, armen omlaag, trap, zitten); cijfers per houding in `beeld/m01.json` en verder.
