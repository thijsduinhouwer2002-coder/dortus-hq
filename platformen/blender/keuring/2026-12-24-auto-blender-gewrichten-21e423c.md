# Keuring toets aanwijzingen (wegwijs) in Pro, 24-12-2026, automatische keurder
Wat ik keurde: commit 21e423c71 (3107dff..21e423c), bestand `producten/blender-gewrichten/e2e/toetsen_wegwijs.py`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De commit doet wat de titel zegt: staan de aanwijzingen uit (Pro), dan toetst hij dat er niets verschijnt. Daarna zet hij de schakelaar `AAN` tijdelijk aan en draait hij de bestaande regels. | Feit (uit de diff) | hoog | n.v.t. |
| 2 | `w.AAN[0]` wordt in `finally` teruggezet, dus een fout in de toets laat de schakelaar niet verkeerd staan. | Feit | hoog | n.v.t. |
| 3 | De toets `w.stukken_regels(ob) == []` gaat ervan uit dat die functie bij `AAN` uit een lege lijst geeft. De code van `wegwijs` staat niet in de diff. | Vermoeden | midden | Een groene e2e-run met de Pro-build. Of lees `wegwijs.py` en kijk of `stukken_regels` naar `AAN` kijkt. |
| 4 | Er is geen uitslag van een e2e-run meegestuurd, dus niet te zien of de toets in gratis en Pro slaagt. | Vermoeden | midden | Een run van `blender-proef-e2e` in 4.2.23, 5.2.3 en 5.3.0 met de gratis en de Pro-build. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is een toets bijgekomen en geen enkele is versoepeld of verwijderd. De bestaande regels draaien ongewijzigd in `inhoud(w)`. | Feit | hoog | Tests niet aanpassen om te slagen |
| 2 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de diff. | Feit | hoog | Geen persoonsgegevens |
| 3 | De diff gebruikt `figuren` en `stap`. Of die in dit bestand worden geïmporteerd, is niet te zien. | Vermoeden | midden | Een run zonder NameError bevestigt het. |
| 4 | De bestandsgrens van ±400 regels is niet te controleren, want de lengte van het bestand staat niet in de diff. | Vermoeden | laag | `wc -l` op het bestand. |
| 5 | `architectuur.md` hoeft niet bij, want dit is alleen een toets zonder gedrag erbij. | Feit | midden | Architectuur bijgewerkt |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Niet te beoordelen. De wijziging raakt alleen een e2e-toets en niets wat een speler of koper ziet. | n.v.t. | n.v.t. |

## Deel C: is het goed genoeg?
Niet van toepassing. Er is geen beeld, video, winkeltekst, spel of site veranderd, en dus ook geen blinde test of cijfers nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Laat de e2e-run voor gratis en Pro in alle drie de Blender-versies groen zien voor het uitbrengen (zie A3 en A4).
- Controleer dat `stukken_regels` echt `[]` geeft bij `AAN` uit. Anders faalt de nieuwe toets in Pro.
- Controleer dat de imports van `figuren` en `stap` bovenin het bestand staan.

---
Automatische keurder, model `claude-sonnet-5-5`, 19434 tokens in, 2197 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
