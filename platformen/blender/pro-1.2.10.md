# Click Joints Pro 1.2.10: releasenote (Bram, 28 nov 2026) CONCEPT

**Uitbrengen niet vóór 1.2.9 live staat (ma 30 nov) en de tak `claude/blender-306` op main zit.** Tak `claude/blender-410`.

## Releasenote 1.2.10 (Engels, Gumroad en Superhive), concept
```
Click Joints Pro 1.2.10
- Shoulder, Hip and Neck now work right after Shift + right click on the surface: the ball joint moves to the middle of the limb and turns along the limb, so the arm or leg comes off as its own part. Before, this said "Too thin here for a ball joint".
- Knee, Elbow and Ankle now work with the 3D cursor exactly on the axis of a clean low poly limb (Shift + S, Cursor to Selected on a loop). Before, this could say "Put the 3D cursor inside the mesh".
- A mesh in the wrong unit now shows its size in plain numbers, like "Mesh is 238,000 mm in size", instead of "2.38e+05 mm".
- Tested on Blender 4.2 LTS, 5.2 LTS and 5.3.
```
Bewijs: toetsen `e2e/toetsen_kogel_huid.py` (Shoulder, Hip, Neck op een staand figuur), `e2e/toetsen_as_laagpoly.py` (issue 411) (Knee, Elbow, Ankle op de as) en `e2e/toetsen_maat_leesbaar.py` (issue 412, paneelregel en Convert to mm; gratis code onveranderd, Pro omhult `schaal.maat_mm`); kopersreis van Iris nagedaan (issue 410). Regels over gratis 0.1.3 (tenen, #306) komen erbij bij het samenvoegen.
