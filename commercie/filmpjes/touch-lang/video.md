# Uitlegvideo Click Together (touch-lang)

## Titel
How to Make Two Characters Hold Hands in Blender (VRoid)

## Beschrijving
```
Free add-on (Blender 4.2 and newer): https://dortus.com/touch/?utm_source=youtube&utm_medium=video

Two characters that hold hands in Blender: the hands float, or the fingers go through each other. This video shows why that happens, how to fix it by hand with IK, and how to do it with Click Together, our free add-on that searches for a pose where both hands touch.

0:00 Before and after
0:17 Why the hands never meet
0:38 Fix it by hand with IK
1:16 Install Click Together
1:33 Import two VRoid characters
1:59 Make them hold hands
2:25 Check it from every side
2:43 Change the pose, or try another
3:02 What still goes wrong
3:29 Try it yourself

What still goes wrong: in our last test hugs worked for 2 of 4 pairs, and an arm around the shoulder failed on both VRoid pairs. Big heads, long loose hair and wide clothes are hard. It makes a still pose, not an animation, and it does not work on control rigs such as Rigify yet. Save your file first: it replaces the current pose.

By hand with VRoid files: choose Bone Dir "Temperance" in the glTF import settings, otherwise the forearm bone does not end at the wrist. The add-on works with the normal import settings. Use a fresh import for the add-on: it stops when IK is still on the arms. If you see grey balls on the bones after the import, turn off Bones in the viewport overlays menu.

Recorded in Blender 5.3 with Click Together 0.1.4. Waiting time is cut. The voice is computer generated, and we built the add-on with help from AI. Which pose breaks on your characters? Tell us in the comments.

Characters: VRoid models by siroihakumai and AnimeFreak.

#blender #vroid #b3d
```
Bij uploaden: "Altered content" op Yes (computerstem), categorie Howto, niet voor kinderen, miniatuur en ondertitels (.srt) erbij.

## Opnieuw maken
`maak_film.py` (tekst en beeldkeuze), `montage.py` (film), `los.py` en `render.py` (3D-beelden), `neem_op.sh` met `stappen-*.json` (schermopnames), `miniatuur.py`.
