# Voorleestekst lange YouTube-tutorial "VRoid avatar to a poseable 3D print figure in Blender (free add-on + Pro)"

Agent yt-lang, vr 11 dec 2026, opdracht hoofdchat. Stem Kokoro (am_michael, Apache 2.0, besluit Thijs 8 dec 18:23). Gratis Click Joints 0.1.9 (main) en Click Joints Pro 1.2.21 (commit f397134c, `pro-zip-vast.sh`, GELIJK). Zin 14 tot 47 zijn zin 5 tot 38 van regisseur-71 (gekeurd 9 dec), bijgewerkt waar Pro 1.2.21 anders is of waar een getal niet zeker is. tijden_lang.py leest de zinnen hieronder; de opname (lang.py) wacht bij elke stap op zijn zin.

## Zinnen (Engels)

**0:00 Your character, as a figure on your desk**
1. What if your own character stood on your desk, as a figure you can pose?
2. In this video we turn a VRoid avatar into a poseable figure for your 3D printer, in Blender. No Blender experience needed.
3. First the free Click Joints add-on, with one ball joint. Then Click Joints Pro, which places every joint for you.
4. The avatar is a free VRoid sample avatar from opengameart, licensed CC0.

**Free: your first ball joint**
5. Get the free Click Joints inside Blender: Edit, Preferences, Get Extensions, search for joints, and click Install.
6. Then press N, and open the Click Joints tab.
7. No model of your own yet? Click Load sample character.
8. Hold Shift and right-click on a knee. That puts the 3D cursor there.
9. Now click Place joint.
10. Click Joints cuts the leg at the cursor, with a ball on one part and a socket in the other.
11. The color shows the fit: green is a good fit, orange is tight, and red is too thin.
12. That's the free version: one ball joint at a time, wherever you click.

**Pro: import your VRoid avatar**
13. For a whole figure, Click Joints Pro reads the rig of your character and places all the joints at once.
14. A VRM file is a glTF file inside, so Blender's own glTF importer can open it.
15. First rename the file from dot VRM to dot GLB: the import window only shows GLB and glTF files.
16. In Blender, go to File, Import, glTF 2.0.
17. Pick your file. Before you import, open Bones and Skin, and set Bone Dir to Temperance.
18. That way every bone points the right way, toward the next bone.
19. Click Import.

**Scale it to about 30 cm**
20. A VRoid avatar comes in at life size, about one and a half meters tall.
21. Everything you imported is still selected. Press S, type 0.2, and press Enter. Then press Control A and pick All Transforms.
22. Now she's a little over 30 centimeters tall.
23. That size matters: thin anime arms need room for a hinge, so make your figure about 30 centimeters tall.

**Before the joints: the fit test strip**
24. Press N again and open the Click Joints tab.
25. Joints only work if they fit your printer, so Pro makes a fit test strip.
26. Click Fit test: hinge. You get a small strip with five hinges, from 0.10 to 0.30 millimeters clearance, each with its number on top.
27. Print the fit test strip first: every printer is different.
28. The number that moves smoothly and still holds its pose is your clearance. Set it here, under Clearance. Then hide the strip with the eye icon, so it's out of the way.

**Make it watertight**
29. Now click the body of the avatar.
30. The panel sees the face and the hair on the same rig, and joins them into one.
31. Click Check mesh. A VRoid avatar is not watertight, so the button changes to Make watertight. Click it.
32. You get one closed copy of the whole character. Your original is kept, hidden.
33. One honest note: clothing with no thickness, like a thin frill, can't be printed, so Pro leaves it out and tells you so.

**Figure from rig**
34. Now the main button: Figure from rig.
35. Pro reads the VRoid bone names and places a joint on each main bone: hinges at the elbows and knees, and on a VRoid avatar at the hips too, and ball joints at the shoulders and the neck.
36. It takes a little while.
37. Done. Your avatar is now a set of parts, with a joint between them.
38. The list shows every joint, what kind it is, and how far it bends.
39. If a joint doesn't fit, Pro skips it and tells you why, so you can place that one by hand.

**How far every joint bends**
40. Click a part to see its joint. This is the left knee, a hinge. The grey arc shows how far it bends.
41. Drag Bend, and the lower leg moves. It stops at the end of its range, like a real knee.
42. Go past the stop and it turns red: there the parts would hit each other.
43. The hip hinges swing the legs forward, for a standing or walking pose.
44. The elbows bend like the knees, and the shoulders are ball joints that turn in every direction.
45. Exploded view is on from the start: it pulls each part a little apart, so you can see every joint. Click it off to see the figure closed, and on again.

**Export**
46. Last step: click Export STL.
47. Every part becomes its own STL file, in millimeters. Prefer 3MF? Switch the format first.

**Where to get it**
48. The free Click Joints is on Blender Extensions, for Blender 4.2 and newer.
49. Click Joints Pro is 19 dollars for your own figures, or 49 for Studio, with a commercial license. Pro works in Blender 4.5 and newer.
50. Not sure it works on your character? Email us your model, and we'll show you Pro on it, for free.
51. Every character is different, and Pro always tells you why a joint was skipped. The links are in the description.

## Bron per zin
| Zin | Bron |
|---|---|
| 2 | "No Blender experience needed" mag (CLAUDE.md, masterplan); "for your 3D printer": er staat nergens dat wij printten of dat het klikt |
| 4 | AvatarSample_D, CC0, https://opengameart.org/content/vroid-studio-cc0-models (regisseur-71: "License(s): CC0") |
| 5 | live dortus.com/click-joints/ (curl 11 dec): "open Edit, Preferences, Get Extensions, search for joints and press Install" |
| 7, 8, 9 | `click_joints/voorbeeld.py` (knop "Load sample character") en `paneel.py` 0.1.9 ("Next: Shift + right click on a knee, then click Place joint below.") |
| 10 | docs: "Place joint ... Cuts the mesh at the 3D cursor"; Ball "turns in every direction" |
| 11 | `passing.py` fit_tekst: Good fit (groen), Tight (oranje), Too thin (rood) |
| 12 | gratis heeft alleen Ball en Pin per klik; scharnieren en Figure from rig alleen in Pro (docs "Hinges PRO") |
| 13 | live pagina: "Pro does the whole figure in one click" |
| 14 tot 22, 24 tot 32, 34, 36, 38, 40, 42, 45 tot 47 | regisseur-71/voorlees.md (bron per zin daar), gekeurd 9 dec |
| 23 | live pagina: "works best on figures of about 200 mm or taller"; VRoid getest op 300 mm (eerlijkheid #14) |
| 33 | eerlijkheid-2 (BOOTH): losse dunne rokdelen gaan uit de printfiguur; Pro meldt "loose bits ... left out" |
| 35, 43 | eerlijkheid #25 en BOOTH-tekst: VRoid-heup is een scharnier dat het been naar voren zwaait (staan, lopen); schouders en nek Ball |
| 37, 39 | bewust zonder getal: de opname laat Pro's eigen telling en melding zien (VRoid 9 van 9 op 300 mm sinds 1.2.15, eerlijkheid #14; de film van 1.2.16 gaf 8) |
| 41 | geen vast getal: de stop komt uit Pro, de film toont hem |
| 44 | schouders Ball (regisseur-71: ±20 graden in elke richting) |
| 48 | live pagina: "free on Blender Extensions and works in Blender 4.2 or newer" |
| 49 | live pagina: "Personal license $19 for your own figures; Studio $49 with a commercial licence", "in Blender 4.5 or newer" |
| 50 | live blok #pro-demo: "Send us your character. We'll show you Pro on it", free |
