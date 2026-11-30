# Broncode: het snijgereedschap van PrusaSlicer (en OrcaSlicer)

**Uitgeplozen:** ma 30 nov 2026, Afkijker (issue #20). Code alleen gelezen met curl van raw.githubusercontent.com, niets uitgevoerd.
**Waarom dit project:** dit is het gratis gereedschap waar elke koper van Click Cuts mee vergelijkt. Bambu Studio is erop gebaseerd ("Bambu Studio is based on PrusaSlicer", GEZIEN in hun README) en OrcaSlicer is weer een afsplitsing van Bambu Studio (GEZIEN in de README van OrcaSlicer, r. 242). Dus wie een Bambu, Prusa of Orca gebruikt, heeft precies deze code in handen.
**Licentie:** AGPL-3.0 (GEZIEN, `LICENSE` en README r. 69 van versie 2.9.2). Code overnemen mag niet in Click Cuts (GPL-add-on, maar AGPL-code erin trekt vreemde plichten mee); ideeën wel.
**Succes:** standaard slicer van Prusa en via de afsplitsingen van Bambu en Orca (DERDEN, de README's hierboven). Sterren en downloads niet geteld: de GitHub-API is voor deze taak dicht voor repo's buiten Dortus.
**Bestanden:** `src/slic3r/GUI/Gizmos/GLGizmoCut.cpp` (3.900 regels) en `.hpp`, `src/libslic3r/CutUtils.cpp`, `src/libslic3r/TriangleMesh.cpp`, tag `version_2.9.2`. Ter controle ook `GLGizmoCut.cpp` en `.hpp` van OrcaSlicer `main` (30 nov).

## Wat ze doen (bestand en regels, GEZIEN)
1. **Drie soorten verbinders**, `GLGizmoCut.cpp` r. 209 tot 214: Plug (pen vast aan één kant), Dowel (gat in beide kanten, losse pen als apart object, `CutUtils.cpp` r. 137 tot 150 en 382 tot 386, naam "-Dowel-") en Snap (een gespleten klikpen, `TriangleMesh.cpp` r. 1312: bolling 15% van de straal, spleet 30% van de straal, top half zo breed; standaard `GLGizmoCut.hpp` r. 132 en 133).
2. **Vier vormen en twee stijlen**, r. 221 tot 226: driehoek, vierkant, zeskant, rond; recht of taps (Frustum). Een "D-shape" staat erin maar is uitgezet (r. 226, als commentaar). Een vierkante of zeskante pen kan niet draaien; een ronde wel.
3. **Geen automatische plaatsing.** r. 2284 tot 2287: `// WIP : Auto : Need to implement`, de knop Auto staat uit. Elke verbinder klik je zelf neer (sneltoetsen r. 1190 tot 1195: klik toevoegen, rechts weghalen, slepen). In OrcaSlicer `main` precies hetzelfde (r. 2473). Ook geen automatisch aantal of grootte per vlak.
4. **Speling staat standaard op 0.** `GLGizmoCut.hpp` r. 140 tot 144: maat 2,5 mm, diepte 3, diepte-speling 0,1, **maat-speling 0**. OrcaSlicer `main` ook 0 (`.hpp` r. 157 tot 161). De speling wordt bij de schaal van het gat opgeteld (`CutUtils.cpp` r. 28 tot 44: "make a hole wider"). Geen speling per materiaal of printer, geen proefblok, niets wordt onthouden.
5. **Controle op foute verbinders**, r. 2914 tot 2928: "out of cut contour", "out of object", "Some connectors are overlapped". Dat is alles: geen controle op de wand rond een gat of op een tweede snede die een gat raakt.
6. **Eén vlak per keer.** Planar of Dovetail (r. 202), één snede, daarna opnieuw beginnen voor het volgende deel.
7. **Deel neerleggen** na het snijden: "Keep orientation", "Place on cut", "Flip upside down" (r. 231 tot 235).

## Wat gebruikers vragen of klagen
- De 38 reacties onder de Prusa-hulppagina laden met JavaScript en kwamen niet mee met curl; GitHub-issues van Prusa en Orca zijn buiten de toegang van deze taak. Wat we al hadden staat in `producten/blender-splitser/concurrentie.md` r. 93 tot 99 (klacht 4 "Pen draait", klacht 7 "4 delen bijhouden" uit de Prusa-hulp).

## Les voor ons
1. **Waar Click Cuts aantoonbaar verder is dan de gratis slicer** (GEZIEN in onze code tegenover hun code): Click Cuts zet pennen zelf (`verbinders.py` `doel_aantal` en `kies_pennen`), kiest kleinere pennen op kleine vlakken, start met speling per materiaal (`passing.py` r. 30: PLA 0,20) en onthoudt de uitslag van het proefblok per printer. De slicer: alles met de hand en speling 0. De FAQ zegt dit al ("you set every cut and connector yourself", `winkel/faq.md` r. 22); de speling van 0 kan er nog bij als feit: "the slicer cut tool starts at 0 mm clearance" (DERDEN met deze bron).
2. **Waar de slicer verder is: de pen kan bij ons draaien.** Onder 36 x d² (bij 5 mm pen: 900 mm², een vlak van 30 x 30 mm) krijgt een stuk precies 1 ronde pen (`verbinders.py` r. 37 tot 41, GEZIEN). Een arm, nek of been van een figuur valt daar vaak onder (GOK), en dan kan het stuk rond die ene pen draaien tijdens het lijmen. De slicer biedt vierkant en zeskant. Klacht 4 in onze eigen lat zegt "Standaard aan", maar Click Cuts heeft nog alleen ronde pennen (`eigenschappen.py` r. 50 tot 54). Dit wordt issue bij de Productbouwer.
3. **Snap-pen**: de slicer heeft een gespleten klikpen zonder lijm. Interessant voor later, maar we mogen nooit beweren dat iets klikt (CLAUDE.md regel 5) zolang niemand het printte, dus nu niet.

## Welk product wordt er beter van
Click Cuts: `split_joints/verbinders.py` (vorm van de enkele pen), `split_joints/passingproef.py` (proefblok met dezelfde vorm), `winkel/faq.md` (speling 0 als feit).
