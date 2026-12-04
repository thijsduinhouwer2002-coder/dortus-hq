# Keuring blender-gewrichten KAART.md, 04-12-2026, automatische keurder
Wat ik keurde: commit 0302d4bdf (alleen `producten/blender-gewrichten/KAART.md`, één alinea erbij)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging is alleen een notitie op de kaart over #858 (deelnamen als "Dog left shin"). Er staat geen code in deze commit, dus ik kan de werking niet uit deze diff halen. | Feit | Hoog | Het diff van commit 344481d (rig.py en `e2e/toetsen_rig.py`), waar de echte wijziging zou moeten zitten. |
| 2 | De kaart beweert dat de namen kloppen in het paneel en in de STL-namen, ook na een tweede klik op de knop. | Vermoeden | Midden | Het log van e2e 47406163387 met de toets uit `toetsen_rig.py` groen in 4.2.23, 5.2.3 en 5.3.0. |
| 3 | De kaart noemt de run groen en "GEZIEN". Ik zie alleen de tekst en kan dat niet nagaan. | Vermoeden | Midden | Dezelfde run opvragen en kijken of de naamtoets daar echt in zit. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen persoonsgegevens, sleutels of wachtwoorden in de diff. | Feit | Hoog | Geen persoonsgegevens |
| 2 | De tekst noemt een toets en een run, dus er is een bewijs, maar de toets zelf zit niet in deze diff. Of een bestaande toets is aangepast om te slagen, kan ik niet zien. | Vermoeden | Laag | Tests niet aangepast om te slagen |
| 3 | De naamgeving in het paneel en de export is veranderd, maar `architectuur.md` staat niet in deze diff. Het kan in 344481d al gedaan zijn. | Vermoeden | Midden | architectuur.md bijgewerkt |
| 4 | De kaart zegt "Mee in de volgende Pro (`winkel/pro-volgende.md`)", maar dat bestand zit niet in deze diff. | Vermoeden | Midden | Winkeltekst en changelog kloppen met de wijziging |
| 5 | De berichtentekst zegt "berichten bram onder de grens", maar er is geen berichtenbestand meegestuurd. Ik kan de bestandsgrens van ±400 regels niet nagaan, ook niet voor KAART.md zelf. | Vermoeden | Laag | Bestanden onder ±400 regels |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Beter leesbare deelnamen in het paneel en in de STL-bestanden zijn voor een gebruiker waarschijnlijk een duidelijke verbetering. Ik kan niet zien hoe het in beeld staat. | Controleer op een schermafbeelding dat lange namen niet worden afgekapt in het paneel. | Klein |
| 2 | Niet te zien uit tekst: wat er gebeurt als de figuurnaam al "left" of "shin" bevat, of als twee leden dezelfde naam krijgen. | Eén extra toets met een dubbele of rare figuurnaam. | Klein |

## Deel C: is het goed genoeg?
Niet van toepassing. Er is geen beeld, video, winkeltekst, spel of site in deze wijziging, alleen een tekstnotitie. Cijfers geef ik daarom niet. De naamgeving zelf valt onder de keuring van Daan, die de kaart al noemt.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Keur ook het diff van 344481d (de code en de toets), want in deze commit zit alleen de notitie.
- Controleer dat `architectuur.md` en `winkel/pro-volgende.md` in dezelfde reeks zijn bijgewerkt.
- Laat Daan op een schermafbeelding van het paneel bekijken of de namen goed passen.
- Voeg een toets toe voor een figuurnaam die dubbel of onverwacht is.

---
Automatische keurder, model `claude-sonnet-5-5`, 18688 tokens in, 2224 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
