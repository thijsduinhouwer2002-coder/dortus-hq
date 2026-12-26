# X66 en X71 · Vier Shorts uit de films VRM naar STL en Hold Hands · vr 25 dec 2026 · CONCEPT, niets geplaatst

Films: `C:/Users/thijs/dortus-lokaal/films-2512/`: `short-2-v2.mp4` en `short-3-v2.mp4` (goedgekeurd door X68); `short-1-v3.mp4` en `short-4-v2.mp4` (X71, verbeterd en goedgekeurd door X73, zie `keuring-x73.md`); `short-1.mp4` en `short-4.mp4` zijn afgewezen, `short-1-v2.mp4` is vervangen (1080x1920, geen muziek, geen merknaam). Contactbladen: `blad-1.jpg` tot `blad-3.jpg` in deze map (elke halve seconde). Van X73: `blad-1-v3.jpg` en `blad-4-v2.jpg`; opnieuw maken: eerst `patch --binary -p1 < x73-shots.patch` op een kopie van deze map, dan `python x71.py stem <werkmap>` en `python x71.py maak <werkmap> 1 4`. Short 2 en 3 opnieuw maken: `python stem.py <werkmap>` en `python maak.py <werkmap> <lange film>`.

**Bij 1, 2 en 3:** gerelateerde video = de lange film "VRM to STL: Make Your VRoid Avatar 3D Printable in Blender (Free)" (nummer volgt, dus eerst de lange film openbaar). Niet voor kinderen. Links onder een Short zijn niet klikbaar; de gerelateerde video is de echte route. Gewijzigde inhoud: computerstem, antwoord aan de hoofdchat.
**Vóór plaatsen:** de drie bronnen staan in `meters/bronnen.py` (GEZIEN 25 dec, X68). Tekst van 2 en 3 gekeurd door X68, zie `keuring-x68.md`. Volgorde en dagen: `keuring-x73.md`.

## Short 1 · jurk · `short-1-v3.mp4` (28 s, X71 en X73)
Titel: `Why does my avatar's dress fall apart? (3D print fix)`
```
An avatar's dress is often a flat sheet with no thickness, so it breaks up when you turn the model into one solid mesh. Give it thickness first with the Solidify modifier.

Select the body, press Tab, A, P and pick By Material. Press Tab again and click the dress in the list.

The numbers here: Solidify on Simple, 1.5 mm, for a figure 30 cm tall. At 15 cm, about 1 mm is a good start. Before you add it: merge the split seams (Tab, A, M, By Distance), set your scene to millimeters and apply the scale.
After it: select all the meshes, then Object, Convert, Mesh, join with Ctrl+J, and Voxel Remesh at 0.5 mm with Volume off.
The hair needs thickness too: Simple, 1 mm, Offset 1.

All steps in text: https://dortus.com/avatar/gids/vrm-to-stl/?utm_source=yt-short-vrm-1&utm_medium=short&utm_campaign=vrm-stl

The gray figures are 3D renders, not photos of a print. Avatar: AvatarSample_G (CC0) from OpenGameArt.
#vroid #3dprinting #blender
```
Tags: `vroid 3d print, vrm to stl, blender solidify, 3d print avatar, blender 3d print thin walls, vroid to stl, blender voxel remesh, 3d print vtuber`

## Short 2 · .vrm wordt .glb (22 s)
Titel: `Blender won't open your VRM file? Rename it`
```
A VRM file is a GLB file with some avatar extras. Make a copy, change .vrm to .glb, and import it in Blender with File, Import, glTF 2.0.

Don't see .vrm at the end of the name? In Windows 11 Explorer, turn on View, Show, File name extensions.
Good to know: the avatar extras, like hair physics and the anime shading, don't come along this way. For a 3D print you don't need them. If you do, use the free VRM add-on for Blender. Keep your original .vrm.
Bones hard to click? Set Bone Dir to Temperance in the import window.

From VRM to a printable STL, in text: https://dortus.com/avatar/gids/vrm-to-stl/?utm_source=yt-short-vrm-2&utm_medium=short&utm_campaign=vrm-stl

Recorded in Blender 5.3. The file icon is a drawing. Avatar: AvatarSample_G (CC0) from OpenGameArt.
#vroid #vrm #blender
```
Tags: `vrm to glb, import vrm blender, open vrm file, vroid to blender, vrm blender without addon, vroid studio, vtuber model blender, vrm to stl`

## Short 3 · niet in T-pose printen (25 s)
Titel: `Don't 3D print your avatar in a T-pose`
```
Pick the pose before you make the STL. In Blender: click the armature, go to Pose Mode, look straight from the front, click an upper arm, press R, bring it down and click to confirm.

To lock it: go back to Object Mode, select the body, the face and the hair, then Object, Convert, Mesh. Save a copy of your file first, because after this the bones no longer move the model.
Front view: press 1 on the numpad, or Ctrl+1 if you see the back.
Bones hard to click? Set Bone Dir to Temperance when you import the .glb.

All steps up to the STL, in text: https://dortus.com/avatar/gids/vrm-to-stl/?utm_source=yt-short-vrm-3&utm_medium=short&utm_campaign=vrm-stl

The figure on the desk is a 3D render, not a photo of a print. An STL has no color. Avatar: AvatarSample_G (CC0) from OpenGameArt.
#vroid #3dprinting #blender
```
Tags: `vroid 3d print, pose vroid in blender, 3d print avatar, t-pose, blender pose mode, vrm to stl, vtuber figure, 3d print character`

## Short 4 · handen zweven · `short-4-v2.mp4` (25 s, X71 en X73)
Gerelateerde video = de lange film "How to Make Two Characters Hold Hands in Blender (VRoid, Free Add-on)" (nieuwe versie, eerst openbaar). **Verplicht:** de stem zegt "The full video shows how", dus zonder gerelateerde video niet plaatsen. Niet voor kinderen. Bron `yt-short-touch-1` staat in `meters/bronnen.py`.
Titel: `Two characters holding hands in Blender? Check this`
```
Posing two characters together? From the front the hands can look fine, while they float or go straight through each other. Hold the middle mouse button and turn around them before you render.

Quick way to get close: click a hand bone in Pose Mode and press the period key on the numpad. The view zooms in and turns around that hand.
No middle mouse button? Drag the ball with the colored axes at the top right.

The hands that meet at the end were posed by Click Together, our own free add-on (early version, Blender 4.2 and newer): https://dortus.com/touch/?utm_source=yt-short-touch-1&utm_medium=short&utm_campaign=touch

It doesn't always work. Hugs are hit and miss, an arm around the shoulder failed on these two, a bare elbow can get a sharp fold, and very close up a few finger edges can still cross. It replaces the pose you have, so save your file first.

The floating and crossing hands are recreated in Blender. Images with a colored background are 3D renders. Characters: AvatarSample_D and AvatarSample_G by VRoid Project, listed as CC0 on OpenGameArt.
#blender #vroid #b3d
```
Tags: `blender pose two characters, characters holding hands blender, blender hands clipping, blender fingers clipping, vroid blender pose, blender couple pose, blender pose mode, blender addon free`
