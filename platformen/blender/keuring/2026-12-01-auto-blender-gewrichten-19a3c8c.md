# Keuring blender-gewrichten: haar en kleren mee in Make watertight en Figure from rig (#675), 01-12-2026 12:22 NL, automatische keurder
Wat ik keurde: commit 19a3c8c56 (f189d8a..19a3c8c), alleen de diff als tekst, geen run, geen beeld
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De code doet wat het issue vraagt: `figuur_delen` pakt de zichtbare meshes op dezelfde rig (zonder rig de geselecteerde). `dichte_kopie` maakt er één voxel-remesh van. Figure from rig snijdt daarna op die ene mesh. | Feit (code) | hoog | Dat het ook slaagt is vermoeden. Bevestigen met `[cj-delen] KLAAR 0 FOUT` en `DELEN BEELD OK` uit een groene e2e in 4.2 en 5.x. In de wijziging zit geen run. |
| 2 | Bij één mesh op een rig krijgt de kopie nu ook een Armature-modifier. De commentaarregel zegt "één mesh: precies zoals voor 675". Test 5 dekt alleen één mesh zonder rig. | Feit (code) | hoog | Een toets met één mesh op een rig, of de modifier alleen toevoegen bij `len(mee) > 1`. |
| 3 | Bij één mesh plus een buitengesloten mesh staat in de melding "one mesh from pop + 0 parts, 1 left out (...)". Er is dan niets samengevoegd. `if samen:` is waar zodra er een buiten-lijst is. | Feit (code) | hoog | Een toets op de meldtekst met één mesh en één mesh zonder vlakken. |
| 4 | Zonder rig gaan nu alle geselecteerde meshes mee in Make watertight, ook een grondplaat of standaard. Het paneel en de changelog zeggen dat wel. Je kunt het alleen ongedaan maken door te deselecteren. | Feit (code) | hoog | Kijken of dit voor de gratis gebruiker prettig is. Mogelijk een korte hint "deselect what should stay out". |
| 5 | Twee broekspijpen die elkaar raken of dicht bij elkaar zitten, groeien in de voxel-remesh aan elkaar. Daarna weigert een knie volgens 0.1.1 ("another part touches that limb"). De test houdt bewust 1,4 mm tussen de pijpen. | Vermoeden | midden | Een toets met pijpen die elkaar raken, en de standaard `voxel_mm` naast de 1,4 mm leggen. |
| 6 | De voxel-remesh bewaart waarschijnlijk geen materialen. De docstring van `scherm_delen.py` belooft een grijs lichaam, bruin haar en een blauwe broek, en dat blijft dan niet staan. | Vermoeden | midden | Plaatje 30 en 30a op tak `schermen` bekijken: zijn de kleuren er na de knop nog? |
| 7 | Er is geen workflowbestand meegewijzigd. Het is onduidelijk of `toetsen_delen.py` en `scherm_delen.py` in CI draaien. Ook `eenheid_per_mm` in `rig.py` en `bmesh` in `gesloten.py` staan buiten de diff (waarschijnlijk al geïmporteerd). | Vermoeden | laag | De workflow kijken (glob op `e2e/toetsen_*.py`?) en de run: geen NameError. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` is niet gewijzigd. Daarin ontbreken `figuur_delen`, `dichte_kopie`, `rig_van`, `waarom_niet`, `samen_mesh`, `delen_tekst`, de nieuwe regel in stap 1 van het paneel en het gedrag van Figure from rig bij meer meshes. | Feit | hoog | architectuur.md bijgewerkt |
| 2 | In `toets_zips.py` zijn de hashes van `gesloten.py` en `paneel.py` vervangen, met uitleg. Er is geen bestaande toets verzwakt en er zijn twee nieuwe toetsen bij. Het hash-slot geldt alleen als iemand de nieuwe gratis code keurt. Dat doet deze keuring voor de tekst, en de paneelregel moet Daan nog zien. | Feit | hoog | Tests niet aangepast om te slagen |
| 3 | In `toetsen_delen.py` zijn twee eisen zwak. `... == [...] or len(...) == 3` en `[...] or (mee[0] is lijf and ...)` laten een fout met de volgorde of de namen door. | Feit | hoog | Tests niet aangepast om te slagen (kwaliteit van de toets) |
| 4 | `rig.py` is minstens 941 regels (de hunk loopt tot regel 941) en groeit met 23. De nieuwe logica zit wel netjes in `gesloten.py`. | Feit | hoog | Bestanden onder ±400 regels (al eerder overschreden) |
| 5 | Geen persoonsgegevens, sleutels of wachtwoorden gezien. Geen nieuwe cijfers zonder label. Geen AI-beeld of -geluid. | Feit | hoog | Geen persoonsgegevens, GEZIEN/DERDEN/GOK, geen AI op Steam |
| 6 | Paneel en changelog van de gratis build noemen de betaalde versie nergens. Wel noemen de Nederlandse commentaarregels in `gesloten.py` "een figuur uit de rig". | Vermoeden | laag | Gratis build zonder verwijzing naar betaald (`toets_zips` zou dit moeten vangen) |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De regel "+ 2 parts on this rig, joined into one" vóór de knop is helder. Je kunt alleen een mesh uitsluiten door hem te verbergen of te deselecteren. Dat staat nergens. | Een korte hint in het paneel: "Hide a mesh to leave it out". | klein |
| 2 | "Left out: naam (reden)" met lange namen past waarschijnlijk niet in een smalle zijbalk. Hij toont ook maar 3 van de buiten gelaten meshes. | Naam inkorten en een telling "+2 more". | klein |
| 3 | Als de materialen na de remesh verdwijnen (Deel A 6), ziet een gebruiker een kleurloos figuur terwijl het uitgangsfiguur gekleurd was. | Dat melden, of de kleuren terugzetten van de bronmeshes. | midden |
| 4 | Haar, wimpers en ogen verdwijnen in details bij een grove voxel. De gebruiker hoort niet welke voxelgrootte is gebruikt. | De voxelgrootte in de succesmelding zetten. | klein |

## Deel C: is het goed genoeg?
Dit is geen hoofdbeeld of omslag, dus de blinde test is niet nodig. Er zijn geen beelden meegestuurd (plaatje 30 en 30a worden door `scherm_delen.py` gemaakt op tak `schermen`).
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Uit tekst niet te zien. Daan en Iris bekijken plaatje 30 en 30a naast Cut Flex en Cleave. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Zelfde reden. |
| Zou Thijs er trots op zijn? | geen cijfer | Zelfde reden. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Werk `architectuur.md` bij met de nieuwe functies in `gesloten.py`, de paneelregel in stap 1 en het gedrag van Figure from rig bij meer meshes (Deel B 1).

**Kan**
1. Voeg de Armature-modifier alleen toe bij meer dan één mesh, of pas de commentaarregel aan (Deel A 2).
2. Laat de "from ..." in de melding weg als er niets is samengevoegd (Deel A 3).
3. Toets pijpen die elkaar raken, en toets dat de materialen of kleuren na de remesh kloppen (Deel A 5 en 6).
4. Maak de zwakke `or`-eisen in `toetsen_delen.py` strak (Deel B 3).
5. Splits `rig.py` op (Deel B 4) en controleer dat de nieuwe toetsen in CI draaien (Deel A 7).
6. Daan bekijkt plaatje 30 en 30a en de paneelregel voor 0.1.3 en de volgende Pro-versie (Deel C).

---
Automatische keurder, model `claude-sonnet-5-5`, 32807 tokens in, 16851 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
