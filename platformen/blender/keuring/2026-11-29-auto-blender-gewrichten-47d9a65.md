# Keuring blender-gewrichten, kaartregel Pro 1.2.12 (#493), 29-11-2026, automatische keurder
Wat ik keurde: commit 47d9a65 (3180c2b..47d9a65), alleen `producten/blender-gewrichten/KAART.md` (twee regels erbij)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging is alleen een kaartregel. De add-on-code van Pro 1.2.12 (83d74fa op tak `claude/blender-419`) zit niet in deze diff en kon ik niet lezen. | Feit | hoog | Een keuring van 83d74fa zelf (keuring #494 staat al genoemd). |
| 2 | De kaart beschrijft een echte fout: na Knee of Elbow zonder rig was deel B soms het hele lijf. De oplossing is dat de knop de kant met de minste huid als deel B kiest. Dit past bij de belofte van het ontwerp dat een gewricht alleen het lid snijdt. | Vermoeden (uit tekst) | midden | De toets `e2e/toetsen_knie_eind.py` in het log: met fix 0 FOUT, zonder fix 2 FOUT. |
| 3 | De kaart noemt e2e-run 46228829410 groen in 4.2.23, 5.2.3 en 5.3.0. Dat past bij de eis van drie versies. Ik kon de run niet zelf openen. | Vermoeden | midden | Het log van die run. |
| 4 | De regel zegt dat 83d74fa pas bij het samenvoegen meegaat als Daan ja zegt. De bestaande akkoorden in `ontwerp.md` gaan tot 1.2.8, dus voor 1.2.12 is er nog geen ja van Daan. De kaart zet dat zelf al als voorwaarde. | Feit | hoog | Een ja van Daan in `ontwerp.md` voor 1.2.12. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Cijfers hebben een label: "GEZIEN" bij de lokale toets, bij `kant_maat` 1,1 s en bij de groene run. De maten 185 x 90 x 90 mm staan erbij als GEZIEN. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 2 | In de diff staan geen persoonsgegevens, sleutels of wachtwoorden. | Feit | hoog | Geen persoonsgegevens |
| 3 | Er zijn geen tests aangepast in deze wijziging. Of de toets `toetsen_knie_eind.py` in de codecommit eerlijk is, kon ik niet zien. | Feit en vermoeden | midden | Tests niet aangepast om te slagen |
| 4 | `architectuur.md` staat niet in de diff. De wijziging van de knop (kant kiezen, L en H samen omdraaien) hoort daar vermoedelijk in, maar die code zit op de tak. | Vermoeden | laag | architectuur.md bijgewerkt |
| 5 | KAART.md is een bestaand notitiebestand. Een grootte boven 400 regels is niet te zien in de diff. | Vermoeden | laag | Bestanden onder ±400 regels |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Er is niets te zien of te spelen in deze wijziging, dus hier kan ik niets over oordelen. | Bij keuring #494 de knie en elleboog op een figuur zonder rig laten bekijken door Daan of Iris. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing op deze wijziging: het is een interne kaartregel, geen beeld, winkeltekst, spel of site die een klant ziet. Er is geen blinde test nodig en ik geef geen cijfers.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Keur 83d74fa zelf (de add-on-code en de toets) voordat het meegaat. Dit akkoord gaat alleen over de kaartregel.
- Controleer dat `architectuur.md` bij 1.2.12 is bijgewerkt voor het nieuwe gedrag van de knop.
- Wacht op een ja van Daan in `ontwerp.md` voor 1.2.12 voor het samenvoegen of uitbrengen, zoals de kaart zelf al zegt.

---
Automatische keurder, model `claude-sonnet-5-5`, 18761 tokens in, 2568 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
