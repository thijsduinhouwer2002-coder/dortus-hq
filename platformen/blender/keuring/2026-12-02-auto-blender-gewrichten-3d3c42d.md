# Keuring plakkaart itch.io Click Joints (tag en status), 02-12-2026, automatische keurder
Wat ik keurde: commit 3d3c42dce, bestand `producten/blender-gewrichten/winkel/plak-itchio.md` (twee regels)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De status gaat van "WACHT op Daan" naar "Klaar om te plakken", met als reden Daan ja (8) in #772. De wijziging zegt zelf dat het pas klaar is na het itch.io-account van Thijs. | Feit (tekst), vermoeden (dat het akkoord echt bestaat) | midden | Het bestand `platformen/blender/keuring/2026-12-02-plakkaart-itchio-772.md` met "Akkoord: ja" bovenaan. Het is niet meegestuurd. |
| 2 | De tag `free` is vervangen door `character`. Het blijven 10 tags, en de lijst past bij de beschrijving (figuren, miniaturen, articulated). | Feit | hoog | Een blik op de itch.io-tagregels bij het plakken: wordt `character` geaccepteerd? |
| 3 | De regel zegt dat de gratis zip 0.1.4 is en live staat op extensions.blender.org, terwijl de broncode op main nog 0.1.2 is. Dat staat er eerlijk bij, met GEZIEN (curl) en sha256. | Feit (de tekst zegt het), vermoeden (dat het klopt) | midden | Een eigen `curl` op de extensiepagina en `unzip -p ... blender_manifest.toml` van de zip. |
| 4 | Het ontwerp heeft in het getoonde stuk alleen een Daan-akkoord voor Pro 1.2.8. Voor Pro 1.2.12 en gratis 0.1.4 staat dat niet in het meegestuurde deel. | Vermoeden | laag | Latere akkoord-regels in `ontwerp.md` (het stuk was afgekapt). |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn geen tests, code of persoonsgegevens aangepast. Het is alleen een tekstbestand. | Feit | hoog | Tests niet aangepast, geen persoonsgegevens |
| 2 | De cijfers hebben labels: GEZIEN voor de blinde test en de itch-lijst, GOK voor de $16,25 per verkoop. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 3 | De blinde test is GESLAAGD (gemiddelde plek 1,0, twee keer plek 1), met verwijzing naar twee uitslagbestanden. Die bestanden zijn niet meegestuurd. | Vermoeden | midden | Blinde test voor beelden die een klant als eerste ziet |
| 4 | De AI-verklaring blijft terecht open als besluit van Thijs. Het is geen Steam, dus de Steam-regel geldt hier niet. | Feit | hoog | Geen AI-beeld op Steam |
| 5 | De broncode van 0.1.4 staat nog niet op main (tak niet samengevoegd). `architectuur.md` en CHANGELOG lopen daardoor achter op wat live staat. | Feit | midden | architectuur.md bijgewerkt |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Niet te beoordelen | Ik zie alleen tekst en geen omslagen. Ik neem alleen over dat Daan 8 gaf (claim) en dat de blinde test geslaagd is. |
| Zou ik het zelf kopen of bekijken op basis van dit? | Niet te beoordelen | Ik zie alleen de tekstwijziging, geen pagina. |
| Zou Thijs er trots op zijn? | Niet te beoordelen | Daan keurt beeld en pagina. De wijziging verandert zelf niets aan wat de klant ziet, behalve één tag. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Controleer vóór het plakken dat het keuringsbestand van #772 bestaat en "Akkoord: ja" heeft. Ik kon het niet zien.
- Voeg tak `claude/blender-014` samen met main, zodat main, architectuur.md en de CHANGELOG weer gelijk lopen met de live 0.1.4.
- Controleer bij het plakken of itch.io de tag `character` accepteert. De prijsfilter "free" regelt itch.io zelf.
- Zet in `ontwerp.md` een Daan-akkoord voor Pro 1.2.12 en gratis 0.1.4, als dat er nog niet staat.

---
Automatische keurder, model `claude-sonnet-5-5`, 19436 tokens in, 3229 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
