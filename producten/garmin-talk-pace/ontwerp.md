# Talk Pace: ontwerp

**Wat:** een Garmin-app die met de microfoon meet hoe lang je op een adem kunt tellen, eerst stilstaand en daarna elke ronde iets sneller. Daaruit komt een hartslaggrens voor rustig lopen, die de app daarna tijdens gewone loopjes bewaakt.

## Het verhaal (Thijs 28 dec: "je moet een droom verkopen")
Je zegt tijdens het lopen steeds "This is my easy pace" en je horloge zegt of dat waar is. Resultaat: rustige loopjes die echt rustig zijn. Tellen is uit de schermen: niemand snapte wat tellen met praten te maken had.
De meting blijft dezelfde: hoe lang houd je het op een adem vol, vergeleken met stilstaan. Een vaste zin die je herhaalt is beter dan vrij praten, want wie nadenkt valt stil en dat lijkt op adem tekort. Nadeel: het onderzoek hieronder deed het met tellen, niet met deze zin. Dat de percentages dan ook gelden is een GOK.

## Waarom op een adem en niet adempauzes tellen
- het bestaat al als onderzochte test (Counting Talk Test);
- je hoeft niet te lezen onder het lopen: het is een korte zin die je onthoudt;
- een lange stilte aan het eind is veel makkelijker te horen dan korte hapjes adem.

Bronnen (GEZIEN): Loose e.a. 2012, 36 mensen, https://pubmed.ncbi.nlm.nih.gov/21904237/ . Mahmod e.a. 2022, 24 mensen, https://doi.org/10.3389/fphys.2022.832647 : 53% van de rusttelling bij 50% hartslagreserve, 48% bij 60%.
De samenhang verschilt sterk per onderzoek (-0,56 in 2022, -0,93 in 2008). De uitslag is dus een schatting, en de app laat zien hoe zeker hij is.

## Keuzes die een GOK zijn
- 47% als grens voor rustig lopen (`Grens.KANTELPUNT`). Het onderzoek gaat over matig en zwaar, niet precies over de rustige zone.
- Rondes van 2 minuten, de eerste 3 minuten.
- 15 seconden boven de grens voordat hij trilt.

## Hoe goed hoort hij het
Getest op de computer met echte gesproken cijfers (Free Spoken Digit Dataset) gemengd met echt hijgen, wind, voetstappen en motoren (ESC-50). Goed = binnen 10% of 0,8 seconde.

| Stem boven het lawaai | Goed | Fout | Zegt "niet gehoord" |
|---|---|---|---|
| 20 dB | 85% | 15% | 0% |
| 14 dB | 81% | 19% | 0% |
| 8 dB | 64% | 19% | 17% |

Deze getallen komen deels van opnames waarop ook is afgesteld, dus reken op iets minder. Daarom: de knop beeindigt het tellen altijd, een ronde kan over, en een uitschieter trekt de lijn niet om.

## Niet getest
Een echt horloge, een echte loper, wind in de microfoon van het horloge, hoeveel batterij het kost, en of het trillen goed voelt.

## Draaien
De bouwstraat `.github/workflows/garmin-talk-pace.yml` doet tests, alle horloges bouwen, de microfoonproef en schermbeelden (tak `schermen`). Letters en icoon: `python3 hulp/maak_fonts.py`.

## Bijgewerkt 28 dec 2026
- Kern van de app is **jouw talking pace**: het tempo en de hartslag waarbij je net nog kunt praten, per persoon gemeten. Tempo klopt alleen op vlakke weg met gps (GOK, niet op een echt horloge getest), daarom waarschuwt de app op hartslag.
- Je zegt steeds "This is my easy pace" op een adem. Oordeel: True, Almost, Not true. Het onderzoek gebruikte tellen; dat deze zin hetzelfde werkt is een GOK.
- Een losse talk check schuift de hartslaggrens hooguit 2 slagen. Een nieuwe test vervangt de uitslag.
- Testronde: de opdracht ("Run a bit faster") staat groot, de hartslag klein.
- Gewone loop: Easy, A bit high, en na 15 seconden te hoog een vol gekleurd scherm met Slow down.
