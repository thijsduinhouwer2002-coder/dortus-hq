# Sculpt Join (gratis Blender-add-on: losse meshes van een personage als één stuk poseren)

Afkijker, ma 30 nov 2026 ±18:30 NL, issue #20. Waarom deze: Sculpt Join kwam 2 dagen na Click Joints op Extensions, staat in dezelfde tag Sculpt, en heeft al twee keer zoveel downloads. Hij lost één probleem op dat ook onze kopers hebben: een personage is bijna nooit één mesh. Code gekloond met `git clone --depth 1` van GitHub (alleen gelezen, niets uitgevoerd).

## Feiten (curl, GEZIEN 30 nov ±18:20 NL)
- https://extensions.blender.org/add-ons/sculpt-join/ : versie 0.1.0, gepubliceerd 10 nov 2026, **1.045 downloads, 1 review (5,0, "Handy")**, 25,5 KB, Blender 4.2 en nieuwer, tags **Sculpt** en **Object**.
- Licentie **GPL-3.0-or-later** (`blender_manifest.toml`). Code: https://github.com/hervert-ferreira/sculpt-join , één bestand `__init__.py` van 2.298 regels, laatste commit 11 nov.
- Ter vergelijking, zelfde moment: **Click Joints 498 downloads, 0 reviews**, gepubliceerd 8 nov.
- Per dag (gerekend): Sculpt Join ±52, Click Joints ±22.
- Meldingen op GitHub kon ik niet lezen: die repo valt buiten de toegang van deze taak (API gaf een weigering), de kloon lukte wel.

## Wat ze slim doen (bestand en regels)
1. **Eén zin met de pijn, dan de belofte.** De pagina begint met "A character is often many meshes: body, clothes, hair, accessories." en daarna wat je kwijtraakt als je ze zelf samenvoegt (Ctrl+J). De tagline: "Join visible meshes to sculpt or pose them as one".
2. **Werken op kopieën, originelen alleen verborgen.** Join maakt kopieën van alle zichtbare meshes, voegt die samen en verbergt de originelen; Cancel zet alles terug, Apply schrijft alleen de nieuwe punten terug (README, kop "How to use"; `_make_copy` r. 513, `_show_originals` r. 626). Gaat het samengevoegde stuk per ongeluk weg, dan biedt het paneel "Restore Originals".
3. **Eerlijke lijst van wat niet meedoet, vóór hij begint.** `_skip_reason` (r. 429 tot 446) geeft per mesh een reden in gewone woorden: "linked data", "no faces (edges or points only)", "has Shape Keys", "shares its mesh data with another object". Zijn er overgeslagen meshes, Mirror-modifiers of Armature-modifiers, dan komt eerst een venster "Before Joining" met die lijst (`invoke`, r. 1588 tot 1600, commentaar: "let the user decide instead of acting silently"). De README heeft er een vaste kop voor: "What joins, what stays out".
4. **Lang werk met een balk midden in beeld en Esc.** `_Steps` (r. 1482 tot 1545) draait elke stap als modal met een timer; `_draw_overlay` (r. 1448 tot 1479) tekent midden in het 3D-venster een balk met "Sculpt Join: <stap>", het percentage en "Esc to cancel", in de kleur van het thema van de gebruiker (`_bar_color`, r. 1407). Bij een fout of Esc ruimt hij alle kopieën op ("never leave the bar or the copies behind", r. 1529).
5. **Een rode balk als het niet meer kan, met wat je moet doen.** `_draw_warning` (r. 1433 tot 1446): "topology changed, this join can't be applied" en daaronder "Press Ctrl+Z to undo the remesh (or Cancel Join)".
6. **Klein pakket.** `paths_exclude_pattern` in het manifest houdt beelden, filmpjes en README uit de zip (25,5 KB), terwijl de README op GitHub 7 uitlegbeelden en 3 filmpjes heeft.

## Wat gebruikers zeggen
- 1 review, 5,0, één woord: "Handy" (Apraxas, GEZIEN). Meer is er niet te lezen.

## Wat dit betekent voor ons (het gat)
**Click Joints werkt alleen op de actieve mesh, en een personage bestaat bijna altijd uit meer meshes.**
- Gratis: `Make watertight` maakt een gesloten kopie van alleen `context.active_object` (`producten/blender-gewrichten/click_joints/gesloten.py` r. 83 tot 117). Haar, kleren of een los hoofd gaan niet mee (GEZIEN in de code).
- Pro: `Figure from rig` neemt de actieve mesh en de rig daarvan (`betaald/rig.py` r. 729 tot 733) en zoekt per gewricht alleen in die mesh en zijn eigen delen (r. 774 tot 778). Andere meshes op dezelfde rig doen niet mee (GEZIEN in de code).
- **MPFB, de rig-add-on met 356.067 downloads waar Pro het best op past** (`mpfb.md`), zet ogen, wimpers, wenkbrauwen, tong, tanden, haar en elk kledingstuk als **aparte mesh** op de rig, elk met een eigen Armature-modifier (GEZIEN: `services/humanservice.py` r. 668 tot 670 en 633 tot 640, `services/clothesservice.py` `set_up_rigging` r. 557 `RigService.ensure_armature_modifier`, MPFB 2.0.18 uit de zip van Extensions). Wie een aangeklede MPFB-mens door Figure from rig haalt, krijgt alleen het lichaam gesneden; haar en kleren blijven heel over de gewrichten heen liggen (GOK wat hij precies ziet: geen Blender in deze taak).
- **Voor printen is het makkelijker dan voor Sculpt Join:** wij hoeven niets terug te schrijven. Kopieën van alle meshes op dezelfde rig (of alle geselecteerde) samen in één voxel remesh maakt er één dicht stuk van; dat is wat Make watertight nu al met één mesh doet. Originelen verborgen, zoals nu.
- **Overnemen:** het venster vooraf met wat meedoet en wat niet, met een reden per mesh (punt 3). Niet overnemen: de balk met Esc (punt 4) is pas nodig als Make watertight op zware figuren lang duurt; eerst meten.

Gezet als issue #675 bij Bram.
