# Keuring blender-gewrichten Mixamo-schaal (#1182), 08-12-2026, automatische keurder
Wat ik keurde: commit b49f7bbcf (8d02fbd..b49f7bb), alleen de diff als tekst
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `beste_keuze` neemt nu de grootste maat binnen 5 tot 500 mm. Een figuur van 1,65 eenheden in een meterscene wordt dus 165 mm (Unit Scale 0,1) en niet meer 16,5 mm. | Feit (uit de code) | Hoog | Een run van `toetsen_schaal.py` met 0 FOUT in het log. Die run heb ik niet gezien. |
| 2 | `dichte_kopie` deelt de voxel door de objectschaal, zodat de voxel onder een rig met schaal 0,01 niet meer 100 keer te fijn is. Dat klopt voor de regel die je laat zien. | Vermoeden | Midden | Het log van Make watertight onder een rig met schaal 0,01. In de afgekapte code kunnen de herhaallus, `veilige_voxel` en de melding "Voxel raised to" nog in scene-eenheden rekenen. |
| 3 | Gedragswijziging: een STL in mm van bijvoorbeeld 20 of 40 mm hoog, geladen in een meterscene, geeft nu 200 of 400 mm in plaats van 20 of 40 mm. Dit staat niet in de opdracht of de KAART. | Feit (uit de code) | Hoog | Een toets met 20 eenheden in een meterscene. Of een besluit dat cm hier bewust wint. |
| 4 | Het commentaar "de grootste is minstens 50 mm" klopt niet voor een heel klein figuur. Bij 0,005 eenheden is de enige keuze in bereik 5 mm. | Feit | Hoog | Een toets met 0,005 eenheden. Het gaat alleen om het commentaar. |
| 5 | In `gewricht.py` gebruikt `schaal.klein_noot(bron, ...)` de variabele `bron`. De diff toont niet of die op die plek bestaat. De import van `schaal` geeft geen kringverwijzing, want `schaal` importeert alleen `eigenschappen`. | Vermoeden | Midden | Een run van de "Too thin"-tak (de bestaande toets voor te dunne plekken) zonder NameError. |
| 6 | De voxelfix heeft geen eigen toets in de diff. De proef (165,3 mm, voxel 0,5 mm, drie keer Good fit) staat alleen als bewering van de bouwer in de KAART. | Vermoeden | Midden | Een toets onder een rig met schaal 0,01 die de gebruikte voxel in mm controleert. |
| 7 | De KAART zegt zelf dat Pro op een Mixamo van 1,65 m niet getest is. De klant gebruikt de gratis versie, maar de fix zit in gedeelde code. | Feit | Hoog | Een run van de Pro-build op hetzelfde figuur. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` is niet gewijzigd. Daar staat bij `schaal.py` nog "eerst 1 mm, dan 1 m, dan 1 cm, de eerste die past". Dat klopt niet meer, want de volgorde is nu mm, cm, 0,1, m en de grootste wint. De voxeldeling in `gesloten.py` staat er ook niet in. | Feit | Hoog | architectuur.md bijgewerkt |
| 2 | In de toets is de tolerantie op de eenheidschaal verruimd van 1e-9 naar 1e-6 keer de verwachte waarde. De reden is float32 (0,1 wordt 0,10000000149). Dat is geen verzwakking om te slagen, want de vergelijking blijft strak. | Feit | Hoog | Tests niet aangepast om te slagen: voldoet |
| 3 | De regelaantallen van `gewricht.py` en `schaal.py` zijn uit de diff niet af te leiden. `gewricht.py` is vermoedelijk al boven ±400 regels, maar deze wijziging maakt het niet erger. | Vermoeden | Laag | Bestanden onder ±400 regels |
| 4 | Geen persoonsgegevens, sleutels of wachtwoorden gezien. De KAART noemt de itch.io-mail zonder naam of adres. | Feit | Hoog | Geen persoonsgegevens: voldoet |
| 5 | De KAART gebruikt GEZIEN bij de cijfers. De cijfers zelf (0 FOUT, 165,3 mm, 87.622 vlakken) kan ik niet nakijken. | Vermoeden | Midden | Cijfers met GEZIEN/DERDEN/GOK |
| 6 | `CHANGELOG.md` heeft onder "Next" geen regel voor deze fix, terwijl een gebruiker het merkt. De KAART noemt `winkel/pro-volgende.md` alleen voor Pro. Voor de gratis build is er mogelijk geen regel. | Vermoeden | Midden | Changelog vanuit de gebruiker |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De nieuwe zin bij "Too thin" noemt de maat en Unit Scale. Dat helpt een koper die vastloopt, en dat kan ik uit de tekst opmaken. | Als de zin hetzelfde in beeld verschijnt (paneelmelding), laat de test dat nog zien met een schermafbeelding. | Klein |
| 2 | Convert to mm kiest nu automatisch, zonder uitleg waarom 165 mm en niet 16,5 mm. | Een korte regel in het paneel of de melding: "Set to 165 mm (1 unit = 10 cm)". | Klein |

## Deel C: is het goed genoeg?
Er is geen beeld, video of winkeltekst gewijzigd, dus er is geen blinde test en geen cijfer te geven. Dit is een bugfix die ik alleen als tekst kan beoordelen. Of het voor de koper voelt als opgelost, kan alleen iemand zien die het in Blender draait (Daan).

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Werk `architectuur.md` bij: de nieuwe volgorde en keuzeregel in `schaal.py`, `klein_noot`, en de voxeldeling door de objectschaal in `gesloten.py` (Deel B 1).

**Kan**
1. Controleer in de code die ik niet zag dat `veilige_voxel`, de herhaallus en de melding "Voxel raised to" consistent zijn met de gedeelde voxel (A2, A5).
2. Voeg een toets toe voor Make watertight onder een rig met schaal 0,01 (A6).
3. Beslis over figuren van 5 tot 50 eenheden (mm-STL van 20 mm wordt nu 200 mm) en voeg een toets toe (A3). Een regel in het paneel over de gekozen maat zou helpen.
4. Corrigeer het commentaar "minstens 50 mm" (A4).
5. Zet de fix in `CHANGELOG.md` onder "Next" en test Pro op een Mixamo van 1,65 m (A7, B6).

---
Automatische keurder, model `claude-sonnet-5-5`, 24480 tokens in, 7202 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
