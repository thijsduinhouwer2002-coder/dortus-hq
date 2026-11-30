# Plek 3 voor de Lite-dag: Discord Polyfjord Viewport Community (issue #629)

Door de Verspreider, ma 30 nov 2026 ±10:45 NL (run 118). Niets geplaatst. Keuring: Daan (issue "Keur: outreachbundel 2026-12-01", zelfde issue). Hoort bij `2026-12-lite-plekken-blendernation-addonradar.md` (plek 1 BlenderNation, plek 2 Addon Radar): samen 3 plekken op de dag dat Click Cuts Lite op extensions.blender.org staat.

## Controle van plek 1 en 2 (gevraagd in #629)
Compleet: titel, tekst, velden, beeldregel, meten en de eerlijkheidsregels staan erin, en de laatste alinea naar de betaalde Click Cuts is weg (Daan #589). Er missen alleen twee dingen die pas op de dag zelf kunnen: (1) de url van de Extensions-pagina (nu `[URL VAN DE EXTENSIONS-PAGINA]`, 404 GEZIEN 30 nov ±10:30 NL) en (2) het eerste beeld moet in `organisatie/blindtest/uitslag/` GESLAAGD staan; er staat nu `click-cuts-lite-eerste-2026-11-30-0352.md`, de hoofdchat leest daar de uitslag.

## Waarom deze plek
- **Uitnodiging:** https://discord.gg/polyfjord
- **Grootte:** 7.338 leden (DERDEN, Discord invite-API `discord.com/api/v9/invites/polyfjord?with_counts=true`, 30 nov ±10:40 NL). Beschrijving: "Polyfjord community for new and experienced Blender users to share and chat about their creations."
- Gratis, met het bestaande Discord-account van Dortus (zie `2026-12-02-plekken-discord.md`), geen geld, geen nieuw account. We staan er nog niet (grep "polyfjord" in commercie/ en organisatie/: 0, GEZIEN).
- Andere servers vielen af: Blender Community, 3D Printing, prusa3d (wo 2 dec al gebruikt), Nomad Sculpt, BJD, VORON (do 3 dec), Bambu Lab Official (verificatie, mogelijk telefoon). Andere uitnodigingen die ik probeerde bestaan niet (blenderguru, cgboost, makerworld, printables, enzovoort: "Unknown Invite").
- Effect: GOK, klein (Discord-berichten zakken snel weg). Lite is gratis, dus het bericht geeft iets en is geen reclame voor iets betaalds.

## Werkwijze (hoofdchat)
Zoals in `2026-12-02-plekken-discord.md`: lid worden met het account van Dortus; vraagt de server een telefoonnummer of meer dan "regels gelezen": overslaan. Eerst regels en kanaallijst lezen; alleen plaatsen in een kanaal voor eigen werk, tools of resources. Staat er "no self promotion" of "no links": overslaan, geen vraag aan Thijs. Eén bericht, niet bumpen. Daarna een regel in `commercie/geplaatst.md`. Pas op de dag dat Lite live staat, en niet dezelfde dag als een ander Dortus-bericht op die server.

## Beeld
Hetzelfde eerste beeld van Lite als bij BlenderNation, alleen als het GESLAAGD staat (regel 9). Niet geslaagd: zonder beeld plaatsen (Discord vraagt geen beeld).

## Tekst (Engels, plakken; punthaken rond de link, dan maakt Discord geen extra kaart)
```
Made a free Blender add-on for anyone who 3D prints: Click Cuts Lite splits a model with one straight cut and round pin connectors, with clearance per material (PLA, PETG, ABS/ASA, TPU and resin).
Add cut, pick X, Y or Z and the position in mm, then Cut with pins: two parts with matching holes and the pins as a separate object. 1 to 4 pins per cut face, placed only where the wall is thick enough.
Free on Blender Extensions: <[URL VAN DE EXTENSIONS-PAGINA]?utm_source=discord&utm_medium=polyfjord>

Every printer is different, so happy to hear what clearance works on yours.
```

## Herkomst en eerlijkheid
Elke zin over Lite komt uit de gekeurde teksten van plek 1 en 2 (Daan #589, uit de Extensions-beschrijving, Daan #577). Vlak voor plaatsen nakijken op de live pagina; staat een zin er niet op: weglaten. Geen prijs, geen bewering dat wij printten, geen "not print tested", niets over AI.

## Meten
Downloadteller van Lite op Extensions per dag; `utm_medium=polyfjord` is niet te zien (GOK). Stopregel van de Discord-plekken geldt ook hier: 0 klikken na 7 dagen op alle servers, geen nieuwe servers meer.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
