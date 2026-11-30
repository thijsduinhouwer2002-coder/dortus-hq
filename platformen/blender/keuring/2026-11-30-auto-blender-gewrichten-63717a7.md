# Keuring Cursor op de huid naar het midden van het lid (#593), 30-11-2026, automatische keurder
Wat ik keurde: commits 7766ccc..63717a7 (63717a719), product blender-gewrichten, gratis 0.1.4 en Pro
Akkoord: ja

Ik zie alleen de tekst van de wijziging. Een run-uitslag, beeld of schermafbeelding kreeg ik niet. "Werkt" staat hieronder dus alleen als vermoeden, tenzij de code het zelf aantoont.

## Deel A: doet het wat beloofd is?
(Opdracht: Place joint op een cursor op de huid, Shift + rechtsklik, geeft niet meer "Too thin here" maar schuift naar het midden van het lid.)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `gewricht.py` bouwt de BVH en roept `cursor_naar_lid` aan vóór `frame_voor`. Punt, as en frame zijn daarna gecorrigeerd. | Feit (uit de diff) | hoog | n.v.t. |
| 2 | `centrum`, `bron` en de rode draadbol komen uit regels die ik niet zie. Gebruiken ze het oude punt, dan klopt `te_dicht` of de plek van het rode teken niet. | Vermoeden | laag | De toets op `cj_snijpunt` (binnen 0,3 mm van de as) zou dat vangen. De uitslag van de run bevestigt het. |
| 3 | De echte route (Shift + rechtsklik in een viewport, kijkrichting via `rv3d`) is niet getoetst. De toets gebruikt de verborgen eigenschap `kijk_richting`. | Feit (uit de diff) | hoog | Een Xvfb-toets met een echte viewport, of een scherm van de Regisseur in Blender 5.3 na deze build. |
| 4 | Een cursor binnen het figuur blijft onaangetast (toets 1d, `cj_bijgesteld` leeg). Zonder kijkrichting verandert er niets. | Feit voor de code, vermoeden dat de toets groen is | midden | Run groen in 4.2, 5.2 en 5.3. |
| 5 | De toets dekt staaf (3 gevallen plus binnen) en robot (beide knieën, Good fit, gesloten, as binnen 15 graden). De oude stand wordt alleen gelogd, niet bewezen. | Feit | hoog | n.v.t. |
| 6 | Staat een lidas bijna horizontaal langs Y (|z| en |x| allebei ongeveer 0), dan bepaalt ruis welke kant omhoog is. Dat kan deel A en B per klik verwisselen. | Vermoeden | laag | Een toets met een staaf langs Y en de cursor op de huid. |
| 7 | Een cursor binnen 0,5 mm van de huid in een bewust dun lid met as-bron View direction krijgt nu een andere as. Dat staat wel in de melding. | Vermoeden | midden | Toets met een staaf van 1 mm. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn geen tests aangepast om te slagen. Er is een toets bijgekomen. In `toets_zips.py` is alleen de hash van `gewricht.py` bijgewerkt en die van `cursor_lid.py` toegevoegd. | Feit | hoog | Tests niet aanpassen om te slagen |
| 2 | Ik kan de hashes niet narekenen. Zijn ze fout, dan wordt `toets_zips` rood. | Vermoeden | midden | Zip is gelijk aan het gekeurde |
| 3 | De docstring van de gratis `cursor_lid.py` eindigt op "en door de scharnier-operator". De opmerking in `toets_zips` zegt "docstring zonder verwijzing naar de betaalde versie". Dat klopt dus niet helemaal. Het is geen tekst voor de gebruiker, maar het is een verwijzing naar betaald in de gratis code. | Feit | hoog | extensions.blender.org 3.3 en 6.1 |
| 4 | `gewricht.py` groeit met ongeveer 33 regels, in een bestand dat al rond de 370 regels moet zijn. Het kan boven ±400 komen. | Vermoeden | midden | Bestanden onder ±400 regels (`wc -l` bevestigt) |
| 5 | `architectuur.md` is bijgewerkt (nieuwe bullet voor `cursor_lid.py`). De Pro 1.2.7-bullet noemt nog `betaald/cursor_lid.py` en `scharnier.py`, maar staat als "oude uitleg" gemarkeerd. | Feit | hoog | architectuur.md bijgewerkt |
| 6 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | hoog | Geen persoonsgegevens |
| 7 | `toetsen_huid.py` laadt de robot uit `commercie/filmpjes/studio`. Dat werkt alleen als die map in de e2e-checkout zit. | Vermoeden | midden | Zelfstandig product |
| 8 | De gratis build moet `cursor_lid.py` meenemen en de Pro-build mag hem niet dubbel hebben. `maak_zip.sh` zie ik niet. Een ander bestand dat nog `betaald.cursor_lid` importeert zou breken. | Vermoeden | laag | `toets_zips` en de e2e-run |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De uitleg staat alleen in de statusbalk, in jargon ("Cursor was on the surface: limb axis from the mesh."). Die verdwijnt snel en de gebruiker weet niet dat het gewricht verschoof. | Kortere tekst, bijvoorbeeld "Moved the joint to the middle of the limb.", en die ook in het paneel tonen. | klein |
| 2 | De gratis tekst ("Cursor was on the surface") verschilt van de Pro-tekst ("Cursor on the surface"). | Eén tekst voor beide builds. | klein |
| 3 | Niets in het paneel zegt dat je met Shift + rechtsklik op het lid mag klikken. | Eén hintregel bij stap 1. | klein |
| 4 | De cursor blijft op de huid staan terwijl het gewricht in het midden komt. Dat kan verwarren bij een tweede klik. | De cursor naar het gebruikte punt zetten, of dat in de melding zeggen. | midden |

## Deel C: is het goed genoeg?
Er is geen beeld van een klant, hoofdbeeld, thumbnail of schermafbeelding meegestuurd, dus de blinde test is hier niet van toepassing. Cijfers geef ik niet: ze zouden uit de lucht gegrepen zijn. Beeld en speelplezier keuren Daan en Iris.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te beoordelen | Alleen code en tekst gezien. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te beoordelen | Er is geen winkelbeeld gewijzigd. |
| Zou Thijs er trots op zijn? | niet te beoordelen | Dat hangt af van een nieuwe opname van de Regisseur met deze build. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen. Het akkoord geldt wel onder de voorwaarde dat de run van deze commit groen is (4.2.23, 5.2.3 en 5.3.0, gratis en Pro). `toets_zips` en `toetsen_huid` moeten daarin slagen. Rood vinkje betekent niet uitbrengen.

**Kan:**
1. Haal "en door de scharnier-operator" uit de docstring van de gratis `cursor_lid.py`, want de opmerking in `toets_zips` zegt dat die verwijzing er niet staat. Houd je de zin toch, pas dan de opmerking aan. Bij een tekstwijziging moet de hash van `cursor_lid.py` mee.
2. Tel de regels van `gewricht.py`. Staat hij boven ±400, splits dan een stuk af zoals eerder met `maat.py`.
3. Voeg een toets toe met een echte viewport (Xvfb) voor de route via `rv3d`, en een toets voor een lid langs Y met de cursor op de huid.
4. Voeg een changelog-regel toe voor 0.1.4 (de gebruiker ziet nu geen "Too thin here" meer op de huid) en een versieverhoging in het manifest.
5. Maak de meldtekst gelijk in beide builds en korter (Deel C 1 en 2), en zet een hint in het paneel (Deel C 3).
6. Laat `toetsen_huid.py` niet afhangen van `commercie/`, of leg die afhankelijkheid vast.

---
Automatische keurder, model `claude-sonnet-5-5`, 38144 tokens in, 10486 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
