# Keuring blender-gewrichten stap 2 (nakeuring moet-punten), 10-12-2026, automatische keurder
Wat ik keurde: commits 48e91dc..477c48f (477c48f9c), alleen de tekst en diff, niets gedraaid
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De vier moet-punten (Pro-woord, CHANGELOG, eerlijke direct-teksten, architectuur) en kan-punt K1 uit de keuring van 10 dec staan in de diff en doen wat de keuring vroeg. | feit (diff) | hoog | niets nodig |
| A2 | Direct-teksten zijn eerlijker geworden: "places the joints it can and names the rest to place" en "a knee stops like a real knee". De belofte "every joint" en "never bends backwards" is weg. | feit | hoog | niets nodig |
| A3 | De tests `test_direct` en `toets_direct_zip` zitten niet in de diff. Eisen ze nog letterlijk de oude UITLEG-zinnen, dan faalt CI. | vermoeden | midden | groene run van beide tests op deze commit |
| A4 | De kogelplek-melding in `gewricht.py` gebruikt `bijgesteld` en `cursor_punt`. In de diff zie ik niet waar `bijgesteld` is gezet, en niet of `cursor_punt` het oorspronkelijke of het bijgestelde punt is. Is het al het bijgestelde punt, dan staat er bijna "0 mm from the cursor". | vermoeden | laag | Place joint op het voorbeeld met een cursor op de huid, melding en paneelgetal naast elkaar |
| A5 | De nieuwe hashes in `GEKEURD` (manifest, gesloten, gewricht, meld, paneel) kan ik uit tekst niet narekenen. Ze komen uit de keuring, die ze op LF-inhoud van een eerdere stand mat. | vermoeden | midden | `toets_zips.py` groen op een schone checkout van 477c48f9c |
| A6 | In de wijziging staat geen uitslag van een groene suite in Blender 4.2 en 5.x (gratis, betaald, direct). De vorige keurder liet dat open (M5). | feit | hoog | link naar een groene run voor gratis, betaalde en direct-zip |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | De docstring van `voortgang` in `gewricht.py` noemt "Pro" niet meer. In de nieuwe regels van de diff staat ook geen Pro-woord. De rest van het bestand zag ik niet. | feit voor de diff, vermoeden voor de rest | midden | gratis code noemt de betaalde versie niet (`toets_zips`) |
| B2 | CHANGELOG 0.1.9 heeft nu 5 regels (4 Added, 1 Fixed), geschreven vanuit de gebruiker, zonder Pro. Eerder 905 tekens, dus nu zeker onder 1024. | feit | hoog | maximaal 5 regels en 1024 tekens |
| B3 | `architectuur.md` is bijgewerkt voor `kogel_lid.py`, de Mixamo-punten 1, 2 en 5, en de 0.1.9-build van direct.py. Oudere alinea's zijn blijven staan en spreken dit tegen: de 0.1.6-regel zegt dat `BEOORDEEL_GRATIS` gevuld is met een "Rate"-knop, de nieuwe regel zegt leeg en alleen tekst. | feit | hoog | architectuur.md bijgewerkt (dit is een kan) |
| B4 | In `toets_zips.py` zijn alleen hashes en commentaar veranderd, geen controle versoepeld. De hashes volgen de keuring, dat is het bedoelde proces. Het zijn wel hashes van bestanden waarvan het schermbeeld (M6) nog niet gezien is. | feit | hoog | tests niet aangepast om te slagen |
| B5 | `gewricht.py` was 402 regels en is nu ongeveer 407. `rig.py` is veel groter. Dat is geen nieuw probleem. | vermoeden | midden | bestanden onder ±400 regels (kan) |
| B6 | In de diff staan geen persoonsgegevens, sleutels of wachtwoorden. In het keuringsbestand staan wel proefresultaten van de maker (5,645 s, 306 s) zonder log erbij. | feit | midden | cijfers met GEZIEN/DERDEN/GOK |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| C1 | De melding zegt soms "past the cursor, along the axis" en soms "from the cursor". Een beginner ziet het verschil niet en weet niet welke kant "past" is. | Eén zin voor beide gevallen, bijvoorbeeld "Ball centre N mm inside the limb from the cursor". | klein |
| C2 | De beginnerstip (voorbeeld, dan Shift + rechtsklik op een knie) stopt na het eerste gewricht. | Een tweede tip bij een geslaagde snede: "Export below" of "Try the elbow". | klein |
| C3 | De losse-stukmelding staat onder "Skipped:", zonder aanwijzing wat je moet doen. | Noem het ontbrekende gewricht en wat je dan moet doen. | midden |

## Deel C: is het goed genoeg?
Er zit geen beeld of scherm bij deze wijziging, dus ik kan niets zien. Ik geef daarom geen cijfers: een cijfer zou een vermoeden voor feit uitgeven. Zonder schermbeeld van het paneel en het direct-paneel is akkoord niet mogelijk (zie M2).
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | niets gezien; vergelijking met Cleave of Cut Flex ontbreekt |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | alleen teksten gezien, die zijn nu eerlijk en rustig |
| Zou Thijs er trots op zijn? | niet te geven | Daan en Iris keuren beeld en plezier |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
- M1 (hoog): laat een groene CI-run zien op 477c48f9c of de tak, met `toets_zips` (nieuwe hashes), `test_direct`, `toets_direct_zip` en de test van gratis en betaald, in Blender 4.2 en 5.x. Hashes en direct-teksten zijn veranderd zonder uitslag. Dit is de open M5 van de vorige keuring.
- M2 (midden): de maker bekijkt zelf één schermbeeld van het gratis paneel (voorbeeldknop met tip, kogelplek, beoordeelregel na export) en één van het direct-paneel met venster, en zet de link in de keuring. Dit is de open M6; zonder beeld blijven de hashes van `paneel.py` en `meld.py` zonder schermbewijs.

**Kan**
- K1: controleer of `bijgesteld` en `cursor_punt` in `gewricht.py` bij bijstelling het goede getal geven (A4), en maak de twee meldingzinnen gelijk (C1).
- K2: zet in `architectuur.md` een regel bij de 0.1.6-alinea dat 0.1.9 dit vervangt (B3). Het dubbel aanwezige `meld.py`-blok kan weg.
- K3: de CHANGELOG van 0.1.4 staat twee keer, met één keer "The rating line from 0.1.4 is gone" in dezelfde versie. Dat is eerder gebleven, maar verwarrend voor wie het leest.
- K4: splits `gewricht.py` en `rig.py` bij de volgende grote wijziging.
- K5: tip na de eerste geslaagde knie (C2) en losse-stukmelding met actie (C3).

---
Automatische keurder, model `claude-sonnet-5-5`, 36932 tokens in, 7807 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
