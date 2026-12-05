# Keuring blender-gewrichten, Pro schouder met kleinere kogel (#953 stap 2), 05-12-2026 20:51 NL, automatische keurder
Wat ik keurde: commit 8facd57be (reeks 6346867..8facd57), `click_joints/betaald/rig.py`, `architectuur.md`, `KAART.md` en de drie uitslagbestanden in `proeven/953-kit/stap2/` (de drie exploded.jpg zijn niet meegestuurd)
Akkoord: ja

## Deel A: doet het wat beloofd is?
Getoetst tegen KAART.md en het weekdoel (de avatar-lijn live) in de tekst. Het eigen opdrachtbericht voor #953 stap 2 zie ik niet, alleen wat KAART.md ervan zegt.

| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De code doet wat er beschreven staat. Alleen een schouder met een kogel die op "too close" strandt krijgt nog een ronde met een kogel 0,5 tot 3 mm kleiner, nooit onder 3 mm. Alle wachters blijven staan. | Feit (uit de diff) | hoog | Niets nodig. |
| 2 | AvatarSample_F gaat van 6 naar 8 van 9: beide schouders als kogel met ±20 graden, alleen de nek valt weg. 9 delen, `open` en `fouten` leeg. | Feit (uitslag.json) | hoog | Niets nodig voor de tellingen. |
| 3 | E (8 van 9, rechterschouder weg) en Shino (7 van 9) zijn ongewijzigd. De redenen kloppen met de code: E strandt ook met een kleinere kogel, Shino heeft "no clean spot", dus de nieuwe route komt daar niet aan de beurt. | Feit | hoog | Niets nodig. |
| 4 | "Elk been en elke arm een eigen deel" staat in KAART als GEZIEN op exploded.jpg. Die beelden heb ik niet. De json zegt alleen: geen open delen, geen fouten, `dijen_samen` null. | Vermoeden | midden | Read op de drie exploded.jpg. |
| 5 | Alleen lokaal getest in Blender 5.2.3. In 4.2 LTS (alleen Exact, trager) kan de nieuwe lus met tot 7 rondes per schouder anders uitpakken. | Vermoeden | midden | Groene e2e van Pro in 4.2.23, 5.2.3 en 5.3.0. |
| 6 | De start van de kleinere maten is de Auto-maat van de laatste plek (`d0 = inst.kogel_mm`). Kozen eerdere plekken een andere maat, dan sluit het rijtje daar misschien niet op aan. | Vermoeden | laag | Een figuur waar Auto per plek verschilt en de logregels `smaller ball` bekijken. |
| 7 | De looptijd groeit: F 543 s en E 639 s. KAART noemt voor E 496 s en voor F 327 s bij proef A (#932), een andere stand van de code. Dat is dus geen schone vergelijking. | Feit (uit KAART en uitslag) | midden | Beide avatars opnieuw draaien zonder en met de wijziging, op dezelfde machine. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test aangepast. Er is ook geen test toegevoegd voor de nieuwe route. Stap 1 kreeg wel een toets (`toetsen_vroid_heup.py`). | Feit | hoog | Tests niet aangepast om te slagen: in orde. De ontbrekende nieuwe toets is een kan. |
| 2 | `rig.py` is ruim boven ±400 regels (de gewijzigde operator staat rond regel 1200). De wijziging maakt het bestand langer. | Feit | hoog | Bestanden onder ±400 regels: al langer overschreden, nu verder. Kan: lus naar een eigen module. |
| 3 | `architectuur.md` en `KAART.md` zijn bijgewerkt, met de reden, de maten en de logregel. | Feit | hoog | architectuur.md bijgewerkt: in orde. |
| 4 | Geen persoonsgegevens, sleutels of wachtwoorden in de tekst die ik zie. | Feit | hoog | Geen persoonsgegevens: in orde. |
| 5 | Cijfers in KAART dragen GEZIEN. De tellingen kloppen met de json. Het kogelmaatcijfer (9 mm, Good fit) staat niet in de json en is alleen uit KAART te lezen. | Feit | midden | Cijfers met GEZIEN/DERDEN/GOK: in orde, maar niet volledig te controleren. |
| 6 | De beelden zijn renders van CC0-avatars (licentie eerder vastgelegd in KAART), geen AI-beeld. | Feit | midden | Geen AI-beeld of -geluid op Steam: n.v.t. |
| 7 | Het blok is opnieuw ingesprongen met 2, 4 en 8 spaties door elkaar. Dat is geldige Python, maar rommelig. De diff laat zich zo moeilijk lezen. | Feit | hoog | Leesbaarheid (kan). |
| 8 | In de wijziging staat geen regel voor de Pro-changelog. Het is nog niet uitgebracht. | Vermoeden | laag | Vóór uitbrengen één regel in klantentaal. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Ik zie geen beelden en kan niets spelen. Dit is dus alleen wat de tekst aanwijst.

| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Een kogel tot 3 mm kan bij het poseren breken. De code zelf noemt dat risico bij de minimummaat. | Minimum op 4 mm, of in README.txt melden dat dit een kleine kogel is. | klein |
| 2 | Een vastgelopen schouder kost nu tot 7 rondes snijden en terugdraaien. Het paneel toont daarbij niets. | Een voortgangsregel ("trying a smaller ball 2 of 6") of een tijdsgrens. | midden |
| 3 | F levert nu zonder nek. De koper moet dat in README.txt kunnen lezen, in gewone woorden. | Controleer of README.txt de kleinere kogel en de ontbrekende nek duidelijk noemt. | klein |

## Deel C: is het goed genoeg?
Dit is geen hoofdbeeld, omslag of thumbnail, dus de blinde test geldt hier niet. De exploded.jpg die de koper krijgt kan ik niet zien en ik heb geen concurrentbeeld ernaast. Ik geef daarom geen cijfers, want die zou ik verzinnen.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Geen beeld gezien. Daan of Iris beoordelen exploded.jpg van F. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Zelfde reden. |
| Zou Thijs er trots op zijn? | geen cijfer | Zelfde reden. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:**
- Geen.

**Kan:**
- Vóór uitbrengen: e2e van Pro groen in 4.2.23, 5.2.3 en 5.3.0 (deel A, rij 5).
- Een toets in de e2e voor de nieuwe route: de schouder strandt op "too close", dan een kleinere kogel, en een schouder die op iets anders strandt houdt zijn eerste reden.
- Iemand bekijkt exploded.jpg van F, E en Shino met de Read-tool. KAART eist dat voor elke levering, en deze keuring kon het niet.
- Kogelminimum van 3 mm heroverwegen en README.txt controleren (deel C, rij 1 en 3).
- De lus uit de operator in `rig.py` halen en de inspringing gelijktrekken. Het bestand is veel te lang.
- Voortgang of tijdsgrens bij de extra rondes (deel C, rij 2).

---
Automatische keurder, model `claude-sonnet-5-5`, 33593 tokens in, 11599 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
