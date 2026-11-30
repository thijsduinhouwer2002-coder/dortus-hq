# Keuring blender-gewrichten, meld.py noemt de betaalde versie niet meer, 30-11-2026, automatische keurder
Wat ik keurde: commits bd12ba4..8500c89 (8500c897d), bestanden `click_joints/meld.py` en `e2e/toets_zips.py`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | In `meld.py` veranderen alleen een commentaarblok en een docstring. De woorden "Pro" en "betaalde versie" zijn eruit en de uitleg van `EXPORT_NODIG` is algemeen gemaakt. Code en gedrag blijven gelijk. | Feit (uit de diff) | hoog | Een groene e2e-run op de gratis build in 4.2, 5.2 en 5.3. |
| 2 | Het doel past bij de regels van extensions.blender.org (geen verwijzing naar de betaalde versie, ontwerp.md). | Feit | hoog | Niet van toepassing. |
| 3 | In de rest van `meld.py` kunnen nog andere vermeldingen van Pro of Superhive staan. De diff laat die niet zien. | Vermoeden | laag | Een zoekopdracht naar "Pro", "Superhive" en "Gumroad" in de gratis zip. |
| 4 | Het akkoord van Daan in `ontwerp.md` gaat over Pro 1.2.8. Deze wijziging raakt de gratis zip, want `meld.py` zit daarin. | Feit | hoog | Een nieuwe zip met nieuwe sha256 en een e2e-run voor de gratis uitgave. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De hash van `meld.py` in `GEKEURD` is aangepast. Dat is bij een gewijzigd bestand normaal, het is geen test die versoepeld is om te slagen. Of de nieuwe hash echt bij het nieuwe bestand hoort, kan ik niet narekenen. | Vermoeden | midden | Een groene `toets_zips`-run in e2e. |
| 2 | Het bestand blijft ruim onder de 400 regels. | Vermoeden (diff toont maar een stuk) | midden | Regeltelling van `meld.py`. |
| 3 | `architectuur.md` is niet aangepast. De beschrijving van `meld.py` daar klopt nog, want het gedrag is gelijk. | Feit | midden | Niet van toepassing. |
| 4 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. De cijfers "0 reviews op 496 downloads" stonden er al en zijn niet nieuw. | Feit | hoog | Niet van toepassing. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Voor de gebruiker verandert niets zichtbaars: alleen commentaar is aangepast. Ik kon niets zien of spelen. | Niet van toepassing. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet van toepassing | Geen beeld, tekst of paneel veranderd. Er is niets om te vergelijken. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet van toepassing | Zie hierboven. |
| Zou Thijs er trots op zijn? | niet van toepassing | Zie hierboven. |

Dit is een onderhoudswijziging. De cijferregel blokkeert hier niets omdat er niets is veranderd dat een klant ziet.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Draai de e2e-run op de gratis build en controleer dat `toets_zips` groen is voordat de zip wordt uitgebracht. Zo weet je dat de nieuwe hash van `meld.py` klopt.
- Zoek in de hele gratis zip naar andere vermeldingen van Pro, Superhive of Gumroad buiten de lijsten die bij register worden gevuld.
- Een nieuwe gratis zip heeft een andere sha256 dan de gekeurde. Noteer die bij de uitgave.

---
Automatische keurder, model `claude-sonnet-5-5`, 18920 tokens in, 2725 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
