# Meters

`meters/stand.md` laat elke ochtend zien of ons werk iets beweegt. De workflow `.github/workflows/meters.yml` draait `meters/meet.py` elke dag om 06:30 NL (reserve om 08:10 NL) en commit alleen `meters/` naar main. Handmatig: Actions, Meters, Run workflow (of skill `actions`). Lokaal: `python3 meters/meet.py --droog` (schrijft niets).

## Wat er staat

Bovenaan een korte tabel met de 10 belangrijkste meters en het verschil met de vorige meetdag. Daaronder per groep elke meter met: waarde, verschil, tijd van meten (NL), label en bron-URL.

| Groep | Wat | Bron |
|---|---|---|
| 1. Verkoop | Betaalde verkopen en bruto omzet per product (Click Joints Pro, Click Cuts, Split Pro) per winkel, en per `utm_source`. Ook hoeveel betaalde producten met een code gratis weggingen. | Gumroad: API `/v2/sales` met secret `GUMROAD_ACCESS_TOKEN` (alleen lezen; zonder sleutel, lokaal, uit `organisatie/meten/verkopen.csv` van het scorebord). Superhive: `organisatie/meten/verkopen-superhive.csv` (verkoopmeldingen, met de hand). itch.io en BOOTH: onbekend, geen verkoop-API zonder sleutel. |
| 2. Zoekplek | Plek van ons eerste product bij een zoekterm. 1 is bovenaan, lager is beter. "niet in top N" = niet gevonden in de N uitslagen die de site in één keer geeft. | itch.io zoekpagina (54 uitslagen), Printables openbare GraphQL `searchPrints2` (100), Gumroad Discover JSON (tot 90), Blender Extensions zoekpagina. |
| 2b. Zoekplek per winkel (breed) | `meters/zoekplek.py` meet elke ochtend in dezelfde workflow ±10 termen per winkel (itch.io, Gumroad, Superhive, Blender Extensions, BOOTH, Printables, Thingiverse, Cults3D, DuckDuckGo en Bing voor dortus.com) en schrijft `meters/zoekplek.md` (met nr 1 tot 3 per term) en historie in `meters/zoekplek.csv`. Termen: `TERMEN` bovenaan het script. Thingiverse, Cults3D en Bing staan op onbekend met de reden (sleutel, Cloudflare, bot-uitslagen). | zelfde bronnen plus Superhive-zoekpagina (48), BOOTH-zoekpagina, DuckDuckGo html. |
| 3. Beoordelingen | Aantal beoordelingen per productpagina; BOOTH heeft geen beoordelingen, daar tellen we de hartjes (verlanglijst). | Gumroad `<product>.json` (`ratings.count`), itch.io `ratingCount` in de pagina (ontbreekt = 0), Superhive `reviewCount`, BOOTH `booth.pm/ja/items/<nr>.json` (`wish_lists_count`), Blender Extensions, Printables. |
| 4. Gratis downloads | Downloads van de gratis Click Joints op Blender Extensions, van elk Printables-model en van de gratis Gumroad-producten (alleen met sleutel). | Productpagina's, Printables `userModels`. |
| 5. Steam | Verlanglijsten Hats of the Fallen: handmatig. Kan alleen met een Financial API-sleutel (`STEAM_FINANCIAL_API_KEY`, ontbreekt) en er is nog geen openbare Steam-pagina. | |

**Labels:** GEZIEN = op het meetmoment met curl op de bron gezien. onbekend = kon niet (geen sleutel, pagina weigert, nog niet live); de reden staat erbij en de rest van de meting gaat door. GOK komt hier niet voor: de meter schat niets.

**Geschiedenis:** `meters/geschiedenis.csv` (datum, sleutel, waarde), één regel per meter per dag. Een tweede run op dezelfde dag vervangt de cijfers van die dag.

## Een meter toevoegen

1. Nieuw product of nieuwe pagina: zet hem in de lijst bovenaan `meet.py` (`GUMROAD`, `ITCH`, `SUPERHIVE`, `BOOTH`, `BLENDER`). Een nieuwe zoekterm: in `ZOEK_ITCH`, `ZOEK_PRINTABLES`, `ZOEK_GUMROAD` of `ZOEK_BLENDER`. Printables-modellen komen vanzelf mee.
2. Een nieuwe bron: schrijf een functie die per meter `meet(groep, sleutel, onderwerp, waarde, label, bron, toelichting)` aanroept, of `onbekend(...)` met de reden. Roep hem aan in `main()`. Lees pagina's alleen met `curl()`.
3. Moet hij in de tabel bovenaan: zet zijn sleutel in `KOP`.
4. Test: `python3 meters/meet.py --droog`.

Regels: nooit gegevens van kopers (alleen product, bedrag, `utm_source`, terugbetaald). Sleutels alleen als GitHub-secret in de workflow, nooit in een bestand of in de uitvoer.

## Meting per bron en per knop (sinds 10 dec, uitgebreid 11 dec)

`meters/bronnen.md` en `meters/bronnen.csv`, gemaakt door `meters/bronnen.py`:
- per utm_source: bezoek op dortus.com (Amami) en betaalde Gumroad-verkopen (Gumroad /v2/sales, vers met GUMROAD_ACCESS_TOKEN, anders uit `organisatie/meten/verkopen.csv`), totaal sinds 10 dec en vandaag. Bronnen met een voorvoegsel (`dortus-gids-`, `pers-`) en elke andere utm_source die Amami of Gumroad ziet, komen er vanzelf bij;
- per knop op dortus.com (`data-umami-event`): kliks per dag, en `koop-gumroad-pro` ook per plek;
- Superhive-verkopen uit `verkopen-superhive.csv` (met de hand).
Links die op Blender Extensions, itch of Superhive landen (zoals `*-twijfel`) staan op "niet meetbaar": daar zien wij bezoek noch verkoop per bron. Het script draait in de workflow Scorebord (06:41 UTC, na `scorebord.py`) en in de eigen workflow Bronnen (19:50 UTC, voor het dagrapport; ook te starten met een opdrachtbestand, skill `actions`). Een nieuwe bron of knop: voeg hem toe aan `BRONNEN` of `KNOPPEN` bovenaan het script. Lokaal: `python3 meters/bronnen.py --droog`.
