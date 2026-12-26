# Slotkeuring Click Joints Pro 1.2.31 (kandidaat n11), 26 december 2026, aparte keurder
Alleen het verschil tussen commit 5e96974ea (n10) en f476d43f4 (n11). Zip `/tmp/cj/pro-n11.zip`, sha256 begint met 0eb3ba4b. In de zip verschillen precies vijf bestanden van n10: `benen_vast.py`, `figuur.py`, `rig.py`, `scharnier.py`, `verlies.py`. Alles is gemeten op de computer. Er is niets geprint.

Akkoord: ja

Geen moet-punten. Een punt voor het uitbrengen: een toets op 5.3.1 is wankel (kan-punt 1). Dat ligt aan de toets, niet aan deze wijziging.

## A. Controle op verlies ver van het gewricht

| Vraag | Uitslag | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| Hoofd van Soldier heel (5.3.1) | ja | feit | hoog |
| Buik en borst van Xbot heel (4.2.23) | ja | feit | hoog |
| Robotenkels terug | ja | feit | hoog |
| Ridderknie terug | ja | feit | hoog |
| Gewone figuren verliezen niets | klopt | feit | hoog op 5.3.1 |

- **Soldier, 5.3.1.** STL's van de bouwer zelf nagemeten: 3 gewrichten, 60.481 mm3 weg, per brok gelijk aan n10. Bij het hoofd is niets weg. Wat weg is, zit bij de linkerelleboog en de knieen. Beeld: `/tmp/keurM/shots/fig.png`.
- **Xbot, 4.2.23.** STL's van de bouwer zelf nagemeten: 2 knieen, 8.691 mm3 weg, alleen bij de knieen, gelijk aan n10. De verkochte 1.2.30 haalt hier 22.790 mm3 weg, met happen uit buik (7.800) en borst (3.310). De nieuwe controle keurde volgens het logboek 14 elleboogsneden af. De ellebogen komen er daardoor niet, net als in n10. 1.2.30 plaatste beide ellebogen en een knie, maar met die happen uit het lijf.
- **Robotenkels.** `toetsen_robot_meer` zelf gedraaid. Op 5.3.1 drie keer: steeds 11 gewrichten met beide enkels 0 tot 90 graden en beide knieen 0 tot 120. Twee keer 0 fout, een keer 1 fout in een ander onderdeel (kan-punt 1). Op 4.2.23: 0 fout.
- **Ridderknie.** `toetsen_meshy_rig` met man_backpack en knight_yellow zelf gedraaid: 0 fout op 5.3.1 en op 4.2.23. Op 5.3.1 heeft de ridder beide knieen, 0 tot 120 graden, drie dichte delen van elk een stuk.
- **Gewone figuren, 5.3.1, zelf gedraaid.** Aantallen en hoeken zijn bij alle negen gelijk aan n10: Xbot 7, VRoid fem 9, readyplayer.me 5, Orion 7, Mixamo 7, Samba 6, Michelle 7, Victoria 8, RobotExpressive 4. Ook het verdwenen volume is gelijk. Alle delen zijn dicht, zonder overlap in rust. Bij Orion week mijn dichte model zelf af van dat in de nakeuring, zie kan-punt 3.
- **Andere houdingen, 5.3.1, zelf gedraaid.** Hier zitten armen of benen dicht bij het lijf, dus hier zou een ruimere grens schade kunnen doorlaten. Xbot met gebogen armen 5, in stap 6, zittend 7: gelijk aan n10. Verdwenen volume ook gelijk (armen gebogen: 21.900 tegen 21.903 mm3).
- **Stille schade.** Geen enkel deel van deze negen figuren en drie houdingen draagt het merk `cj_verlies`.
- **Wat hij in theorie doorlaat (codelezing, vermoeden).** Verlies tussen het buigbereik en de ruimere straal (0,6 keer het bot, minstens 15 mm) wordt niet meer geweigerd. Op geen figuur gezien, en 1.2.30 liet dit ook toe.

## B. De uitleg "The legs are joined" blijft staan
Echt venster op 5.3.1, 1600 px breed, echte muis op de knoppen en modellen, cryptovoxels.glb op 30 cm. Het verbergen van de kopieen en het draaien van de benen deed ik met een script.

| Moment | Vak te zien | Beeld in `/tmp/keurM/shots/` |
|---|---|---|
| Na Figure from rig met vaste benen | ja | `a4.jpg` |
| Stap 2: rig gekozen | ja | `b1.jpg` |
| Stap 2 en 3: rig in Pose Mode | ja | `b2.jpg` |
| Stap 4: eerste model gekozen | ja | `b5.jpg` |
| Na Make watertight op dat model | ja | `b6.jpg` |
| Na geslaagde Figure from rig (8 gewrichten) | weg | `b7.jpg` |
| Daarna de rig weer gekozen | weg | `b8.jpg` |
| Losse bol zonder rig in dezelfde scene | nee | `b3.jpg` |
| Ander figuur met eigen rig in dezelfde scene | nee | `b4.jpg` |

Alle regels zijn helemaal leesbaar. Na het slagen staat het merk op geen enkel object meer. Feit, zekerheid hoog. Kan-punt 1 uit de nakeuring is hiermee opgelost.

## Moet
Geen.

## Kan (mag later)
1. **`toetsen_robot_meer` is op 5.3.1 wankel en kan de testronde rood maken.** Feit, hoog. Een van mijn drie keer met n11 gaf hij "A3 Left ankle: weggevallen voet gevangen (6% > 6%)". De bouwer had 9% en 0 fout. De gemeten waarde springt per keer: links 6 tot 12%, rechts 11 tot 14%, met een grens van 6%. De gemeten functie `rig.verloren_stuk` is precies gelijk aan die in 1.2.30. Met 1.2.30 kreeg ik links 9% en 12%, dus ook daar is de marge klein. Waarschijnlijke oorzaak (vermoeden): Make watertight geeft elke keer een iets andere mesh (273.112 tegen 273.120 vlakken) en de functie prikt maar ongeveer 400 punten. Oplossing in de toets: meer punten nemen. Wordt GitHub rood op precies deze regel, dan is dat geen nieuwe fout in de extensie.
2. **Het vak blijft hangen als je na het openen de knop Knee gebruikt in plaats van Figure from rig.** Feit, hoog. De knie lukt en op de nieuwe delen is het vak weg. Kies je daarna de rig, het eerste model of een oude kopie, dan staat het er weer, omdat de oude kopie het merk houdt. Alleen `Figure from rig` roept `klaar` aan. Het hindert niets.
3. **Make watertight geeft bij Orion niet elke keer hetzelfde haar.** Feit, hoog. Bij mij bleven in het hoofd drie losse brokjes over (31, 32 en 112 mm3) en vielen 588 dunne haarstukjes weg; in de nakeuring waren dat er 46 en geen los brokje. Dat komt niet door deze wijziging: negen keer alleen Make watertight (n11, n10 en 1.2.30, elk drie keer) gaf steeds een ander aantal vlakken, met alle drie dezelfde buitenmaat zonder de haarpunten (297 in plaats van 300 mm). De opmerking in de nakeuring dat de brokjes uit n7 weg zijn, was dus geluk en geen reparatie. De melding noemt de weggelaten haarstukjes en het losse stuk in het hoofd wel. Geen moet: de verkochte versie doet bij het dichtmaken hetzelfde.
4. De overige kan-punten uit de nakeuring (3 tot 6) gelden nog.

## Niet gecontroleerd
- Soldier (5.3.1) en Xbot (4.2.23) zelf opnieuw draaien; ik mat de uitvoer van de bouwer.
- Andere figuren op 4.2.23 met n11 dan Xbot, de robot, de ridder en man_backpack.
- Hoeveel er bij de robotenkel en de ridderknie precies wordt weggesneden; alleen de uitslag van de toetsen.
- Het venster op 4.2.23, Windows en macOS.
- De testronde op GitHub voor deze commit.
- Printen, passing en sterkte.
