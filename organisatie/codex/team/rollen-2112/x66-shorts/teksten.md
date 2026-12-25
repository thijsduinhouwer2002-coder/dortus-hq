# X66 · Drie Shorts uit de film VRM naar STL · vr 25 dec 2026 · CONCEPT, niets geplaatst

Films: `C:/Users/thijs/dortus-lokaal/films-2512/`: `short-2-v2.mp4` en `short-3-v2.mp4` (goedgekeurd door X68); `short-1.mp4` is afgewezen en wacht op een nieuw begin en eind (1080x1920, geen muziek, geen merknaam). Contactbladen: `blad-1.jpg` tot `blad-3.jpg` in deze map (elke halve seconde). Opnieuw maken: `python stem.py <werkmap>` en `python maak.py <werkmap> <lange film>`.

**Bij alle drie:** gerelateerde video = de lange film "VRM to STL: Make Your VRoid Avatar 3D Printable in Blender (Free)" (nummer volgt, dus eerst de lange film openbaar). Niet voor kinderen. Links onder een Short zijn niet klikbaar; de gerelateerde video is de echte route. Gewijzigde inhoud: computerstem, antwoord aan de hoofdchat.
**Vóór plaatsen:** de drie bronnen staan in `meters/bronnen.py` (GEZIEN 25 dec, X68). Tekst van 2 en 3 gekeurd door X68, zie `keuring-x68.md`. Voorstel volgorde (GOK): 3, 2, 1, met een dag of twee ertussen.

## Short 1 · jurk (26 s)
Titel: `Why does my avatar's dress fall apart? (3D print fix)`
```
An avatar's dress is often a flat sheet with no thickness, so it breaks up when you turn the model into one solid mesh. Give it thickness first with the Solidify modifier.

The numbers here: Solidify on Simple, 1.5 mm, for a figure 30 cm tall. At 15 cm, about 1 mm is a good start. Set your scene to millimeters and apply the scale first. Then Object, Convert, Mesh, join with Ctrl+J, and Voxel Remesh at 0.5 mm with Volume off.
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
