# Keuring blender-gewrichten Click Joints gratis 0.1.16 (concept), 24-12-2026, automatische keurder
Wat ik keurde: commit 27490e52a (1210024..c4988c9), map `producten/blender-gewrichten/concept-0116-gratis/`
Akkoord: ja

Dit ja geldt alleen voor het concept, niet voor uitbrengen. Ik zag geen testuitslag, alleen code en scripts. De volledige `gewricht.py`, `toets_zonder_blender.py` en de zip kreeg ik niet te zien. Ik keurde de patch, `bron/` en de changelog.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Place joint snijdt het deel onder de cursor (`onder_cursor` en `_wijs_aan`), ook als skelet of gezicht gekozen is. De logica past bij de changelog. | Feit (code), werking is vermoeden | midden | Een groene run van `toets_zonder_blender.py` en `proef_beeld.py` in 4.2 en 5.3 |
| 2 | Cursor naast het model geeft de melding "The 3D cursor is not on ..." en stopt vóór de bol is gemaakt. Dat past bij "leaves no red ball behind". | Feit (code) | midden | `proef_beeld.py` stap 4 (`ernaast`, `reden`, `delen`) |
| 3 | De reden blijft in het paneel via `cj_melding`, zolang hetzelfde object gekozen is. Dat past bij de belofte. | Feit (code) | hoog | Schermbeeld `c-na-weigering.png` bekijken |
| 4 | "Open export folder" gebruikt `os.path.dirname(laatste[0])`. Is `cj_laatste_export` een lijst met paden, dan klopt het. Is het een tekst, dan opent de knop de verkeerde map. | Vermoeden | laag | Kijken wat `exporteer.py` in `cj_laatste_export` zet, of één klik in Blender na een export |
| 5 | De poll laat Place joint ook toe zonder actieve mesh. Alleen de klik in beeld (`in_beeld`) vangt dat op via `_wijs_aan`. Een scriptaanroep zonder actief object kan crashen. | Vermoeden | laag | Een toets die `plaats` zonder actief object aanroept |
| 6 | De changelog zegt "shape of joints, fit and export files are the same as 0.1.15". In de patch raakt niets de vorm, maar het grote `gewricht.py`-deel zag ik niet. | Vermoeden | midden | Patch of toetsrun waaruit blijkt dat de speling- en gesloten-toetsen ongewijzigd groen zijn |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` is niet bijgewerkt. `EERSTE_HULP`, `cj_melding`, `onder_cursor`, de knop "Join N parts into one" en "Open export folder" staan er niet in. Het concept staat nog buiten `click_joints/`, dus dit moet vóór het samenvoegen. | Feit | hoog | architectuur.md bijgewerkt |
| 2 | De changelog heeft 8 regels voor 0.1.16. Het eigen kader zegt hooguit 5 regels per versie, en maximaal 1024 tekens voor de release-notes. | Feit | hoog | CHANGELOG.md eigen regel |
| 3 | `bron/paneel.py` is 300 regels. De lengte van `gewricht.py` kon ik niet zien. De diff alleen is al 30.761 tekens. | Vermoeden | laag | Bestanden onder ±400 regels |
| 4 | Er is geen test aangepast om te slagen. De nieuwe toetsbestanden zijn nieuw. Persoonsgegevens, sleutels en cijfers zonder bron zag ik niet. Wel staat er een publiek contactadres in het manifest, zoals ook in 0.1.15. | Feit | midden | Tests, persoonsgegevens |
| 5 | Er zit geen AI-beeld of -geluid in en geen spelerstekst van Hats. | Feit | hoog | Steam- en Hats-regels |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De stappenhulp `_HULP` (stap 7 en 8: "left-click the chest") is niet aangepast. Place joint kiest nu zelf het deel onder de cursor. De hulp klinkt omslachtiger dan nodig. | De hulptekst inkorten en tegen het nieuwe gedrag leggen | klein |
| 2 | De knop "Join N parts into one" vervangt "Check mesh" zodra er meer dan één deel is. Een beginner kan daardoor niet meer alleen controleren. | Check mesh ernaast laten staan, of de knop uitleggen | klein |
| 3 | De uitleg "Print at 100%. Scaling changes the gap" staat als drie losse regels. Dat is nuttig, maar het kan als één tooltip of korte regel. | Inkorten | klein |
| 4 | Het beeld in beeld brengen na Load sample character is een duidelijke winst voor de eerste 30 seconden. Of het goed in beeld komt, zie ik niet. | `a-na-laden.png` bekijken (Daan of Iris) | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Ik zie alleen tekst, geen beeld. Daan en Iris moeten het paneel naast Cleave en Cut Flex leggen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Hetzelfde: geen beeld of spel gezien. |
| Zou Thijs er trots op zijn? | geen cijfer | Hetzelfde. Dit is een concept en geen klantbeeld, dus er is geen blinde test nodig. Voor uitbrengen is een beoordeling op beeld wel verplicht. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen voor het concept. Voor uitbrengen zijn dit de voorwaarden:
- Een groene e2e-run met uitslag in 4.2 en 5.x.
- `proef_beeld.py` en `proef_e30.py` gedraaid, met de beelden bekeken door Daan of Iris.
- Een nieuwe keuring op de dan geleverde zip.

**Kan:**
1. `architectuur.md` bijwerken vóór het samenvoegen (B1).
2. De changelog terugbrengen naar 5 regels (B2).
3. Controleren wat `cj_laatste_export` bevat, voor de knop "Open export folder" (A4).
4. Een toets toevoegen voor Place joint zonder actief object (A5).
5. De hulptekst stap 7 en 8 en de knop "Join parts" nalopen (C1, C2).

---
Automatische keurder, model `claude-sonnet-5-5`, 43381 tokens in, 7535 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
