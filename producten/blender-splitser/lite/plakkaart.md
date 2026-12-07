# Plakkaart: Pin Cut 1.1.0 (was Click Cuts Lite) opnieuw indienen op extensions.blender.org

Productbouwer, ma 7 dec 2026, issue #1019. Plakken door de hoofdchat (Thijs is ingelogd op Blender ID op de werklaptop). Pas na Daans ja in "Keur: Click Cuts Lite opnieuw".
Afgewezen 1 dec door nickberckley (GEZIEN, https://extensions.blender.org/approval-queue/click-cuts-lite/): "does not have enough features to be worth hosting on the platform, includes advertisment and intrusive pop-up asking for rating." Wat 1.1.0 daaraan doet:
1. **Pop-up weg:** `beoordeel.py` is uit de zip, geen venster, geen url_open, geen http in de code (e2e-toetsen "geen beoordeel.py meer", "geen url_open, http, rate of Click Cuts in de knoppen", "geen rate-knop geregistreerd").
2. **Reclame weg:** het woord "Lite" (leest als proefversie van iets betaalds) is uit de naam, het paneel en de objectnamen: nu "Pin Cut". `vertaal.py` is een lege helper zonder teksten van Click Cuts. Enige weg naar Dortus: het veld Website uit het manifest (zoals Click Joints 0.1.5, Daan ja #984). Id blijft `click_cuts_lite`, anders past de zip niet op deze inzending.
3. **Meer functies:** twee knoppen erbij die een maker zonder iets anders tot een printklaar resultaat brengen: **Make fit test** (klein blok in twee met jouw pen en speling, om eerst de passing te printen) en **Export STL files** (elk deel en de pennen als los STL-bestand in mm, elk deel plat op zijn snijvlak).

## 1. De zip
| | |
|---|---|
| Bestand | `producten/blender-splitser/lite/uitgave/click_cuts_lite-1.1.0.zip` |
| Raw (na push) | https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/producten/blender-splitser/lite/uitgave/click_cuts_lite-1.1.0.zip |
| Grootte | 28.827 bytes (GEZIEN) |
| sha256 | `0b9564397200c231403967e259ca9c2932d047f35bb65b76c9396e97513d97fb` (GEZIEN) |
| Getest | lokaal Blender 4.2.23: `extension validate` groen, `test_lite.py` KLAAR 0 FOUT (261 toetsen), losse installatie onder xvfb bekeken (3 beelden in `winkel/`). e2e in GitHub Actions 4.2.23 en 5.3.0: zie de reactie in #1019. |

Niet uitpakken, niet hernoemen. Narekenen: `sha256sum click_cuts_lite-1.1.0.zip`.

## 2. Indienen (zelfde extensie, nieuwe versie)
1. Open https://extensions.blender.org/add-ons/click-cuts-lite/ (ingelogd als Thijs-Dortus) en kies **Upload new version** (staat het daar niet: https://extensions.blender.org/submit/ met dezelfde zip; het id is gelijk, dus de site hangt hem aan dezelfde inzending). Zip kiezen. Releasenote:
```
Renamed to Pin Cut. New: Make fit test and Export STL files. Removed the rating pop-up.
```
2. **Edit details**: naam en tagline komen uit de zip ("Pin Cut: Split for 3D Print", "Cut a model for 3D print with pins, a fit test and STL export"). Beschrijving vervangen door (Engels, zo plakken):
```
Cut a model for 3D printing, with round pin connectors, clearance per material, a fit test and STL export.

1. Click your model, then Add cut. An orange plane goes through the middle, across the longest side. The part on one side lights up orange: that becomes part 2.
2. Pick X, Y or Z and set the position in mm (or move the plane with G).
3. Cut with pins. You get two parts with matching holes, and the pins as a separate object.
4. Export STL files. Every part and the pins get their own STL file in mm, each part lying flat on its cut face.

- Make fit test: a small block cut in two with your pin size and clearance. Print it first to check the fit before you print the big parts.
- 1 to 4 pins per cut face, placed only where the wall around the hole is thick enough. Smaller pins (down to 3 mm) where the part is thin; a single pin gets a flat side so the parts cannot turn.
- Clearance per side, with a start value per material: PLA, PETG, ABS/ASA, TPU and resin.
- Open model? One button makes a watertight copy. Unapplied scale? One button applies it.
- Need more pieces? Click a part and cut again.
- After the cut every part is checked: a part with open edges gets a red line telling you what to do, never a tick.

Find it in the sidebar (N), tab Cut.
```
   Bron per zin: stap 1 en 2 `CCL_OT_snede` en `maak_plaat` (e2e "Add cut: langste as en midden", "deel 2 licht oranje op"); stap 3 `CCL_OT_snij` (e2e "elk gat in beide delen", "pennen gelijk aan gatenparen"); stap 4 `CCL_OT_export` (e2e "export as 0/2: een STL per deel en pennen", "plat op het snijvlak, in mm"); fit test `CCL_OT_proef` (e2e "fit test PLA/RESIN", speling 0.202 en 0.104 mm gemeten); pennen 1 tot 4 en 3 mm `verbind_3d.plan_alles` met `min_d 3.0`, platte kant bij één pen = D-pen (e2e "D-gat vlakke kant"); materialen `MATERIALEN`; watertight en Apply scale (e2e "Make watertight copy", "Apply scale en dan snijden"); opnieuw snijden (e2e "deel opnieuw snijden"); rode regel (e2e "open deel: rode uitslag"). Geen woord over Click Cuts of een betaalde versie (regel 6.2).
3. **Beelden:** het oude eerste beeld (`ontwerp/cuts-lite-eerste/...`) toont "Click Cuts Lite FREE" en het oude paneel: **weghalen**. Nieuw eerste beeld is gevraagd in `berichten/hoofdchat.md` (Beeldmaker, blinde test). Wel houden: de 3 galerijbeelden (`ontwerp/cuts-lite-galerij/beelden/lite-galerij-1-te-groot-r2`, `-2-pennen-r2`, `-3-nog-eens-r1`, geen merknaam, Daan ja #619 #632). De 3 schermafbeeldingen vervangen door de nieuwe met paneel "Pin Cut": `producten/blender-splitser/lite/winkel/lite-snede.png`, `lite-start.png`, `lite-na.png` (die laatste toont ook het vak Export).
4. **Status terug naar Awaiting Review** op https://extensions.blender.org/approval-queue/click-cuts-lite/ met deze reactie (Engels, zo plakken):
```
Thanks for the review. Version 1.1.0 addresses each point:
- The rating pop-up is removed completely; the add-on never opens a window or a web page by itself.
- No advertisement: the "Lite" name is gone (now "Pin Cut"), and nothing in Blender refers to another product. The only link is the Website field.
- More features: besides the cut with pin connectors it now makes a fit test (a small block with your pin size and clearance) and exports every part and the pins as separate STL files, each part lying flat on its cut face, ready for the slicer.
```
5. Vraagt het formulier iets anders (voorwaarden, betaalgegevens, nieuwe toestemmingen): stoppen en melden in #1019.

## 3. Na het plakken
- Regel in `commercie/geplaatst.md` (wat, waar, wanneer, status Awaiting Review).
- Zodra live: curl op https://extensions.blender.org/search/?q=split en `?q=3d+print`, plek noteren (GEZIEN).

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
