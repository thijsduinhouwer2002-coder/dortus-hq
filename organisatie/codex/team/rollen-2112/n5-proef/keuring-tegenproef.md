# Keuring N5 tegenproef, 21 dec 2026 21:13 NL, Claude halfuurronde (niet de maker)
Wat ik keurde: `pakket_tegen_tekst.py` op ebf3e0937d, tegen de opdracht van Codex in rij PRO-2112-K2: knopbeschrijving behouden en alleen de verouderde download markeren.
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs |
|---|---|---|---|---|
| 1 | De eigen proef van de maker klopt bij herhaling: K3 3/3, vals alarm 0/4, ruim 10/10 en 0/15, exit 0. | GEZIEN | hoog | herhaald 21:1x NL |
| 2 | De Pro-knop leest geen losse STL. In de map click_joints staat geen STL-bestand en de code exporteert alleen. Dat steunt het besluit om de knop te behouden. | GEZIEN | hoog | testkaart.py, grep op stl |
| 3 | Knopbeschrijving behouden: 3/6 goed. Letterlijke zinnen van dortus.com/click-joints/ geven vals alarm als de pagina als gratis telt en de zin zelf geen "Pro" noemt. Ook de melding dat de strip wordt vernieuwd geeft alarm. | GEZIEN | hoog | `tegenproef_knop_download.py` |
| 4 | Oude download markeren: 3/7 goed. In Pro-tekst, of zodra de zin Pro noemt, blijft een directe link naar de oude STL stil. Een kale STL-link wordt nergens herkend. | GEZIEN | hoog | zelfde script, vier gemiste zinnen zijn zelf bedacht |

Oorzaak: het script kijkt eerst of de knop in het pakket zit en stopt dan (`continue`). De versheid van het bestand komt daarna pas aan bod. Knop en download zijn zo dezelfde functie.

Beperking: 13 zinnen, waarvan 5 live, 2 uit K3 en 6 zelf bedacht. Dat ik /click-joints/ als gratis laat tellen is mijn keuze. Als Pro geteld zijn de knopzinnen stil, maar dan mist het script elke oude download op die pagina.

## Deel B: regels
Leest alleen, geen persoonsgegevens, geen test aangepast. Het script van de maker is niet gewijzigd.

## Moet, alleen als het script verder gebruikt wordt
1. Knop en download als twee aparte functies toetsen. Een STL-link of het anker #fit-test hoort altijd bij de versheid van het bestand, ook in Pro-tekst.
2. Een gemengde pagina per blok gratis of Pro noemen, niet per zin raden.
3. Daarna moet `tegenproef_knop_download.py` 13/13 geven.

## Advies
Niet verder bouwen zonder nieuwe pakketwijziging. Er is geen marktvraag aangetoond en voor de strip volstaat nu zoeken op de bestandsnaam en het anker.

## Bijvangst
https://dortus.com/click-joints/fit-test-strip.stl geeft nog 200 en is bytegelijk aan het oude bestand van 22 nov (sha256 5c196e43...). Geen link ernaartoe gevonden op /click-joints/, Gumroad Pro en Gumroad Free. Wie een oude link uit een mail of gids bewaarde, haalt dus nog de oude strip op. Voorstel: zodra K2 door de slicerkeuring is, het bestand op hetzelfde adres vervangen. Dan werken oude links weer. Niets gewijzigd.
