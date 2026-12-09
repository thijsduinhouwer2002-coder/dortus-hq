# Keuring Click Joints 1.2.20, herstart na overlap, 09-12-2026, automatische keurder
Wat ik keurde: commit db617895a (8968b8b..db61789), bestanden `scharnier.py`, `scharnier_buig.py`, `toetsen_place_buig.py`, `architectuur.md`
Akkoord: nee

## Deel A: doet het wat beloofd is?
De opdracht is moet 1 uit keuring 8968b8b2: de herstart na overlap moet ook werken als `self` een `verlies._Stil` is.
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | In `scharnier.py` roept de herstart nu `CLICK_JOINTS_OT_plaats_scharnier.execute(self, context)` aan in plaats van `self.execute`. Dat is de juiste soort oplossing voor een `_Stil` zonder `execute`. | Feit (diff) | Hoog | Een groene run van toets (c) in 4.2.23, 5.2.3 en 5.3.0. |
| 2 | Of de reparatie werkt, is niet aangetoond. Toets (c) is in deze wijziging kapot (zie deel B, punt 1) en kan dus niet slagen. Een run of log van deze commit staat er niet bij. | Feit | Hoog | Een groene e2e-run op db61789 met de regel "Herstart na overlap met verlies._Stil als self: volgende kandidaat geplaatst". |
| 3 | De toets gaat ervan uit dat `_Stil` precies deze velden heeft (`stand`, `flip_bend`, `graden`, `kijk_richting`, `kijk_omhoog`, `berichten`) en dat `beweeg.bereik` met `(None, None)` als overlap telt. Dat staat niet in de wijziging. | Vermoeden | Laag | Een blik in `verlies._Stil` en in hoe `scharnier.py` het resultaat van `bereik` leest. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | In `toetsen_place_buig.py` is `_plaats(as_bron)` doorgeknipt. Bovenaan staat nu `_herstart(stap, eigen)`, met `stap` en `eigen` die in `_plaats` waarschijnlijk niet bestaan. Daarna staat de nieuwe functie `_herstart` midden in de oude. De oorspronkelijke rest van `_plaats` (`inst.as_bron = as_bron` enzovoort) staat nu in `_herstart`, waar `as_bron` niet bestaat. Gevolg: de bestaande toetsen (a) en (b) breken waarschijnlijk (NameError), en toets (c) draait nergens omdat niemand `_herstart` aanroept zoals bedoeld. | Feit voor de structuur, vermoeden voor de NameError op `stap` en `eigen` | Hoog | Toetsen moeten kloppen en meetellen; een kapotte toets is geen bewijs. |
| 2 | `architectuur.md` is bijgewerkt en noemt moet 1, toets (c) en de `self.execute`-reden. De zin "Na keuring zijn alleen de teksten veranderd ... niet opnieuw in Blender gedraaid" staat er nog onveranderd tussen. Hij hoort niet bij deze nieuwe wijziging en is verwarrend. | Feit | Hoog | architectuur.md bijgewerkt en eerlijk (GEZIEN of niet). |
| 3 | De nieuwe code in `architectuur.md` zegt niet dat de herstart niet in Blender is gedraaid. Er staat ook geen runnummer bij. | Feit | Midden | Cijfers en beweringen met GEZIEN, DERDEN of GOK. |
| 4 | De toets is niet aangepast om te slagen. Er is een nieuwe toets bij gekomen. Persoonsgegevens of sleutels zag ik niet. | Feit | Hoog | Regels over toetsen en persoonsgegevens. |
| 5 | De lengte van `scharnier.py` en `toetsen_place_buig.py` is uit de diff niet te zien. | Vermoeden | Laag | `wc -l` op beide bestanden (grens ±400 regels). |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Dit is een foutreparatie zonder zichtbare verandering in beeld, tekst of spel. Ik kan hier niets over speelplezier of uiterlijk zeggen. | Niet van toepassing. Wel merkt een koper het als de herstart na overlap alsnog crasht met een AttributeError. Dat is waarom punt B1 telt. | n.v.t. |

## Deel C: is het goed genoeg?
Geen klantzichtbaar beeld, video, winkeltekst of spel in deze wijziging. Daarom geef ik geen cijfers en is de blinde test niet nodig. Het akkoord is nee vanwege het moet-punt hieronder, niet vanwege een cijfer.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Repareer `toetsen_place_buig.py`. Zet `_plaats` terug zoals hij was en laat hem zijn eigen body houden, met `as_bron`. Roep `_herstart(stap, eigen)` apart aan vanuit de plek waar `stap` en `eigen` bekend zijn. Draai de e2e opnieuw in 4.2.23, 5.2.3 en 5.3.0 en toon de regels van toets (c) uit het log. Zonder dat is moet 1 uit keuring 8968b8b2 niet bewezen.

**Kan**
1. Haal de oude zin "Na keuring zijn alleen de teksten ... niet opnieuw in Blender gedraaid" uit `architectuur.md`, of vervang hem door wat nu klopt, met runnummer.
2. Controleer dat `_Stil` en `beweeg.bereik` doen wat toets (c) aanneemt, en zet dat kort in de toets.
3. Controleer de regelaantallen van `scharnier.py` en de toetsbestanden tegen de grens van ±400.

---
Automatische keurder, model `claude-sonnet-5-5`, 26153 tokens in, 3676 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
