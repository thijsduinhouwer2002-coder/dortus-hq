# Keuring blender-gewrichten #900 naden van VRoid-haar, 05-12-2026 10:35 NL, automatische keurder
Wat ik keurde: commit 447de099a (gesloten.py, e2e/toetsen_vroid_haar.py, architectuur.md), tak `claude/blender-900`
Akkoord: nee

## Deel A: doet het wat beloofd is?
Beloofd (commitbericht): naden van VRoid-haar dichtnaaien voor de remesh. De ontwerptekst zegt hier verder niets over, dus ik toets tegen het commitbericht en het commentaar in de code.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De code zegt twee dingen over de ingestelde waarde. Bij `naden_dicht` staat dat met naden dichtnaaien het haar klaar is (piek 4,2 GB). Bij `NAAD_LOS` staat dat 0 (de ingestelde waarde) "vol liep bij 5,8 GB zoals voorheen". | Feit (tegenspraak in de tekst), vermoeden (dat de fix met 0 niet werkt) | Midden | Een groene run van de nieuwe toets met haar, met geheugenpiek in het log, op de ingestelde `NAAD_LOS = 0.0`. |
| 2 | De toets staat niet in de e2e-workflow ("in de maak") en er is geen uitslag meegestuurd. Er is dus geen bewijs dat de fix werkt. | Feit | Hoog | Een run-id met de uitslag, en de toets in de workflow. |
| 3 | De toets controleert de heupen, de overige gewrichten en gesloten delen, maar niet of de naden dicht zijn of hoeveel geheugen het kost. Het eigenlijke probleem (vollopen met haar) kan dus groen blijven zonder dat het is opgelost. | Vermoeden | Midden | Een eis in de toets, bijvoorbeeld 0 open randen op Hair001 of een geheugengrens. |
| 4 | `dicht_gaten` geeft nu gaten plus samengevoegde punten terug. Als een aanroeper dat getal als "aantal gaten" in een melding toont, klopt de tekst niet meer. | Vermoeden | Laag | Alle aanroepen van `dicht_gaten` nalopen. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` is bijgewerkt en noemt de tak, `naden_dicht` en de toets. | Feit | Hoog | architectuur.md bijgewerkt: voldaan |
| 2 | Er is geen bestaande toets aangepast. De nieuwe toets is een kopie van 1.2.15 en is alleen streng vanaf Blender 5.3. Op 4.2 en 5.2 staat de uitslag alleen in het log. | Feit | Hoog | Tests niet verzwakken: de add-on ondersteunt 4.2 tot 5.2, dus de fix is daar niet afgedwongen. |
| 3 | De grootte van `gesloten.py` na deze wijziging kan ik niet zien. Er komen ±57 regels bij. De toets is 129 regels. | Vermoeden | Laag | Bestanden onder ±400 regels: nakijken met `wc -l`. |
| 4 | De cijfers in het commentaar hebben "GEZIEN 5.3.0" erbij (5,8 GB, 4,2 GB, 223 s). Ze komen uit een eigen proef, niet uit een run in het log. | Feit | Midden | Cijfers met GEZIEN/DERDEN/GOK: voldaan |
| 5 | Het gebruiksvoorbeeld in de docstring noemt `toetsen_vroid_heup.py`, maar het bestand heet `toetsen_vroid_haar.py`. | Feit | Hoog | Netheid, kan |
| 6 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | Hoog | Geen persoonsgegevens: voldaan |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Er is niets te zien of te spelen in deze wijziging. Wat de gebruiker merkt, kan ik uit tekst niet halen.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een figuur met VRoid-haar liep eerder vol bij Make watertight. Of dat nu klaar is, weet ik niet. | Eerst de run met haar laten slagen, daarna pas de heupen en de nek er mee vergelijken. | midden |
| 2 | De CHANGELOG-sectie "Next" noemt het haar nog niet. | Eén regel: "Make watertight now works on characters with VRoid-style hair." | klein |

## Deel C: is het goed genoeg?
Niet te keuren: er is geen beeld, geen winkeltekst en geen speelbare versie, dus geen blinde test en geen cijfers. Daan en Iris keuren pas als er een bewezen werkende versie op main staat.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Bewijs dat de fix werkt met de ingestelde waarde. Het eigen commentaar zegt dat `NAAD_LOS = 0.0` vol liep. Haal een groene run met haar op en zet het run-id en de piek in het geheugen erbij (A1, A2).
2. Zet de toets in de e2e-workflow. Nu is hij nergens afgedwongen (A2).

**Kan**
- Een eis in de toets voor de naden of het geheugen (A3).
- Een streng resultaat ook onder Blender 5.3, of een uitleg waarom dat niet kan (B2).
- Controleren wat `dicht_gaten` nu teruggeeft in de meldingen (A4).
- Bestandsgrootte nakijken (B3).
- De naam in de docstring rechtzetten (B5).
- Een regel in de CHANGELOG (C2).

---
Automatische keurder, model `claude-sonnet-5-5`, 25516 tokens in, 4220 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
