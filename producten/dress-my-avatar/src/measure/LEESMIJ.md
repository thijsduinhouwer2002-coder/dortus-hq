# Meten

`measure(avatar, garment, fitted)` in `index.ts` geeft wat `Measured` in `../model.ts` afspreekt, met extra uitleg erbij. Los van het passen gemaakt: de code van `src/fit` is niet gelezen.

- `node src/measure/tabel.mjs` meet alle 15 combinaties. Met `--eigen` meet hij de outfits op hun eigen lijf.
- `--zonder-lijf` geeft het passen alleen de kleding mee, niet het lijf waarvoor die gemaakt is. `--zelfgemaakt` meet de jas, rok en broek uit `modellen/eigen`.
- Eerst `node modellen/haal.mjs`. Zonder die modellen slaat `npm test` deze tests over.

**Grenzen, vast:** in elke houding onder 1 procent, en onder 60 seconden.

## Hoe het telt
- Van elk lijfpunt gaat een lijn van het bot naar de huid en verder naar buiten. Hangt er buiten de huid stof, dan is het punt bedekt. Zit de stof alleen onder de huid, dan steekt het punt erdoor.
- Welke punten onder de kleding horen, ligt vast in de ruststand. Het percentage is een deel van die punten, niet van het hele lijf. Dat is strenger.
- Komt een heel bot in een houding door de stof naar buiten, dan telt alles wat eraan zit mee.
- "Tussen de punten" is dezelfde telling midden op de driehoeken. Is dat veel hoger, dan zit de stof alleen bij de punten goed.
- "Bloot" is huid die vrijkomt zonder door de stof te gaan, zoals onder een rok bij het zitten. Dat keurt niet af.
- Rek is de lengte van elke rand in alle acht houdingen, gedeeld door de lengte in het oorspronkelijke kledingstuk. Voor rek staat geen grens in het opdrachtblad, dus die keurt ook niet af. Wel bekijken.

## Wat het niet ziet
- Doorzichtige stukken in de textuur van de kleding tellen als stof.
- Stof die door andere stof steekt, en of het mooi zit.
- Kleding die netjes meebeweegt maar op de verkeerde plek zit, bijvoorbeeld een te hoge broekrand.
- Bij oksels, lies en zomen kan een paar tiende procent te veel geteld worden. Rond 1 procent dus ook kijken.
- Steekt een losse mouw in de romp van een jas, dan telt de oksel te veel. Bij de zelfgemaakte jas met de armen naar voren was 50 tot 67 procent van de getelde punten van buiten niet te zien. De telling is daar niet op aangepast.

## Uiterlijk: drie losse toetsen
In `looks.ts`. Ze veranderen niets aan de uitslag op doorsteken, die blijft er los naast staan.
- **Rok als bord:** deel van de rok dat bij het zitten plat of omhoog staat, terwijl er binnen 5 cm geen lijf is. Telt voor alles wat om beide benen samen hangt, dus ook een lange jas, als het minstens 5 cm onder het kruis doorloopt.
- **Trekt bij schouder:** deel van de stof rond de schouders dat meer dan 1,5 keer zo ver rekt als de rest van het kledingstuk. Een groter lijf telt dus niet als trekken.
- **Stof door stof:** deel van de stof dat door andere stof steekt. Wat in het origineel in de ruststand al door elkaar zat, zoals knopen, telt niet mee.

**Grenzen, vast:** rok onder 19 procent, schouder onder 20 procent, stof door stof onder 12 procent.

**Waarom deze:** voor stof die er lelijk uitziet bestaat geen vaste maat. Daarom is de slechtste originele outfit op zijn eigen lijf genomen die er met het oog goed uitziet, maal 1,25, naar boven afgerond. Rok 14,9, schouder 15,7 en stof door stof 9,5 procent. De factor 1,25 is een keuze, geen gemeten grens van wat klanten zien.

- De jurken van Victoria_Rubin (45,8) en HairSample_Female (44,0) staan ook op hun eigen lijf als een bord omhoog, want deze meting kent geen zwaartekracht en geen zwaaiende botten. Ze zijn geen voorbeeld voor de grens en worden gewoon afgekeurd.
- De grenzen zijn gekozen voordat deze toetsen op gepaste kleding zijn gedraaid. Plaatjes van gepaste kleding uit de eerste meting waren toen al wel gezien.
- In de tabel staat tussen haakjes hoe dezelfde outfit op zijn eigen lijf scoort.

## Bekende fout: een broek bij het hurken
Uitgezocht op fc19eb89d. De telling en de grens zijn hiervoor **niet** aangepast. Alles hieronder is in de hurkhouding.

| | Geteld | Van buiten zichtbaar | Waar |
|---|---|---|---|
| broek op HairSample_Female | 28 van 880, 3,18% | 16 | 16 enkel en voet onder de zoom, 10 knieholte, 2 bovenbeen |
| broek op fem_vroid | 22 van 1233, 1,78% | 14 | 14 enkel en voet onder de zoom, 8 knieholte |
| broek op masc_vroid | 17 van 1231, 1,38% | 10 | 10 enkel en voet onder de zoom, 6 knieholte, 1 bovenbeen |
| Seed-san op HairSample_Female | 21 van 1769, 1,19% | 11 | 9 kruis (zichtbaar), 2 bij de zoom (zichtbaar), 6 knieholte, 4 heup en bovenbeen |

- Geen enkel punt zit in het andere been of in de andere pijp.
- **De enkels bij de broek steken nergens doorheen.** Ze komen onder de zoom vandaan en horen onder "bloot".
- Oorzaak: bij diep hurken loopt de lijn van het bovenbeenbot door een plooi in de knieholte, er eerst in en dan weer uit. De meting ziet alleen "eruit" en rekent dan het hele onderbeen en de voet als buiten de stof.
- Mogelijk herstel, staat sinds kort als tweede getal naast de officiële telling (`repaired`, laatste kolom voor uiterlijk). **De officiële uitslag verandert er niet door**, tot Thijs of de HP-chat het goedkeurt: tel erin en eruit tegen elkaar weg. De broeken komen dan op 0,23, 0,00 en 0,08 procent en zelfgemaakt gaat van 5 naar 8 van 9. De gewone tabel blijft 14 van 15 en zonder lijf 13 van 15. Alle 14 tests blijven goed. Op het eigen lijf gaat Sakurada van 1,16 naar 0,87 procent.
- Seed-san op HairSample_Female blijft ook met dat herstel op 1,19 procent. Het gat in het kruis is echt en van voren te zien.

## Samen
De tabel telt ook hoeveel combinaties op doorsteken en uiterlijk allebei goed zijn. **Vaste grens, van het opdrachtblad:** 11 van 15 gewoon en 9 van 15 zonder lijf. Dat telt met de officiële uitslag, niet met het tweede getal.

### Nagekeken door iemand die niet aan passen of meten werkte
- De diagnose klopt: het bot gaat bij hurken erin en 54 tot 56 mm verder weer uit.
- De eerste versie van het tweede getal klopte niet. Bij gevoerde stof telde hij tot vijf keer te laag, omdat voering en buitenkant ook "erin, eruit" geven. Nu tellen twee kruisingen binnen 3 cm als één wand. Daar is een test bij gekomen.
- Wat overblijft: een plooi smaller dan 3 cm telt nog te streng, een wand dikker dan 3 cm glipt er nog door.
- Een gevoerd pak dat goed zit, haalde bij de controle officieel al 1,2 tot 2,0 procent. Dat is een aparte zwakte van de telling en is niet opgelost.

Stand 23 dec: Dress My Avatar ligt stil (opdracht 8). Het tweede getal is niet goedgekeurd en blijft een voorstel. Officieel is zelfgemaakt 5 van 9.
