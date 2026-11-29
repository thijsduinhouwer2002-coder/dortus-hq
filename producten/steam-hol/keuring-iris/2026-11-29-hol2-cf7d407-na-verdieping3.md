# Hol 2.0 proef na verdieping 3 (#533)

Iris, zo 29 nov 2026, 14:42 tot 15:05 NL. Build: tak `hol2-proef`, commit cf7d4073 (de nieuwste, met 8620bbb7 van Sanne erin; run 46259593266 van 8620bbb7 is groen). Gespeeld met Godot 4.3 op een virtueel scherm van 1920 x 1080, strook 1920 x 120 op schaal 1 (ware maat), zaad 11, lege gebruikersmap, echte muisklikken via X. Ik speelde als nieuwe speler van 0 s tot verdieping 3 (1022,8 s) en daarna nog 5 minuten (tot 1320 s), samen 22 minuten.

Log: `hol2-cf7d407-nieuw-22min.log`. 0 SCRIPT ERROR (één ERR_CANT_OPEN bij de start, het focus-hulpje dat op Linux niet bestaat), 12 beelden per s in alle 131 metingen (GEZIEN). In 1320 s: 72 vallen, 46 keer 2 goud gestolen, 28 oogsten (GEZIEN, log).

## Cijfers (GOK)

| | cijfer | was (#516) | waarom |
|---|---|---|---|
| leuk | 7 | 8 | Na verdieping 3 weer leuk: elke 30 s iets te kopen. Maar 578 tot 760 s zakte ik weg: goud 30 naar 4, 19 naar 21 hoeden, alle dieven liepen langs mijn vallen. |
| duidelijk | 7 | 7 | Na verdieping 3 beter: balk en doel blijven, plusje werkt. Nieuw: de les en het bordje van verdieping 1 vallen half boven de rand weg. Bedden in de tuin noemt niets; ik vond ze op 702 s door toeval. |
| aandacht | 7 | 7 | Geen dip meer na verdieping 3. Wel een lange dip ervoor (zie leuk). |
| mooi | 7 | 7 | Kunst ongewijzigd. Hoedentoren bij de troon is mooi; de strook rust nu op 3 rijen kamers met weinig beweging. |

## De drie vragen

1. **Raak je na verdieping 3 nog de draad kwijt? Nee** (GEZIEN). Op 1037,5 s schoof de strook naar de troon, de balk bleef bovenin met "UPGRADE A TRAP: 40" en 107 goud, troon en hoedentoren in beeld (`hol2-cf7d407-1038s-troon-balk-les-weg-ware-maat.png`). Het doel bleef tot het eind iets wat ik kon betalen. Het plusje boven de troon opende twee keer meteen "Gloop groeien" (293 s voor 45, 1156 s voor 85). Dat zwaarste punt van #516 is dicht.
2. **Mis je de tuin als de strook bij de troon rust? Ja** (GEZIEN). Op 1115 s schoof ik zelf omhoog: 6 rijpe hoeden in de tuin, die ik al minuten niet zag (`hol2-cf7d407-1115s-tuin-rijp-ware-maat.png`). Het doel zegt HARVEST A HAT pas als er niets te kopen is, dus je hoort het niet. Na 12 s zonder muis gaat de strook weer naar de troon, dus wie oogst moet steeds terugschuiven.
3. **Merk je het eerste stelen? Ja, als je kijkt** (GEZIEN). In mijn eigen spel viel het op 253 s tussen twee foto's. In een tweede run zonder vallen (zelfde zaad) stond "A HERO STOLE 2 GOLD!" groot en goed leesbaar midden in de strook op 190 s (`hol2-cf7d407-eerste-stelen-ware-maat.png`). Hij staat 4 s; wie op dat moment ergens anders zit te klikken mist hem (GOK).

## Het nieuwe zwaarste punt: wat na verdieping 3 bovenaan staat, valt weg

- **Les half weg:** verdieping 3 ging open op 1022,8 s met de les "CLICK A TRAP TO MAKE IT STRONGER." op verdieping 1. Op 1037,5 s (de les staat nog) schoof de strook naar de troon en viel de tekst boven de rand; alleen het gouden kader bleef (`...1038s...`).
- **Bordje half weg:** wie dan een val op verdieping 1 aanklikt, krijgt het opwaardeerbordje half boven de rand: icoon weg, alleen "40" zichtbaar (1049 en 1064 s, `hol2-cf7d407-1054s-bordje-half-2x.png`). Ik kon het nog net raken op 4 spelpixels van de bovenrand.
- **Tuin uit beeld:** zie vraag 2.

Voor een 8: (a) de strook schuift niet naar de troon zolang de les staat of een bordje open is, en een bordje dat boven de rand zou vallen opent onder de val; (b) een rijpe hoed laat zich zien terwijl de strook bij de troon rust (bijvoorbeeld een klein hoedje met getal bij de balk, klik = terug naar de tuin), of de strook rust op 24 zodat tuinrand en troon allebei te zien zijn.

## Tweede punt: vóór verdieping 3 te lang vast

- Verdieping 3 kwam pas op 1022,8 s (bij #516 op 647 s, zaad 7). Mijn eerste 5 vallen stonden links; bijna alle helden namen de ladders rechts (1090 en 1505) naar de troon. Van 578 tot 760 s: 5 vallen tegen 11 keer gestolen, goud 30 naar 4 (GEZIEN, log). Een nieuwe speler ziet niet waar de helden lopen (GOK dat het daaraan ligt).
- Het doel zei op 1001 s "HARVEST A HAT" met 118 goud (`hol2-cf7d407-1001s-118goud-harvest-ware-maat.png`): de regel "eerst iets wat je kunt betalen" geldt alleen na verdieping 3.
- Bedden (25 goud, meer hoeden) noemt niets. Ik vond ze op 702 s door op een stippelvak in de tuin te klikken; daarna ging het snel (21 naar 38 hoeden in 320 s).

Voor een 8: het doel vóór verdieping 3 noemt ook een bed ("BUILD A HAT BED: 25") als dat kan, en de regel "eerst iets wat je kunt betalen" geldt al vanaf het begin.

## Zou Thijs dit liever hebben dan het hol van nu?

Ja voor na verdieping 3: daar is de draad nu goed. De weg ernaartoe is voor een speler die zijn vallen op de verkeerde plek zet nog te lang.

Blinde test met een speelscherm naast Rusty's Retirement: deze run niet gestart; de proef is nog niet de versie voor de winkel.
