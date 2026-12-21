# Keuring nulmeting en klikproefvoorbereiding rol 5 (ma 21 dec 2026)

Keurder: losse keurder-agent (niet rol 5). Gekeurd: `meter-nulmeting.md` (12:35 NL). Alles zelf nagerekend met python en curl; niets aan de nulmeting veranderd.

## (1) Kloppen de getallen met de bronnen? JA

Steekproef (8 getallen), som over 2026-12-07 tot en met 2026-12-20 in `organisatie/scorebord-data.csv`, platform dortus.com, één rij per dag (14 rijen, geen dubbele):

| Getal in nulmeting | Zelf uitgerekend | Oordeel |
|---|---|---|
| 507 bezoeken | 507 (50+110+17+28+31+12+37+49+41+26+26+23+35+22) | JA |
| 461 bezoekers, 593 weergaven | 461, 593 | JA |
| Avatar 56, Click Joints 108, YouTube-adres 15 | 56, 108, 15 | JA |
| verwijzer youtube.com 23, moguravr.com 18, bing.com 24 | 23, 18, 24 | JA |
| itch-verwijzer 3 (15, 18, 20 dec) | 3, precies die dagen | JA |
| 6 koopkliks (trechter) | alle oude versies van scorebord.md doorgelopen: 8 dec hero 1, 11 dec boven 1, 12 dec hero 1, 14 dec hero 1, 17 dec hero 1, 18 dec hero 1; overige dagen "geen" | JA |
| 6 koopkliks (bronnen.csv) | knop:koop-gumroad-pro 1 op 10, 11, 12, 14, 17, 18 dec; 0 op 13, 15, 16, 19, 20 | JA, tegenstrijdigheid 8 tegen 10 dec terecht gemeld |
| itch-docs 1 bezoek op 17 dec; free-kit-top, docs-gif, already-free 0 van 10 tot en met 20 dec | zo in bronnen.csv | JA |

Ook nagekeken: rekensommen 6/507 = 0,0118, 5/108 = 0,046, 1/15 = 0,067 kloppen; verkopen.csv heeft in het venster 0 regels met free-kit, docs of itch als bron. In dortus-site af86966: `hero` op precies 10 pagina's, `onder` op 11, en 19 andere pagina's met koop-gumroad-pro zonder plek (de free-kit-pagina niet meegeteld). Klopt alles.

## (2) Is onbekend terecht en nergens stilletjes 0? JA

- Noemers voor free-kit, docs en losse click-joints-pagina staan als onbekend met reden (groepering in `PAGINAS`, scorebord_amami.py r24, zelf gezien). Terecht.
- 7 tot 9 dec voor plek onder-download en docs-gif staat als onbekend, niet als 0 (bronnen.csv begint 10 dec). Terecht.
- "gids 0" en "compare, onder ... 0" leunen op afwezigheid in de trechter. Dat mag: de trechter heeft voor elke dag van het venster een eindregel en toont alleen plekken met kliks. Het is GEZIEN, geen stille 0.
- itch: bezoek, kliks en verkoop op itch zelf onbekend; alleen "Gumroad-verkopen met itch-utm 0" is GEZIEN. Netjes gescheiden.
- Kleine kanttekening (mag): "0 Studio-kliks" wordt nergens genoemd; zelf gezien in bronnen.csv: knop:koop-gumroad-studio 0 op alle dagen 10 tot en met 21 dec. Het totaal van 6 koopkliks klopt dus ook met Studio erbij, voor 10 tot en met 20 dec. Voor 7 tot 9 dec is Studio onbekend.

## (3) Kloppen de 4 free-kit-links? JA

Zelf met curl op https://dortus.com/avatar/free-kit/ (21 dec) en `curl -sIL` per link:

| # | Event, pagina, plek in live html | utm in live html | curl -sIL |
|---|---|---|---|
| 1 | koop-gumroad-pro, free-kit, onder-download | dortus-free-kit-top / conversie / gratis-kit-d, option 1mHrvgaPRTHFGYM4QWZSCA== | 200, 0 doorverwijzingen, eind-URL gelijk |
| 2 | koop-gumroad-studio, free-kit, onder-download | dortus-free-kit-top / conversie / gratis-kit-d / content studio, option Lzd8uGgbNKd3Wcu8rV1RBQ== | 200, 0, gelijk |
| 3 | koop-gumroad-pro, free-kit, geen plek | dortus-free-kit / free-kit / gratis-kit-d, option Personal | 200, 0, gelijk |
| 4 | koop-gumroad-studio, free-kit, geen plek | dortus-free-kit / free-kit / gratis-kit-d / content studio, option Studio | 200, 0, gelijk |

Productpagina duinhouwer8.gumroad.com/l/click-joints-pro: veld options bevat `1mHrvgaPRTHFGYM4QWZSCA==` = "Personal" en `Lzd8uGgbNKd3Wcu8rV1RBQ==` = "Studio (commercial licence, up to 5 people)". Klopt met de tabel. Dat Gumroad de optie echt voorselecteert is terecht als onbekend zonder browser gemeld.

## (4) Zijn de 7 meetgaten echt en concreet? JA, met één gat dat ontbreekt

Alle 7 zijn echt (zelf gezien in code of data) en hebben een concrete vervolgstap. Wel een ontbrekend achtste gat:

- **Studio-kliks worden niet per plek gelezen.** scorebord_amami.py r318 en bronnen.py r174 vragen event-data alleen op voor eventName `koop-gumroad-pro`. Links 2 en 4 vuren `koop-gumroad-studio`. Een Studio-klik onder de download (plek onder-download) komt dus niet in de plek-telling voor free-kit; alleen in het totaal knop:koop-gumroad-studio van bronnen.py (r73). Dat raakt precies de net live gezette wijziging.
- Verwant (mag): utm-door.js zet de eigen utm van de link alleen in utm_content "als die leeg is". Links 2 en 4 hebben al utm_content=studio, dus bij een bezoeker die met utm binnenkomt is op Gumroad niet meer te zien dat de Studio-koop van free-kit kwam.

**De 2 gaten met de meeste invloed op het meten van de doelweek:**
1. **Gat 4 (geen noemer per losse pagina), met de haast erbij**: zonder eigen regel voor `/avatar/free-kit` en `/click-joints/docs` in `PAGINAS` is kliks per bezoek voor het 48-uursvenster van rol 2 (tot 23 dec ±13:00) niet uit te rekenen. Amami bewaart 7 dagen: 14 tot en met 20 dec free-kit-bezoek nu nog ophalen, anders is de nulmeting voorgoed zonder noemer.
2. **Gat 2 plus het Studio-gat (kliks vallen buiten de plek-telling)**: van de 4 nieuwe free-kit-links worden er nu maar 1 per plek geteld (link 1). Links 2, 3 en 4 tellen alleen in het sitetotaal. De teller voor de wijziging die deze week moet verkopen ziet dus 3 van de 4 knoppen niet.

Gat 1 (klikproef in Chrome) is ook nodig, maar eenmalig en geblokkeerd op Chrome; gat 6 (itch) en gat 7 (daguitlijning) wegen deze week minder.

## Moet

1. Een achtste meetgat toevoegen: koop-gumroad-studio wordt niet per plek (en niet per pagina) gelezen in scorebord_amami.py r318 en bronnen.py r174; vervolgstap: dezelfde event-data-aanroep ook voor eventName koop-gumroad-studio.
2. Bij gat 4 vermelden dat 14 tot en met 20 dec free-kit- en docs-bezoek vandaag nog op te halen is en wie dat doet, vóór het uit Amami valt.

## Mag

1. Bij gat 5 de utm-door.js-kanttekening over Studio-links met eigen utm_content noemen.
2. "Studio-kliks 10 tot en met 20 dec: 0 (GEZIEN, bronnen.csv); 7 tot 9 dec onbekend" in tabel (a) zetten, zodat de 6 koopkliks ook voor Studio sluiten.
3. "19 andere pagina's" verduidelijken met "naast free-kit" (klopt, maar leest dubbelzinnig).

## Eindoordeel: AKKOORD

Alle nagekeken getallen kloppen met de bronnen, onbekend is overal eerlijk en de 4 links zijn goed. De twee moet-punten zijn aanvullingen op de meetgaten, geen fouten in de nulmeting; de nulmeting zelf mag zo gebruikt worden. Graag de moet-punten verwerken voor de volgende scorebordronde.
