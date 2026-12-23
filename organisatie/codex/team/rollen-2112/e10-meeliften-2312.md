# E10 · Meeliften: in welk bestaand programma passen wij? · wo 23 dec 2026, 23:35 NL
**Uitslag: begin bij MPFB (MakeHuman voor Blender).** Bijna een half miljoen downloads, en eergisteren stuurde een buitenstaander daar een pagina over zijn eigen hulpmiddel in: een dag later stond die live, mét nieuwsbericht. Click Bind in Auto-Rig Pro: niet doen.
Niets verstuurd, geen productcode gewijzigd. GEZIEN = 23 dec met curl of in hun broncode. De telling van E1 was nog niet klaar.

| Kandidaat | Bereik | Hoe zij met anderen werken | Koppeling en werk | Oordeel |
|---|---|---|---|---|
| **1 MPFB** | "approaching half a million downloads", 8e extensie ([19 dec](http://static.makehumancommunity.org/news/2026-12-19-anniversary.html), DERDEN) | Rubriek [Related Systems](http://static.makehumancommunity.org/relatedsystems/unity/index.html): pagina van een buitenstaander ingestuurd 21 dec, erin 22 dec; ook de betaalde licentie staat erbij (GEZIEN) | Eén pagina plus voorbeeldscript. Klein | **eerst** |
| **2 VRM Add-on** | 112.862 downloads op GitHub sinds mei 2025, updates tellen mee (GEZIEN) | [Haakje voor add-ons van anderen](https://github.com/saturday06/VRM-Addon-for-Blender/pull/1285) sinds 4.6.0, na een verzoek van buiten. Staat nog niet in hun handleiding (GEZIEN) | Handleidingpagina voor hen; bij ons het haakje. Middel | tweede |
| **3 Auto-Rig Pro** | 73.000+ verkocht, $50 ([Addon Radar](https://addonradar.com/addon/auto-rig-pro/), DERDEN) | [Handleiding](https://www.lucky3d.fr/auto-rig-pro/doc/auto_rig.html#compatibility-with-other-addons) noemt Rig UI en Cascadeur, en twee skin-add-ons, bijna allemaal met partnerlink (GEZIEN) | Eén regel tekst. Wij lezen hun botnamen: 9 van 9 (GEZIEN, alleen namen). Klein | derde |
| MMD Tools | 606.792 downloads sinds 2021 (GEZIEN) | Heeft "Recommended Add-ons", maar door een eigen lid toegevoegd en voor animatie | Eén regel; botnamen 9 van 9 | nee: hun gids sluit werk buiten MMD uit; rechten per model niet nagekeken |
| CC/iC Blender Tools | geen teller; 529 sterren (GEZIEN) | Forum en GitHub | Botnamen 9 van 9 | later: rechten voor printen niet nagekeken |
| CharMorph | 33.661 downloads, laatste uitgave maart 2025 (GEZIEN) | Discord | Klein | nee, te stil |
| KayKit (gratis modellen) | 303 beoordelingen op [itch](https://kaylousberg.itch.io/kaykit-adventurers) (GEZIEN) | CC0 | Toestemming niet nodig | nee: publiek maakt spellen |
| Meshy, VRoid Hub | niet gevonden | Meshy heeft een [knop naar Bambu Studio](https://www.meshy.ai/integrations/bambu-studio); VRoid Hub heeft een [API](https://developer.vroid.com/en/api) (beide via zoekresultaat) | Eigen webdienst nodig. Groot | nee, nu niet |

**Waarom Click Bind niet in Auto-Rig Pro:** daar zitten al vier manieren om te binden in, twee van anderen (GEZIEN). Onze eigen meting zei STOPPEN (`m27-uitslag-2312.md`). Dat de plek in Auto-Rig Pro de 1.300 verkopen gaf, is niet gemeten.

## Wat zij eraan hebben, hoe je ze bereikt, regels
- **MPFB:** figuren zijn CC0, dus printen en verkopen mag. Weg: pull request op [de site](https://github.com/makehumancommunity/makehuman-static-website); "always the need for new tutorials". **Let op:** zij volgen het [AI-beleid van Blender](https://github.com/makehumancommunity/makehuman-static-website/blob/master/content/MPFB/FAQ/ai_stance.md) voor bijdragen. Die beleidspagina sluit onze agents uit, dus niet gelezen. Iemand moet hem zelf lezen vóór wij tekst of code insturen; vraagt hij om melding, dan is dat aan Thijs.
- **VRM Add-on:** krijgt de ontbrekende uitleg van het haakje. Weg: issue op GitHub. Hun README zegt dat "pull requests, and contributions are welcome". Er staat nergens een lijst met andere add-ons, dus dit levert eerder goodwill dan kliks op.
- **Auto-Rig Pro:** krijgt 40% via het bestaande partnerprogramma. Weg: contact op hun supportpagina; kopers gaan voor. Geen regels over samenwerking gevonden.

## Voorstellen (concept, niet versturen, eerst keuren)
**1. MPFB, issue of pull request**
> Add a "3D printing" page under Related Systems? Hi, I'm Thijs. I make Click Joints, a free, GPL Blender extension that cuts a character into printable parts with ball joints. MPFB fits it well: the output is CC0, the bone names are predictable, and clothes sit on the same rig. The page would show one route: make a character, create an export copy, scale it, make it watertight, place an elbow joint, export STL. It would also say what goes wrong: shoulders and hips often have too little room. There is a paid Pro version too. I can mention it in one sentence or leave it out, whichever you prefer. Would this be welcome? Thijs, Dortus

**2. VRM Add-on, issue**
> Docs: a page for the VRM 1.0 import and export hooks? Hi, I'm Thijs, maker of Click Joints, a Blender add-on for poseable 3D printed figures. The third-party hooks from 4.6.0 look very useful, but I only found them in the examples folder and in PR #1285. I'd be happy to write a short docs page in English, with your two examples and nothing about my add-on. I'd like to use the import hook myself, to read the humanoid bones and show the model's modification and commercial-use settings before someone cuts it. Is the hook signature stable enough to document now? Thijs, Dortus

**3. Auto-Rig Pro, bericht**
> Hi, I'm Thijs, maker of Click Joints Pro, a Blender add-on that uses a character's rig to cut it into parts with ball joints and hinges for a poseable 3D print. It recognises Auto-Rig Pro's deform bone names. Would it fit under "Compatibility with other Addons" in your docs? I can send one line of text and an example made with your rig. If you use affiliate links, ours pays 40% of each Pro sale through Gumroad. Results vary by model, and I'd say so in the text. Thijs, Dortus

## Schets voor nummer 1 (gratis versie; niet gedraaid in Blender, alleen op schrijffouten nagekeken)
Komt na hun voorbeeld 03, waar `dynamic_import`, `basemesh` en `rig` al bestaan. Bewust één elleboog: alles tegelijk is Pro.
```python
import bpy
from mathutils import Vector
Export = dynamic_import("mpfb.services.exportservice", "ExportService")
Objects = dynamic_import("mpfb.services.objectservice", "ObjectService")
copy = Export.create_character_copy(rig, name_suffix="_print")  # original stays untouched
body = Objects.find_object_of_type_amongst_nearest_relatives(copy, "Basemesh")
Export.bake_modifiers_remove_helpers(body, bake_masks=True, bake_subdiv=True)
bpy.context.view_layer.update()
height = max((body.matrix_world @ Vector(c)).z for c in body.bound_box) - min((body.matrix_world @ Vector(c)).z for c in body.bound_box)
copy.scale *= 0.25 / (height * bpy.context.scene.unit_settings.scale_length)  # 250 mm tall
bpy.context.view_layer.update()
bpy.context.view_layer.objects.active = body
bpy.ops.click_joints.maak_gesloten()  # Make watertight, takes clothes on the same rig along
bone, cursor = copy.pose.bones["lowerarm01.L"], bpy.context.scene.cursor
cursor.location = copy.matrix_world @ bone.head
cursor.rotation_mode = "QUATERNION"
cursor.rotation_quaternion = (copy.matrix_world.to_3x3() @ (bone.tail - bone.head)).to_track_quat("Z", "Y")
bpy.context.scene.click_joints.as_bron = "CURSOR"
bpy.ops.click_joints.plaats()  # Place joint
```
**Vóór insturen:** dit draaien in Blender 5.3 met een aangekleed figuur. Slaagt als beide delen dicht zijn en de ring groen is. Eerdere proeven op MakeHuman-mensen met Pro gaven 4 tot 9 van de 9 gewrichten (`KAART.md`, `taken.md`, `geplaatst.md`), dus niet meer beloven dan de elleboog.
**Meten:** `utm_source=makehuman`. Stop als er 14 dagen na plaatsing minder dan 20 bezoeken zijn (grens is een GOK).
