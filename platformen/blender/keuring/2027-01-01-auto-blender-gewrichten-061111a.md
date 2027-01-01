# Keuring blender-gewrichten toets korte figuur, 01-01-2027, automatische keurder
Wat ik keurde: commit 061111a84 (bestand `producten/blender-gewrichten/e2e/toetsen_rig_armen.py`)
Akkoord: ja

## Deel A: doet het wat beloofd is?
De opdracht is de commitboodschap: de korte figuur eist twee heupen en knieën tot 135 in elke Blender. Er is geen nieuwe ontwerpeis.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De toets eist nu in alle versies, ook 4.2, beide heupen en knieën boven 130 graden. Dat is strenger dan voorheen, toen 4.2 de heup eerlijk oversloeg. | Feit (uit de diff) | Hoog | Niet van toepassing, dit staat in de diff. |
| 2 | Of de add-on dit in 4.2 ook echt haalt, kan ik niet zien. De diff bevat alleen de toets en geen e2e-uitslag. | Vermoeden | Midden | Een groene e2e-run met 4.2.23, 5.2.3 en 5.3.0 op deze toets. |
| 3 | Het vangnet blijft gedekt. Met `DICHT_WAND_MM` op 1e6 eist de toets in 4.2 een eerlijke overslag ("too close" of "no room") en in nieuwere versies twee heupen met knieën tot 90. De waarde wordt in `finally` teruggezet. | Feit | Hoog | Niet van toepassing. |
| 4 | De figuur van 42 mm blijft alleen buiten 4.2 getoetst. Het docstring-punt "niet in 4.2" klopt dus nog. | Feit | Hoog | Niet van toepassing. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De toets is niet afgezwakt om te slagen. De eis voor 4.2 is juist strenger geworden, en de oude eis blijft als vangnet bestaan. | Feit | Hoog | Tests niet aanpassen om te slagen |
| 2 | `af` wordt nu ook in 4.2 gebruikt, terwijl het eerder alleen in de tak `not oud` stond. Ik zie niet of `af` onvoorwaardelijk is geïmporteerd. | Vermoeden | Midden | Een run in 4.2 zonder NameError |
| 3 | De bestandsgrootte is niet te zien. De toets is waarschijnlijk onder de ±400 regels, want er zijn meer dan 166 regels. Een exact aantal geeft de diff niet. | Vermoeden | Laag | Bestanden onder ±400 regels |
| 4 | Er staan geen persoonsgegevens of sleutels in de diff. Er is geen wijziging aan beeld of geluid. `architectuur.md` hoeft niet bij, want het is alleen een toets. | Feit | Hoog | Persoonsgegevens, architectuur.md |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Niet van toepassing: er is niets wat een speler of koper ziet of speelt. Of twee heupen naast knieën tot 135 ook in 4.2 goed buigen, zie ik niet. | Een beeld van de korte figuur in 4.2 naast 5.2 laten bekijken door Daan of Iris. | Klein |

## Deel C: is het goed genoeg?
Niet van toepassing: het is een interne toets en geen beeld, winkeltekst of product dat een klant als eerste ziet. Er is geen blindtest nodig en ik geef geen cijfers.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Laat de e2e-run in 4.2.23, 5.2.3 en 5.3.0 groen zien voor deze toets. Zonder run is de belofte "in elke Blender" een vermoeden.
- Controleer dat `af` in 4.2 ook is geïmporteerd (nu pas in alle takken gebruikt).
- Werk het docstring-regeltje over 4.2 bij: het noemt 4.2 bij de heel korte figuur nog apart, en dat klopt alleen voor die figuur.

---
Automatische keurder, model `claude-sonnet-5-5`, 20716 tokens in, 2803 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
