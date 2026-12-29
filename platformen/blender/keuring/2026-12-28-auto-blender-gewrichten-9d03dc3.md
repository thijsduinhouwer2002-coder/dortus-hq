# Keuring blender-gewrichten Click Joints Pro 1.2.33 (botten langs hun lid), 28-12-2026, automatische keurder
Wat ik keurde: commits 538db11..9d03dc3 (9d03dc3f5), bestanden `recht_bot.py`, `rig.py`, `toetsen_reis_vroid.py` en `architectuur.md`
Akkoord: ja

Dit is een akkoord voor de tekst en de code, niet voor uitbrengen. De commit zegt zelf "nog niet uitbrengen". Er is ook geen uitslag van een run bij, zie A1.

## Deel A: doet het wat beloofd is?
Er is geen aparte opdracht voor 1.2.33. Ik toets tegen de belofte in de commit en het docstring: een VRoid-avatar met de standaard Bone Dir geeft 9 gewrichten in plaats van 4.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Er staat geen uitslag in de wijziging dat 1.2.33 met Bone Dir "Blender" nu 9 gewrichten geeft. De vierde toetsronde is er wel. | Vermoeden | midden | Een groene e2e-run van `toetsen_reis_vroid.py` met de ronde "Bone Dir standaard", met "9 gewrichten" in het log. |
| A2 | Het probleem (4 in plaats van 9) staat als GEZIEN in het docstring van `recht_bot.py`. De logica ziet er in de tekst plausibel uit: kwartslag naar het midden van de kinderen, alleen bij 45 graden of meer, niet bij botten met eigen grenzen. | Feit (de beschrijving), vermoeden (het effect) | midden | Zie A1. |
| A3 | De drempel van 45 graden is gemeten aan de som van de kinderen. Bij een bot met meerdere kinderen, zoals een heup met een rug en twee benen, kan die som ver van de eigen Y-as liggen. Zo kan ook een goed geplaatste rig opeens "rechtgezet" worden. Dat botst met de belofte dat een goede rig niets merkt. | Vermoeden | laag tot midden | Dezelfde toetsen voor MakeHuman, Mixamo en Rigify (`toetsen_knie_achter`, `toetsen_mens_rust`) groen, plus het logregel `[cj-rig] N bones ... straightened` dat daar ontbreekt. |
| A4 | `RechteRig` en `_Bot` geven alleen leestoegang door. Gaat later in `rig.py` een wrapper naar een Blender-functie die een echt object wil (parent zetten, modifier-object, selecteren), dan geeft dat een fout. Alleen `benen_vast.klaar` kreeg `echte_arm`. | Vermoeden | midden | Een run waarin Figure from rig volledig doorloopt op VRoid met Bone Dir standaard, zonder TypeError in het log. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Er is een toetsronde toegevoegd en geen bestaande toets versoepeld. | Feit | hoog | Tests niet aangepast om te slagen: goed. |
| B2 | `architectuur.md` heeft een nieuwe regel voor `recht_bot.py`. Daar staat "gaf dan 4 gewrichten in plaats van 9" zonder label GEZIEN, DERDEN of GOK, en zonder uitslag na de reparatie. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK. |
| B3 | `recht_bot.py` is 143 regels. `rig.py` (regelnummers boven de 1600) en `architectuur.md` zijn veel groter dan 400 regels. Dat was al zo en deze wijziging maakt het iets erger. | Feit | hoog | Bestanden onder ±400 regels. |
| B4 | In de gewijzigde tekst staan geen persoonsgegevens of sleutels. Er is geen AI-beeld of -geluid en geen spelerstekst. | Feit | hoog | Geen persoonsgegevens. |
| B5 | Er is geen aanpassing van het manifest of de CHANGELOG voor versie 1.2.33. Dat is te verwachten zolang het "nog niet uitbrengen" is. | Feit | hoog | Geen regel geschonden, wel iets voor de uitgave. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Er is niets te zien of te spelen in deze wijziging. Het gaat om rekenwerk achter de knop Figure from rig. De gebruiker merkt alleen dat er meer gewrichten komen. | Zet in de melding na Figure from rig dat botten rechtgezet zijn voor de berekening, zodat de koper begrijpt waarom het nu wel lukt. | klein |

## Deel C: is het goed genoeg?
Er is geen beeld, video, winkeltekst of site voor een klant in deze wijziging. Er is geen blinde test en ik geef geen cijfers. Het oordeel hierboven geldt alleen voor de code en de regels.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan, en eerst doen voor uitbrengen:**
- Een groene e2e-run op 4.2, 5.2 en 5.3 met de nieuwe VRoid-ronde (A1).
- Nog eens alle bestaande riggeluiden draaien (MakeHuman, Mixamo, Rigify) om te bevestigen dat een goede rig ongewijzigd blijft (A3).
- Zet GEZIEN of GOK en de uitslag na de reparatie in de nieuwe regel van `architectuur.md` (B2).
- Splits `rig.py` en `architectuur.md` op (B3).
- Bekijk of de wrapper `RechteRig` overal waar een echt object nodig is, vervangen wordt door `echte_arm` (A4).

---
Automatische keurder, model `claude-sonnet-5-5`, 28067 tokens in, 5005 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
