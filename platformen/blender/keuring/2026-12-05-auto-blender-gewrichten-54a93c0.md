# Keuring blender-gewrichten (Pro VRoid-haar, #900/#914), 05-12-2026, automatische keurder
Wat ik keurde: commit 54a93c0 (reeks 7581e87..54a93c0), alleen de tekst en de diff
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | #914 moet 2 (gladde halve romp): `betaald/naden.py` haalt na de remesh eilanden onder 0,2% van de punten weg. De toets eist nu dat geen deel `cj_verlies` heeft. | Feit dat de code en de eis er staan. Vermoeden dat het de halve romp oplost. | midden | Een e2e-run met `toetsen_vroid_haar.py` waarin de nieuwe eis slaagt (nu alleen "GEZIEN Bram lokaal", geen run-id). |
| 2 | #914 moet 3 (gratis deel terug op de gekeurde stand): de VRoid-code is uit `gesloten.py` en `een_lid.py` gehaald en naar Pro verplaatst. | Vermoeden dat het gratis deel nu gelijk is aan de gekeurde stand. De diff toont alleen verwijderingen. | midden | Een groene `toets_zips.py` en een `git diff` van deze twee bestanden tegen de gekeurde commit. |
| 3 | #914 moet 1 (beeld): `kijk_vroid_haar.py` zet verborgen tussenstappen op `hide_render`. | Feit dat de regel er staat. Of het beeld nu klopt is niet te zien. | hoog | De twee voor_na-beelden bekijken: geen grijze kopie over de gekleurde delen. |
| 4 | `omhulsel.samen_schoon` zet `lid_dicht` op False boven 60.000 vlakken en zegt "dan meteen de voxelvorm". Op 4.5+ (Manifold) is die route in de diff niet te zien. | Vermoeden | laag | De e2e op 5.2.3 en 5.3.0 met een figuur boven 60.000 vlakken. |
| 5 | Het resultaat staat in KAART: 9 van 9 gewrichten, 10 gesloten delen, piek 3,3 GB, 355 s. Eerder was het 199 s en 2,99 GB. | Feit dat het zo gemeld is (één lokale meting). Eerlijk gemeld, maar de run is trager en zwaarder. | midden | Een CI-run op 2 kernen met dezelfde cijfers. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De toets is niet versoepeld maar strenger gemaakt (extra eis op `cj_verlies`). | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | `architectuur.md` en KAART zijn bijgewerkt en beschrijven de verplaatsing naar Pro en de snippers. | Feit | hoog | architectuur.md bijgewerkt |
| 3 | `naden.py` heeft 143 regels. De andere gewijzigde bestanden worden kleiner of krijgen een paar regels erbij. De lengte van `omhulsel.py` en `een_lid.py` is niet te zien. | Vermoeden | midden | Bestanden onder ±400 regels |
| 4 | De cijfers in KAART zijn gemerkt als GEZIEN (Bram lokaal 5.3.0). De bron is vermeld (opengameart, CC0). | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | Ik zag geen persoonsgegevens, sleutels of wachtwoorden. | Feit | hoog | Geen persoonsgegevens |
| 6 | `naden.py` vervangt bij `register` twee functies in het gratis `gesloten` en zet ze bij `unregister` terug. Dit is netjes met een controle `is`. Of Make watertight in de gratis build de oude naam bij het aanroepen opzoekt, kan ik niet zien. | Vermoeden | midden | Gratis en betaald gescheiden (toets_zips) |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Eén klik op een VRoid-avatar duurt volgens KAART 355 s (±6 minuten) op 2 kernen. Of het paneel in die tijd voortgang toont, is uit de tekst niet te halen. | Een voortgangsregel of een melding vooraf ("dit kan enkele minuten duren"). | klein |
| 2 | De rok valt bij Make watertight weg, want hij is dunner dan de voxel. De 717 snippers worden stil verwijderd (`cj_snippers_weg` staat alleen op de mesh). Een koper kan dat pas merken als de print klaar is. | Een melding in het paneel: "thin parts (skirt) left out". | klein |
| 3 | Beelden niet gezien (`voor_na.png`, `hoofd_voor_na.png` zijn niet meegestuurd). Haar en pony moeten er goed uitzien. | Daan of Iris bekijkt ze met Read naast een goed voorbeeld. | klein |

## Deel C: is het goed genoeg?
Dit zijn bewijsbeelden voor de keuring, geen hoofdbeeld of thumbnail, dus de blinde test geldt hier niet. Cijfers geef ik niet: ik kan niets zien of spelen en heb geen concurrentvoorbeeld naast het beeld gelegd.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet beoordeeld | Beeld niet gezien. Daan moet dit nog doen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet beoordeeld | Idem. |
| Zou Thijs er trots op zijn? | niet beoordeeld | Idem. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Draai een CI-run (e2e in 4.2, 5.2 en 5.3) en `toets_zips.py` vóór het uitbrengen, want nu staat alleen een lokale meting.
2. Daan keurt de beelden (Deel C) voordat ze ergens gebruikt worden.
3. Meld in het paneel dat de rok en andere dunne delen wegvallen (zie Deel C rij 2).
4. Voortgangs- of wachtmelding bij ±6 minuten rekenen.
5. De free CHANGELOG ("Next") zegt dat Figure from rig op VRoid niet meer vol loopt. Dat zit nu alleen in Pro. Controleer dat die regel niet in de release notes van extensions.blender.org komt.
6. Controleer dat andere toetsen niet meer verwijzen naar de weggehaalde `gesloten.naden_dicht` of `NAAD_LOS`.

---
Automatische keurder, model `claude-sonnet-5-5`, 32319 tokens in, 6181 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
