# Hol 2.0 kernlus: headless koper (Olaf, #462, 29 nov)

Script: `producten/steam-hol/godot/systemen/toetsen/koper_hol2.gd` (`-- zaden=12 duur=900`). De koper kijkt elke seconde: oogst elke rijpe hoed, koopt een tuinbed als alle bedden vol zijn (tot 4) en koopt anders een valluik op de beste plek (eerste val op de plek van de les). Uitslag per zaad in `koper-12-zaden-900s.csv`. Alles GEZIEN (Linux, Godot 4.3, op tak hol2-proef).

| eis (#462) | mediaan | slechtste | klopt |
|---|---|---|---|
| eerste koop vóór 90 s | 1 s | 1 s | ja (startgoud 25, valluik 20) |
| tweede koop vóór 120 s (Daan #463 kan 1) | 39 s | 72 s | ja |
| langste stuk zonder koop of oogst onder 120 s | 43,5 s | 70 s | ja |
| verdieping 3 tussen minuut 6 en 12 | 528 s (8,8 min) | 383 s en 634 s (6,4 en 10,6 min) | ja |

Wat ik aan de getallen van het bouwblad veranderde, en waarom (eerste runs, zelfde koper):
- valluik 25 naar 20, stekelput 40 naar 35, tuinbed 30 naar 25: met 25 kwam de tweede koop pas op 130 tot 554 s.
- helden 9 tot 16 s naar 8 tot 13 s, en de eerste 2 minuten 4 tot 7 s; helden lopen 28 in plaats van 20 spelpx/s.
- na 30 s zonder vangst valt de volgende held die over een val loopt zeker (zoals main, #134); zonder dit bleef één zaad op 2 vallen hangen.
- verdieping 3 bij 38 hoeden (was 15; met 15, 20, 28 en 35 ging hij in sommige zaden al voor minuut 6 open), verdieping 4 bij 80 (alleen bij Height 168 of 216).
- de les wijst de plek op verdieping 1 aan die een held het snelst haalt, en zolang er nog niets gevangen is komen helden langs die kant binnen: eerste vangst in de film op 22 s (was 47 tot 69 s).
- Daan #463 moet 1: een held die de schat haalt pakt 2 goud en vlucht zonder hoed. Moet 3: een hoed bij volle bedden gaat meteen naar de toren.

Wat niet klopt (voor Sanne): na ±5 minuten zijn alle plekken op de route bebouwd en spaart de koper op tot 493 tot 959 goud aan het eind (mediaan 698). "Altijd iets te kopen binnen 3 min" klopt dus alleen tot verdieping 3 opengaat. Er moet een uitgave bij (stekels in plaats van een luik, een groter bed, of iets voor Gloop).
