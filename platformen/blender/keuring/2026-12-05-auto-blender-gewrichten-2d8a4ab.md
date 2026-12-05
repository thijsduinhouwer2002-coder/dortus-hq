# Keuring blender-gewrichten, snippers na de maatcontrole (#900), 05-12-2026, automatische keurder
Wat ik keurde: commit 2d8a4ab93 (551d830..2d8a4ab), bestanden `KAART.md`, `architectuur.md`, `click_joints/betaald/naden.py`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De snipperverwijdering zit nu in een omhulsel om `gesloten.dichte_kopie` en loopt dus pas na de maatcontrole (`MIN_MAAT`). Dat past bij de oorzaak die de commit noemt: Make watertight zonder haar zei "much smaller" (e2e 47514715150). | Feit (uit de diff) | Hoog | Niet nodig. |
| 2 | Of het probleem echt weg is, staat alleen als lokale meting van Bram: 9 van 9, 2,9 GB, 231 s zonder haar en 293 s met haar (Blender 5.3.0). Een groene e2e na deze commit staat nergens in de tekst. | Vermoeden | Midden | Een groene run van `toetsen_vroid_haar.py` in 4.2, 5.2 en 5.3 op deze commit. |
| 3 | Het omhulsel gaat uit van een `(kopie, fout)`-paar en van een object met `.data`. Dat klopt zolang `dichte_kopie` in `gesloten.py` zo is gebouwd; dat bestand is niet meegestuurd. Het klopt ook alleen als geen andere module `dichte_kopie` al vóór het registreren naar zich toe heeft gehaald (`from .gesloten import dichte_kopie`). | Vermoeden | Midden | Een groene e2e, plus het bestand `gesloten.py` bekijken op de handtekening en op andere aanroepers. |
| 4 | `cj_vlakken` wordt na het verwijderen opnieuw gezet. Dat is logisch: de telling blijft zo kloppen met de mesh zonder snippers. | Feit | Hoog | Niet nodig. |
| 5 | `unregister` zet de oude functie netjes terug en controleert eerst of het omhulsel er nog hangt. | Feit | Hoog | Niet nodig. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test aangepast, dus ook niet om hem te laten slagen. De bestaande e2e die rood was, blijft de toets. | Feit | Hoog | Tests niet aangepast om te slagen |
| 2 | `architectuur.md` en `KAART.md` zijn bijgewerkt met de nieuwe plek en de reden (e2e 47514715150). | Feit | Hoog | architectuur.md bijgewerkt |
| 3 | De cijfers in KAART staan als GEZIEN (Bram lokaal). "GOK waarom" staat er eerlijk bij voor de verklaring over de rokflarden. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | De wijziging is klein. Hoe lang `naden.py` in totaal is, kan ik niet zien. | Vermoeden | Laag | Bestanden onder ±400 regels |
| 5 | Ik zie geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. De betaalde code blijft in `betaald/`, het gratis deel blijft gelijk. | Feit | Hoog | Geen persoonsgegevens, gratis deel ongewijzigd |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Er is geen beeld of speelbare uitkomst meegestuurd, dus hier kan ik niets over zeggen. De verwijzing naar `voor_na.png` is geen bewijs voor mij. | Daan of Iris bekijkt `proeven/900-haar/voor_na.png` na een groene run. | klein |
| 2 | Een run van 293 s op 2 kernen is lang voor een koper. Dit kan de wijziging niet oplossen. | Een voortgangsmelding of een duidelijke tijdsindicatie in het paneel. | midden |

## Deel C: is het goed genoeg?
Dit is geen klantbeeld (geen hoofdbeeld, omslag of thumbnail), dus de blinde test is hier niet van toepassing. Cijfers geef ik niet, omdat ik niets kan zien of draaien. Het eindoordeel over beeld en plezier blijft bij Daan en Iris.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Wacht met uitbrengen tot een groene e2e (4.2, 5.2 en 5.3) op deze commit of een nieuwere staat. Nu is alleen een lokale meting van Bram bekend (deel A, punt 2).
- Controleer in `gesloten.py` of de handtekening van `dichte_kopie` overeenkomt en of niemand de functie vóór het registreren al heeft opgehaald (deel A, punt 3).
- Laat Daan het keurbeeld `voor_na.png` bekijken voor het live gaat (deel C, punt 1).
- Een tijdsindicatie voor de lange remesh in het paneel (deel C, punt 2).

---
Automatische keurder, model `claude-sonnet-5-5`, 24632 tokens in, 3444 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
