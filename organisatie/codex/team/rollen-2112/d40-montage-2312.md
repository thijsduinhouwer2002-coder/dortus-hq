# D40 · menselijke montage voor elk figuur · wo 23 dec 2026, klaar do 24 dec 00:13 · niets geplaatst, geen film gemaakt
**Klaar:** `ontwerp/winkelset/short_n_montage.sh` plus knippenbestanden. `short_m_montage.sh` en `fabriek*.*` zijn niet gewijzigd.
**Lijsten:** `short_n_<figuur>.json` in dezelfde map; uitleg en deellengtes in `short_n_sjabloon.json`.

## Commando's (vanuit de repomap)
- Losse beelden: `PROEF=1 bash ontwerp/winkelset/short_n_montage.sh tekenpop` (of `kat-piloot`, `vroid-g-gezicht`, later `vroid-e`)
- Film zonder geluid: `bash ontwerp/winkelset/short_n_montage.sh tekenpop`
- Muziek eronder, beeld blijft gelijk: `STIL=<map>/stil.mp4 MUZIEK=<bestand> MUZIEK_BRON='<letterlijke regel uit d41>' bash ontwerp/winkelset/short_n_montage.sh tekenpop`
- Podium: `RENDER=0` of `RENDER=2.4` ervoor. Eigen lijst: pad als tweede woord. Uitvoer: nieuwe map in `dortus-uitgaven/winkelset-2212/short-n/`, met `plaatstekst.txt` (concept: titel, beschrijving met muziekregel, reactie).

## De films (allemaal zonder podium)
| Lijst | Duur | Opbouw | Zin en vraag | Stand |
|---|---|---|---|---|
| tekenpop | 14,6 s | 7 stukken, rustig; leeg hoofd aan begin en eind | 187,558 faces and no face. ten parts now, still no face | proef 2 goed (24 dec) |
| kat-piloot | 14,0 s | 8 stukken; opent op het kantelende hoofd, eindigt op het losse hoofd | his head moves, his hips don't. add them by hand or leave him? | proef 2 goed (24 dec) |
| vroid-g-gezicht | 15,1 s | eerste keus van D42; voor en na Make watertight | she had normal eyes before this step | proef goed |
| vroid-e | 11,2 s | 6 stukken; groene lijn, dan Exploded view | looks like it cut her dress. it didn't, still one piece | proef goed (24 dec), tekst niet gekeurd |

## Wat het script extra weigert (naast alles van short_m)
Tekst over figuur of paneel (elke 0,4 s gemeten) · overgeslagen gewricht dat de lijst niet noemt · wachttijd die niet in beeld staat of niet klopt (`{wacht}` vult hem uit de opname) · getal in beeld zonder regel in een logboek (`feiten`) · makersnaam die ontbreekt in de beschrijving · opbouw die meer dan 70% op een andere lijst lijkt · figuur dat in de fabriek afviel.

## Getest
- GEZIEN op 390 x 693: alle tekst van tekenpop, kat en vroid-g, begin, midden en eind; en het eerste en laatste beeld van elke knip. Bladen: `short-n/proefbladen-d40/`.
- De meting werkte echt: de eerste zin van de tekenpop lag over zijn hoofd (15%) en die van vroid-g over haar haar (41%). Beide verplaatst.
- Weigeringen gedraaid: sprong, te lang, te kort leesbaar, buiten het vak, verkeerde of ontbrekende wachttijd, getal, heupen, makersnaam, opbouw, muziek zonder bron, `muziek_hol.ogg`.
- Filmdeel getest met drie stukjes van 0,5 tot 1,5 s: zonder podium, met podium van 1,2 s, en met de opname van 60 beelden per seconde. Knip en tekst wisselen op het juiste beeld.
- NIET: een hele film gemaakt, in beweging bekeken of met muziek gehoord. Het geluidsdeel komt uit short_m en is hier niet opnieuw gedraaid.

## Voor de hoofdchat
- De kat heeft in het podiumbeeld witte vlakken op kap en jas; daarom staat het uit.
- vroid-e: "it cut through her skirt" is vervallen: in `los_draai` blijft de jurk een stuk met de romp (GEZIEN). Nog zichtbaar: witte spikkels in de pony en blauwe vlakken op de mouw. Rekentijd 24 min 45, gemeten terwijl er meer draaide.
- vroid-g: het grijs zet ons script, dat staat in de beschrijving. Het gezicht is echt lelijk (zie twijfel van D42).
- Alle Engelse tekst moet nog apart gekeurd worden. Dat dit meer kijkers geeft, is GOK.
- Kat en tekenpop hebben sinds 24 dec 01:35 de tekst en volgorde uit `keuring-d40-2412.md`. Bladen: `*-v2-*.jpg`. De versies van D42 niet ook plaatsen.
