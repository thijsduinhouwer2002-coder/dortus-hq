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
