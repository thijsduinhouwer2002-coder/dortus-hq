# Keuring blender-gewrichten (toetsen_place_buig.py), 09-12-2026, automatische keurder
Wat ik keurde: commits db61789..d9e0a11 (d9e0a114c, Click Joints 1.2.20, plakfout in `producten/blender-gewrichten/e2e/toetsen_place_buig.py`)
Akkoord: ja

## Deel A: doet het wat beloofd is?
De opdracht is hier de nakeuring van db617895: een plakfout in de test herstellen. De add-on zelf is niet veranderd.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `_plaats` riep `_herstart(stap, eigen)` aan terwijl `stap` en `eigen` daar niet bestaan, en het opzetten van de scène stond onderaan in `_herstart`. In de diff is dat netjes teruggezet: `_plaats` bouwt nu de scène, plaatst het scharnier en geeft `(r, lid)` terug. | Feit (diff) | Hoog | Een groene e2e-run van `toetsen_place_buig` in 4.2.23, 5.2.3 en 5.3.0. |
| 2 | `_herstart` wordt nu één keer aangeroepen, aan het eind van `toets`, na de twee `_plaats`-proeven. Of die test vroeger op die plek stond, kan ik uit de diff niet halen. | Vermoeden | Midden | De volledige `toets()` en `_herstart()` lezen, of de run: draait de stap "Herstart na overlap met verlies" en staat `OVERSLAAN` weer op 0? |
| 3 | Het begin van `_herstart` is niet meegestuurd. Ik kan dus niet zien of de test zelf zijn scène opzet na het wegvallen van `figuren.mm_scene()` en de instellingen. | Vermoeden | Laag | Het begin van `_herstart` lezen, of de run: faalt er een stap met een scène die niet in mm staat? |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test versoepeld om te slagen. Er zijn geen eisen weggehaald, de controles `TIGHT_KORT` en `CANCELLED` staan er nog en de herstelproef is teruggezet. | Feit (diff) | Hoog | Tests niet aanpassen om te slagen |
| 2 | Het gaat om één klein testbestand, ruim onder ±400 regels. | Vermoeden | Midden | Bestanden onder ±400 regels |
| 3 | Het is alleen een testwijziging, dus `architectuur.md` en `CHANGELOG.md` hoeven niet bij. De titel noemt wel "1.2.20", maar er is geen manifest of versiebestand gewijzigd. Dat kan kloppen als het versienummer al eerder is gezet. | Vermoeden | Midden | architectuur.md bijgewerkt |
| 4 | Er staan geen persoonsgegevens, sleutels of cijfers zonder bron in de wijziging. | Feit (diff) | Hoog | Geen persoonsgegevens, cijfers met GEZIEN/DERDEN/GOK |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Niet van toepassing: de wijziging is een intern testbestand zonder beeld, spel of tekst voor een klant.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Niets om te zien of te spelen in deze wijziging. | Niet van toepassing | Klein |

## Deel C: is het goed genoeg?
Niet van toepassing: er is niets wat een klant als eerste ziet, dus geen blinde test en geen cijfers. De cijferregel (onder 8 is nee) speelt hier niet.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Kijk of de run op deze commit groen is in 4.2.23, 5.2.3 en 5.3.0, en of de regel "Herstart na overlap met verlies" en "OVERSLAAN weer op 0" erin staat. Dat bevestigt de herstelde plakfout. Zonder groene run is dit akkoord alleen een vermoeden.
- Zet `_herstart` bij voorkeur zelf zijn scène op (`figuren.mm_scene()`), zodat hij niet afhangt van wat `_plaats` heeft achtergelaten.
- Zorg dat de titel "1.2.20" klopt met de versie in het manifest, of laat het versienummer weg bij een commit die alleen een test raakt.

---
Automatische keurder, model `claude-sonnet-5-5`, 19799 tokens in, 2996 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
