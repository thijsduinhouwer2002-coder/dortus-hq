# Nakeuring Click Joints Pro 1.2.32, arm dicht langs het lijf, 26 december 2026, aparte keurder
Wat ik keurde: alleen de wijziging in commit 49405a8b (/tmp/v/rc1232b.zip), naast /tmp/v/rc1232.zip (vorige kandidaat) en /tmp/v/rc2.zip (1.2.31, verkocht). Alles gemeten op de computer, niets geprint.

Akkoord: ja, voor deze wijziging

Let op: ik vond een ander nadeel van 1.2.32 tegenover 1.2.31, dat ook al in de vorige kandidaat zat en in de eerste keuring gemist is. Zie kan-punt 1. Het hoort niet bij deze wijziging, maar kijk ernaar voor de uitgave.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs |
|---|---|---|---|---|
| 1 | De 12 geweigerde plekken op de robot worden weer geplaatst, op 4.2.23 zelf gesneden met 1.2.31 en met de nieuwe. Volumes van beide delen op 1 mm3 gelijk aan 1.2.31. Alles dicht, elk deel een stuk, passing groen, geen overlap, kogel vrij, evenveel weggesneden | feit | hoog | c42_b.log, c42_o.log, an1.log |
| 2 | Op 5.3.0 staan dezelfde 12 in de logs van de bouwer, met precies dezelfde volumes als 1.2.31. Die heb ik nagerekend, niet opnieuw gesneden | feit uit zijn logs | hoog | /tmp/k32/arm-*.log |
| 3 | Ander figuur: VRoid A (grof gemaakt, 200 mm), 3 plekken hoog op het figuur (z 179 mm, dus rond het hoofd). Vorige kandidaat weigert, nieuwe plaatst, en de delen zijn op 1 mm3 gelijk aan 1.2.31. Op 5.3.0 en 4.2.23. Dicht, een stuk, geen overlap, kogel vrij | feit | hoog, maar 3 plekken vlak bij elkaar | vA_*.log, an2.log |
| 4 | Twee benen dicht naast elkaar (1 en 1,6 mm ertussen): in 90 proeven op de nieuwe versie nooit een herkansing nodig, dus daar verandert niets. Tot vlak voor de snede | feit | midden | jit.log |
| 5 | Iets geplaatst dat slechter is dan in 1.2.31: niet gevonden. De herkansing kan ook de hapjes uit het lijf van 1.2.31 terugbrengen (tot 51 mm3, 22 Place joint), maar niet meer dan dat | feit voor de 15 plekken, vermoeden voor de rest | midden | an1.log |
| 6 | Vaste benen: de controle op broek, rok en voetstuk zit nog om de herkansing heen. toetsen_benen_vast zelf gedraaid op 5.3.0: 0 fout, ook Knee, Ankle en Hip | feit | hoog | t/benen53.log |
| 7 | Figure from rig: VRoid M 200 mm geeft dezelfde delen en volumes als de vorige kandidaat. In de code krijgt hij geen herkansing (RIG staat dan aan) | feit | hoog, een figuur | rig_b.log naast /tmp/keur5/m32.log |
| 8 | Geen stand blijft hangen. Zelf een fout laten optreden in Figure from rig en midden in de smalle poging: KOM, KRAAG, _huid_punten en RIG staan daarna weer goed, en het volgende gewricht komt er goed uit. Ook na gewone plaatsingen en een geweigerde poging schoon | feit | hoog | fout.log, c42_b.log |
| 9 | De nieuwe test wordt rood zonder de wijziging. Eigen kopie met alleen de herkansing uit: 1 FOUT, op de juiste regel. Op de vorige kandidaat loopt hij vast op RIG, dus ook rood. Met de wijziging 0 fout op 5.3.0 en 5.2.3 zelf gedraaid | feit | hoog | t/mut.log, t/vorige53.log, t/nieuw53.log, t/nieuw52.log |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | Bestaande tests niet versoepeld, alleen een test erbij | feit | hoog |
| 2 | architectuur.md bijgewerkt en klopt met de code | feit | hoog |
| 3 | rig.py is 1661 regels, ver boven de richtlijn van 400. Was al zo | feit | hoog |

## Moet
Geen voor deze wijziging.

## Kan
1. **1.2.32 neemt met Place joint soms een grotere hap uit het lijf dan 1.2.31. Feit, zekerheid hoog. Zat al in de vorige kandidaat.** Op de robot, van de 74 plaatsingen: 13 keer minstens 29 mm3 meer weg, waarvan 4 keer 421 tot 925 mm3 (plekken 6, 13, 26, 27). Op 4.2.23 heb ik 6 en 27 zelf nagesneden: 926 en 542 mm3 meer weg. Je ziet het: onder de arm is een groot plat vlak uit de flank weg, en de melding is gewoon Good fit. Zie lijf.png (per rij links 1.2.31, rechts 1.2.32). Het gebeurt bij een scheve as; op de rechte plekken is het hooguit 29 mm3, en met de knop Shoulder zag ik het niet. Oorzaak (vermoeden, midden): het ruime omhulsel reikt tot in de flank en die telt nog als eigen huid, dus er komt geen weigering en ook geen herkansing. Mijn raad: voor de uitgave bekijken, want voor deze plekken is een koper slechter af dan met 1.2.31.
2. **Scharnier op Blender 4.2 krijgt geen herkansing.** Daar gebruikt scharnier.py de gewone bereid (origineel), niet bereid_smal. Dat staat in de code (feit, hoog). Of het ooit een goede plek weigert, heb ik niet gezien (vermoeden, laag).
3. **De test bootst het geval na** met extra punten in het andere been. Een echt geval, zoals de robotarm, zit er niet in. Feit, hoog.

## Niet gecontroleerd
- Benen dicht naast elkaar waarbij de herkansing echt nodig is, buiten de nagebootste test: zo'n figuur vond ik niet.
- De knop Hip op een echte heup met herkansing, en een scharnier met herkansing: kwam in mijn proeven niet voor.
- Figure from rig op een tweede figuur en op 4.2.23.
- Ridder en Cesium: geen enkele plek waar de herkansing nodig was.
- Mijn brede vergelijking van drie versies op zes zelfgemaakte figuren heb ik halverwege gestopt omdat hij te traag was. In de ongeveer 190 proeven die klaar waren, was er geen verschil.
- De volledige testronde, Make figurine, venster, Windows en macOS, en printen.
