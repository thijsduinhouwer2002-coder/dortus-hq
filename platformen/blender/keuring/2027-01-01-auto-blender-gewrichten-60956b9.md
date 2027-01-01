# Keuring blender-gewrichten (toets korte figuur, Pro 1.2.37), 01-01-2027, automatische keurder
Wat ik keurde: commit 60956b9af (872eebb..60956b9), bestand `producten/blender-gewrichten/e2e/toetsen_rig_armen.py`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De toets eist op de korte figuur (benen 70 mm) nu dat de knieën boven 130° blijven, naast de twee heupen. Voorheen was dat 90° ±1. | Feit | Hoog | De diff zelf. |
| 2 | De wijziging raakt alleen een testbestand. De code die de belofte waarmaakt (`afstand.dicht_op`, heupen naast knieën van 135°) zit niet in deze commit. | Feit | Hoog | Een groene e2e-run op 60956b9 in 5.2.3 en 5.3.0, of de commit met `afstand.dicht_op`. |
| 3 | Of de toets slaagt, kan ik niet zien. Is de productcode niet al aanwezig, dan wordt de run rood. | Vermoeden | Midden | De run van deze commit, en of `afstand.dicht_op` al op main staat. |
| 4 | Het pad voor Blender 4.2 en ouder (`oud`: heup eerlijk overgeslagen) is ongewijzigd. De docstring past erbij. | Feit | Hoog | De diff. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De toets is strenger gemaakt (90 werd "boven 130"), niet versoepeld. | Feit | Hoog | Tests niet aangepast om te slagen: in orde. |
| 2 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | Hoog | Geen persoonsgegevens: in orde. |
| 3 | De bestandslengte is niet meegestuurd. De regelnummers in de diff lopen tot ±180 regels, dus waarschijnlijk onder de 400. | Vermoeden | Midden | Bestanden onder ±400 regels: het aantal regels zou het bevestigen. |
| 4 | `architectuur.md` is niet bijgewerkt. Dat hoeft niet bij een wijziging die alleen een toets is. Bij de commit met de productcode moet het wel. | Vermoeden | Midden | architectuur.md bijgewerkt. |
| 5 | Het commitbericht noemt geen uitbrengbesluit. Het laatste akkoord in het zichtbare deel van `ontwerp.md` is voor 1.2.8. Uitbrengen van 1.2.37 is dus niet gedekt. | Feit | Hoog | Alleen van belang bij uitbrengen, niet voor deze toetswijziging. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Er is niets te zien of te spelen. Wel is het voor de gebruiker een goede richting dat knieën niet meer buigbereik inleveren voor heupen. | Bij de productcommit laten zien (beeld of log) hoeveel graden de korte figuur echt haalt. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing: dit is een toets, geen beeld, spel of winkeltekst die een klant ziet. Er is geen blinde test of cijfer nodig. Beeld en speelplezier blijven voor Daan en Iris.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Controleer de e2e-run van 60956b9 in alle drie de Blender-versies voordat 1.2.37 wordt uitgebracht. Het is een vermoeden dat de productcode al klaar is.
- Zorg dat bij de productcommit `architectuur.md` en een uitbrengakkoord voor 1.2.37 komen.
- Zet in het commitbericht in welke commit `afstand.dicht_op` zit, zodat duidelijk is dat deze toets niet vooruitloopt.

---
Automatische keurder, model `claude-sonnet-5-5`, 19985 tokens in, 2248 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
