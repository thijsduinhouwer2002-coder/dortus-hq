# V2 · montagescript voor de menselijke Short (robot) · wo 23 dec 2026 · niets geplaatst, geen film gemaakt
**Klaar:** `ontwerp/winkelset/short_m_montage.sh` met `short_m_knippen.json`. 23,7 s: 10 knippen van 0,9 tot 2,8 s plus 6 s render. Bestaande scripts zijn niet gewijzigd.

## Commando's (vanuit de repomap)
- Alleen losse beelden: `PROEF=1 bash ontwerp/winkelset/short_m_montage.sh`
- Film zonder geluid: `bash ontwerp/winkelset/short_m_montage.sh`
- Daarna muziek, beeld blijft gelijk: `STIL=<map>/stil.mp4 MUZIEK=<bestand> MUZIEK_BRON="titel, artiest, licentie" bash ontwerp/winkelset/short_m_montage.sh`
- Uitvoer: nieuwe map in `dortus-uitgaven/winkelset-2212/short-m/`. Andere zin: `ZIN=trade` of `ZIN=ugly`.

## Anders dan script c van V1
- **Fout in V1:** `dichtbij2` is de knie, niet de elleboog (GEZIEN in beeld en in `fabriek_opname.py`). Die knip is eruit; het hoofd dat kantelt staat er 1,9 s, met de vlakke onderarm in beeld.
- De openingsvraag stond bij V1 deels over de nog hele robot. Nu staat hij alleen bij de snede; het laatste beeld blijft daar 0,6 s staan.
- De klik op Exploded view en het uit elkaar gaan zitten in een knip, zoals het echt gebeurde.
- Tekst staat op donkere grond, niet over het paneel. "Click Joints" is wel leesbaar in het echte paneel van Blender.

## Beweringen nagekeken
| Zin | Uitslag |
|---|---|
| 1 min 50 of waiting, cut out | KLOPT. `knop.json` en `blender.log`: 110,2 s tussen klik en klaar, op deze HP. De naad zit precies daar (beeld 59 naar 60). Het script stopt als dit getal afwijkt |
| it makes room to bend | KLOPT in Blender. `scharnier_vorm.py` uit de zip van 1.2.30 zet voor de as twee schuine stopvlakken, een open wig. Paneel: 0 tot 140 graden; de arm buigt in de opname tot 99. Over een print zegt dit niets |
| the add-on made the cuts | KLOPT voor de vorm. De kleur niet: ons script kleurde 125 lege vlakken na de klik. Staat nu in de beschrijving |
| a script moves the mouse and the camera | ONVOLLEDIG: het script beweegt ook de arm en het hoofd. Aangepast |

## Welke zin
"ugly or fine?" legt zelf het woord lelijk bij ons product, en "ugly" is dan het makkelijkste antwoord. Even echt:
1. **would you hide this cut or leave it? (gekozen)**: een keuze die een maker echt heeft, zonder oordeel, en beide antwoorden gaan over hoe je hem gebruikt.
2. flat forearm, but he bends. good trade?: eerlijk over de prijs, maar vraagt meer denkwerk.
Welke zin meer reacties geeft, is niet gemeten (GOK).

## Tekst (concept, nog keuren)
**Titel:** Flat cut at the elbow: hide it or leave it?
**Beschrijving:** We make this add-on, Click Joints Pro for Blender. It cuts the forearm flat so the elbow has room to bend. A script moves the mouse, the camera and the robot; the cuts come from the add-on. We put the colors back on the cut faces and left out 1 min 50 of waiting. The last 6 seconds are a 3D render, and results vary by model.
The add-on: first link on our channel page, or https://dortus.com/yt/?utm_source=yt-cut-robot&utm_medium=short&utm_campaign=figuren
**Vaste reactie:** Hide it or leave it? If you'd hide it, what would you put over it?

## Getest en niet getest
- GEZIEN: alle tekst van de gekozen zin op 390 x 693, van de twee andere samen drie beelden; begin en eind van elke knip; zes knipgrenzen op het beeld gelijk aan de opname; weigering bij ontbrekende opname, sprong, tekst buiten beeld, te korte tekst, verkeerde wachttijd en `muziek_hol.ogg`. Geluid met testtoon: klikken vallen op 5,70 en 12,87 s.
- NIET: de hele film in een keer gemaakt, in beweging bekeken of met echte muziek gehoord. Klikgeluid: alleen door code gemaakte tikken gevonden, geen opname, dus weggelaten (`KLIK=` staat klaar).
