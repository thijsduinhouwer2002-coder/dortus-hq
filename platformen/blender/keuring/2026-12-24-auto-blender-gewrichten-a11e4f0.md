# Keuring blender-gewrichten, 24-12-2026, automatische keurder
Wat ik keurde: commits d45b8a1..a11e4f0 (a11e4f0eb), bestand producten/blender-gewrichten/e2e/scherm_wegwijs.py
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Alleen de regel `gebied.spaces.active.clip_end = 1e5` is weggehaald uit `voorkant()`. De berekening van `view_distance` (afstand 2.6 / 1.8) staat er nog, en de diff laat geen andere afstandswijziging zien. | Feit (uit de diff) | Hoog | Het volledige bestand of de diff van de eerdere commits in dit bereik. |
| 2 | Het commitbericht zegt dat de schermproef "de gewone kijkafstand" gebruikt, zodat de cursor op de huid landt. Dat past bij het verwijderen van de aangepaste clipafstand, maar de diff bewijst niet dat de cursor nu op de huid landt. | Vermoeden | Midden | Een groene e2e-run met de schermen op tak `schermen`, en een controle dat de cursor binnen enkele mm van het oppervlak ligt. |
| 3 | Dit is alleen een schermscript voor de test. De add-on zelf en de beloften uit het ontwerp (gewricht, speling, passing) veranderen niet. | Feit | Hoog | Niet van toepassing. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Eén regel is verwijderd en er is geen bewering of drempel in een test aangepast. Het lijkt geen test die is aangepast om te slagen. | Vermoeden | Midden | Tests niet aanpassen om te slagen |
| 2 | Het bestand wordt niet groter. Het is een wijziging van één regel. | Feit | Hoog | Bestanden onder ±400 regels |
| 3 | `architectuur.md` is niet bijgewerkt. Voor een kijkafstand in een schermproef is dat niet nodig. | Vermoeden | Midden | architectuur.md bijgewerkt |
| 4 | In de wijziging staan geen persoonsgegevens, sleutels of cijferclaims. | Feit | Hoog | Geen persoonsgegevens, GEZIEN/DERDEN/GOK |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Ik zie alleen tekst en kan de schermen niet bekijken. Of de cursor op de huid landt en het beeld beter wordt, weet ik niet. | Een Read-keuring van het nieuwe schermbeeld door Daan of Iris. | klein |

## Deel C: is het goed genoeg?
Dit is geen beeld dat een klant als eerste ziet, en ik kan geen beeld bekijken. Ik geef daarom geen cijfers en de blinde test is hier niet van toepassing. Als het schermbeeld later in een winkelplaatje wordt gebruikt, moet het alsnog door de blinde test en door Daan.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Meestuur de uitslag van de e2e-run (of de link naar het scherm op tak `schermen`), zodat zichtbaar is dat de cursor nu op de huid landt.
- Pas het commitbericht aan of voeg uitleg toe: het noemt een andere kijkafstand, terwijl de diff alleen de clipafstand verwijdert.
- Controleer bij een scène in meters of het figuur niet wegvalt achter het standaard clipvlak, nu `clip_end` niet meer is verhoogd.

---
Automatische keurder, model `claude-sonnet-5-5`, 19194 tokens in, 2067 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
