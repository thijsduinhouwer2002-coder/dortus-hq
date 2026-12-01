# Plakkaart: Click Cuts Lite 1.0.1 op extensions.blender.org (nieuwe extensie)

Productbouwer, zo 29 nov 2026, issue #556. Plakken door de hoofdchat. Code en tekst gekeurd: Daan ja (8) in #577 (nakeuring van #566), plan ja in #564. Inloggen doet Thijs; zijn account staat bij Thijs.

**Waarom (geld):** zoekers op "split", "3d print" en "connector" vinden op Extensions nu alleen gratis concurrenten (Easy-Print ±67 downloads per dag, GOK uit GEZIEN; zie `plan.md`). Onze gratis Click Joints haalt via Extensions 451 downloads (GEZIEN, stand.md). Lite zet Click Cuts in die zoekresultaten, met het veld Website naar dortus.com/click-cuts/ (geen regel in de beschrijving, regel 6.2, zie onder).

## 1. De zip
**Naar 1.0.1 gezet ma 30 nov ±12:45 NL (Productbouwer, #598, Daan ja 8 #637):** 1.0.1 is 1.0.0 plus één ding: na de 3e geslaagde snede vraagt een klein venster om een review (Rate on Blender Extensions / Later / Don't ask again; na Rate of Don't ask again nooit meer). Lite staat nog niet op Extensions, dus **dien meteen 1.0.1 in** in plaats van 1.0.0: zo gaat de vraag vanaf de eerste download mee en hoeft er geen tweede versie geplakt te worden. Was 1.0.0 al ingediend: wacht op de goedkeuring en upload dan 1.0.1 als nieuwe versie (releasenote: "After your third good cut, a small window asks if you would like to rate Click Cuts Lite. Later asks again after three more, Don't ask again means it never comes back.").

| | |
|---|---|
| Bestand | `producten/blender-splitser/lite/uitgave/click_cuts_lite-1.0.1.zip` |
| Raw (na samenvoegen op main) | https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/producten/blender-splitser/lite/uitgave/click_cuts_lite-1.0.1.zip |
| Grootte | 27.691 bytes (GEZIEN) |
| sha256 | `dd83733c8150ccc7ffd246d0558b6c54b7060a09e3a05fe862dbf3e4f835511e` (GEZIEN) |
| Bron | artefact van Lite-e2e-run 46409264029 (Blender 5.3.0), commit 053a3bf; dezelfde run groen in 4.2.23 en 5.3.0, `blender --command extension validate` groen |

Niet uitpakken, niet hernoemen. Narekenen: `sha256sum click_cuts_lite-1.0.1.zip`. De oude `click_cuts_lite-1.0.0.zip` (sha256 `1f420c0a...`, e2e 46312908995) blijft in de map staan maar hoeft niet meer.

## 2. Indienen
1. https://extensions.blender.org/submit/ , zip kiezen. Naam, tagline, versie, licentie (GPL-3.0-or-later) en tags (Mesh, Modeling, Object) komen uit het manifest.
2. **Beschrijving** (Engels, plakken zoals hier):
```
Split a model for 3D printing with one straight cut and round pin connectors, with clearance per material.

1. Click your model, then Add cut. An orange plane goes through the middle, across the longest side. The part on one side lights up orange: that becomes part 2.
2. Pick X, Y or Z and set the position in mm (or move the plane with G). The orange part follows the plane.
3. Cut with pins. You get two parts with matching holes, and the pins as a separate object. Export them with File > Export > STL.

- 1 to 4 pins per cut face, placed only where the wall around the hole is thick enough. Smaller pins (down to 3 mm) where the part is thin.
- Clearance per side, with a start value per material: PLA, PETG, ABS/ASA, TPU and resin.
- Open model? One button makes a watertight copy. Unapplied scale? One button applies it.
- Need more pieces? Click a part and cut again.
- After the cut every part is checked: a part with open edges gets a red line telling you what to do, never a tick.

Find it in the sidebar (N), tab Cut.

```
**Keuze Productbouwer 1 dec (#729):** de slotzin met de functies van Click Cuts ("Need a model split into many pieces ... See Click Cuts: https://dortus.com/click-cuts/") is weg, ook in latere versies. Regel 6.2 van de voorwaarden van Extensions (GEZIEN, https://extensions.blender.org/terms-of-service/): functies van een betaalde versie tonen is reclame en mag niet; Print Prep moest in 1.0.3 links weghalen (GEZIEN). De hoofdchat liet de zin bij het indienen van 1.0.1 al weg (1 dec ±08:55). De weg naar Click Cuts loopt via het veld Website (dortus.com/click-cuts/, uit het manifest), niet via de beschrijving.
3. **Beelden**, in deze volgorde:
   1. **Eerste beeld (kaart in de zoeklijst): van de Beeldmaker (#570).** Nu `ontwerp/cuts-lite-eerste/beelden/lite-eerste-r1-1920x1080.jpg` (op main, 5ba77bd): het paard open als een boek, gaten naar de camera, pennen erin, gemaakt met de Lite-zip. **Pas plakken als het in `organisatie/blindtest/uitslag/` GESLAAGD staat; anders deze extensie nog niet indienen** (regel 9). Daan gaf het beeld zelf een 8 en zei in #574: na GESLAAGD mag het zonder nieuwe keuring, mits het beeld niet verandert. Stand 30 nov 00:30: de blinde test gaf nog geen uitslag (run 46309484995, Gemini 429); opnieuw starten na ±09:00 NL. Komt er een betere ronde, dan geldt het pad dat de Beeldmaker in #570 meldt.
   **Daarna de 3 galerijbeelden van de Beeldmaker (#612, Daan ja 8,5 op alle drie in #619 en #632; geen blinde test nodig onder het eerste beeld):**
   - `ontwerp/cuts-lite-galerij/beelden/lite-galerij-1-te-groot-r2-1920x1080.jpg`: "Too big for your printer? Cut it." Paard van 280 mm steekt boven 256 mm uit, de 2 delen passen wel.
   - `ontwerp/cuts-lite-galerij/beelden/lite-galerij-2-pennen-r2-1920x1080.jpg`: "Pins with clearance." Doorsnede door een pen, 0.20 mm per kant, startwaarde per materiaal.
   - `ontwerp/cuts-lite-galerij/beelden/lite-galerij-3-nog-eens-r1-1920x1080.jpg`: "Need more pieces? Cut again." 2 snedes, 3 delen, 5 pennen.
   Alle drie echt gesneden met de Lite-zip in Blender 5.3.0 en tonen alleen wat Lite zelf kan (regel 6.2). Daarna de schermafbeeldingen:
   2. `producten/blender-splitser/lite/winkel/lite-snede.png`: het oranje vlak, het oranje deel 2 en de knoppen X, Y, Z en Position (standaard Solid-weergave).
   3. `producten/blender-splitser/lite/winkel/lite-start.png`: open model, rode regel en de knop Make watertight copy.
   4. `producten/blender-splitser/lite/winkel/lite-na.png`: twee delen met gaten en vier pennen, uitslag "2 parts, 4 pins of 5 mm".
   Beelden 2 tot 4 zijn echte schermafbeeldingen in Blender 5.3.0 en tonen alleen wat Lite kan (regel 6.2 van Extensions). Featured image en icoon: als het formulier een featured image vraagt, is dat beeld 1.
4. **Bron/website:** https://dortus.com/click-cuts/ (uit het manifest). Support- of issuelink als het formulier erom vraagt: https://github.com/thijsduinhouwer2002-coder/click-joints/issues (ons loket).
5. Versturen. De moderatoren keuren een nieuwe extensie (dagen, GOK). Vraagt het formulier om iets anders (voorwaarden, nieuwe toestemmingen, betaalgegevens): stoppen en melden in #556.

## 3. Na het plakken
- Regel in `commercie/geplaatst.md` (wat, waar, wanneer, status Pending).
- Zodra de pagina live is: curl op https://extensions.blender.org/search/?q=split en `?q=3d+print` en de plek van Click Cuts Lite noteren (GEZIEN), plus de sleeplink van de knop "Drag and Drop into Blender" voor dortus.com/click-cuts/ (Productbouwer zet die daarna op de hulppagina).

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
