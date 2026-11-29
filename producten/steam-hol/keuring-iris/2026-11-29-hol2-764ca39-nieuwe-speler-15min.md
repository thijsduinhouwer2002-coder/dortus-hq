# Hol 2.0 proef als nieuwe speler, 15 minuten (#498)

Iris, zo 29 nov 2026, 08:42 tot 08:58 NL. Build: tak `hol2-proef`, commit 764ca395 (nieuwer dan 76cd3938 uit het issue; de nieuwste build, run 46233219152). Gespeeld met Godot 4.3 op een virtueel scherm van 1920 x 1080, schaal 1, strook 1920 x 120 (ware maat), zaad 7, lege save. Echte muisklikken via X (geen filmscript). Ik deed wat een nieuwe speler doet: lezen wat er staat, klikken op wat oplicht, verder niets weten.

Log: `hol2-764ca39-nieuw-15min.log`. 0 SCRIPT ERROR, 12 beelden per s in alle 87 metingen (GEZIEN).

## Cijfers (GOK)

| | cijfer | waarom |
|---|---|---|
| leuk | 7 | De lus werkt: bouwen, vangen, oogsten, samensmelten, opwaarderen. Van 230 tot 800 s steeds iets te doen. Maar de eerste 3 minuten lopen leeg. |
| duidelijk | 7 | Binnen 15 s snapte ik het: zin "HEROES WANT GLOOP'S GOLD. BUILD A TRAP!" met een geel vak, bordje met prijs. Later zie je het grote doel bijna nooit. |
| aandacht | 6 | 42 tot 209 s niets te kopen terwijl het goud wegloopt; op 840 s 269 goud ongebruikt zonder prikkel. |
| mooi | 7 | Kunst is de oude verkleind (bekend, #389). Paddenstoelen in de tuin, de brede luik na samensmelten en de hoedentorens bij de troon zijn mooi. Veel lege kamers. |

Ter vergelijking het hol op main (#474, 621c449): leuk 8, aandacht 8, mooi 7 (GOK).

## Wat gebeurde (GEZIEN in log en beeld)

- 0 s: zin en geel vak boven de eerste plek. Ik klik erop, bordje met valluik 20 en stekelput 35 (grijs). Beeld `hol2-764ca39-nieuw-14s-bordje-4x.png`.
- 42 s: valluik gekocht, goud 5. 58 s eerste vangst, "A HAT! IT GROWS IN THE GARDEN."
- 71 tot 191 s: dieven pakken 2 goud per keer, goud 23 naar 5. Beeld `hol2-764ca39-nieuw-113s-goud-9-ware-maat.png`.
- 128 s: "CLICK THE HAT TO HARVEST.", geoogst, goud 10.
- 209 s: pas weer 20 goud. 228 s tweede valluik onderin bij de troon.
- Daarna loopt het: 46 vangsten tegen 30 dieven in 860 s. 450 s twee luiken naast elkaar smelten tot een brede luik (beeld `hol2-764ca39-nieuw-450s-samengesmolten-4x.png`), 472 s tweede tuinbed, 490 s brede luik naar niveau 2 (80 goud), 635 s stekelput.
- 796 s: verdieping 3 open bij 38 hoeden. Op de strook van 120 px zie je dat niet; de troon staat nu onder de rand. Alleen met het wiel (853 s) zag ik verdieping 3 met de hoedentorens. Beeld `hol2-764ca39-nieuw-853s-verdieping3-2x.png`.
- 840 s: 269 goud, doel zegt "HARVEST A HAT". Beeld `hol2-764ca39-nieuw-840s-269-goud-ware-maat.png`.

## De 3 zwaarste punten

1. **42 tot 209 s: niets te kopen, goud loopt weg** (167 s, GEZIEN). Na het eerste valluik heb je 5 goud; dieven pakken 2 per keer sneller dan één luik van 50% vangt (23 naar 5 tussen 70 en 191 s). Je kijkt drie minuten toe hoe je verliest. Beeld 113 s. Voor een 8: de tweede val moet binnen ±60 s kunnen (bijvoorbeeld dieven in de eerste 3 minuten niets laten pakken, of meer startgoud).
2. **Het doel verdwijnt achter "HARVEST A HAT"** (GEZIEN). Van 128 tot 860 s stond er bijna steeds HARVEST A HAT, omdat er altijd wel een rijpe hoed is. "x/38 HATS: DIG DEEPER" zag ik alleen op 70 s; het moment op 796 s dat verdieping 3 opengaat zie je niet, en daarna nooit "UPGRADE" of "GROW GLOOP" terwijl er 269 goud ligt. Beeld 191 s en 840 s. Voor een 8: de teller naar 38 altijd tonen (los van de oogstzin), en bij dieper een zichtbaar moment op de strook (schuif even mee of een zin bovenin).
3. **Het keuzebordje sluit na 5 s, ook als de muis erop staat** (GEZIEN, 6 van 12 bordjes sloten voor ik koos: geopend op 14, 216, 440, 460, 478 en 626 s). Mijn klik kwam steeds na ±6 s, trager dan een vlotte speler; een twijfelende nieuwe speler haalt het soms ook niet (GOK). Dan loopt Gloop naar de plek en is er niets gekocht. Voor een 8: bordje open houden zolang de muis erop staat.

## Zou Thijs dit liever hebben dan het hol van nu?

Ja, zodra punt 1 en 2 zijn opgelost: hier kies je echt (waar bouw je, samensmelten, oogsten, opwaarderen) in plaats van alleen kijken, maar nu voelt de eerste 3 minuten als verliezen zonder iets te kunnen doen, en dat is precies het stuk dat Thijs als eerste ziet.

Blinde test met een speelscherm naast Rusty's Retirement: deze run niet gestart; de proef is nog niet de versie voor de winkel.
