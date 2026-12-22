# GUMROAD-2112 · nakeuring 22 december

| Beeld | Gumroad 1920 × 1080 | Superhive 2400 × 1200 |
|---|---|---|
| Free en Pro | [Vergelijking](versus-1920.jpg) | [Vergelijking](versus-2400.jpg) |
| Knie en schouder | [Detail](detail-1920.jpg) | [Detail](detail-2400.jpg) |

Alleen stilstaande kandidaten. De [galerijvolgorde](../../team/rollen-2112/galerij-2212.md) en stops blijven gelden. Geen lus of fysieke print. Zet de verschillen ook in de toegankelijke producttekst. De kleine labels zijn secundair op 320 px.

## Herkomst en controle

Correctie op de [vergelijking van V5](../../team/rollen-2112/galerij-2212-keuring.md) en de [detailkeuring](../detail-2212/keuring.md). Zelfde robot aan beide kanten. De vorige beelden waren gebaseerd op oude versies. Nu vier nieuwe Blender-weergaven van de eigen robot, met goud voor de gewrichten en delen uit elkaar voor de uitleg.

- Free 0.1.14 uit [uitgave](../../../../producten/blender-gewrichten/uitgave/click_joints-0.1.14.zip), gelijke Git-blob 1dbee3f543fa1ee95cd64358de546bbdaba78b79. Blender 5.3, robot_prep40.py, previews.py, 220 mm. Place joint voltooid, twee delen, kogel 13 mm, wand 2 mm, speling 0,20 mm. De twee Free-weergaven komen uit dezelfde uitvoering.
- Pro 1.2.30 lokaal gebouwd met maak_zip.sh betaald op bacb2b21. Alle 66 overige bestanden hebben dezelfde SHA256 als de [HP-lijst](../../team/rollen-2112/pro-1230-sha256.txt) op cf629758f. Het gewone manifest heeft SHA256 7947c43b06c4f5289320970dd19cb53ca33a57310e6790eddb07960c8ff5c4ed. Alleen in de vergelijking de id van click_joints in click_joints_pro veranderen geeft 4ccd5ca71032b7006b4da0da7a3d0f70d269a76923e58ea433c3a5bf69e886ab. Dan 67/67 gelijk aan Blendkit. Geen verse download van een winkel.
- Pro via galerij.py en Figure from rig. Op deze rig vier scharnieren en vijf kogels, waarvan een halskogel van 6,50 mm. 2 uit de rig, 2 gespiegeld en 5 standaardinstellingen. Na geheugenuitval de opgeslagen scène gebruikt. Overzicht vanuit de rustmatrices met poseer en 16 mm afstand. Voor beide details alleen het aangrenzende paar zichtbaar. Knie aan de stop, schouder apart, geen gradenclaim. De getoonde afstanden zijn ter illustratie.
- Eerste controle op mobiele breedte bracht een harde achtergrondrand en kleine tekst aan het licht. Na correctie achtergrond geleidelijk laten verlopen, aantallen op twee regels en bijschriften groter. Chromium heeft op beide uitvoermaten de tekstgrenzen en lokale bronnen gecontroleerd. Zelfde opmaak als uitgangspunt, opnieuw getoetst op kleine breedte. Nakeuring op HP open.

Onafhankelijke visuele controle door Codex Winkels. Geen resterende blokkade voor de vergelijking. Bij de schouder was een witte rand van de romp zichtbaar. De camera-uitsnede verder naar rechts verplaatst. De controleur bevestigt dat de rand op beide formaten weg is.

## Vergelijking R2 · vervangt uitsluitend de vergelijking bovenaan

[Gumroad](vergelijk-r2-1920.jpg) · [Superhive](vergelijk-r2-2400.jpg) · V4 tekstloos [16:9](blank-vergelijk-r2-1920.jpg) en [2:1](blank-vergelijk-r2-2400.jpg). Tekstloos alleen voor opmaak. Zet het renderlabel terug.

Op het borstvlak van de robot 351 × 271 stralen vanaf de voorkant, stap 0,1 mm, x van −17,5 tot 17,5 mm en z van 150 tot 177 mm. Blender BVHTree op de Free-bron vóór de bewerking en de Pro-romp in rust. 94.831 keer beide geraakt en 290 keer beide gemist. Drie afstanden verschilden meer dan 0,05 mm, maximaal 0,0791 mm. Geen bewijs voor een kruisvormige snede. In beide banen het materiaal studio_gewricht op de buitenkant. Alleen bij overeenkomst van oppervlak binnen 0,025 mm en normaalproduct boven 0,95 de oorspronkelijke kleur hersteld op 3.968 vlakken. Geen vorm gewijzigd. Zelfde camera en geometrie, kruis verdwenen. Deze proef toetst alleen deze borst, geen printbaarheid. Onderschrift aangepast naar “Results vary by model.”

## 01.08 NL · laatste bestanden voor de nakeuring

| Beeld | Gumroad | Superhive | V4 zonder tekst |
|---|---|---|---|
| Vergelijking R2 met lichtere knie | [1920](vergelijk-licht-1920.jpg) | [2400](vergelijk-licht-2400.jpg) | [1920](blank-vergelijk-licht-1920.jpg) · [2400](blank-vergelijk-licht-2400.jpg) |
| Detail R2 | [1920](detail-r2-1920.jpg) | [2400](detail-r2-2400.jpg) | [1920](blank-detail-r2-1920.jpg) · [2400](blank-detail-r2-2400.jpg) |

Voor [punt 3 en 4](../../team/rollen-2112/galerij-codex-keuring.md) met dezelfde camera en onderdelen. Twee extra lichtbronnen bij de knie, het donkere materiaal opgehelderd en de kleuren langs de vlakgrenzen geïnterpoleerd met een kleurattribuut op de hoekpunten. Geen geometrie aangepast. Gemiddelde grijswaarde in dezelfde rechthoek van 55 × 40 pixels vanaf (307,570) op het 1920-beeld ging van 21,8 naar 104,6 op 255. Dezelfde knie in de Pro-cirkel. Vergelijking verder identiek aan R2. V4 behoudt renderlabel en voorbehoud bij Japanse opmaak. Geen nieuwe publicatievrijgave.
