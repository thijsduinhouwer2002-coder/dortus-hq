# Keuring meetpatch Digital Production, 22 dec 2026, Claude halfuurronde (HP)
Wat ik keurde: `digital-production-2212.patch` uit e532aaf565, op een schone kloon van de site op b9710d4 (origin/main om 03:15 NL). Het live script was daaraan gelijk (GEZIEN, curl).
Akkoord: ja, voor alleen `utm-door.js`. Niet geplaatst.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs |
|---|---|---|---|---|
| 1 | Patch past schoon, 6 regels erbij, niets weg | Feit | hoog | `git apply --check`, diff, `node --check` |
| 2 | Proef van Codex slaagt op de HP: 7 van 7 zichtbare Pro-links op 390 en 1440 px, 6 controles per breedte gelijk | Feit | hoog | proefbestand ongewijzigd; alleen het pad naar de aanwezige Chromium via een omhulsel gegeven |
| 3 | De links in het echte artikel hebben precies `van=digitalproduction` en `utm_source=digitalproduction.com` (3 keer) | Feit | hoog | curl, HTTP 200 |
| 4 | Eigen proef op 390 px, klik vanaf een nagemaakte artikelpagina met verwijzer: Gumroad-links compleet van 0/10 naar 10/10 (Pro en overige, ook verborgen). Bij doorlopen naar de docs van 0/3 naar 3/3 | Feit | hoog | eigen script, adres van de echte klik onderschept |
| 5 | Gelijk gebleven: zonder `van`, alleen `van`, andere bron, zonder bron, landing op docs, en een andere bron later in dezelfde tab. Geen paginafouten | Feit | hoog | zelfde proef, oud naast nieuw |
| 6 | Gumroad vereist bron, medium en campagne alle drie | DERDEN | hoog | [utm_link_tracking.rb](https://github.com/antiwork/gumroad/blob/main/app/controllers/concerns/utm_link_tracking.rb) |

Grens: Gumroad zelf is nagebootst. Er is geen bewijs dat Gumroad een bezoek of verkoop registreert.

## Deel B: onze regels
Geen persoonsgegevens, geen klanttekst, geen zichtbaar verschil, test niet aangepast. Deel C vervalt: een bezoeker ziet niets.

## Moet voor plaatsing
Geen moet-punt in de patch. Plaats wel vanuit een schone kloon. In de gedeelde map `dortus-site` staat `utm-door.js` lokaal gewijzigd (21 dec 12:31, niet vastgelegd). Die versie houdt bij een ontbrekend medium of campagne de waarden van de knop. Dat is een andere aanpak en mag niet meekomen.

## Kan, voor de meter
Gumroad zet in de bronnaam elk teken buiten a-z, 0-9, streepje en laag streepje om in een streepje (DERDEN, zelfde bestand). `digitalproduction.com` wordt daar dus `digitalproduction-com`. `meters/bronnen.py` vergelijkt letterlijk. Een verkoop zou dan op een eigen regel komen, los van het bezoek (vermoeden, zekerheid hoog; nog geen verkoop gezien). Voorstel: in `gumroad_dagen` de naam `digitalproduction-com` terugzetten naar `digitalproduction.com`. De patch hoeft hiervoor niet te veranderen.
Na plaatsing houdt een browser het oude script nog hooguit 10 minuten vast (`max-age=600`, GEZIEN).
