# V1b: artikel voor CGDive, tweede versie (23 dec 2026)
CONCEPT. Nog keuren, en pas insturen na de Blender-proef `v1b-gratisstappen-test.py`. Niets verstuurd.

<!-- artikel-begin -->
# Bone Heat Weighting failed: what to try first

*Disclosure: this article is by the maker of Click Bind, a paid add-on covered near the end. The free steps come first, and they don't need it.*

You parent a character to its armature with Automatic Weights, and Blender says: "Bone Heat Weighting: failed to find solution for one or more bones". You move a bone and the mesh stays put.

No error message? Then check the basics first: select the mesh before the armature, test in Pose Mode, and make sure Deform is on for your bones.

## Why it happens

Automatic Weights treats bones as heat sources and spreads that heat across the mesh. A vertex takes heat from its nearest bone only if no other surface blocks the straight line between them.

Think of a button floating in front of a shirt. The chest surface sits between the button and the spine, so the button gets no heat of its own. If it isn't connected to anything that does, the calculation can fail. When it fails, it fails for the whole object, not just for the button.

So the question to ask is: which loose piece can't see a bone?

## Free things to try first

Work on a copy, and try them in this order.

**1. Merge doubles.** In Edit Mode, select all and use Mesh > Merge > By Distance. Points that share a spot but aren't connected cut a surface into separate pieces. Merging joins them again.

**2. Split the loose parts and bind them all.**

- In Edit Mode, select all and press P > By Loose Parts. Do this after step 1, or the mesh may fall apart into many small pieces.
- In Object Mode, select all the parts, then the armature, and press Ctrl+P > With Automatic Weights.

Blender now calculates each part on its own, so the shirt no longer blocks the button. You can join the parts again with Ctrl+J, and the vertex groups stay. Watch small hard parts: a button bound this way can bend a little, so you may want to give it one bone at full weight.

If the error still shows up, bind the parts one by one to find the culprit.

**3. Use a voxel copy as a weight donor.** This takes longer, but it suits characters with many layers.

- In Object Mode, duplicate the character's meshes (not the armature) and join the copies with Ctrl+J. Apply the scale of the copy with Ctrl+A > Scale, because Voxel Size is measured in the object's own units.
- In Object Data properties > Remesh, choose Voxel and lower Voxel Size. The default of 0.1 m is too coarse for fingers. Try about 0.01 m on a human-sized character, then click Voxel Remesh.
- In Edit Mode, delete loose pieces that have no bone in them, such as closed shells left inside the body. They can trigger the same error.
- Select the copy, then the armature, and press Ctrl+P > With Automatic Weights.
- Select the original meshes, then the armature, and press Ctrl+P > With Empty Groups.
- For each original mesh: select the copy, then the original, enter Weight Paint Mode and run Weights > Transfer Weights. In the Adjust Last Operation panel, set Source Layers Selection to By Name, then Destination Layers Matching to All Layers, and Vertex Mapping to Nearest Face Interpolated. The first two look swapped, but that is how this menu entry works.
- Hide or delete the copy.

If this gives you good weights, you don't need an add-on.

## Two common tips that may not help

**Recalculate normals (Shift+N).** Worth doing, because Blender uses normals when it picks the nearest bone. But it doesn't connect a loose piece to anything.

**Apply scale.** Good practice, and you need it for the voxel step. But Automatic Weights already works in world space, so it may not clear this error.

## Add-ons that tackle the same problem

CGDive's directory lists ten tools under [Automatic Skinning](https://addons.cgdive.com/sub-categories/weight-paint). A few to know:

- **[Voxel Heat Diffuse Skinning](https://addons.cgdive.com/tools/voxel-heat-diffuse-skinning)** (paid). A long-standing CGDive recommendation. The review praises it on overlapping meshes, and notes that fingers and mouths can fuse. A newer mode mixes in standard automatic weights for those areas.
- **[Adaptive Auto Skinning](https://addons.cgdive.com/tools/adaptive-auto-skinning)** (paid). Runs on the GPU. In CGDive's tests it was much faster, and it handled fingers well with default settings. CGDive currently leans towards this one if you own neither and don't specialize in Rigify.
- **[SkinReady](https://addons.cgdive.com/tools/skinready)** (free and paid). Also uses a voxel version of the character. The free Lite version handles up to 15,000 vertices per run.
- **[Robust Weight Transfer](https://addons.cgdive.com/tools/robust-weight-transfer)** (free). It copies weights from a mesh that already has good ones, so it can replace the last part of step 3.

We have not compared Click Bind with any of them.

## Where Click Bind fits

Click Bind automates the idea behind step 3. It adds a finer surface around each hand it finds and reports what still has no weight.

**It may help** with layered, anime-style characters such as VRoid avatars, if you already have a rig that fits.

**Skip it** if Automatic Weights or one of the free steps already works. On our clean test models it did no better than Automatic Weights. It doesn't build a rig, and it isn't meant for scanned statues.

### Quick start (version 0.2.3, Blender 4.2 or newer)

1. **Install.** Go to Edit > Preferences > Get Extensions, open the menu at the top right and choose Install from Disk. Pick the zip without unpacking it.
2. **Select.** Save a copy of your file. In Object Mode, select your meshes and the armature.
3. **Check.** Press N and open the Click Bind tab. Leave Separate parts on Auto.
4. **Bind.** Click Bind to rig. This replaces existing weights for deform bones. It leaves out helper bones such as IK targets and lists some of them in the report.
5. **Read and pose.** The report counts vertices without weight, names bones that got nothing (up to four) and warns if a raised arm or bent knee stretches the mesh far. Test an arm and a knee yourself. Ctrl+Z undoes the bind.

It refuses, and tells you why, if a mesh shares its data with another object, has a Mirror modifier, or has a locked vertex group for a deform bone.

### What we measured

We imported a VRoid sample avatar into Blender 5.3 with the glTF importer, with Bone Dir set to Temperance, and removed its weights. Automatic Weights left most of the vertices without weights. Click Bind gave all 25,152 a weight, and the arms and fingers followed the rig.

These are our own tests. We also tried five characters with a Mixamo skeleton: two followed the rig, two needed touch-ups on small parts, and on one a jacket flap still stretched a little.

### Limits

A weight on every vertex doesn't guarantee a good pose. The avatar's shoe still tore in a deep knee bend. The import setting matters too. With the importer's default Bone Dir, two of our three VRoid samples still got a weight on every vertex, but Click Bind warned about stretching around the knees.

An arm can pull the torso along, and clothing can follow the wrong bone. Check shoulders, fingers, skirts and shoes, and expect some weight painting. That advice holds for every method on this page.

Click Bind costs $14.99 before tax: https://duinhouwer8.gumroad.com/l/clickbind?utm_source=cgdive-article
<!-- artikel-eind -->

## Verwerkt
- Moet 1 (alternatieven), 2 (voxelstap), 3 (Temperance en knieën), 4 (rapport), 5 (meetlink) en beide kan-punten. De voxelstap is nu stap 3.
- Besluit Thijs 06:38: geen zin over hoe Click Bind of de tekst gemaakt is, en ook niet het tegendeel. De maker staat er wel bij.
- **Keurpunt 2 had de velden bij Transfer Weights omgewisseld.** Via het menu in Weight Paint is het Source = By Name en Destination = All Layers (GEZIEN: handleiding 5.3 en `object_data_transfer.cc`, 4.5 en main).
- Voorbeeld met het oog in het hoofd vervangen door een knoop: een oog in een dicht hoofd wordt volgens de broncode niet geblokkeerd, want achterkanten tellen niet mee.
- Alternatieven GEZIEN met curl op addons.cgdive.com, 23 dec. De 15.000 punten van SkinReady Lite staan in de README van de maker.

## Hangt af van de proef (nu alleen broncode, niet in Blender gezien)
| Zin | Kijk naar | Als het tegenvalt |
|---|---|---|
| Stap 1 maakt de stukken weer vast | B, Merge by Distance | stap 1 afzwakken |
| Stap 2 alle delen binden; groepen blijven na Ctrl+J | A, ALLE delen en Ctrl+J | stap 2 weg, en ook antwoord 1 in `m1-bindvragers-2312.md` niet plaatsen |
| 0,01 m, stukken weghalen | A en D, voxelkopie | maat of zin aanpassen; mislukt alles, dan stap 3 weg |
| Normalen en schaal helpen vaak niet | A en C | "Two common tips" herschrijven |

Vingers zitten niet in het proefmodel: 0,01 m voor vingers blijft een GOK tot de VRoid-proef.

## Beelden
1. `renders/bind-voor.png` en `bind-na.png` (geen logo), bij "What we measured": "The same VRoid sample avatar and rig, bound with Automatic Weights and with Click Bind. 3D render."
2. `winkel/bind-4-handen-en-1920x1080.jpg`, bij "Where Click Bind fits": "Fingers bent in Pose Mode after binding with Fine hands on. 3D render."
3. `winkel/bind-5-grenzen-en-1920x1080.jpg`, bij "Limits": "Left: the shoe and knee deform in a deep knee bend. Right: on a clean mesh, Automatic Weights and Click Bind both work. CesiumMan by Cesium, CC BY 4.0. 3D render."

Map: `C:/Users/thijs/Projects/dortus-uitgaven/winkelset-2212/gumroad-rest/`.
