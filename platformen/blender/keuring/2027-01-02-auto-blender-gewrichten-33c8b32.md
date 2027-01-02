# Keuring blender-gewrichten Pro 1.2.41 (testversie), 02-01-2027, automatische keurder
Wat ik keurde: commit 33c8b32bf (dac3f00..33c8b32), alleen de tekst van de diff
Akkoord: ja

Dit is een akkoord voor de testversie op tak of main, niet voor uitbrengen. Ik zag geen testuitslag, geen beeld en geen speelproef. Alles wat een figuur laat zien of laat bewegen is dus vermoeden.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De nek probeert nu drie hoogtes (0, lager, hoger) als het hoofd te weinig beweegt. Dat past bij de beloofde nek voor figuren met een groot hoofd. | Vermoeden | midden | Een groene e2e-run van `toetsen_nek_taille.py` met beelden van figuren met cape of kaak. |
| 2 | Een dikke lok onder de snede gaat nu heel mee met het hoofd (`MAX_HAAR` 2%). Een groot stuk boven de snede blijft een weigering. De test dekt beide gevallen. | Feit (testopzet), uitslag onbekend | midden | Uitslag van `toetsen_losse_lok.py` en het echte model van de Mage van KayKit. |
| 3 | De tweede heup krijgt ook een schuine snede als de eerste die al had, zodat het figuur niet scheef staat. De test eist nu twee schuine heupen met knieën op 135 graden. | Vermoeden | midden | Uitslag van `toetsen_rig_armen.py` in 5.x. |
| 4 | Nieuwe weigeringen: "the leg would take a piece of the body along" en "the cut would take a piece of the head along". Zo komt er geen kapotte kogel meer. Of ze ook te vaak goede sneden weigeren, is niet te zien. | Vermoeden | laag | Een proef op de figuren waarop de eerdere versie slaagde (Rogue, Kringle, Possum). |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De toetsen zijn niet versoepeld om te slagen. Een oud gedrag (dikke lok is weigering) is bewust omgedraaid en staat in architectuur.md. In `toetsen_rig_armen.py` staan de nieuwe functies tijdelijk uit om het vangnet te blijven toetsen, en daarna is er een aparte toets met ze aan. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | architectuur.md is bijgewerkt voor nek_taille en los_vast. `_armen_heel` en `door_gezicht` staan in de tekst, maar hun definitie zit niet in deze diff. Ze bestaan misschien al uit een eerdere commit. | Vermoeden | midden | architectuur.md bijgewerkt |
| 3 | `rig.py` is ruim 2200 regels en groeit hier met ongeveer 30 regels. Dat was al zo en nu wordt het niet erger gemaakt dan nodig. | Feit | hoog | Bestanden onder ±400 regels |
| 4 | De toelichtingen noemen "GEZIEN" bij Rogue, Mage en Skeleton Warrior. Ik kan dat niet nagaan uit de tekst. | Vermoeden | laag | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | Geen persoonsgegevens, sleutels of wachtwoorden in de diff. | Feit | hoog | Geen persoonsgegevens |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Niets van het resultaat is te zien: geen beeld van nek of heup. Of mond en kin heel blijven, is dus onbekend. | Schermen van de nek en de schuine heup op tak `schermen`, naast een concurrent (Cut Flex). | klein |
| 2 | Bij een weigering staat er alleen een korte Engelse reden. Het is onbekend of de speler daarna weet wat hij moet doen. | Bij elke nieuwe weigering een zin toevoegen over wat de gebruiker zelf kan doen, bijvoorbeeld "place it by hand". | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Op het niveau van de beste in de winkel? | niet te geven | Geen beeld en geen vergelijking met een concurrent gezien. |
| Zou ik het kopen op basis van dit? | niet te geven | Dit is code en toetsen zonder winkelbeeld. |
| Zou Thijs er trots op zijn? | niet te geven | Eerst moeten Daan en Iris de uitkomst op echte figuren zien. |

Er is geen cijfer gegeven. Uitbrengen blijft dus uit tot er beeld is.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Draai `toetsen_losse_lok.py`, `toetsen_nek_taille.py`, `toetsen_rig_armen.py` en `toetsen_heup_schuin.py` groen in 4.2, 5.2 en 5.3 voor je uitbrengt.
- Controleer in `los_vast.ruim` de vergelijking `abs(x / u ** 3 - v) <= 0.11`. Het is niet te zien uit de diff of `los` en `_stukken` dezelfde eenheid gebruiken. Ook gaat de code ervan uit dat `deel_a` de kant onder de snede is.
- Controleer dat `plaats_gewricht` de derde waarde in `waar=("waist", schuin, hoger)` aankan.
- Controleer dat `eigen` bestaat op de plek waar `_stuk_hoofd` in `kogel_fout` wordt aangeroepen.
- Controleer dat `lv` in `toetsen_losse_lok.py` gedefinieerd is, want de nieuwe testmelding gebruikt `lv.TERUG`.
- In de nekkus stopt een kleinere kogel nu na "blocked". Dat gedrag is veranderd en niet bewezen. Toets of een figuur dat eerst slaagde met een kleinere kogel nu niet faalt.
- Zet in `toetsen_rig_armen.py` het terugzetten van `hs.probeer` in een `finally`, zoals bij de andere stubs.

---
Automatische keurder, model `claude-sonnet-5-5`, 32922 tokens in, 5924 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
