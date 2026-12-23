# M51: meter per losse pagina, 23 dec 2026
**Uitslag:** gebouwd en getest met nagemaakte antwoorden, nog niet met de echte Amami (geen sleutel gelezen, geen workflow gestart). Niets gecommit.

## Hoe hij draait
Vanzelf mee in de workflow Scorebord, elke dag na 06:30 UTC. De workflow hoefde niet te veranderen: hij commit `organisatie/meten/` al. **Pushen van `scorebord*.py` start meteen een run.** Doe dat vandaag: 17 dec valt morgen buiten bereik en hoort bij de vergelijking.

## Wat hij bewaart
- Nieuw: `organisatie/meten/paginas.csv` met datum, pad, bezoekers, bezoeken, weergaven. Alleen hele dagen, Amsterdamse tijd. De eerste run haalt ook de zes dagen ervoor op. Een opgeslagen dag wordt nooit herschreven.
- Alleen tellingen per pad, zonder alles na `?`. Onze 404-pagina telt ook mee, dus een bezoeker kan een pad verzinnen. Vreemde paden (apenstaart, zes cijfers op rij, hoofdletters, sleutels) tellen samen als `(anders)`. Een verzonnen pad van gewone woorden blijft wel staan.
- Nieuwe groepen in het scorebord: Click Bind, Japans (alles onder /ja) en Koreaans (alles onder /ko).
- **Breuk in "overig":** die groep wordt lager vanaf 23 dec, want deze pagina's zaten erin. Oude dagen blijven staan en tonen "?" bij de nieuwe groepen.
- Het oude getal per pagina is volgens de broncode van Umami het aantal **bezoekers**, niet bezoeken. Het M42-rapport noemt het bezoek; het nieuwe bestand houdt ze uit elkaar.

## Getest
- `python3 organisatie/controle/scorebord_paginas_test.py`: 10 goed. Bestaande toetsen herkomst (15) en codes (5) goed.
- Oude en nieuwe versie met hetzelfde antwoord: alleen "overig" verschilt, drie groepen erbij. Hele stroom nagespeeld: geen oude regel weg uit `scorebord-data.csv` of `meten/dag.csv`.
- Amami kent het adres `metrics/expanded` (400 zonder sleutel, een onzinadres geeft 404; GEZIEN). Of onze sleutel het mag lezen, blijkt pas bij de eerste run. Zo niet, dan bewaart hij alleen bezoekers en meldt dat.

## Controleren na de eerste run
1. Staat `organisatie/meten/paginas.csv` op main, met 17 tot en met 22 dec?
2. Zijn bezoeken en weergaven gevuld? Leeg betekent dat Amami het uitgebreide adres weigerde.
3. Staat er iets over losse pagina's onder "Meldingen van deze run" in `organisatie/scorebord.md`?
4. Tel de weergaven van 22 dec op: dat hoort rond de 73 van de hele site te liggen.
5. Bleef de run onder 15 minuten? Vanochtend was het 9 minuten; de eerste run duurt ongeveer 1 minuut langer (GOK).

## Vergelijken op 30 december
`python3 organisatie/codex/team/rollen-2112/m51-vergelijk.py`, na de ochtendrun: 17 t/m 22 dec tegen 24 t/m 29 dec. De lijst staat in `m51-paginas-2312.csv`. Nieuw vandaag:
- /click-joints/free/
- /click-bind/gids/bone-heat-weighting-failed/ en dezelfde onder /ja/
- /ko/click-joints/
- /click-bind/gids/automatic-weights-alternatives/

Verder 12 aangepaste pagina's en 26 met alleen de kerstregel, die na 27 dec 06:59 verdwijnt. Kerstdagen en automaten maken het beeld ruw: bij minder dan 10 bezoeken per pagina geen conclusie trekken.
