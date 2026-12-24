# Keuring Tijdelijke schermproef 0.1.15 weghalen, 24-12-2026, automatische keurder
Wat ik keurde: commits b499273..af4b085 (af4b085aa), product blender-gewrichten
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging verwijdert alleen `e2e/nabouw-0115.patch`, `e2e/scherm_0115.py` en 25 schermafbeeldingen in `schermen-0115/`. Er verandert geen code van de add-on, dus het gedrag uit `ontwerp.md` blijft zoals het was. | Feit (diff) | Hoog | Niets nodig. |
| 2 | De patch bevatte wijzigingen voor 0.1.15: een uitklapbare hulp "First steps: two knees", tips in het paneel en een andere website in het manifest. Of die ook in de echte add-on zitten, kan ik niet zien. De CHANGELOG noemt bij 0.1.16 vergelijkbare tips, maar de hulp zelf staat daar niet in. | Vermoeden | Midden | Een `git grep "First steps"` op `paneel.py` in main. Is die er, dan is het werk bewaard. Is die er niet, dan is het alleen weggegooid omdat het een proef was. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test aangepast om te slagen. Er is een tijdelijk proefscript weggehaald. `scherm_basis.py` en de vaste e2e-tests blijven staan. | Feit (diff) | Hoog | Tests niet aangepast om te slagen |
| 2 | Er komt geen bestand bij. Twee grote bestanden verdwijnen (207 en 140 regels). | Feit | Hoog | Bestanden onder ±400 regels |
| 3 | `architectuur.md` hoeft niet bij, want de architectuur verandert niet. Het weggehaalde script komt daar in de zichtbare tekst niet in voor. | Vermoeden (de tekst is afgekapt) | Midden | architectuur.md bijgewerkt |
| 4 | In de verwijderde patch staat alleen het publieke maintainer-adres uit het manifest. Er zijn geen sleutels of wachtwoorden en geen persoonsgegevens van klanten gezien. Het adres is met de patch weg. | Feit | Hoog | Geen persoonsgegevens |
| 5 | De afbeeldingen zijn schermen uit Blender en niet bedoeld voor Steam. Er is geen cijfer of spelerstekst bij. | Feit | Hoog | Geen AI-beeld op Steam, cijfers GEZIEN/DERDEN/GOK |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een gebruiker ziet hier niets van. Het gaat om opruimen van proefmateriaal, en de verwijderde beelden heb ik niet kunnen zien. | Niet van toepassing | klein |

## Deel C: is het goed genoeg?
Niet van toepassing. Er is niets nieuws dat een klant ziet, dus ik geef geen cijfers en de blinde test is niet nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Controleer dat de 0.1.15-wijzigingen (hulp en tips in het paneel) elders in de tak of main bewaard zijn (zie Deel A, punt 2). Alleen dan is er niets verloren.
- Houd van de proef een korte notitie of een link naar de run bij, zodat Daan de oude voor/na-beelden kan terugvinden als hij ze voor de keuring van 0.1.16 wil vergelijken.

---
Automatische keurder, model `claude-sonnet-5-5`, 27810 tokens in, 2331 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
