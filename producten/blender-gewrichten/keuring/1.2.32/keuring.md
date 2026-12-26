# Keuring Click Joints Pro 1.2.32 tegen 1.2.31, 26 december 2026, aparte keurder
Wat ik keurde: /tmp/v/rc1232.zip (commit ff2c8761) naast /tmp/v/rc2.zip (verkocht, commit 7ec70b11). Alles gemeten op de computer, niets geprint.

Akkoord: ja
Cijfer: 8 van 10 voor "een koper is hier beter mee af dan met 1.2.31"

Een echte achteruitgang gevonden (kan-punt 1): bij een arm die dicht langs het lijf hangt weigert 1.2.32 soms een goed gewricht. Geen kapot model en de melding zegt wat je moet doen, dus geen moet. Omdat er nog tijd is, raad ik aan dit voor de uitgave te laten bekijken.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs |
|---|---|---|---|---|
| 1 | Tweede gewricht op deel B komt op de cursor. 40 gevallen in een echt venster via invoke, 5.3.0: eerst scharnier of kogel, daarna Hinge, Place joint, Elbow of Shoulder; Exploded view aan; zonder en met Bend 40; deel B verplaatst, gedraaid, of beide. Afwijking 0,00 tot 0,01 mm. 1.2.31: 10 keer 17 tot 22 mm ernaast en 30 keer geen gewricht | feit | hoog | t1w_32.log, t1w_31.log |
| 2 | Deel A gekozen: komt op de cursor, in beide versies gelijk. Te dicht bij het eerste gewricht (30 mm) weigeren beide | feit | hoog (weinig gevallen) | t10.py, t1w |
| 3 | Vaste benen: geen snede door allebei. toetsen_benen_vast zelf gedraaid: 0 fout op 5.3.0 en 4.2.23 | feit | hoog | uitvoer |
| 4 | De uitleg is volledig leesbaar, venster 1600 x 1000, zijbalk in standaardbreedte, 5.3.0 en 4.2.23. Geen regel afgeknipt. Echte muisklik op Knee: de melding bij de muis en in de statusbalk is ook heel | feit | hoog | v32_53_na_knie.png, k32_53d_na_klik.png, k32_42d_na_terug.png |
| 5 | 120 gevallen op staven, bollen, dozen, platen, kegel en twee benen naast elkaar: 105 geplaatst in beide versies, precies dezelfde gevallen, op 5.3.0 en 4.2.23. Volumes op 1 mm3 na gelijk, behalve staaf r6 op 4.2.23 (kogelknoppen wisselen tussen 6828 en 6966 mm3; beide waarden komen in beide versies voor) | feit | hoog | t3_*.txt, t342_*.log |
| 6 | Willekeurige plekken op grof gemaakte echte modellen (VRoid A, ridder, robot; 234 proeven, tot vlak voor de snede): geen verschil. Cesium kwam niet aan de beurt | feit | midden (snede zelf niet gedaan) | t7_*.txt |
| 7 | Robot, bij de schouder: 1.2.32 weigert plekken die 1.2.31 goed plaatst, zie kan-punt 1 | feit | hoog | t8_*.txt, t9.log, an9.log, p0.png |
| 8 | Figure from rig op VRoid A en M (200 mm): zelfde delen, zelfde volumes, alles dicht. Beide versies geven alleen twee ellebogen | feit | hoog | t4_*.log, m3*.log |
| 9 | Snelheid: Figure from rig 282 naar 297 s (VRoid A) en 102 naar 110 s (VRoid M), dus 5 tot 8 procent. Robot 223.000 vlakken: samen ongeveer 10 procent trager. Staven: gelijk op 5.3.0, 3 procent op 4.2.23. Er liep ander meetwerk, dus deels ruis | feit, een meting | midden | zelfde logs |
| 10 | Opwaarderen: .blend uit 1.2.31 met gebogen scharnier of kogel opent in 1.2.32; tweede gewricht staat goed (z 40,00), Bend en STL-export werken, maten in de STL kloppen. Ook 1.2.31 en 1.2.32 geven voor de oude delen dezelfde STL-maten | feit | hoog (staaf), geen echt figuur | t5a.py, t5b.py |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | Geen test versoepeld om te slagen. knie_eind is strenger (de waarschuwing mag nu nooit komen). rig heeft alleen toevoegingen. benen_vast volgt de nieuwe tekst, heeft een geval erbij (voetstuk) en toetst regellengte | feit | hoog |
| 2 | toets_zips: vingerafdrukken van 7 kernbestanden vernieuwd en los_stuk.py toegevoegd, met verwijzing naar keuring 1.2.31. Dat hoort zo, maar geldt niet als keuring voor de gratis versie | feit | hoog |
| 3 | Bestanden boven 400 regels: rig.py 1659, gewricht.py 632, scharnier.py 580, gesloten.py 578, een_lid.py 539 | feit | hoog |

## Deel C: voor de koper
- Een beginner ziet wat er mis is en krijgt vier stappen die blijven staan terwijl hij ze uitvoert. Het venster van 1.2.31 is weg zodra je verder gaat (zo werken zulke vensters in Blender, niet nagemeten). Leesbaarheid 8, bruikbaarheid 8.
- "Turn each thigh 10-15° outward" vraagt kennis van Pose Mode. Voor een echte beginner blijft dat lastig (vermoeden, midden).

## Moet
Geen.

## Kan
1. **Onterechte weigering bij een arm dicht langs het lijf. Feit, zekerheid hoog.** Robot van 200 mm, 40 plekken rond de schouders, Place joint en Shoulder. Van de 75 plaatsingen die 1.2.31 toelaat, weigert 1.2.32 er 12 met "Another part of the mesh is too close to this limb". Ik heb die 12 met 1.2.31 echt laten snijden: alle delen dicht en uit een stuk, passing groen, geen overlap, kogel vrij. Bij 8 was er niets of hooguit 0,3 mm3 uit het lijf weg: daar is de weigering onterecht. Bij 4 nam 1.2.31 een hapje van 20 tot 51 mm3 uit het lijf: daar is ze te verdedigen. Op het fijne model is dezelfde plek (26,6 / 0,2 / 153,7 mm) ook goed in 1.2.31 en geweigerd in 1.2.32. Oorzaak (vermoeden, hoog): de nieuwe extra punten in een_lid.py (_huid_punten, _kom_punten) maken het omhulsel groter, van 10,0 naar 16,7 mm aan een kant, en het raakt dan 19 vlakjes van het lijf. Omweg voor de koper: de cursor een paar mm verder langs de arm; in dezelfde richting 3 mm verder lukt het wel.
2. **De stappen staan niet waar je klikt. Feit, hoog.** De knop Knee zit onderaan het paneel; na de klik moet je helemaal omhoog scrollen. 1.2.31 toonde de stappen direct bij de muis. De melding wijst wel de weg.
3. **Scripts:** via Python zonder in_beeld blijft de cursor de echte plek, zoals in 1.2.31. Gewone kopers merken dit niet. Feit, hoog.
4. Figure from rig is 5 tot 8 procent trager. Een keer gemeten, zekerheid midden.

## Niet gecontroleerd
- VRoid B en AvatarSample_D met Figure from rig: D was na ruim 10 minuten in geen van beide versies klaar op de drukke machine en mijn meting is toen gestopt; B kwam niet aan de beurt.
- Figure from rig op robot, ridder en cesium: beide versies vinden daar geen bruikbare botten in deze bestanden.
- Of de vier stappen bij vaste benen echt tot een goed figuur leiden; dat heb ik niet nagedaan.
- Tweede gewricht op een echt figuur (alleen op staven), en het venster op 5.2.3, Windows en macOS.
- De volledige testronde, Make figurine, 3MF, en printen.
- Ik had kort meer dan 2 Blenders open (venstertest naast twee metingen); de tijden kunnen daardoor extra ruis hebben.
