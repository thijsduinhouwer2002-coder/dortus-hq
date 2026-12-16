# Click Bind | Superhive (betaald, $14.99)

**CONCEPT voor de hoofdchat.** Alleen de Engelse velden kopiëren. Bron: de gekeurde gratis tekst `organisatie/codex/click-bind/winkel-gratis.md`, omgezet naar betaald. Cijfers uit `producten/bind-to-rig/winkel/meting/avatar-meting.json` (Blender 5.3.0, 16 dec 2026), `producten/bind-to-rig/LEESMIJ.md` en `organisatie/codex/click-bind/testmodellen.md`. Hoofdbeeld: `producten/bind-to-rig/winkel/1-hoofdbeeld-2400x1200.jpg` zegt nog "Free Blender add-on" en moet eerst aangepast (zie `keuring.md`). Keuring: `keuring.md` in deze map.

## Product name

Click Bind | Automatic weights for messy Blender characters

## Price

$14.99 (one-time)

## Short description

“Bone Heat Weighting: failed to find solution” in Blender? Click Bind binds your character to its rig through a temporary voxel mesh, so you can finally pose it.

## Description

“Bone Heat Weighting: failed to find solution for one or more bones”

Your character is modeled, the rig fits, and when you raise the arm bone, nothing moves. Click Bind is for characters that won't bind cleanly to an existing armature, like a VRoid avatar with layered clothing, overlapping surfaces and open edges. Select, press **Bind to rig**, and pose.

### Same character, same rig, different bind

We imported VRoid AvatarSample_D in a T-pose with Blender's glTF importer (bone heuristic set to TEMPERANCE) and removed the original weights. In our Blender 5.3.0 test, Automatic Weights left 25,152 vertices unweighted. Click Bind left none, in 11.9 seconds. The arms moved with the rig and the fingers bent on their own, but the shoe still tore when we bent the leg deeply. A weight on every vertex doesn't guarantee a good pose.

### How it works

Click Bind builds a temporary voxel surface from your selection. Blender calculates automatic weights on that surface. Click Bind smooths the weights and transfers them back to each original mesh, with up to four deform bones per vertex.

**Smooth** controls how much the weights blend across neighboring vertices. **Fine hands** tries a finer surface around detected hands. **Keep left and right apart** reduces some left-to-right weight spill. An arm can still pull the torso along with it, and clothing can follow the wrong bone.

### Try it

Save a separate copy first. Existing weights for deform bones will be replaced. Click Bind changes nothing and tells you why if a selected object shares mesh data, has a Mirror modifier or has a locked vertex group for a deform bone.

In Object Mode, select the meshes and their armature. Choose **Object → Parent → Click Bind: bind to rig** or **Sidebar → Click Bind → Bind to rig**.

Check the report for unused bones and unweighted vertices. Try a shoulder lift and a deep knee bend before animating. If Blender already binds your clean mesh well, use that result. Our tests on clean meshes showed no improvement.

### FAQ

**Will it work on my model?**
It is made for anime-style characters like VRoid avatars. On three VRoid sample avatars where Blender's Automatic Weights failed and left thousands of vertices without weight, Click Bind weighted every vertex and the raised arm and bent knee followed the rig. Check skirts, shoes and shoulders; you may still need some weight painting. It is not made for low-poly characters built from separate rigid pieces, like KayKit kits: hands near the head stretch and coats bend at the knee. Scanned statues are not a fit either. We have not tested Mixamo, Meshy or Tripo characters. You need a rig that already fits the character.

**Which Blender versions?**
Blender 4.2 and newer. We tested it on 4.2 LTS, 4.3 and 5.3.

**What if it doesn't work?**
The report tells you how many vertices still have no weight and which bones got nothing. If the result is not usable for your character, message us through Superhive within 30 days and we will approve a full refund.

### Refund

If the result is not usable for your character, message us through Superhive within 30 days and we will approve a full refund.

### Contents

Click Bind 0.1.0 as a Blender extension ZIP (GPL-3.0). The add-on interface is in English.

**Image credits:** VRoid AvatarSample_D (CC0, VRoid Project). CesiumMan by Cesium, from the Khronos glTF Sample Models, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Suggested tags

Blender, rigging, skinning, automatic weights, bone heat weighting, armature, weight painting, VRoid
