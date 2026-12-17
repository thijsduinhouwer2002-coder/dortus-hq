# NEK-D-BRON | twee punten in Body_head, kit D

GEZIEN 17 december 2026, 16:15 NL. Bestand: Body_head.stl uit release printkit-d-30cm (sha256 9e968ad0…, gelijk aan raw/parts in dezelfde zip). Geen productwijziging gedaan.

## Oordeel
**Bedoeld detail van de vorm (plooi in de strikknoop), geen verbinding met de kom en geen gat. Geen blokkade voor de kit; wel een nadeel voor een close-up.**

## Bewijs
- [close_voor.png](close_voor.png): de twee donkere punten zijn de diepe plooien links en rechts van de knoop, waar de lussen van de strik in de knoop lopen. [doorsnede.png](doorsnede.png) laat per punt een smalle insnijding zien.
- Maat ([meting.txt](meting.txt), GEZIEN): punt x=417 is 2,1 mm diep en loopt naar één kant open (ring 0,5 mm: laagste rand 0,01 mm boven de bodem), dus een groef. Punt x=452 is 3,2 mm diep en rondom dicht (ring 0,5 mm: rand 3,9 tot 4,4 mm hoger), dus een putje van ongeveer 1 mm breed.
- Kom: afstand tot Body_torso 4,2 en 4,9 mm. Geen open randen in het hoofd (eigen telling [rand.py](rand.py): 0 open, 11 randen met meer dan twee vlakken); de dichtstbijzijnde afwijkende rand ligt 4,6 en 4,8 mm van de punten. Geen verbinding met de kom.
- Geen doorlopend gat: langs de kijkrichting vier snijpunten per straal (strik en hoofd als lagen), de put eindigt in materiaal.

## Wat ontbreekt
- De originele VRoid-bron (VRM) staat niet op de HP; de STL in raw/ is bytegelijk aan de release. Of de plooi in de VRM even diep is, is dus niet nagegaan. GOK: komt uit het samenvoegen van strik en hoofd tot één dichte vorm, want de VRoid-strik is in de bron een losse laag.
- Geen printbewijs. Een putje van 1 mm breed en 3 mm diep kan bij 0,4 mm spuitmond deels dichtlopen; voor de klikwerking maakt dat niets uit.

## Advies
Kit laten zoals hij is. Voor beelden van dichtbij: een hoek kiezen waar de knoop van opzij te zien is, of geen close-up van de strik (sluit aan bij "geen close-up vrijgeven" in controle15.md). Niet wegpoetsen met beeldbewerking.
