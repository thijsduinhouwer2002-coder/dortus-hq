# Keuring blender-gewrichten gratis 0.1.4, 01-12-2026, automatische keurder
Wat ik keurde: commits 9e6c47e..a3dc220 (a3dc220f0), alleen de vier meegestuurde bestanden: CHANGELOG.md, architectuur.md, blender_manifest.toml en e2e/toets_zips.py
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het manifest gaat van 0.1.3 naar 0.1.4 en de CHANGELOG heeft een nieuw kopje 0.1.4. 0.1.3 krijgt zijn datum (2026-11-30). | Feit (diff) | hoog | n.v.t. |
| 2 | De drie regels in de changelog (cursor op de huid, vraag om een beoordeling na de eerste Good fit, Website-knop met tag) komen overeen met de beschrijving in architectuur.md voor #660. Voor #593 en #639 kan ik dat niet nagaan. | Feit voor #660, vermoeden voor #593 en #639 | midden | De codewijzigingen zelf staan niet in dit bereik. Een `git diff` van `gewricht.py`, `cursor_lid.py`, `meld.py` en de Website-knop tussen 0.1.3 en a3dc220 zou het bevestigen. |
| 3 | De changelog heeft 3 regels (maximaal 5 toegestaan) en blijft naar schatting ruim onder 1024 tekens. De regels zijn vanuit de gebruiker geschreven. | Feit (geteld op het oog, niet gemeten) | midden | `click-joints-uitgave.yml` doet de lengtecheck bij het uitbrengen. |
| 4 | De beoordelingsregel verwijst alleen naar Blender Extensions en noemt de betaalde versie niet. Dat past bij de regels van extensions.blender.org. | Vermoeden (alleen uit changelog en architectuur) | midden | Een scherm van het gratis paneel na een Good fit, of de toets "gratis wel na Good fit zonder export (issue 660)" groen in het log. |
| 5 | In `ontwerp.md` staat nog geen akkoord voor gratis 0.1.4. Het laatste akkoord gaat over Pro 1.2.8. De changelog zegt "not released yet", dus dit blokkeert nu niets. | Feit | hoog | Een keuring of akkoord voor 0.1.4 vóór het indienen. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | architectuur.md is bijgewerkt voor #660: vlag `EXPORT_NODIG`, gedrag in gratis en Pro, en de nieuwe toetsnamen. Dat was de eis van de vorige keurder. | Feit (diff) | hoog | architectuur.md bijgewerkt |
| 2 | Voor #593 (cursor op de huid) en #639 (utm op de Website-knop) zie ik in deze diff geen bijwerking van architectuur.md. Misschien staat het in het afgekapte deel of in een eerdere commit. | Vermoeden | laag | architectuur.md bijgewerkt |
| 3 | In toets_zips.py zijn de hashes van `blender_manifest.toml` en `gewricht.py` vervangen, met een uitleg in een commentaarregel. Dat is de bedoelde werkwijze van de GEKEURD-lijst. Of de nieuwe hashes kloppen met de echte bestanden kan ik niet nagaan. | Vermoeden | midden | Tests niet aangepast om te slagen |
| 4 | `gewricht.py` staat als gewijzigd in de hashlijst, maar niet in de gewijzigde bestanden van dit bereik. De code zit dus in een eerdere commit op de tak. | Feit | hoog | Tests niet aangepast om te slagen |
| 5 | Het commentaar zegt "nergens de betaalde versie", en de toets_zips-run is bedoeld om dat te bewaken. De uitslag van die run zie ik niet. | Vermoeden | midden | Run van `e2e/toets_zips.py` groen voor commit a3dc220 |
| 6 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging, behalve het openbare maintainer-adres in het manifest. Dat was er al en is onveranderd. | Feit (diff) | hoog | Geen persoonsgegevens |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Ik kan niets zien of spelen: alleen tekst en een manifestwijziging. De cursor-op-de-huid-verbetering lijkt voor de gebruiker prettig (minder gedoe met plaatsen), maar dat is een vermoeden uit de changelogtekst. | Een korte schermopname of schermen van Shift + rechtermuisklik op een schuin gezien ledemaat, voor en na. | klein |
| 2 | De vraag om een beoordeling komt nu al na het eerste Good fit, dus vóór een export. Dat kan voor sommige gebruikers te vroeg voelen. De regel is klein, zonder popup, met een kruisje, en dat is verstandig. | Na een paar dagen kijken of er klachten komen. Het kruisje is al de uitweg. | klein |
| 3 | De architectuurtekst noemt nog "Click Joints 0.1.1" als voorbeeld van de meld-tekst. Dat is verouderd en alleen intern. | Voorbeeld verwijderen of "0.1.x" gebruiken. | klein |

## Deel C: is het goed genoeg?
De wijziging bevat geen beeld, video, winkelpagina of spel dat een klant als eerste ziet. Alleen de releasenotes op extensions.blender.org worden geraakt. Een blinde test is hier niet van toepassing. Ik kan zonder iets te zien geen eerlijk cijfer geven, dus ik laat de drie cijfers leeg.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet beoordeeld | Niets te zien in deze tekstwijziging. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet beoordeeld | De releasenotes zijn kort en helder, maar geen reden om te kopen. |
| Zou Thijs er trots op zijn? | niet beoordeeld | Het is een kleine onderhoudsversie. Beeld en speelplezier keuren Daan en Iris. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Voor het indienen op extensions.blender.org: een keuring van de codewijzigingen voor #593, #639 en #660 (`gewricht.py`, `cursor_lid.py`, `meld.py`, de Website-knop). Die zitten niet in dit bereik, en ik kan alleen de documentatie en de hashes zien.
- Bevestig dat de toets_zips-run groen is voor a3dc220. Dat bewijst dat de nieuwe hashes kloppen en dat de gratis zip de betaalde versie niet noemt.
- Zet een akkoord voor gratis 0.1.4 in `ontwerp.md` voor het uitbrengen, zoals bij eerdere versies.
- Controleer of architectuur.md ook #593 en #639 beschrijft (in het afgekapte deel).
- Verouderd voorbeeld "Click Joints 0.1.1" in de meld-alinea van architectuur.md bijwerken.
- Een schermopname of scherm van de cursor-op-de-huid-verbetering toevoegen, zodat Daan en Iris kunnen keuren.

---
Automatische keurder, model `claude-sonnet-5-5`, 24971 tokens in, 5813 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
