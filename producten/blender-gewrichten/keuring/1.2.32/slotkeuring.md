# Slotkeuring Click Joints Pro 1.2.32, geen hap uit de flank, 26 december 2026, aparte keurder
Wat ik keurde: commit 4199b257, /tmp/v/rc1232c.zip (eindversie), naast /tmp/v/rc1232b.zip (vorige) en /tmp/v/rc2.zip (1.2.31, verkocht). Alles gemeten op de computer, niets geprint.

Akkoord: ja

Is een koper beter af dan met 1.2.31? **9 van 10.**

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs |
|---|---|---|---|---|
| 1 | De hap is weg. Plekken 6, 13, 26 en 27 op de robot, Place joint, zelf gesneden: volumes van beide delen gelijk aan 1.2.31, op 5.3.0 en op 4.2.23. De vorige versie nam op 5.3.0 nog 925, 421, 852 en 541 mm3 meer weg. Alles dicht, elk deel een stuk, kogel vrij | feit | hoog | rob_*.log |
| 2 | Gezien op plek 6: het grote platte vlak onder de arm zit alleen in de vorige versie. De eindversie ziet er hetzelfde uit als 1.2.31, op 5.3.0 en 4.2.23 | feit | hoog | plek6.png (van links: 1.2.31, vorige, eind, alle drie 5.3.0; 1.2.31 en eind op 4.2.23) |
| 3 | De logs van de bouwer (80 proeven, 74 geplaatst, hooguit 5 mm3 verschil) heb ik nagerekend. Dat klopt | feit uit zijn logs | hoog | cmp.py |
| 4 | De extra huidpunten werken nog waar ze nodig zijn. 185 proeven op 5.3.0 met gladde figuren: twee benen, benen die snel breder worden, arm naast een lijf, dik lijf, benen met een los knobbeltje aan een kant. Vorige en eindversie: 161 geplaatst, alle 161 goed. 1.2.31: ook 161 geplaatst, maar 43 goed. Bij 114 zat de kogel vast of raakten de delen elkaar, 5 keer waren er losse brokken, met gewoon passing groen | feit | hoog | f_*.log |
| 5 | Zelfde soort figuren op 4.2.23, 75 proeven: eindversie 63 geplaatst en 63 goed, 1.2.31 62 geplaatst en 14 goed | feit | hoog | g42_*.log |
| 6 | Dezelfde vormen met een fijn net, met een nek naast een staaf erbij, 60 proeven: vorige en eind 41 geplaatst en 41 goed, 1.2.31 41 en 40 | feit | hoog | d_*.log |
| 7 | De zwakke plek die ik zocht: een enkel punt aan een kant zet de extra huidpunten al uit. Met knobbeltjes nagebootst: geen vaste kogel en geen slechtere uitkomst. De kompunten vangen dit op (dat laatste is een vermoeden, midden) | feit voor mijn proeven | midden | knob en knob2 in f_c.log |
| 8 | Echte modellen, 89 plekken rond armen, nek en heupen (VRoid A grof, VRoid M, ridder, robot), Place joint op 5.3.0. Geen plek die goed was in 1.2.31 en nu niet. Verschil in weggehaald materiaal hooguit 7 mm3. Van de 52 plaatsingen hadden er 29 twee of meer lussen, vooral op de robot (23); alleen daar doet deze wijziging iets. Op de heupen van VRoid A was er steeds een lus | feit | hoog voor deze plekken | e1_*.log, e2_*.log |
| 9 | 1.2.31 plaatste er 57, de eindversie 52. De 6 nieuwe weigeringen waren in 1.2.31 allemaal snedes met losse brokken en Good fit. Er kwam 1 goede nekplek bij | feit | hoog | zelfde logs |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | De test is herschreven, niet versoepeld: de oude proef met de herkansing blijft via de kom, en een proef voor de huidpunten kwam erbij. In de logs van de bouwer 0 fout op 5.3.0 en 4.2.23; op de vorige versie rood (1 fout, op de juiste regel). Zelf niet opnieuw gedraaid | feit uit zijn logs | hoog |
| 2 | architectuur.md is bijgewerkt en klopt met de code. De code van deze wijziging in de zip is gelijk aan de commit | feit | hoog |

## Moet
Geen.

## Kan
1. De gewone `een_lid.bereid` (gratis versie) zet de extra huidpunten bij een kogel nog altijd aan, zonder deze grens. Dat staat in de code (feit, hoog). Komt deze code in de gratis versie, dan kan de hap daar terugkomen (vermoeden, midden). Kijk ernaar voor de volgende gratis uitgave.
2. Figure from rig houdt het ruime omhulsel en kan dus nog een grotere hap nemen bij een schuine as. Dat is bewust zo gelaten (feit, hoog). Of het echt gebeurt, heb ik niet gemeten (vermoeden, laag).
3. Place joint haalt op een nek of heup van echte figuren soms duizenden mm3 weg. Dat is gelijk aan 1.2.31, dus geen achteruitgang (feit, hoog).

## Niet gecontroleerd
- De knoppen Shoulder, Hip en Neck, scharnieren en Figure from rig in deze ronde. Shoulder staat wel in de logs van de bouwer.
- VRoid A in volle fijnheid (wel de grove versie), en echte modellen op 4.2.23 buiten de vier robotplekken.
- Blender 5.2.3.
- De ridder gaf op de nek geen enkele plaatsing, in geen van beide versies. Die is daar dus niet vergeleken.
- Mijn nek met grof net was niet dicht en viel af; de nek is alleen met fijn net getoetst.
- De volledige testronde, Windows, macOS en printen.
