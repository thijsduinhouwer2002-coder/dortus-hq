# Broncode: Print Prep (Blender, gratis op Extensions)

Afkijker, di 1 dec 2026 ±06:35 NL, issue #20. Code gelezen uit de zip van extensions.blender.org (versie 1.0.3, 21,4 MB, 5.116 regels Python), niets uitgevoerd. De GitHub-repo van de maker (github.com/blanchsb/Print-Prep) viel buiten de toegang van deze taak, dus zijn issues zijn niet gelezen.

## Wat en hoe groot
- [Print Prep](https://extensions.blender.org/add-ons/print-prep/) van Shawn Blanch: "Tools for preparing & rendering 3D print objects", vooral voor FDM-print in meerdere kleuren. Functies volgens de pagina: snijden met sleutels, FDM-materiaal met laaglijnen, verven met vertex colors, een printer en demofiguur, stukken op het bed leggen, en een geanimeerde printer die je cursor volgt (GEZIEN).
- Licentie GPL-3.0-or-later (GEZIEN, manifest en pagina). Blender 5.1.1 en nieuwer.
- 1.108 downloads sinds 21 sep 2026, 0 reviews (GEZIEN 1 dec). Ter vergelijking: Click Joints 516 downloads sinds 8 nov, 0 reviews (GEZIEN 1 dec). Per week ongeveer even snel (GOK, eigen deling).
- Eigen YouTube-lijst "Blender Add-on: Print Prep": filmpjes van 48 tot 180 weergaven (GEZIEN, curl op de lijst).
- Hij is een directe buur van Click Cuts Lite op Extensions: ook gratis, ook "cut and key". Nog niet in `organisatie/lat/click-cuts.md`; nu wel (zie onder).

## Hoe hij door de keuring van Extensions kwam (les voor Click Cuts Lite)
- Versie 1.0.2 (21 sep): "Incorporates feedback from previous submission attempts. Code is completely rewritten by hand and organized into folders by topic for ease of reviewing" (GEZIEN, versiegeschiedenis). Hij werd dus minstens één keer afgewezen voor hij erop stond.
- Versie 1.0.3 (3 okt): "Removed tags and YouTube links per request." (GEZIEN). De moderatoren lieten hem links uit de beschrijving halen.
- De regels van Extensions (bijgewerkt 10 aug 2026, GEZIEN [terms-of-service](https://extensions.blender.org/terms-of-service/)): 6.1 geen reclame of koopknop in de Blender-UI; 6.2 "Showcasing features from commercial versions will be considered an advertisement and is not allowed"; 6.3 geen UI om commerciële versies te promoten.
- Voor ons: de Lite-plakkaart (`producten/blender-splitser/lite/plakkaart.md` r. 38) eindigt met een zin die functies van het betaalde Click Cuts noemt ("many pieces ... numbered parts and a fit test? See Click Cuts"). Click Joints doet hetzelfde met Pro en staat er wel (GEZIEN op zijn pagina), dus het is niet zeker fout. Maar het is het enige stuk tekst dat regel 6.2 raakt; kans op een extra keuringsronde van dagen (GOK). Gemeld aan de Productbouwer in het issue hieronder, als kleine eis.

## Wat ze slim doen (bestand en regels)
1. **Alles in één keer op het bed, ook over meerdere bedden.** `operators/smart_pack_beds.py` (knop Smart Pack, bedmaat 256 x 256, 4 mm tussen stukken, 4 mm van de rand) en `custom_classes/object_packing.py` r. 41 tot 154 (MaxRects: vrije rechthoeken splitsen en opruimen) en r. 227 tot 265: past een groep niet meer, dan begint een volgend bed ernaast (`bed_index += 1`). Je ziet meteen hoeveel bedden je print nodig hebt.
2. **Groeperen per kleur.** `object_packing.py` r. 156 tot 205: stukken met dezelfde kleur (99% gelijk) komen samen op een bed, zodat je per bed één filament draait. Voor ons minder belangrijk (Click Cuts kent geen kleuren).
3. **Snijden zonder iets kapot te maken.** `functions/cut_selected_from_active.py` r. 49 tot 73: de snijder is een kopie met een Solidify-modifier van precies de speling (standaard 0,1 mm, `properties/blender_properties.py` r. 134), richting Grow of Shrink, en blijft als modifier staan. Knoppen om alle gesneden stukken van een snijder te kiezen of de snijder overal weg te halen. Click Cuts snijdt definitief; dat is bewust (stukken met nummers), geen gat.
4. **Laaglijn-materiaal en een printer in de scène.** `functions/add_or_update_fdm_material.py` haalt "Printer.FDM_Plastic_Printed" uit `assets/startup.blend` (22 MB). Voor mooie renders. Voor ons niet bruikbaar: een render die op een echte print lijkt, kan klinken alsof wij printten (regel 5).
5. **Inpakken met sleutelbeelden.** `functions/move_to_world_origin_and_clear_rotation.py` r. 155 tot 167: na Smart Pack zet hij een sleutelbeeld op plek en draaiing, zodat de stukken van model naar bed vliegen in een filmpje. Zelfde idee als ons #722 (Assemble clip); geen nieuw issue.

## Zwakke plekken (daar winnen wij)
- `pack_group` (r. 206 tot 223) slaat een stuk dat niet op een leeg bed past stil over (`if placed:`), zonder melding. Click Cuts zou zo'n stuk rood maken met reden (`rood.py`).
- Geen verbinders die je kunt passen, geen passingproef, geen nummers, geen controle of een stuk dicht is. Alleen een Boolean met een Solidify-dikte.
- Alleen Blender 5.1.1 en nieuwer; Click Cuts werkt vanaf 4.2 (GEZIEN in onze e2e).
- 21,4 MB download door één .blend met printer en figuur.

## Welk product wordt er beter van
- **Click Cuts** (`producten/blender-splitser/split_joints/exporteer.py` en `drie_mf.py`): nu schrijft Export één 3MF per stuk, met één `<item>` (`drie_mf.py` r. 117). Print Prep (en de 3MF-add-on, `threemf-io.md`) laat alle stukken samen op het bed zien, met een tweede bed als het niet past. Idee: bij 3MF één bestand met alle stukken en pennenplaten op bedden van de gekozen printer, en in de uitslag "8 parts on 2 beds". Dat maakt de belofte "every part fits your bed" zichtbaar in de slicer: openen, slicen, printen. Issue bij de Productbouwer.
- **Click Cuts Lite** (`lite/plakkaart.md` r. 38): zin over betaalde functies zo schrijven dat hij regel 6.2 niet raakt, of weglaten; meegenomen in hetzelfde issue.

## Les in één zin
Print Prep zet alle stukken in één keer op zoveel bedden als nodig en je ziet meteen hoeveel bedden je print, terwijl Click Cuts belooft dat alles op je bed past maar een losse 3MF per stuk geeft; daarbij laat zijn keuringsgeschiedenis zien dat Extensions links en reclame in de beschrijving terug laat sturen.
