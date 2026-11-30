# Keuring Daan-keuring voorpagina #641 (blender-gewrichten), 30-11-2026 20:59 NL, automatische keurder
Wat ik keurde: commit 6533a43 (alleen `producten/blender-gewrichten/keuring/2026-11-30-voorpagina-641-daan.md`, een nieuw keuringsbestand van Daan)
Akkoord: ja

Ik keur hier alleen dit keuringsdocument. De add-on en de voorpagina zelf zitten niet in deze wijziging. Het "nee (7)" van Daan over de voorpagina blijft staan en blokkeert die pagina, niet dit bestand.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Het bestand volgt het formulier: kop, "Wat ik keurde", Akkoord, de delen A, B en C, en een moet/kan-lijst. | feit | hoog | het bestand zelf |
| A2 | Het oordeel is intern consistent. Cijfers 7, 8 en 7 geven "nee", en er staan twee moet-punten (M1, M2) bij. Elk moet verwijst naar een bevinding (B1, C1). | feit | hoog | het bestand zelf |
| A3 | De bevindingen over de voorpagina steunen op commit 8f5e6ce in de repo dortus en op vier schermbeelden. Die staan niet in deze wijziging. Ik kan dus niet nagaan of de beschrijving klopt. | vermoeden | midden | de schermbeelden en `index.html` uit de repo dortus erbij leggen |
| A4 | "Beide koopknoppen geven 200 (curl 20:58)" en "GESLAAGD" voor de twee beelden zijn beweringen die ik niet kan nalopen. Ze zijn wel concreet genoeg om te controleren. | vermoeden | midden | het curl-log en de uitslagbestanden in `organisatie/blindtest/` |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in het bestand. | feit | hoog | geen persoonsgegevens |
| B2 | Het bestand is klein (44 regels). Er zijn geen tests of code aangepast. | feit | hoog | ±400 regels, tests niet aangepast |
| B3 | Het bestand citeert de AI-zin van de pagina alleen als bevinding in een intern document. Dat is geen vermelding naar buiten. | feit | hoog | besluiten r21 |
| B4 | In B1 en B3 van Daan wordt "regel 5" voor twee verschillende dingen aangehaald (geen AI vermelden, en geen beloftes zoals "free updates"). Een van de twee verwijzingen is waarschijnlijk niet precies. | vermoeden | laag | CLAUDE.md regel 5 nalezen |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Niet van toepassing op deze wijziging: het is een intern tekstbestand en er is niets te zien of te spelen. De Cs van Daan over de voorpagina kan ik niet bevestigen. Ze zijn wel logisch en goed te controleren, want vier keer dezelfde productnaam binnen één scherm is uit de beschreven opbouw te volgen.

## Deel C: is het goed genoeg?
Niet van toepassing: dit bestand wordt door geen klant gezien. De cijfers van Daan voor de voorpagina (7, 8, 7) klopt met zijn "nee". Of het Cleave-voorbeeld naast het eigen beeld met Read is bekeken, staat er niet bij. Dat blijft een vermoeden.

## Moet (blokkeert akkoord) / Kan (mag later)
Moet: geen.

Kan:
- **K1:** zet de schermbeelden `2026-11-30-voorpagina-641-*.png` naast dit bestand, of noem in het bestand waar ze staan. Nu is de keuring niet te controleren.
- **K2:** controleer de verwijzing "regel 5" bij B1 en B3 van Daan.
- **K3:** dit bestand gaat over dortus.com, maar staat onder `producten/blender-gewrichten/keuring/`. Een plek onder `organisatie/` of de site-map past beter.
- **K4:** de nakeuring (alleen M1 en M2 van Daan) moet gebeuren voor de voorpagina live gaat. Dat is een aparte keuring op een nieuwe commit in de repo dortus.

---
Automatische keurder, model `claude-sonnet-5-5`, 20290 tokens in, 3381 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
