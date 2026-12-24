# Keuring blender-gewrichten (omhulsel binnen de diepte, STL-toets), 24-12-2026, automatische keurder
Wat ik keurde: commit be95c2d8b (b3ed5ed..be95c2d), bestanden `drie_mf.py`, `een_lid.py`, `e2e/toetsen_fouten.py`
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `een_lid.py`: het omhulsel gebruikt weer straal `diepte` in plaats van `r_bij`. Dat is wat de commit zegt te doen, zodat Blender 4.2 de snede dicht krijgt. | Feit (diff) | hoog | Niet van toepassing. |
| 2 | Of 4.2 de snede nu dicht krijgt, staat nergens in de tekst: er is geen run-nummer of loguitslag bij. | Vermoeden | laag | Een groene e2e-run in 4.2.23, 5.2.3 en 5.3.0 met "gesloten" voor deel A en B. |
| 3 | Het weggehaalde commentaar zei dat met straal `diepte` het omhulsel eerder ophield dan de spleet, en dat de kogel bij een been met kraag in rechte stand vastzat. Die fout kan nu terugkomen. | Vermoeden | midden | Een toets met een been met kraag in rechte stand waarin de kogel vrij is in deel B. Zo'n toets zie ik in deze wijziging niet. |
| 4 | `drie_mf.py`: alleen de docstring is aangepast ("Blender 5.3"). Het gedrag blijft hetzelfde: de eigen schrijver gebruikt de renderstand, ook op 4.2. | Feit (diff) | hoog | Niet van toepassing. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | In `toetsen_fouten.py` is de STL-toets aangepast. Voor de Blender-export staat nu `m.levels = 1`, dus scherm- en renderstand zijn gelijk. De toets slaagt nu ook op 4.2, waar de export de schermstand neemt. De reden (4.2 en 5.3 verschillen) staat wel in het commentaar. | Feit (diff) | hoog | Tests niet aanpassen om te slagen. Dit is waarschijnlijk te verdedigen, want de toets eist nog steeds dat onze schrijver de renderstand gebruikt. Zie kan 1. |
| 2 | Er is geen run, log of sha bij de wijziging. | Feit | hoog | Cijfers en uitslagen met GEZIEN/DERDEN/GOK. |
| 3 | `architectuur.md` is niet aangepast. Of daar de straal van het omhulsel in staat, kan ik uit de tekst niet zien. | Vermoeden | laag | architectuur.md bijgewerkt. Nakijken of het omhulsel er genoemd wordt. |
| 4 | Bestandsgrootte en persoonsgegevens: niets te zien in de diff. | Feit | midden | Bestanden onder ±400 regels, geen persoonsgegevens. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Ik kan hier niets zien of spelen. Voor de gebruiker telt vooral of de snede op 4.2 dicht is en of de kogel bij een been met kraag niet vastzit. Beide staan in A2 en A3. | Een scherm van een been met kraag in rechte stand uit de run. | klein |

## Deel C: is het goed genoeg?
Er is geen beeld of winkeltekst in deze wijziging, dus geen blinde test nodig. Ik geef geen cijfers, want ik heb niets gezien om te vergelijken.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Er is geen bewijs dat de wijziging werkt en niets terugdraait. Het draait een fix van dezelfde dag terug (kogel vast bij een been met kraag) en geeft geen groene run in 4.2, 5.2 en 5.3. Ook staat er geen toets bij die het kraagbeen in rechte stand afdekt. Voeg zo'n toets toe, of laat zien dat er al een bestaat, en geef het run-nummer. Dan keur ik alleen dit punt opnieuw.

**Kan**
1. Maak de STL-toets sterker, zodat hij ook op 4.2 de renderstand test zonder de schermstand gelijk te zetten. Bijvoorbeeld een vaste verwachte driehoekentelling in plaats van de vergelijking met de export van Blender.
2. De eigen schrijver wijkt op 4.2 af van de STL-export van Blender (render- tegenover schermstand). Zet dat in `architectuur.md`, zodat het bewust blijft.
3. Controleer of `architectuur.md` de straal van het omhulsel noemt en pas die zin aan.

---
Automatische keurder, model `claude-sonnet-5-5`, 20566 tokens in, 3481 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
