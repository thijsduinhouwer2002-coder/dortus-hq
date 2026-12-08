# Voorleestekst lange video "VRoid avatar to poseable 3D print" (#1075), voor ElevenLabs "Max"

Regisseur, versie 1, ma 7 dec 2026 (Click Joints Pro 1.2.16, zip uit commit 8facd57, GELIJK aan de geteste zip). Hoofdchat: lees deze zinnen in deze volgorde voor, één opname, gewone pauze tussen de zinnen (±0,4 s), en zet hem als `commercie/filmpjes/regisseur-71/lang-elevenlabs.mp3`. Rustig en uitleggend, geen reclamestem: dit is een zoekvideo. Lengte met stem: GOK 4:45 tot 5:30, de opname wacht bij elke klik op zijn zin, dus het beeld rekt mee tot 5 minuten of meer.

KLAAR VOOR DE STEM (ma 7 dec 22:51): volledige proefopname 21 en 22 met precies deze stappen, echte kliks, vangnet alleen een tweede klik op Bones & Skin (GEZIEN, film-opname22.json). Graag inspreken.

## Zinnen (Engels, letterlijk zo voorlezen)

**0:00 Your avatar as a figure**
1. Can your VRoid avatar become a figure you can print and pose?
2. In this video I take a VRoid avatar from the VRM file all the way to printable parts with joints, step by step, in Blender.
3. I'm using Click Joints Pro, an add-on for Blender, and a free VRoid sample avatar from opengameart, licensed CC0.
4. Here's the plan: import the avatar, scale it, print a fit test, place the joints, check how far each joint bends, and export.

**Import your VRM**
5. A VRM file is a glTF file inside, so Blender's own glTF importer can open it.
6. First rename the file from dot VRM to dot GLB: the import window only shows GLB and glTF files.
7. In Blender, go to File, Import, glTF 2.0.
8. Pick your file. Before you import, open Bones and Skin, and set Bone Dir to Temperance.
9. That way every bone points the right way, toward the next bone.
10. Click Import.

**Scale it to about 30 cm**
11. A VRoid avatar comes in at life size, about one and a half meters tall.
12. Everything you imported is still selected. Press S, type 0.2, and press Enter. Then press Control A and pick All Transforms.
13. Now she's a little over 30 centimeters tall.
14. That size matters: thin anime arms need room for a hinge. At 20 centimeters, the elbows of this avatar are too thin.

**Before the joints: the fit test strip**
15. Press N and open the Click Joints tab.
16. Joints only work if they fit your printer, so there's a fit test strip.
17. Click Fit test: hinge. You get a small strip with five hinges, from 0.10 to 0.30 millimeters clearance, each with its number on top.
18. Print the Fit test strip first: every printer is different.
19. The number that moves smoothly and still holds its pose is your clearance. Set it here, under Clearance. Then hide the strip with the eye icon, so it's out of the way.

**Make it watertight**
20. Now click the body of the avatar.
21. The panel sees the face and the hair on the same rig, and joins them into one.
22. Click Check mesh. A VRoid avatar is not watertight, so the button changes to Make watertight. Click it.
23. You get one closed copy of the whole character. Your original is kept, hidden.
24. One honest note: thin clothing, like this skirt, has no thickness, so it's left out, and Pro tells you so.

**Figure from rig**
25. Now the main button: Figure from rig.
26. Pro reads the VRoid bone names and places a joint on each main bone: hinges at the elbows, knees and hips, and ball joints at the shoulders.
27. It takes a little while.
28. Done: 8 joints, in 9 parts. The warning is about the thin skirt and frills I mentioned: those bits are left out.
29. The list shows every joint, what kind it is, and how far it bends.
30. A joint that doesn't fit is skipped, and Pro tells you why. Here it's the neck: Pro finds no clean spot for a ball, because the neck is short or sits inside the head. You can place that one by hand.

**How far every joint bends**
31. Click a part to see its joint. This is the left knee, a hinge. The grey arc shows how far it bends.
32. Drag Bend, and the lower leg moves. It stops at 135 degrees, like a real knee.
33. Go past the stop and it turns red: there the parts would hit each other.
34. The hips are hinges from 0 to 60 degrees, so the legs can swing forward.
35. The elbows are hinges from 0 to 135 degrees, and the shoulders are balls that turn 20 degrees in every direction.
36. Exploded view is on from the start: it pulls each part a little apart, so you can see every joint. Click it off to see the figure closed, and on again.

**Export**
37. Last step: click Export STL.
38. Every part becomes its own STL file, in millimeters. Prefer 3MF? Switch the format first.

**Where to get it**
39. Click Joints Pro is 19 dollars, once, with all Pro 1 updates included. It works in Blender 4.2 and newer.
40. No Blender? Send us a VRM of an avatar you made yourself, and we make the kit for you, for 29 dollars. You get the files: we don't print or ship.
41. Both links are in the description. Every avatar is different, and Pro always tells you why a joint was skipped.

## Bron per zin
| Zin | Bron |
|---|---|
| 3 | AvatarSample_D, CC0, https://opengameart.org/sites/default/files/avatarsample_d_0.zip (issue #1075: zo noemen, nooit "the sample avatar from VRoid Studio") |
| 5 | VRM is gebouwd op glTF 2.0 (formaat van VRoid; de .vrm laadt in Blender met import_scene.gltf, GEZIEN in deze run) |
| 6, 8, 9 | live dortus.com/avatar/ (curl 7 dec): "rename .vrm to .glb first: the import window only shows .glb and .gltf", "Bone Dir set to Temperance, so the bones point the right way" |
| 11, 13 | GEZIEN in deze run: Body na import 1,598 m hoog; na S 0.2 noemt Pro 319,6 mm |
| 14 | `producten/blender-gewrichten/proeven/vroid-avatarsample-d.md`: op 200 mm ellebogen "Too thin here for a hinge" (arm ±3 mm) |
| 17 | `click_joints/betaald/testkaart.py`: "five joints from 0.10 to 0.30 mm clearance, each with its number on top"; knop "Fit test: hinge" |
| 18 | vaste zin (opdracht Regisseur) |
| 19 | paneel stap 2: "Clearance (mm)" |
| 21 | paneel stap 1: "+ 2 parts on this rig, joined into one" (Body, Face, Hair001; GEZIEN in deze run) |
| 22, 23 | `gesloten.py`: Check mesh, "Make watertight", "The original is kept, hidden" |
| 24, 28 (eind) | live pagina: "Thin clothing such as a skirt is lost when the mesh is made watertight"; melding na Figure from rig "loose bits thinner than the voxel left out (a thin skirt or frill ...)" (GEZIEN in deze run) |
| 26 | live pagina: "hinges at the elbows, knees and hips ... ball joints at the shoulders"; "Pro reads the VRoid bone names" |
| 12, 28, 30, 35 | proef deze run (GEZIEN, Blender 5.3.0 zonder venster, Pro-zip 1.2.16): import Temperance, S 0.2 en toepassen, Make watertight, Figure from rig: "8 joints. 719 loose bits thinner than the voxel left out ... Skipped: Neck (the cut lost part of the model here, place it by hand)", 9 delen; lijst: ellebogen en knieën Hinge 0–135°, schouders Ball ±20°, heupen Hinge 0–60°. Zonder toepassen van de schaal: 6 gewrichten (rechterknie weg), dus Ctrl A hoort erbij. Draaien hoeft niet. |
| 31, 32, 33 | opname 22 (GEZIEN): linkerknie Hinge 0–135°, Bend loopt zichtbaar op, stopt op 134,7, daarna rood met "+2° past limit" tot "+12° past limit"; grijze boog = Show bend range ("protractor", `eigenschappen.py`) |
| 34 | live pagina: "the hips get a hinge too, from 0 to 60 degrees" |
| 36 | `eigenschappen.py` (1.2.16): Exploded view `default=True`, "Show part B a little apart along the joint axis"; GEZIEN op14: knop stond al blauw |
| 37, 38 | paneel stap 3: Export STL of 3MF; `exporteer.py`: "every visible joint part as an STL or 3MF file in millimeters" |
| 39 | live pagina: "$19 once, all Pro 1.x updates included"; plakkaart 1.2.16: "Blender 4.2 or newer" |
| 40 | live pagina: "No Blender? We make the kit for you ($29), from an avatar you made yourself in VRoid Studio"; regisseur-69 (live kitpagina): "We don't print or ship anything: you get the files" |

| 19 (eind), 30 | GEZIEN opname 10 en 12 (ma 7 dec, Blender met venster): oogje van de collectie Fit test in de outliner; Pro zegt "Skipped: Neck (no clean spot for a neck ball (the neck is short or sits inside the head), place it by hand)", 734 losse stukjes. Zonder venster gaf hij eerder een andere reden; de film volgt wat in beeld staat. |
