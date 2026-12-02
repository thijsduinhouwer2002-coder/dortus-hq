# Keuring plakkaart Blendkit gratis (status klaar om te plakken), 02-12-2026, automatische keurder
Wat ik keurde: commit 476e7d15c, wijzigingen in `producten/blender-gewrichten/KAART.md` en `producten/blender-gewrichten/winkel/plak-blendkit.md`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging zet alleen de status van "wacht op Daan" naar "klaar om te plakken" en voegt een verwijzing naar Daans akkoord toe (#765). Er is geen opdracht in `ontwerp.md` die dit anders eist. | Feit | Hoog | Diff: alleen tekst in twee bestanden. |
| 2 | Het keuringsbestand `platformen/blender/keuring/2026-12-02-plakkaart-blendkit-gratis-765.md` staat niet in deze diff. Ik kan dus niet zien of Daans ja bestaat en klopt. | Vermoeden | Midden | Dat bestand met `Akkoord: ja` bovenaan. |
| 3 | "Daan akkoord ja, 8" en "Daan ja (8, #765)": het cijfer 8 is waarschijnlijk zijn kwaliteitscijfer. Dat haalt de lat van minstens 8, maar de tekst legt het nergens uit. | Vermoeden | Midden | Het cijfer in het keuringsbestand van Daan. |
| 4 | De plakkaart noemt gratis versie 0.1.4. In het meegestuurde begin van `CHANGELOG.md` staat 0.1.2 als nieuwste uitgebrachte versie, plus een "Next". Waarschijnlijk is dat bestand verouderd, of is 0.1.4 elders uitgebracht. | Vermoeden | Laag | Changelog of release met 0.1.4 en de zip die in de Blendkit-draft staat. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn geen tests of code aangeraakt en geen bestand wordt groter. `architectuur.md` hoeft niet mee. | Feit | Hoog | Tests niet aangepast, bestanden onder ±400 regels, architectuur.md |
| 2 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. Er wordt alleen gezegd dat een Blendkit-account al is ingelogd. | Feit | Hoog | Geen persoonsgegevens |
| 3 | Het hoofdbeeld wordt GESLAAGD genoemd, met gemiddelde plek 1,0 en twee keer plek 1, en met een pad naar de uitslag. Dat uitslagbestand zit niet in deze diff. | Vermoeden | Midden | Blinde test voor eerste beelden |
| 4 | Cijfers dragen labels (GEZIEN, DERDEN). Het getal 75% voor de maker heeft DERDEN met bron. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Beeld en winkeltekst zijn niet meegestuurd. Ik zie alleen de statuswijziging en kan daarom geen cijfers 1 tot 10 geven. De kwaliteit van beeld en tekst rust op de beweerde blinde test en op Daan.
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Niet te beoordelen uit tekst: het vierkante hoofdbeeld en de 13 blokken. | Laat de blinde-testuitslag en het beeld naast het beste voorbeeld van een concurrent meesturen. | Klein |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Controleer vóór het plakken dat het keuringsbestand van Daan (#765) in de repo staat en `Akkoord: ja` zegt. Zonder dat bestand staat "klaar om te plakken" op een bewering.
- Schrijf bij "Daan ja, 8" wat die 8 is (kwaliteitscijfer?), zodat het niet als versienummer wordt gelezen.
- Controleer dat 0.1.4 echt uitgebracht is en dat de zip in de Blendkit-draft die versie is.

---
Automatische keurder, model `claude-sonnet-5-5`, 19755 tokens in, 2915 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
