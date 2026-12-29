# Keuring Click Joints Pro, geen extra schouderronde in 4.2, 29-12-2026, automatische keurder
Wat ik keurde: commit d2f248669 (b0b365e..d2f2486): `rig.py`, `terugval.py`, `e2e/toetsen_meer_figuren.py`, `architectuur.md`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De extra ronde met krappe ellebogen (tot 90°) draait alleen nog met de Manifold-solver (`mag_krap`). In 4.2 blijft de uitkomst die van 1.2.33. Dat past bij het doel: geen volle geheugen meer. | Feit (uit de diff) | Hoog | Groene e2e in 4.2.23 op de MPFB-mens van 1700 mm. De commit noemt geen runnummer. |
| 2 | `ZUINIG` is overal weggehaald (import, `finally`, `_zwaar`, `_met_h`). Geen restverwijzing in de getoonde stukken. | Feit voor de diff, vermoeden voor de rest van de bestanden | Midden | Een run zonder NameError. In `_uit_rig` is `terugval` uit de import gehaald: wordt het daar verderop nog gebruikt? Dat kan ik niet zien. |
| 3 | Kleinere gevolgen voor 4.2: een figuur met korte bovenarm krijgt daar ellebogen maar geen schouders. De gebruiker krijgt dus minder gewrichten dan in 4.5 en nieuwer. | Feit (volgt uit het ontwerp van de wijziging) | Hoog | Staat in `architectuur.md`, maar niet in de winkeltekst of in de melding aan de gebruiker. Of de melding bij het ontbreken van schouders duidelijk is, kan ik niet zien. |
| 4 | De 4.2-tak van de test controleert dat de ellebogen er zijn en dat "Elbows bend" niet in de tekst staat. Ze controleert niet dat de schouders ontbreken. | Feit | Hoog | Een extra check op het verwachte gedrag, als dat vastligt. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Test aangepast: de 4.2-eis is bewust verlaagd om bij het nieuwe gedrag te passen, niet omdat de test fout was. Het is een ontwerpkeuze met reden (geheugen), uitgelegd in docstring en commit. De zwakkere check staat alleen in de 4.2-tak. | Feit | Hoog | Tests niet aanpassen om te slagen: hier te verdedigen, maar blijf het in de gaten houden. |
| 2 | `architectuur.md` is bijgewerkt (regel over `rig._uit_rig`). | Feit | Hoog | architectuur.md bijgewerkt: ok |
| 3 | In de test staat `importlib.import_module(P.replace(".betaald.", ".gewricht"))`. Als `P` een pad als `click_joints.betaald.rig` is, geeft dat `click_joints.gewrichtrig` en faalt de import. Ik zie niet wat `P` is, en ook niet of `importlib` in het bestand is geïmporteerd. | Vermoeden | Laag | Een groene e2e-run (de toets draait in alle versies, dus een fout zou meteen rood zijn). |
| 4 | De nieuwe code-opmerking noemt "14,9 GB" zonder GEZIEN, DERDEN of GOK. De oude opmerking in `terugval.py` zei 14,7 GB. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | `rig.py` en `architectuur.md` zijn veel groter dan 400 regels. Dat was al zo, deze wijziging maakt het niet erger. | Feit | Midden | Bestanden onder ±400 regels |
| 6 | In de diff staan geen persoonsgegevens of sleutels, geen spelerstekst van Hats en geen AI-beeld of -geluid. | Feit | Hoog | Overige regels |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een 4.2-gebruiker met een korte bovenarm krijgt zonder uitleg minder schouders dan iemand op 4.5 of nieuwer. | Een korte melding in het eindbericht: "Shoulders skipped: need Blender 4.5 or newer". | Klein |
| 2 | Het gedrag is nu per versie verschillend. Dat is lastig te begrijpen en te ondersteunen. | Zet het in de Pro-beschrijving of FAQ, en in `CHANGELOG.md` als het de gebruiker raakt. | Klein |

## Deel C: is het goed genoeg?
Niet van toepassing: dit is een code- en testwijziging zonder beeld, winkeltekst of ander klantzichtbaar werk. Ik geef daarom geen cijfers.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Laat de e2e in 4.2.23, 5.2.x en 5.3.0 draaien en noteer het runnummer. Dat bevestigt Deel A 1 en 2 en Deel B 3.
2. Voeg in de 4.2-tak van de test een check toe op het verwachte gedrag voor de schouders.
3. Zet een label (GEZIEN of DERDEN) bij de 14,9 GB, en leg uit waarom het getal afwijkt van de 14,7 GB uit de oude opmerking.
4. Meld de gebruiker in 4.2 duidelijk dat de schouders zijn overgeslagen, of zet het in de FAQ.

---
Automatische keurder, model `claude-sonnet-5-5`, 25365 tokens in, 3780 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
