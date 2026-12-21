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

**A2-3 itch Pro snapshot r54** (toegevoegd ma 21 dec 18:40 NL. Gevonden bij het plaatsblok: live geeft `curl -sL https://thijs-dortus.itch.io/click-joints-pro | grep -c 'list tells you'` 3, en r82 en r90 dekken er 2.)
Oud: "Results differ per model. On the VRoid sample avatar Pro placed 9 of 9 joints, on our test figure with a Mixamo rig 7 (the hips sat too close to other joints at 30 cm), and on one buyer's own Mixamo model only the two elbows. A joint that does not fit is skipped, and the list tells you why."
Nieuw: "Results differ per model. On the VRoid sample avatar Pro placed 9 of 9 joints, on our test figure with a Mixamo rig 7 (the hips sat too close to other joints at 30 cm), and on one buyer's own Mixamo model only the two elbows. Some joints may be skipped, so check every joint before you print, even if you see no warning."
Getoetst aan claimlijst.md:
- A2: de verboden zin "the list tells you why" is weg. De nieuwe zin is de slotzin uit A2 en A5 ("some joints may be skipped, so check every joint before you print, even if you see no warning"), zonder "Results vary by model:", omdat de alinea al begint met "Results differ per model." Dat is dezelfde vorm als de gekeurde Superhive-zin hieronder.
- A3: "9 of 9 joints" staat er alleen met het voorbeeld erbij (VRoid sample avatar) en met "Results differ per model". Dat is toegestaan.
- A6: er staat niets over met de hand plaatsen.
- De rest van de alinea (Mixamo 7 met reden, twee ellebogen) is ongewijzigd en bestaande live tekst.

Laten staan: r87 "On a realistic figure at 150 mm the arms are too thin for a hinge; the list says so." en r88 "hips are skipped with a reason". Daar gaat het om herkende botten die niet passen; die meldt Pro wel (rig.py vult `overgeslagen` voor elk herkend gewricht dat niet past).

## 2. Superhive Pro (geplaatste tekst 14 dec, bron `commercie/plaatsrij/2026-12-14-winkeltekst-pro-kort/superhive.html` r29, onder de kop "Honest when it cannot")

Oud: "Results differ per model: on the VRoid sample avatar Pro placed 9 of 9 joints, on our Mixamo test figure 7, on one buyer's own Mixamo model only the two elbows. A joint that does not fit is skipped, and the list tells you why. No rig? Use the six body-part buttons."
Nieuw: "Results differ per model: on the VRoid sample avatar Pro placed 9 of 9 joints, on our Mixamo test figure 7, on one buyer's own Mixamo model only the two elbows. Some joints may be skipped, so check every joint before you print, even if you see no warning. No rig? Use the six body-part buttons."

**Tweede zin, r17 (stap 5, versie 2 na kerst-beide-keuring.md)**
Oud: "5. Look and bend: drag Bend. Past the stop, the parts turn red. A skipped joint tells you why."
Nieuw: "5. Look and bend: drag Bend. Past the stop, the parts turn red. Check every joint before you print."

De droom blijft in de rest van de pagina; alleen deze twee zinnen veranderen. Superhive geeft curl 403, dus de live tekst is niet opnieuw GEZIEN; de hoofdchat zoekt in Chrome op "tells you why" (twee treffers: stap 5 en "Honest when it cannot") en vervangt alleen die zinnen. Tijdens de sale-campagne alleen de beschrijving aanpassen, geen nieuwe versie uploaden (`superhive-actie.md` §5).

## Na plaatsen
- itch: `curl -sL <itch-Pro-URL> | grep -c 'list tells you'` geeft 0, `grep -c 'even if you see no warning'` 2 (r82 en A2-3; was 1 vóór A2-3). (Niet op 'tells you': r75 "the panel tells you why" blijft staan, die gaat over een herkend gewricht.)
- Superhive: in Chrome op de pagina zoeken naar "tells you why": 0 treffers.
- Superhive: in Chrome (403 met curl) de zin gezien; één regel in `commercie/geplaatst.md`.
- Nog open voor rol 2: de itch-alinea PRO-2112-B in `verkoop-2112/itch.md` ("it skips it and tells you which joint and why") staat nog op de A2-lijst; die pas ik aan als de hoofdchat dat vraagt, dan nakeuren.

## Nakeuring A2-3, 21 dec 2026, keurder (Claude, los van de maker)
Gekeurd: blok "A2-3 itch Pro snapshot r54" hierboven, tegen claimlijst.md (A2, A3, A5, A6) en de live itch-pagina (curl https://thijs-dortus.itch.io/click-joints-pro, 200).

| Toets | Oordeel | Bewijs |
|---|---|---|
| Oude tekst staat letterlijk live | JA | De oude zin uit A2-3 komt precies 1 keer voor in de live tekst. |
| A2 | JA | "the list tells you why" verdwijnt; de nieuwe zin is de A2/A5-slotzin zonder "Results vary by model:", die al vooraan staat als "Results differ per model." Belooft geen melding. |
| A3 | JA | "9 of 9" alleen bij het voorbeeld (VRoid sample avatar), in de verleden tijd, met "Results differ per model" ervoor. |
| A6 | JA | Geen "by hand" in de nieuwe zin. |
| Leest goed | JA | Opent met "Results differ per model.", dan drie voorbeelden, dan de waarschuwing; daarna gaat de pagina door met "Can I see it on my own character first?". Geen herhaling van "results". |
| Curl-tellingen stap 2a | JA | Live nu: `list tells you` 3 (A2-3, r82, r90; alle drie gezien), `even if you see no warning` 0. Na A2-3 plus r82 en r90: `list tells you` 0 en `even if you see no warning` 2 (A2-3 en r82; r90 krijgt "check every joint" zonder die woorden), zoals "Na plaatsen" zegt. De overige "tells you" (wanddikte "the panel tells you why", changelog "it tells you" bij neck onder 2.5 mm en "tells you the size") gaan over meldingen die het product wel geeft en vallen niet onder de grep. |

Moet: geen.

Mag:
1. Zet de A2-3-vervanging ook letterlijk in plaatsblok-definitief.md onder stap 2a (itch Pro); daar staan nu alleen r82 en r90, en de vervanging staat alleen in de melding bovenaan. Zo mist de plaatser hem niet. De nacontrole (`list tells you` moet 0 zijn) vangt het anders pas achteraf.

Eindoordeel: AKKOORD.
