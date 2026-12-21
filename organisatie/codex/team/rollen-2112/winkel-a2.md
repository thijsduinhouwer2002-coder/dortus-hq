# Winkelteksten zonder skip-belofte: itch Pro en Superhive Pro (rol 2 Kooproute, 21 dec 14:30 NL)

Waarom: claimlijst A2. Een gewricht waarvan Pro het bot niet herkent, komt niet in de lijst Skipped (Cat Pilot, schouders weg zonder melding; `claims-hero-keuring.md`). Dus geen "the list tells you why" of "tells you which" meer. Vervanging is de goedgekeurde slotzin uit A2. Voor plaatsing vanavond door de hoofdchat (Chrome). Nog niet gekeurd. Engels zoals het in de winkel komt, alleen de genoemde zinnen veranderen.

## 1. itch Pro (bron `meters/winkeltekst/itch-click-joints-pro.txt`)

**r82**
Oud: "Honest when it can not. A joint that does not fit is skipped, and the list tells you why and what to try."
Nieuw: "Honest when it can not. Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning."

**r90**
Oud: "Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3. Best in Blender 4.5 and newer; in 4.2 some joints may need to be placed by hand (the list tells you which)."
Nieuw: "Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3. Best in Blender 4.5 and newer; in 4.2 some joints may be skipped, so check every joint."

(Ook claimlijst A6: niet beloven dat met de hand plaatsen lukt.)

Laten staan: r87 "On a realistic figure at 150 mm the arms are too thin for a hinge; the list says so." en r88 "hips are skipped with a reason". Daar gaat het om herkende botten die niet passen; die meldt Pro wel (rig.py vult `overgeslagen` voor elk herkend gewricht dat niet past).

## 2. Superhive Pro (geplaatste tekst 14 dec, bron `commercie/plaatsrij/2026-12-14-winkeltekst-pro-kort/superhive.html` r29, onder de kop "Honest when it cannot")

Oud: "Results differ per model: on the VRoid sample avatar Pro placed 9 of 9 joints, on our Mixamo test figure 7, on one buyer's own Mixamo model only the two elbows. A joint that does not fit is skipped, and the list tells you why. No rig? Use the six body-part buttons."
Nieuw: "Results differ per model: on the VRoid sample avatar Pro placed 9 of 9 joints, on our Mixamo test figure 7, on one buyer's own Mixamo model only the two elbows. Some joints may be skipped, so check every joint before you print, even if you see no warning. No rig? Use the six body-part buttons."

**Tweede zin, r17 (stap 5, versie 2 na kerst-beide-keuring.md)**
Oud: "5. Look and bend: drag Bend. Past the stop, the parts turn red. A skipped joint tells you why."
Nieuw: "5. Look and bend: drag Bend. Past the stop, the parts turn red. Check every joint before you print."

De droom blijft in de rest van de pagina; alleen deze twee zinnen veranderen. Superhive geeft curl 403, dus de live tekst is niet opnieuw GEZIEN; de hoofdchat zoekt in Chrome op "tells you why" (twee treffers: stap 5 en "Honest when it cannot") en vervangt alleen die zinnen. Tijdens de sale-campagne alleen de beschrijving aanpassen, geen nieuwe versie uploaden (`superhive-actie.md` §5).

## Na plaatsen
- itch: `curl -sL <itch-Pro-URL> | grep -c 'list tells you'` geeft 0, `grep -c 'even if you see no warning'` 1. (Niet op 'tells you': r75 "the panel tells you why" blijft staan, die gaat over een herkend gewricht.)
- Superhive: in Chrome op de pagina zoeken naar "tells you why": 0 treffers.
- Superhive: in Chrome (403 met curl) de zin gezien; één regel in `commercie/geplaatst.md`.
- Nog open voor rol 2: de itch-alinea PRO-2112-B in `verkoop-2112/itch.md` ("it skips it and tells you which joint and why") staat nog op de A2-lijst; die pas ik aan als de hoofdchat dat vraagt, dan nakeuren.
