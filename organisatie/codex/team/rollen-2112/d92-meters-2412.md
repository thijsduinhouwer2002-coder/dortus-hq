# D92: meters bijgewerkt, do 24 dec 2026
**Uitslag:** vijf punten klaar in de werkmap, niets gecommit of geplaatst. Hetzelfde als patch: `d92-meters.patch` (11 bestanden; het deel van D73 zit erin, die patch dus niet nog eens toepassen).
**Nog niet gezien:** een echte run met de Amami-sleutel. Die staat alleen in de workflow; ik testte met nagemaakte antwoorden.

1. **Kliks en utm.** De vijf live pagina's met curl gelezen, ook hun scripts: 24 events en 3 utm-bronnen (`dortus-cj-try`, `dortus-kerst-try`, `joint-check`). Alles staat nu in `meters/bronnen.py`, nagekeken met een script. Ook erbij: D73; `yt-hips-kat-piloot`, `yt-face-tekenpop`, `yt-cut-robot` (D78); `dortus-avatar`, `dortus-kit-knop`, `naar-werkt-het` (D82, tellen pas als die patch geplaatst is).
2. **KeyError 2026-12-15.** Op main slaagde de toets al (22 van 22). De fout kwam uit een kopie van de repo zonder `organisatie/scorebord-data.csv` (nagespeeld, zelfde fout). 15 dec staat alleen daar; het script liet de dag dan stil verdwijnen. Nu valt het terug op `echt.csv`. Bestaande toetsen niet aangeraakt, wel een nieuwe erbij.
3. **itch.io/search** is uit `meet.py`. Onder groep 2 in `stand.md` komt een zin dat dit niet meer wordt gemeten en waarom, vanaf de volgende run. `zoekplek.py` vroeg dezelfde zoekpagina op voor tien termen; daar ook gestopt, met de reden in de tabel.
4. **"land" in plaats van "sessie".** De run werkte wel: 18 en 19 dec werden "sessie". Het script deed hooguit twee dagen per run, de oudste eerst, dus 20 tot en met 22 dec bleven op "land". Nu krijgt elke hele dag van de laatste zes meteen "sessie" (twee vragen per dag). Land per pagina blijft twee dagen per run. 17 dec en ouder blijven "land": Amami geeft die niet meer.
5. **Tabel:** `meters/nieuwe-paginas.md`, bij elke run van `bronnen.py` opnieuw gemaakt; `bronnen.yml` en `scorebord.yml` nemen hem mee. Nu nog leeg: alleen hele dagen tellen, de eerste is 24 dec. Eerste cijfers na het Scorebord van 25 dec.

## Toetsen, letterlijk
- `python3 meters/echt_test.py`: "Ran 25 tests" "OK"
- `python3 meters/nieuwe_paginas_test.py` (nieuw): "Ran 10 tests" "OK"
- `python3 meters/proef_hulppagina_test.py`: "Ran 8 tests" "OK"
- `python3 organisatie/controle/scorebord_paginas_test.py`: "Ran 10 tests" "OK"

## Goed om te weten
- `mazepuzzlebox-klaar` gaat vanzelf af bij het openen. Als gebruik telt daarom alleen de download.
- Het doolhofdoosje, de Bone Heat-check en de hulppagina hebben geen knop naar een gratis versie: "n.v.t.".
- De tabel telt eigen bezoek en automaten mee.
- **Niet aangepast, wel tegen onze regels:** `meet.py` en `zoekplek.py` vragen elke dag extensions.blender.org op (regel 19) en sturen een browsernaam mee (regel 15). Stoppen kost ons de teller van de gratis downloads (1317 op 23 dec). Dat is een keuze voor de hoofdchat.

## Volgende stap
Committen en pushen, daarna `bronnen.yml` starten met een opdrachtbestand. Goed als 20 tot en met 23 dec in `meters/echt.md` op "sessie" staan.
