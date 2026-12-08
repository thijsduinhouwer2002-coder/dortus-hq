# Keuring blender-gewrichten Click Joints 0.1.6, 08-12-2026, automatische keurder
Wat ik keurde: commits e6c2618..8f8134a (8f8134a5c), alleen `CHANGELOG.md` als tekst. De zip `uitgave/click_joints-0.1.6.zip` is niet meegestuurd en dus niet gelezen.
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het changelog zegt dat de gratis 0.1.6 weer een "Rate Click Joints"-knop toont. Architectuur.md (issue 981, 6 dec) zegt dat `BEOORDEEL_GRATIS` leeg is en de gratis build nooit om een beoordeling vraagt, omdat Click Cuts Lite op extensions.blender.org werd afgewezen op "intrusive pop-up asking for rating". Er staat geen reden bij waarom dit nu wel mag. | Feit (tegenstrijdigheid in tekst) | Hoog | Een besluit of reactie van extensions.blender.org dat een knop wel mag, of de code in de zip. |
| 2 | Het changelog zegt "after your first joint with a Good fit". Architectuur.md (issue 100) zegt dat de vraag pas komt na een export. Het is onduidelijk wat de zip doet. | Vermoeden | Midden | `toetsen_paneel.py` of de e2e-run voor 0.1.6: komt de knop ook zonder export? |
| 3 | Het changelog zegt dat de Website-knop zonder tracking-tag opent. Dat past bij een terugdraaiing van 0.1.4. De zip is niet gezien. | Vermoeden | Midden | `git diff` van de add-on tussen 0.1.5 en 0.1.6, of de URL in de zip. |
| 4 | De zip is niet meegestuurd. Er is dus geen bewijs dat hij gebouwd is uit de bron, groen was in 4.2, 5.2 en 5.3, of dat `toets_zips` slaagt. | Vermoeden | Hoog | Hash van de zip, `toets_zips` en een groene e2e-run in het log. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` is niet bijgewerkt. Het zegt nog dat de gratis build nooit de beoordelingsregel toont en dat 0.1.5 de laatste gratis stand is. | Feit | Hoog | architectuur.md bijgewerkt |
| 2 | In `ontwerp.md` staat geen Akkoord van Daan of Thijs voor 0.1.6. De laatste ja's gaan over Pro 1.2.8 en eerder. | Feit | Hoog | Keuring en akkoord voor uitbrengen |
| 3 | Het changelog heeft hooguit 5 regels per versie en de datum van 0.1.5 is ingevuld. Of 0.1.5 echt live is, staat niet in deze tekst. | Vermoeden | Laag | Changelog klopt met de uitgave |
| 4 | De datumvorm is niet eenduidig: "8 Dec 2026" naast "2026-12-03". | Feit | Hoog | Alleen netheid |
| 5 | Persoonsgegevens, sleutels of wachtwoorden zag ik niet in de tekst. | Feit | Hoog | Geen persoonsgegevens |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een vaste knop onderaan het paneel vraagt om een beoordeling voordat de gebruiker een geprint resultaat heeft. Dat voelt vroeg en kan opdringerig zijn. | Pas tonen na een geslaagde export, zoals issue 100 al bedoelde. | Klein |
| 2 | Ik kan het paneel niet zien en kan dus niet zeggen hoe opvallend de knop is. | Een schermafbeelding van het paneel met de knop. | Klein |

## Deel C: is het goed genoeg?
Er is niets gezien of gespeeld: alleen tekst en een niet meegestuurde zip. Ik geef daarom geen cijfers. De blinde test geldt niet voor deze wijziging, want er is geen klantbeeld bij.
| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te beoordelen | Geen beeld. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te beoordelen | Dit is een changelog, geen winkelbeeld. |
| Zou Thijs er trots op zijn? | niet te beoordelen | Een afwijzing door extensions.blender.org zou hem juist kosten. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Leg vast waarom de beoordelingsknop in de gratis build weer terugkomt, terwijl issue 981 hem op 6 dec verwijderde na een afwijzing. Werk `architectuur.md` bij (`BEOORDEEL_GRATIS`, 0.1.5 en 0.1.6). Zonder dit is de kans groot dat extensions.blender.org 0.1.6 opnieuw afwijst.
2. Lever bewijs voor de zip: hash, `toets_zips` en een groene e2e-run in 4.2, 5.2 en 5.3. Laat ook zien wat de knop precies doet, voor en na export.
3. Zorg voor een Akkoord van Daan of Thijs voor 0.1.6 in `ontwerp.md`.

**Kan**
1. Toon de knop pas na een export (Deel C 1).
2. Gebruik één datumvorm in het changelog.
3. Voeg een schermafbeelding van het paneel met de knop toe voor Daan.

---
Automatische keurder, model `claude-sonnet-5-5`, 19079 tokens in, 3802 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
