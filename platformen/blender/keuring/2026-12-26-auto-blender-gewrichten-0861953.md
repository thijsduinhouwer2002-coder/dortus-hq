# Keuring blender-gewrichten Click Joints 1.2.31 en 1.2.32, 26-12-2026, automatische keurder
Wat ik keurde: commits 9f686ed..0861953 (22 commits, 3b0351fe5 is de nieuwste). Ik zag de tekst van de wijziging zonder de bestanden die zijn weggelaten, zie Deel B.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Place joint zegt geen "Good fit" meer als er iets misging. `los_stuk.py` en `snij_heel` weigeren bij een los brok, een kogel of pen die in deel B vastzit, of een stuk dat verdwijnt. Dat past bij de belofte "zie of het klikt". | Feit (code), werking vermoeden | midden | Groene `toetsen_fouten.py` en `toetsen_lange_staaf.py` in 4.2 en 5.x, met de vis- en robotarm-gevallen uit de commentaren. |
| 2 | Het ontwerp eist onder 5 s voor één gewricht op 200K driehoeken. Nu komen er een meting met 4000 steekpunten en bomen van beide delen en de snijvormen bij. Bij verlies volgt een tweede en derde snede, de laatste met Self Intersection, die in het ontwerp 87 s mat. | Vermoeden | midden | Tijdmeting op de arm van 261K driehoeken (de normale route en de terugvalroute) op de runner. |
| 3 | De STL-export schrijft nu een eigen binaire STL met dezelfde driehoeken als 3MF. De code ziet er goed uit (50 bytes per driehoek, genormaliseerde normalen). Eis 7 vraagt dezelfde maat in mm na opnieuw openen. | Vermoeden | midden | De terugleestoets in `toets_zips.py` of de e2e-export, met aantal driehoeken en afmetingen in mm. |
| 4 | De 3MF-export zet modifiers vanaf Blender 5.2 in de renderstand. Een gebruiker met Subdivision op scherm 1 en render 2 krijgt dan een ander bestand dan hij ziet. Dat is bewust en gelijk aan Blender zelf. | Feit | hoog | Een regel in de uitleg of changelog is genoeg. |
| 5 | Het 4.2-risico: bij `bereid_smal` wordt een module-functie (`_l._huid_punten`) tijdelijk vervangen. Het herstel zit in `finally`, dus de uitkomst klopt. Wel breekt een nieuwe aanroeper van `_huid_punten` in dezelfde periode dit stilletjes. | Feit | hoog | Een toets op Figure from rig met een arm dicht langs het lijf, die vóór en na de terugval dezelfde delen geeft. |
| 6 | De regel "Make watertight keeps more of figures built from separate or flipped pieces" in de changelog van 0.1.16 klopt voor samengevoegde punten en schaal. Voor omgekeerde onderdelen niet zeker: `SCHIL_VOXELS = 0.0` laat `zet_naar_buiten` in `dichte_kopie` over een lege lijst lopen. | Vermoeden | midden | Een toets met een gespiegeld of binnenstebuiten onderdeel door Make watertight, of de zin aanpassen. |
| 7 | Figure from rig (`rig.py`, 35K tekens) en de vier toetsbestanden voor rig, benen en één lid zijn niet meegestuurd. De wijziging aan de rig (`STRENG`, `RIG`, `klaar`) is dus niet door mij beoordeeld. | Feit | hoog | De volledige diff of de uitslag van `toetsen_rig.py` en `toetsen_benen_vast.py`. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Tests: `toetsen_knie_eind.py` is strenger geworden (de melding hoort er nooit te zijn, met uitleg). De hashes in `toets_zips.py` zijn bijgewerkt met een verwijzing naar de keuringen in `keuring/1.2.31/`. De commentaren noemen 1.2.31, terwijl 1.2.32-werk er ook in zit. | Feit | hoog | Tests niet aangepast om te slagen: in orde, alleen de commentaren zijn verouderd. |
| 2 | Zeven toetsbestanden, `rig.py` en alle keuringsbestanden zijn niet meegestuurd. Ik kan dus niet zien of daar toetsen zijn aangepast om te slagen. Een uitslag van de CI-run staat niet in de aanvraag. | Feit | hoog | Tests niet aangepast om te slagen. |
| 3 | `gewricht.py` is nu minstens ±620 regels (laatste hunk op regel 570), `gesloten.py` minstens ±540 en `scharnier.py` minstens ±410. Dat was al te groot en is hier gegroeid. Het nieuwe `los_stuk.py` (231 regels) is wel apart gezet. | Feit | hoog | Bestanden onder ±400 regels. |
| 4 | `architectuur.md` staat in de lijst van gewijzigde bestanden, maar de diff is te groot om te lezen. Of `los_stuk.py`, `snij_heel`, de uitleg in het paneel en `schrijf_stl` erin staan, zie ik niet. In het zichtbare stuk staat de alinea over `meld.py` twee keer. | Vermoeden | midden | architectuur.md bijgewerkt. |
| 5 | In de zichtbare diff staan geen persoonsgegevens, sleutels of wachtwoorden. De niet meegestuurde bestanden heb ik niet kunnen nalezen. | Feit voor het zichtbare deel | midden | Geen persoonsgegevens. |
| 6 | Nieuwe cijfers in commentaren hebben meestal GEZIEN met datum (vis 81 procent, 421 tot 925 mm3). Een paar hebben geen label, zoals "Seed-san 13 mm3". | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK. |
| 7 | `verlies.py` staat als volledig nieuw bestand in de diff, waarschijnlijk door een wijziging in regeleinden. De echte wijziging is klein (STRENG, BEREIK, VER) en moeilijk te zien. | Vermoeden | midden | Leesbaarheid, geen harde regel. |

## Deel C: zou een gebruiker het leuk en fijn vinden? (alles wat je kunt zien of spelen)
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Er komen meer weigeringen van het type "nothing was cut, try a spot a little further along the limb". Dat is eerlijker dan een stille fout, maar de gebruiker moet zelf zoeken waar het wel kan. | Bied een knop aan die de cursor zelf een paar mm langs het lid verschuift en opnieuw probeert, zoals Figure from rig al doet. | midden |
| 2 | Bij vastzittende benen staat bovenaan het paneel een kader met ±12 regels, inclusief Pose Mode en draaien van de dijen. Dat is veel tekst en duwt de knoppen omlaag. | Een korte regel met een uitklapper "Show steps", of een knop die het originele model weer zichtbaar maakt. | midden |
| 3 | Het label "Knee, elbow, ankle: look from the side" staat bij elke klik, ook voor een schouder of nek, zodra de as de kijkrichting volgt. Dat wordt na 30 seconden ruis. | Alleen tonen bij Knee, Elbow en Ankle, of na een eerste keer wegklikbaar maken. | klein |
| 4 | Check mesh zegt nu "N parts run through each other" bij figuren met losse onderdelen zoals ogen die in het hoofd steken. Dat is waarschijnlijk vaak een vals alarm en stuurt mensen naar een voxel-remesh die detail kost. | Alleen waarschuwen als Place joint echt "Too thin" gaf, of een drempel op het overlappende volume. | midden |
| 5 | Aan de pluskant: Place joint geeft uitleg waarom het weigert en de oorzaken zijn leesbaar (`redenen.py`). Dat past bij "zie of het klikt". | Geen actie. | klein |

## Deel C: is het goed genoeg?
Uit tekst alleen kan ik geen cijfers geven: er zijn geen beelden, geen spelers en geen blindtest bij deze wijziging (het gaat om code en paneeltekst). Daan en Iris keuren de beeldkant. Bij live zetten is nog een keuring door een agent nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
Moet: geen. In het zichtbare deel zie ik geen blokkerend probleem. De niet meegestuurde bestanden (zie B2 en A7) beoordeel ik niet.

Kan:
- Meet de tijd van de nieuwe snijcontroles op de arm van 261K driehoeken, ook voor de terugval met Self Intersection (A2).
- Pas de changelogzin over "flipped pieces" aan, of toets hem (A6).
- Splits `gewricht.py`, `gesloten.py` en `scharnier.py` bij de volgende ronde (B3).
- Controleer `architectuur.md` op de nieuwe modules en haal de dubbele `meld.py`-alinea weg (B4).
- Werk de commentaren bij `GEKEURD` in `toets_zips.py` bij naar 1.2.32 (B1).
- Maak de paneeltekst rustiger: label alleen bij knie, elleboog en enkel (C3), korter stappenkader (C2), minder vals alarm bij "parts run through each other" (C4).

---
Automatische keurder, model `claude-sonnet-5-5`, 78858 tokens in, 17584 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
