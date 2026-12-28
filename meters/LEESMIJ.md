# Meters

`meters/stand.md` laat elke ochtend zien of ons werk iets beweegt. De workflow `.github/workflows/meters.yml` draait `meters/meet.py` elke dag om 06:30 NL (reserve om 08:10 NL) en commit alleen `meters/` naar main. Handmatig: Actions, Meters, Run workflow (of skill `actions`). Lokaal: `python3 meters/meet.py --droog` (schrijft niets).

## Wat er staat

Bovenaan een korte tabel met de 10 belangrijkste meters en het verschil met de vorige meetdag. Daaronder per groep elke meter met: waarde, verschil, tijd van meten (NL), label en bron-URL.

| Groep | Wat | Bron |
|---|---|---|
| 1. Verkoop | Betaalde verkopen en bruto omzet per product (Click Joints Pro, Click Cuts, Split Pro) per winkel, en per `utm_source`. Ook hoeveel betaalde producten met een code gratis weggingen. | Gumroad: API `/v2/sales` met secret `GUMROAD_ACCESS_TOKEN` (alleen lezen; zonder sleutel, lokaal, uit `organisatie/meten/verkopen.csv` van het scorebord). Superhive: `organisatie/meten/verkopen-superhive.csv` (verkoopmeldingen, met de hand). BOOTH: `organisatie/meten/verkopen-booth.csv` (met de hand uit de verkoopmail in thijs@dortus.com; yen als kaal getal, dus `3000`, wordt niet omgerekend naar dollars). itch.io: onbekend, geen verkoop-API zonder sleutel. |
| 2. Zoekplek | Plek van ons eerste product bij een zoekterm. 1 is bovenaan, lager is beter. "niet in top N" = niet gevonden in de N uitslagen die de site in één keer geeft. | Printables openbare GraphQL `searchPrints2` (100). itch.io en Blender Extensions sinds 24 dec niet meer: robots.txt verbiedt het. Gumroad Discover sinds 28 dec niet meer: de voorwaarden verbieden het. |
| 2b. Zoekplek per winkel (breed) | `meters/zoekplek.py` meet elke ochtend in dezelfde workflow ±10 termen per winkel (itch.io, Gumroad, Superhive, Blender Extensions, BOOTH, Printables, Thingiverse, Cults3D, DuckDuckGo en Bing voor dortus.com) en schrijft `meters/zoekplek.md` (met nr 1 tot 3 per term) en historie in `meters/zoekplek.csv`. Termen: `TERMEN` bovenaan het script. Thingiverse, Cults3D, Bing, itch.io en Blender Extensions worden niet opgevraagd en staan op onbekend met de reden (sleutel, weigert curl, robots.txt). | zelfde bronnen plus Superhive-zoekpagina (48), BOOTH-zoekpagina, DuckDuckGo html. |
| 3. Beoordelingen | Aantal beoordelingen per productpagina; BOOTH heeft geen beoordelingen, daar tellen we de hartjes (verlanglijst). | Gumroad `<product>.json` (`ratings.count`), itch.io `ratingCount` in de pagina (ontbreekt = 0), Superhive `reviewCount`, BOOTH `booth.pm/ja/items/<nr>.json` (`wish_lists_count`), Printables. Blender Extensions sinds 24 dec niet meer. |
| 4. Gratis downloads | Downloads van de gratis Click Joints op Blender Extensions, van elk Printables-model en van de gratis Gumroad-producten (alleen met sleutel). | Blender: met de hand, zie hieronder. Printables `userModels`, Gumroad-API. |
| 5. Steam | Verlanglijsten Hats of the Fallen: handmatig. Kan alleen met een Financial API-sleutel (`STEAM_FINANCIAL_API_KEY`, ontbreekt) en er is nog geen openbare Steam-pagina. | |

**Labels:** GEZIEN = op het meetmoment met curl op de bron gezien. onbekend = kon niet (geen sleutel, pagina weigert, nog niet live); de reden staat erbij en de rest van de meting gaat door. GOK komt hier niet voor: de meter schat niets.

**Geschiedenis:** `meters/geschiedenis.csv` (datum, sleutel, waarde), één regel per meter per dag. Een tweede run op dezelfde dag vervangt de cijfers van die dag.

## Een meter toevoegen

1. Nieuw product of nieuwe pagina: zet hem in de lijst bovenaan `meet.py` (`GUMROAD`, `ITCH`, `SUPERHIVE`, `BOOTH`). Een nieuwe zoekterm: in `ZOEK_PRINTABLES`. Printables-modellen komen vanzelf mee.
2. Een nieuwe bron: schrijf een functie die per meter `meet(groep, sleutel, onderwerp, waarde, label, bron, toelichting)` aanroept, of `onbekend(...)` met de reden. Roep hem aan in `main()`. Lees pagina's alleen met `curl()`.
3. Moet hij in de tabel bovenaan: zet zijn sleutel in `KOP`.
4. Nieuwe site: lees eerst robots.txt met curl. Verboden of geweigerd is niet meten; zet hem dan in `GEWEIGERD` in `meters/netjes_test.py`.
5. Test: `python3 meters/netjes_test.py` en `python3 meters/meet.py --droog`.

**Blender-downloads met de hand (sinds 24 dec).** extensions.blender.org weert automaten, dus geen script vraagt die site op. Kijkt de hoofdchat in Chrome op https://extensions.blender.org/add-ons/click-joints/, dan zet hij onderaan `meters/blender-downloads.csv` een regel `datum,getal`, zonder punt of komma in het getal: `2026-12-25,1350`. `stand.md` toont het laatste getal met zijn datum. Een foute regel telt niet mee en wordt in `stand.md` gemeld. Cijfers tot en met de laatste meting met curl staan in `geschiedenis.csv`; nieuwe staan alleen in het handbestand.

**Naam.** Alle scripts in `meters/` noemen zich `dortus-meter/1.0`, nooit een browser.

Regels: nooit gegevens van kopers (alleen product, bedrag, `utm_source`, terugbetaald). Sleutels alleen als GitHub-secret in de workflow, nooit in een bestand of in de uitvoer.

## Meting per bron en per knop (sinds 10 dec, uitgebreid 11 dec)

`meters/bronnen.md` en `meters/bronnen.csv`, gemaakt door `meters/bronnen.py`:
- per utm_source: bezoek op dortus.com (Amami) en betaalde Gumroad-verkopen (Gumroad /v2/sales, vers met GUMROAD_ACCESS_TOKEN, anders uit `organisatie/meten/verkopen.csv`), totaal sinds 10 dec en vandaag. Bronnen met een voorvoegsel (`dortus-gids-`, `pers-`) en elke andere utm_source die Amami of Gumroad ziet, komen er vanzelf bij;
- per knop op dortus.com (`data-umami-event`): kliks per dag, en `koop-gumroad-pro` ook per plek;
- Superhive-verkopen uit `verkopen-superhive.csv` (met de hand).
Links die op Blender Extensions, itch of Superhive landen (zoals `*-twijfel`) staan op "niet meetbaar": daar zien wij bezoek noch verkoop per bron. Het script draait in de workflow Scorebord (06:41 UTC, na `scorebord.py`) en in de eigen workflow Bronnen (19:50 UTC, voor het dagrapport; ook te starten met een opdrachtbestand, skill `actions`). Een nieuwe bron of knop: voeg hem toe aan `BRONNEN` of `KNOPPEN` bovenaan het script. Lokaal: `python3 meters/bronnen.py --droog`.

**Proef hulppagina (sinds 23 dec):** `meters/proef_hulppagina.py` zet in `bronnen.md` zelf de uitslag: DOORGAAN, STOPPEN, GEEN UITSLAG of "loopt nog". Bezoek komt uit `organisatie/meten/paginas.csv`, kliks uit `hulp-pro-rig`. De grens staat vast in dat script. Toets: `python3 meters/proef_hulppagina_test.py`.

**Nieuwe gratis pagina's (sinds 24 dec):** `meters/nieuwe_paginas.py` schrijft bij elke run van `bronnen.py` de tabel `meters/nieuwe-paginas.md`: bezoek, gebruik van het hulpje, klik naar gratis, klik naar Pro. Leeg is niet gemeten. Toets: `python3 meters/nieuwe_paginas_test.py`.

## Echt, wij of automaat (sinds 24 dec)

`meters/echt.py` verdeelt de bezoekers van dortus.com per dag over echt, wij, automaat en niet te zeggen, en geeft voor echt een onderkant en een bovenkant. De regels staan bovenaan het script (`REGELS`) en in `meters/echt.md`. Vanaf de eerste run bewaart het ook het land per bron, per verwijzer en per pagina in `meters/land.csv`, want Amami gooit het na 7 dagen weg. De landen van 27 nov tot en met 22 dec komen uit oude versies van `organisatie/scorebord.md`; 15 dec ontbreekt. Draait in de workflow Bronnen. De vier bakken per sessie krijgt elke hele dag meteen; land per bron en per pagina gaat met hooguit twee dagen per run. Toets: `python3 meters/echt_test.py`.

**Eigen bezoek voorkomen.** Het meetscript stuurt niets als in de browser `umami.disabled` staat (GEZIEN in analytics.amami.dev/script.js, 24 dec). Een keer per browser en per profiel, op dortus.com: `localStorage.setItem('umami.disabled', '1')`. Opnieuw na het wissen van sitegegevens; een privévenster telt altijd mee. In een script met Playwright, voor het openen: `context.add_init_script("localStorage.setItem('umami.disabled', '1')")`. `curl` telt nooit mee.

## Vraag aan gratis gebruikers (sinds 14 dec)

Pagina `https://dortus.com/click-joints/feedback/` vraagt "Did you get a print out of Click Joints? What stopped you?" met zes antwoorden. Telling:
- **Bezoek per link:** utm_source `docs-feedback`, `free-kit-feedback`, `kit-readme-feedback`, `gumroad-free-feedback`, `itch-free-feedback`, `extensions-feedback`, `free-addon-feedback` staan in `BRONNEN` van `bronnen.py` (Amami-bezoek, kolom bezoek in `bronnen.md`).
- **Antwoorden:** elke klik op een antwoord is één Amami-event: `feedback-geprint`, `feedback-vast-blender`, `feedback-twijfel-model`, `feedback-geen-printer`, `feedback-gratis-genoeg`, `feedback-anders`. Dezelfde bezoeker die twee keer hetzelfde antwoord klikt telt één keer; een ander antwoord kiezen telt wel mee (het aandeel telt dus kliks, niet personen). Elk event heeft `bron` (utm_source van de link). Ze staan in `KNOPPEN`, dus per dag in `bronnen.csv` en `bronnen.md`. Ook `naar-feedback` (klik op de link in docs en free-kit) en `feedback-tekst` (tekst verstuurd).
- **Vrije tekst:** event `feedback-tekst` met eventdata `keuze`, `bron`, `tekst` (hooguit 450 tekens). De tekst komt NIET in de repo (kan een naam of adres bevatten). Lezen in het Amami-dashboard, Events, `feedback-tekst`, eventdata `tekst`. Amami bewaart maar 7 dagen: de hoofdchat leest de teksten elke 3 dagen en zet een samenvatting zonder namen of adressen in `meters/stand.md`. Wie de teller blokkeert, kan via mailto naar support@dortus.com sturen; die mails tellen met de hand mee.
- **Uitslag:** aandeel per antwoord = event per antwoord gedeeld door de som van de zes. Labels GEZIEN (Amami). Pas conclusies trekken vanaf 20 antwoorden; daaronder is het een GOK.

## Eigen gratis zip en teller in de eigen build (sinds 14 dec)

Gekozen ideeën 1 en 2 uit `producten/blender-gewrichten/gratis-tegen-pro-2026-12-14.md`. Telling:
- **Downloads van de eigen zip op dortus.com:** Amami-event `gratis-zip` (klik op een downloadlink naar `/click-joints/click-joints-free.zip`), eventdata `plek` (`hero`, `install`, `docs-menu`, `docs-install`, `gids-menu`, `gids-tekst`) en `versie` (`0.1.11`). GitHub Pages geeft geen serverlog, dus wie de zip direct opent (zonder klik op onze pagina, of met een adblocker) telt niet mee: het cijfer is een ondergrens (GEZIEN, Amami). Vergelijk met `gratis-extensions` (klik naar Blender Extensions, zelfde `plek`). Drempel uit het advies: oordeel over nerf N2 pas na 100 `gratis-zip`.
- **Teller in de add-on (alleen eigen build):** vanaf het derde gewricht gaat "Get Pro" naar Gumroad met `utm_source=free-addon&utm_content=teller`; zonder teller `utm_content=panel`, de slotknoppen hun eigen `utm_content`. Verkoop per link lezen in Gumroad (Analytics, Referrers en de utm van de bestelling).
- **Feedbackknop in de add-on (alleen eigen build, na de eerste export):** bezoek met `utm_source=free-addon-feedback`, zie hierboven bij "Vraag aan gratis gebruikers".
- Nulmeting 14 dec: 0 `gratis-zip` met `versie` 0.1.11, 0 verkopen met `utm_content=teller` (nieuw).
- Sinds 14 dec (nieuwe pagina, dortus-site 71acb52): de knoppen 'Try it free' op /click-joints/ (plek `hero`, `compare`, `onder`) sturen het Umami-event `naar-gratis`, niet meer `gratis-zip` of `gratis-extensions`. Tel voor de hero-knop dus `naar-gratis`; `gratis-zip` meet alleen nog de directe zip-links (docs, gidsen). Vergelijk van voor en na 14 dec niet één op één. (hoofdchat 14 dec 16:42)
