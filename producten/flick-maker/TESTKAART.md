# Testkaart: vind de speling van jouw printer
Drie kleine buisjes met een kern erin, 26 mm breed en 40 mm hoog. Ze staan klaar in `voorbeelden/`. Print ze samen, **rechtop, zonder steun, zonder brim, op 100% grootte**, met je gewone 0,4 mm spuitmond en 0,2 mm laagjes.

| Volgorde | Bestand | Op het buisje | Kern steekt uit als je printer precies print |
|---|---|---|---|
| 1 | `teststuk-0.4.stl` | 0.4 | 20 mm |
| 2 | `teststuk-0.3.stl` | 0.3 | 15 mm |
| 3 | `teststuk-0.5.stl` | 0.5 | 25 mm |

**Zo meet je:** duw de kern met je vinger van onderaf omhoog tot hij vastloopt. Trek één keer stevig. Meet met een liniaal hoeveel mm de kern boven het buisje uitsteekt. Elke 5 mm is 0,1 mm speling: steekt hij bij 0.4 maar 16 mm uit, dan is je echte speling 0,32 mm.

**Wat vul je daarna in?** Neem per stukje: mm gedeeld door 50, min het getal op het buisje. Het gemiddelde is de afwijking van je printer. Vul in: 0,4 min die afwijking. In het voorbeeld: 0,32 min 0,40 is min 0,08, dus vul je 0,48 in. (De kern rekent dit uit met `spelingUitTest`.)

## Formulier
1. Welke printer, welk filament en welke laaghoogte?
2. Welke stukjes kwamen los met de hand? (0.3 / 0.4 / 0.5)
3. Hoeveel mm steekt de kern uit, per stukje dat loskwam? En blijft hij staan als je hem op zijn kop houdt?

**Kwam niets los?** Dan print je printer te dik: stel eerst de materiaalstroom bij. **Valt een kern er bovenaan uit?** Schrijf dat op, ook dat is een antwoord.
